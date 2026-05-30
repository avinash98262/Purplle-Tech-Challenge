import cv2
from ultralytics import YOLO

class ObjectDetector:
    def __init__(self, model_name="yolov8n.pt"):
        self.model = YOLO(model_name)
        # Class 0 represents 'person' in Common Objects in Context dataset layout
        self.target_class = 0 

    def detect_frames(self, frame):
        results = self.model(frame, verbose=False)[0]
        detections = []
        
        for box in results.boxes:
            if int(box.cls[0]) == self.target_class:
                xyxy = box.xyxy[0].cpu().numpy()
                confidence = float(box.conf[0])
                if confidence > 0.40:
                    x1, y1, x2, y2 = map(int, xyxy)
                    detections.append(([x1, y1, x2 - x1, y2 - y1], confidence, "person"))
        return detections