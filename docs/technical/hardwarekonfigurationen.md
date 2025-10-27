# Hardwarekonfigurationen

## Roboterverbindung

### WLAN

- *SSID*: TEMPWLAN
- *Passwort*: 12345678

### SSH

- *Name*: jetson@[ip-adresse]
- *Passwort*: yahboom

### TP Link Router

- *SSID*: Router SEK Team
- *Passwort*: tplink12
- *Admin Passwort*: tplink!

### Rosmaster Address Reservation

- *IP-Adresse*: 192.168.0.111

* * *

## Automatische Routerverbindung

```bash
# 1.
nmcli connection add type wifi ifname wlan0 con-name "MeinWLAN" ssid "Dein_WLAN_SSID"

# 2.
nmcli connection modify "MeinWLAN" wifi-sec.key-mgmt wpa-psk
nmcli connection modify "MeinWLAN" wifi-sec.psk "Dein_WLAN_Passwort"

# 3.
nmcli connection up "MeinWLAN"
```

* * *

## Docker

### Zugriff

```bash
ssh jetson@192.168.0.111
cd ~
./ run_docker.sh
```

### Einklinken

```bash
docker ps
docker exec -it DOCKER_NAME_OR_ID /bin/bash
```

## LiDAR Command

```bash
cd /root/yahboomcar_ros2_ws/software/library_ws/src/sllidar_ros2/launch/
ros2 launch sllidar_ros2 sllidar_launch.py
ros2 topic echo /scan
```
