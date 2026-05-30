import json
from kafka import KafkaConsumer
from sqlalchemy import create_engine, text
from streaming.kafka_config import KAFKA_SERVERS, TELEMETRY_TOPIC

DATABASE_URI = os.getenv("DATABASE_URL", "postgresql://store_admin:admin_password@localhost:5432/store_intelligence")
engine = create_engine(DATABASE_URI)

def start_analytics_consumer():
    consumer = KafkaConsumer(
        TELEMETRY_TOPIC,
        bootstrap_servers=KAFKA_SERVERS,
        value_deserializer=lambda m: json.loads(m.decode('utf-8')),
        group_id="analytics-persist-group"
    )

    with engine.connect() as connection:
        connection.execute(text("""
            CREATE TABLE IF NOT EXISTS store_metrics (
                id SERIAL PRIMARY KEY,
                camera_id VARCHAR(50),
                timestamp TIMESTAMP,
                occupancy_count INT,
                raw_payload JSONB
            );
        """))
        connection.commit()

    for event in consumer:
        data = event.value
        with engine.connect() as connection:
            connection.execute(
                text("""
                    INSERT INTO store_metrics (camera_id, timestamp, occupancy_count, raw_payload)
                    VALUES (:camera_id, TO_TIMESTAMP(:ts), :count, :payload);
                """),
                {
                    "camera_id": data["camera_id"],
                    "ts": data["timestamp"],
                    "count": data["occupancy_count"],
                    "payload": json.dumps(data)
                }
            )
            connection.commit()

if __name__ == "__main__":
    start_analytics_consumer()