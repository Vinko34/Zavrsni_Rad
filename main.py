from ultralytics import YOLO
model = YOLO("yolov8n.yaml")
results = model.train(
    data=r"C:\Users\matij\OneDrive\data\config.yaml",
    epochs=100
)
