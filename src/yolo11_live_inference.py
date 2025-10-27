import numpy as np
import cv2 as cv
from ultralytics import YOLO
from PIL import Image
from threading import Thread

DEFAULT_CONF: float = 0.35 # default confidence threshold to be used during YOLO object detection
video_path: str = r"http://192.168.0.111:8080?action=stream"
model: YOLO = YOLO(r"/home/spe/spe/best.pt")

def predict(chosen_model, img, classes=[], confidence=DEFAULT_CONF):
    if classes:
        results: list = chosen_model.predict(img, classes=classes, conf=confidence)
    else:
        results: list = chosen_model.predict(img, conf=confidence)

    return results


def predict_and_detect(chosen_model, img, classes=[], confidence_treshold=DEFAULT_CONF):
    results: list = predict(chosen_model, img, classes, conf=confidence_treshold)

    

    for result in results:
        for box in result.boxes:
            x_min, y_min, x_max, y_max = int(box.xyxy[0][0]), int(box.xyxy[0][1]), int(box.xyxy[0][2]), int(box.xyxy[0][3])
            x_center = (x_min + x_max) // 2
            y_center = (y_min + y_max) // 2
            if classes[0]:
                cv.rectangle(img, (x_min, y_min), (x_max, y_max), (255, 0, 0), 2),

                cv.putText(img, f"{result.names[int(box.cls[0])]}",
                            (x_min, y_min - 10), cv.FONT_HERSHEY_PLAIN, 1, (255, 0, 0), 1)
                            
            elif classes[1]:
                cv.rectangle(img, (x_min, y_min), (x_max, y_max), (0, 255, 0), 2),

                cv.putText(img, f"{result.names[int(box.cls[0])]}",
                            (x_min, y_min - 10), cv.FONT_HERSHEY_PLAIN, 1, (0, 255, 0), 1)
            elif classes[2]:
               cv.rectangle(img, (x_min, y_min), (x_max, y_max), (0, 0, 255), 2),

               cv.putText(img, f"{result.names[int(box.cls[0])]}",
                            (x_min, y_min - 10), cv.FONT_HERSHEY_PLAIN, 1, (0, 0, 255), 1)
            
            print(f"Objekt erkannt: {result.names[int(box.cls[0])]} - Zentrum: ({x_center}, {y_center})")
            
    return img, results


def create_video_writer(video_cap, output_filename):
    # die Breite, Höhe und fps der Bilder im Videostrom zu erfassen.
    frame_width: int = int(video_cap.get(cv.CAP_PROP_FRAME_WIDTH))
    frame_height: int = int(video_cap.get(cv.CAP_PROP_FRAME_HEIGHT))
    fps: int = int(video_cap.get(cv.CAP_PROP_FPS))

    # Initialisierung des FourCC und eines Video-Writer-Objekts
    fourcc = cv.VideoWriter_fourcc(*'MP4V')
    writer = cv.VideoWriter(output_filename, fourcc, fps,
                             (frame_width, frame_height))

    return writer


class ThreadedCamera(object):
    def __init__(self, source = 0):

        self.capture = cv.VideoCapture(source)

        self.thread = Thread(target = self.update, args = ())
        self.thread.daemon = True
        self.thread.start()

        self.status = False
        self.frame  = None


    def update(self):
            while True:
                if self.capture.isOpened():
                    (self.status, self.frame) = self.capture.read()


    def grab_frame(self):
            if self.status:
                return self.frame
            return None 

# lese das Bild
#image_path: str = r"/home/spe/spe/bottles.jpg"
#image = cv.imread(image_path)
#if image is None:
    #print("Bild konnte nicht gefunden werden")
    #exit()

# lese das Video
#output_filename: str = r"/home/spe/spe/output.mp4"
#video_path = "http://192.168.0.111:8080?action=stream"
#cap = cv.VideoCapture(video_path)
#cap.set(cv.CAP_PROP_BUFFERSIZE,1)
#writer = create_video_writer(cap, output_filename)

#if not cap.isOpened():
    #print("Stream konnte nicht geöffnet werden")
#else: 
     #print("Stream geöffnet")
     #while True:
         #ret, frame = cap.read()
         #if not ret:
             #print("Kein Frame empfangen")
             #break
         #cv.imshow(frame)

         #if cv.waitKey(1) & 0xFF == ord('q'):
            #break


if __name__ == '__main__':
    stream_link = "http://192.168.0.111:8080?action=stream"
    streamer = ThreadedCamera(stream_link)

    while True:
        frame = streamer.grab_frame()
        if frame is not None:
            result_img, _ = predict_and_detect(model, frame, classes=[], confidence_treshold=DEFAULT_CONF)
            cv.imshow("Context", result_img)
        cv.waitKey(1) 
  
#output_path = "/home/spe/spe/ergebnis.jpg"
#cv.imwrite(output_path, result_img)
cap.release()
#writer.release()
cv.destroyAllWindows()