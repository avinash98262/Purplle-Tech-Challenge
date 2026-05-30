import os

KAFKA_BOOTSTRAP_SERVERS = os.getenv("KAFKA_BOOTSTRAP_SERVERS", "localhost:9092")
TELEMETRY_TOPIC = "store-telemetry"
ANOMALY_TOPIC = "store-anomalies"
MODEL_VARIANT = "yolov8n.pt"  # Production choice for speed/latency balancing