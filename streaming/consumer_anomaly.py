import json
import os
from kafka import KafkaConsumer, KafkaProducer
from streaming.kafka_config import KAFKA_SERVERS, TELEMETRY_TOPIC, ANOMALY_TOPIC

MAX_THRESHOLD_LIMIT = 15  # Specific anomaly ceiling boundary for layout instances

def start_anomaly_consumer():
    consumer = KafkaConsumer(
        TELEMETRY_TOPIC,
        bootstrap_servers=KAFKA_SERVERS,
        value_deserializer=lambda m: json.loads(m.decode('utf-8')),
        group_id="anomaly-detector-group"
    )
    
    producer = KafkaProducer(
        bootstrap_servers=KAFKA_SERVERS,
        value_serializer=lambda v: json.dumps(v).encode('utf-8')
    )

    for event in consumer:
        payload = event.value
        if payload["occupancy_count"] > MAX_THRESHOLD_LIMIT:
            anomaly_payload = {
                "camera_id": payload["camera_id"],
                "timestamp": payload["timestamp"],
                "trigger_type": "OVER_CROWDING",
                "observed_value": payload["occupancy_count"],
                "limit_ceiling": MAX_THRESHOLD_LIMIT
            }
            producer.send(ANOMALY_TOPIC, value=anomaly_payload)
            producer.flush()

if __name__ == "__main__":
    start_anomaly_consumer()