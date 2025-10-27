# LiDAR
>
> Der Radar

## Command Line Access

```sh
cd /root/yahboomcar_ros2_ws/software/library_ws/src/sllidar_ros2/launch/
ros2 launch sllidar_ros2 sllidar_launch.py
ros2 topic echo /scan
```

---

## Ausgabe

- Header
- Distanzen der Scans reihum
- Stärke des wieder gefangenen Lichts (?)

---

## Informationen

- Vorne (in Laserpointerrichtung) ist beim Radar 0°. Er dreht sich im Uhrzeigersinn, also hat man "rechts" > 0° und "links" < 360° (programmier-technisch gesehen, da 0° und 360° im Restklassenring 360 das gleiche wären).
- Mit einem Blatt Papier hinten dran kann man das Scannen von nahe-gelegenen Objekten erleichtern.
- **RVIZ** visualisiert die Daten des Radars.
- Navigation durch den Raum wird womöglich mittels (Richtungs-)Vektoren umgesetzt. Für die einzelnen Himmelsrichtungen kann man die Vektoren $[1,0], [0,1], [-1,0], [0,-1]$ nutzen.

---

## RPLidar

- **Bewegungsrichtungen**: Können manipuliert werden mittels ```set_car_run(state, speed)```.
  - *state* = [1, 2, 3] -> [Vorwärtsgang, Rückwärtsgang, Seitwärtsgang] 

### Buffer
- **Problem**: ```info = "Data in buffer, you can't have info ! Run clean_input() to emptied the buffer."```
- **Lösung**: Ausführung des folgenden Skripts innerhalb der *rplidar.py*:
```python3
lidar.start() # Versuche mal, das nochmal auszuführen, wenn der LiDAR gestartet wurde, er sollte ggf. einen Hinweis liefern
lidar.clean_input()
``` 
