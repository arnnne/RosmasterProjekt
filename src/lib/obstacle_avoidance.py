from CarWithEmergencyStop import Car
from time import sleep

def kaese(car: Car):
    while True:
        if (car.obstacle_right and car.obstacle_left and car.obstacle_front_left and car.obstacle_front_right):
            car.setRunning(0)
            is_Wall()
        elif (car.obstacle_front_right and car.obstacle_front_left):
            car.setRunning(0)
            runRight()
        elif (car.obstacle_front_right):
            car.setRunning(0)
            runLeft()
        elif (car.obstacle_front_left):
            car.setRunning(0)
            runRight()

        car.setRunning(1)
    
def runLeft():
    car.setRotating(-30)
    sleep(0.5)
    car.setRotating(0)
    car.setRunning(1)
    sleep(0.5)
    car.setRunning(0)
    car.setRotating(30)
    sleep(0.5)
    car.setRotating(0)

def runRight():
    car.setRotating(30)
    sleep(0.5)
    car.setRotating(0)
    car.setRunning(1)
    sleep(0.5)
    car.setRunning(0)
    car.setRotating(-30)
    sleep(0.5)
    car.setRotating(0)

def is_Wall():
    car.setRotating(30)
    sleep(0.5)
    car.setRotating(0)
    car.setRunning(1)
    sleep(1)
    car.setRunning(0)
    car.setRotating(30)
    sleep(0.5)
    car.setRotating(0)

car = Car()
kaese(car)