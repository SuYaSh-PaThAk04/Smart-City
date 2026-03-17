import cv2
import requests
from ultralytics import YOLO

model = YOLO("yolov8n.pt")

def detect(frame):

    results = model(frame)

    for r in results:
        for box in r.boxes:

            label = model.names[int(box.cls[0])]

            event = {
                "type": label,
                "x": 10,
                "z": 20
            }

            requests.post(
                "http://127.0.0.1:5000/report",
                json=event
            )

    return frame