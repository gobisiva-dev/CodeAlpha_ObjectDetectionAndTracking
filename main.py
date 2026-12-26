from ultralytics import YOLO
model = YOLO("yolo11n.pt")
model.track(source=0, show=True)