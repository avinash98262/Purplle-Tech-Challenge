import os

KAFKA_SERVERS = os.getenv("KAFKA_BOOTSTRAP_SERVERS", "localhost:9092")
TELEMETRY_TOPIC = "store-telemetry"
ANOMALY_TOPIC = "store-anomalies"