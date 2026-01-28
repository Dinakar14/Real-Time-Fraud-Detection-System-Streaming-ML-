import json
import time
import random
from kafka import KafkaProducer
from kafka.errors import NoBrokersAvailable

TOPIC = "transactions"
BROKER = "kafka:9092"

# Wait until Kafka is ready
while True:
    try:
        producer = KafkaProducer(
            bootstrap_servers=BROKER,
            value_serializer=lambda v: json.dumps(v).encode("utf-8")
        )
        print("✅ Producer connected to Kafka")
        break
    except NoBrokersAvailable:
        print("⏳ Kafka not ready, retrying...")
        time.sleep(5)

tx_id = 0

while True:
    tx_id += 1
    data = {
        "tx_id": tx_id,
        "amount": random.randint(100, 20000),
        "is_foreign": random.choice([0, 1])
    }

    producer.send(TOPIC, data)
    print(f"📤 SENT → {data}")
    time.sleep(2)
