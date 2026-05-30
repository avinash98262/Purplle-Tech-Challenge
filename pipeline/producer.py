import json
from kafka import KafkaProducer
from pipeline.config import KAFKA_BOOTSTRAP_SERVERS

class EventProducer:
    def __init__(self):
        self.producer = KafkaProducer(
            bootstrap_servers=KAFKA_BOOTSTRAP_SERVERS,
            value_serializer=lambda v: json.dumps(v).encode('utf-8')
        )

    def emit_event(self, topic, payload):
        self.producer.send(topic, value=payload)
        self.producer.flush()