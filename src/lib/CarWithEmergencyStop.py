from concurrent.futures import ThreadPoolExecutor
from threading import Lock
from rplidar import RPLidar
import threading
import time
from queue import Queue
from typing import cast

# Import der Steuerungsbibliothek (Auto)
from Car_Serial_Lib import Rosmaster

class LidarResult:
    def __init__(self, crashed: bool, car_should_run: bool, obstacle_front: bool, rotation_speed: int):
        self.crashed = crashed
        self.car_should_run = car_should_run
        self.obstacle_front = obstacle_front
        self.rotation_speed = rotation_speed
        

class Car:

    def __init__(self):
        # Boolesche Variablen für Hinderniserkennung
        self.obstacle_front = False
        self.obstacle_front_left = False
        self.obstacle_front_right = False
        self.obstacle_left = False
        self.obstacle_right = False
        self.crashed = False
        self.rotation_speed = 0

        # Generelle Geschwindigkeit
        self.car_speed = 13

        # Sperre für Thread-Sicherheit
        self.lock = Lock()

        # Lidar-Konfiguration
        self.lidar = RPLidar('/dev/rplidar')
        self.car = Rosmaster()
        self.car.set_colorful_effect(6)

        self.car_should_run = False

        # Hinderniserkennungsparameter
        self.minDist = 300
        self.minDistDeadSp = 195
        self.obsAngle = 22
        self.obsAngleDeadSp = 42
        self.angleBehind = 50

        self.thread_lidar = threading.Thread(target=self.lidar_scan)
        self.thread_motor = threading.Thread(target=self.update_motors)

        self.queue = Queue()

        self.thread_lidar.start()
        self.thread_motor.start()

    def __update_motors(self):
        self.queue.put(LidarResult(self.crashed, self.car_should_run, self.obstacle_front, rotation_speed=self.rotation_speed))

    def setRunning(self, run: bool):
        with self.lock:
            self.car_should_run = run
            self.rotation_speed = 0
        self.__update_motors()

    # Negative is counter clockwise, positive is clockwise. Valid input range: [-100; 100]
    def setRotating(self, speed: int):
        self.rotation_speed = speed
        self.car_should_run = False
        self.__update_motors()


    def lidar_scan(self):
        self.lidar.clean_input()

        try:
            for i, scans in enumerate(self.lidar.iter_scans()):
                # Sperre für Zugriff auf boolesche Variablen
                # Reset der Hindernisflags
                obstacle_front = False
                obstacle_front_left = False
                obstacle_front_right = False
                obstacle_left = False
                obstacle_right = False

                # Scandaten durchgehen und Richtungen zuweisen
                for scan in scans:
                    quality, angle, dist = scan
                    if (angle >= (360 - self.obsAngle) or angle <= (0 + self.obsAngle)) and dist > 0 and dist < self.minDist:
                        obstacle_front = True
                    elif (angle >= (360 - self.obsAngleDeadSp) or angle <= (0 + self.obsAngleDeadSp)) and dist > 0 and dist < self.minDistDeadSp:
                        obstacle_front = True
                    elif (angle > (180 + self.angleBehind) and angle < (360 - self.obsAngleDeadSp)) and dist > 0 and dist < self.minDist:
                        obstacle_left = True
                    elif (angle > (360 - self.obsAngleDeadSp) and angle < (360 - self.obsAngle)) and dist > self.minDistDeadSp and dist < self.minDist:
                        obstacle_left = True
                    elif (angle < (180 - self.angleBehind) and angle > (0 + self.obsAngleDeadSp)) and dist > 0 and dist < self.minDist:
                        obstacle_right = True
                    elif (angle < (0 + self.obsAngleDeadSp) and angle > (0 + self.obsAngle)) and dist > self.minDistDeadSp and dist < self.minDist:
                        obstacle_right = True

                with self.lock:
                    self.obstacle_front = obstacle_front
                    self.obstacle_right = obstacle_right
                    self.obstacle_left = obstacle_left
                    self.obstacle_front_left = obstacle_front_left
                    self.obstacle_front_right = obstacle_front_right
                self.__update_motors()

        except Exception as e:
            print("Exception occurred in lidar_scan:", e)

        finally:
            # print("finally")
            with self.lock:
                self.crashed = True
            self.__update_motors()
            self.lidar.stop()
            self.lidar.stop_motor()
            self.lidar.disconnect()

    def update_motors(self):
        lastMotorState = False
        lastRotationSpeed = 0

        while True:
            data = cast(LidarResult, self.queue.get(block=True))

            crashed = data.crashed
            car_should_run = data.car_should_run
            obstacle_front = data.obstacle_front
            rotation_speed = data.rotation_speed

            # print("Updating motors...")
            # print("car_should_run: "+str(car_should_run))
            # print("obstacle_front: "+str(obstacle_front))
            # print("crashed: "+str(crashed))
            # print("rotation_speed: "+str(rotation_speed))
            # Important crash detection first

            canRun = (not crashed) and (not obstacle_front) 
            motorState = canRun and car_should_run and (rotation_speed == 0)

            if(motorState == lastMotorState and lastRotationSpeed == rotation_speed):
                # print("No updates needed")
                continue

            if(rotation_speed != 0):
               self.car.set_car_run(6 if rotation_speed > 0 else 5, abs(rotation_speed)) 
            else:
                self.car.set_car_run(1 if motorState else 0, self.car_speed)

            lastMotorState = motorState
            lastRotationSpeed = rotation_speed

            # print("Motors updated")

if __name__ == "__main__":

    car = Car()
    car.setRunning(True)


    x = True
    while True:
        time.sleep(5)
        x = not x
        # print("Changing car should run to "+str(x))
        car.setRunning(x)