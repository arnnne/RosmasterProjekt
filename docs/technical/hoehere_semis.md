# Höhere Semester "Interview"

## Yannes und Annika

- Gruppe die den Roboter dazu gebracht, durch ein Labyrinth mit Tiles durchzufahren + Karte aufbauen + Labyrinth Exploration
- LiDAR für Kollisionserkennung
- Kamera für Straßenerkennung
- Klassische Computer Vision + Edge Detection (ohne ML)
  - mittels CNN mit zwei Schichten => Art von Kreuzung erkannt(T-Kreuzung, vierer-Kreuzung, Kurven)
  - Kameradaten abgegriffen, an Server-Laptop gesendet
  - Wege müssen kontrastreich sein
  - Trainingsdaten selbst aufgenommen (~ 3.000 Bilder)
  - LINIEN wurden ins CNN reingespeisst
  - Hauptproblem: Roboter hat Drift, Räder ungearde, Motoren ungleich, kann nicht gut gerade fahren
  - Gyroskop nicht kalibriert
  - Kalman-Filter? Rohe Daten über Serial Bus, hilft bei der Kalibrierung von Daten (wenn wir wollen dass der Roboter "gerader" fährt)
- Einzige Ross-Funktion vom Gyroskop
- Latenzzeiten bei Kommandos während des Fahrens beachten
- Mit Tiefenkamera + LiDAR kann ich Abstand vom Stoppschild messen
- Nutzt das 5G Netz für mehr Bandbreite
- Karte war graph-basiert (jede Tile Knoten im Graphen)
- Es muss möglich sein, Roboter im Raum zu tracken
- Siehe: **ArUco** Marker
- Nicht LLMs für Kommandoerkennung (zu komplex)
- Yahboom Mikro grottig
- - 720p Bilder gesendet, gar nich so viel Latenz

* * *

## Dreier Gang

-ROSCONTAINER, Python auf Roboter nimmer mehr verwendent
- Nur ein einziges (GO) Modul aufm Roboter
- Kameraauflösung heruntergeschraubt
- Keine Berechnungen auf dem Roboter
- Nagle Algorithmus deaktivieren für schnellere Versendung von TCP Packeten
- Mit UDP gehen Frames verloren
- Ros kann auch mit C++ programmiert werden
- Kamera über Ros anzusprechen lastet System aus (lieber: direkt ansprechen)
- Wenn Batterie auf leer zuläuft, kann man Motoren / LED-Leiste nimmer mehr ansteuern
- Kamera auf Host nimmer mehr verwendbar, nur aufm Docker Container
- OLED Screen ggf. killen mit htop (verbraucht ca. 10% der CPU)
- Würden nichts aufm Roboter machen, da limitierte Graphikkarte, CLI mit SSH ist aber noch okay
- CI/CD Pipelines
- Hat auf Git nachgeschaut, ob neues Update, es dann gepullt, wurde dann neugestartet
- Näher dran als 10 cm ist schwer, weiter weg als 10 Meter(?) schwer
- Nicht zu schnell unterwegs sein, damit LiDAR Hindernisse rechtzeitig registrieren kann.
- LiDAR hat eigenes Koordinantesystem (Kamera ebenso) => Transformation notwendig!
- **GPIO Pin #13 (auf dem Board) ist auf GPIO PIN #14 gemappt => man beachte darauf, s ersparrt graue Haare!**
- Termius SSH Client praktisch, da mehrere SSH Verbindungen und SFTP Support => kann man sich über *GitHub Student Developer Pack*
- Eigenes Git sinnvoll, da man auf code.siemens.com eingeschränkten Zugriff (auf ARM?) hat
- Object Detection mit YOLO v4 schnell
- **Kameraauflösung**: 720p 24 Hz
- Sprachein-und Ausgabe schwierig (auch das Ansprechen vom Buzzer)
- **Docker Container hat keinen großen Overhead (ROS schon viel eher), wenn man den abschaffen möchte, hat man ggf. 1-2 Wochen mehr Arbeit**
- Wer mit C++ programmieren möchte - SiemensGPT kann das gut übersetzen
- RPLidar hat gut funktioniert, man musste jedoch eine Reihenfolge beachten, das Problem war: er hat manchmal eine Exception geworfen, **MAN MUSS DEN KORREKT BEENDEN, SONST WIRD BUFFER NICHT LEER**
- Object Detection lieber extern machen, da Performance aufm Roboter suckt
- Kamera-Stream herunterfahren für mehr Performance

## Fazit

- Docker-Container-Abschaffung gut überdenken! Minimaler Performance-Boost, viel Arbeit!
- Lösung zu LiDAR Buffer in den Notizen.
- Lieber nicht zu viel auf dem Roboter durchführen, er hat nicht so viel Rechenleistung