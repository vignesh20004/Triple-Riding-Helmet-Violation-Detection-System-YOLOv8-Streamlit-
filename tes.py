
from ultralytics import YOLO
import cv2

model = YOLO("models/best.pt")

results = model.predict(source="test/images/3_jpg.rf.74b3a814b371d4df94f98b110e42cc83.jpg", conf=0.4, show=True)
print(results[0].boxes)
