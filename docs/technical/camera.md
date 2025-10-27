# Kamera [^1]

## Kerndaten

- **Hersteller**: Orbbec
- **Model**: Astra Pro Plus - 3D Depth Camera
- **Anschluss**: USB
- **RGB-Auflösung**: 1280x960
- **3D-Auflösung**: 640x480
- **FPS**: max. 30 FPS
- **Preis**: 150$

* * *

## Einrichtung
>
> **Host**: Die Ubuntu-Linux-Distribution auf dem Bewegungsroboter, deren GUI angezeigt wird, wenn man sich auf dem Roboter mit dem HDMI Kabel anschließt.

- Damit der Host die Kamera erkennen kann, muss beim Hochfahren des Docker-Containers das Astra-Gerät hochgefahren werden. Dafür muss vom Host die Datei *"/etc/udev/rules.d/56 orbbec-usb rules"* hin zu *"/etc/udev/rules.d"* in der neuen Umgebung herüberkopiert werden und anschließend das System neugestartet werden.
Nun müssten wir das Programm starten können, mit dem die Kamera Bilder von Außen einlesen kann.

```bash
# Navigiere hin zum Ort, wo das Programm sich befindet
cd /root/yahboomcar_ros2_ws/software/library_ws/src/ros2_astra_camera/astra_camera/launch/

# Programm starten (im Falle von Astra Pro Plus)
ros2 launch astra_camera astro_pro_plus.launch.xml	
```

Während die Kamera läuft, kann man sich Topics ausgeben lassen mithilfe des Befehls:

```bash
ros2 topic list
```

- Die wichtigsten Topics sind folgende:
  - */camera/color/image_raw*: RGB color image data
  - */camera/depth/image_raw*: Depth image data
  - */camera/depth/points*: Depth point cloud data
  - */camera/ir/image_raw*: IR infrared image data

* * *

## Anzeige

- Um Kamera-Aufnahmen sehen zu können, können wir die Funktionalität vom **rqt_Image_View Tool** nutzen, in dem wir in den Docker Terminal eingeben:

```bash
ros2 run rqt_image_view rqt_image_view
```

## OpenCV
>
> foobar

## FFmpeg

### Kamerazugriff
> Hier nun Hinweise, direkt auf den Stream zugreifen (/dev/video0) und die Daten weiterzuleiten und die Kamera-Auflösung direkt in der Kamera zu reduzieren, um die Datenmenge zu reduzieren:

 ``` bash
ffmpeg -f v4l2 -i /dev/video0 -c:v copy -f mpegts tcp://<client_ip>:<client_port> # Client-IP: 192.168.0.111 ; Client-Port: 5 000
# By using -c:v copy, you're telling FFmpeg to copy the video stream directly without re-encoding, which means it will use whatever bitrate and framerate the camera is set to produce.
```
``` bash
v4l2-ctl --device=/dev/video0 --set-fmt-video=width=1920,height=1080,pixelformat=1 v4l2-ctl --device=/dev/video0 --set-parm=30
# These commands set the resolution to 1920x1080 and the framerate to 30 frames per second. The pixelformat=1 sets the pixel format to a specific format (you will need to know the appropriate value for your camera).
```

``` bash
# To change the pixel format for a video device in Linux, you can use the v4l2-ctl utility, which provides a command-line interface to the Video4Linux2 (V4L2) driver. The pixel format determines how the pixels are encoded and represented in the video stream.
v4l2-ctl --device=/dev/video0 --list-formats-ext
```

``` bash
# First, find out which pixel formats are supported by your camera:
v4l2-ctl --device=/dev/video0 --list-formats # This will provide a list of supported pixel formats with their respective index numbers.
```
From the list, you can choose a pixel format. Each format has a four-character code (FourCC) that uniquely identifies it. Set the Pixel Format by using the option:

``` bash
--set-fmt-video # You need to provide the pixel format as a FourCC code.
```

``` bash
# For example, if you want to set the format to MJPEG, which typically has the FourCC code 'MJPG', you would use the following command:
v4l2-ctl --device=/dev/video0 --set-fmt-video=pixelformat=MJPG
```

``` bash
# After setting the pixel format, you can verify the current settings using:
v4l2-ctl --device=/dev/video0 --get-fmt-video
```