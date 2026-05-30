import cv2
import time
import argparse
from pipeline.detector import ObjectDetector
from pipeline.tracker import FrameTracker
from pipeline.producer import EventProducer
from pipeline.config import TELEMETRY_TOPIC

def execute_pipeline(video_path, camera_id):
    capture = cv2.VideoCapture(video_path)
    detector = ObjectDetector()
    tracker = FrameTracker()
    emitter = EventProducer()

    while capture.isOpened():
        success, frame = capture.read()
        if not success:
            break

        timestamp = time.time()
        detections = detector.detect_frames(frame)
        tracked_objects = tracker.update_tracks(detections, frame)

        payload = {
            "camera_id": camera_id,
            "timestamp": timestamp,
            "occupancy_count": len(tracked_objects),
            "tracked_entities": [
                {"track_id": tid, "box": info["bbox"]} for tid, info in tracked_objects.items()
            ]
        }
        
        emitter.emit_event(TELEMETRY_TOPIC, payload)
        time.sleep(0.033)  # Emulate real-time ingestion around ~30 FPS profile

    capture.release()

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--video", type=str, required=True)
    parser.add_argument("--camera", type=str, required=True)
    arguments = parser.parse_args()
    execute_pipeline(arguments.video, arguments.camera)