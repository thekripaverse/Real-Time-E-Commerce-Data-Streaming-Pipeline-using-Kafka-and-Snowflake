from kafka import KafkaProducer
import json
import time
import random
from datetime import datetime

# Kafka Producer Configuration
producer = KafkaProducer(
    bootstrap_servers='localhost:9092',
    value_serializer=lambda v: json.dumps(v).encode('utf-8')
)

products = [
    "Laptop",
    "Mobile Phone",
    "Headphones",
    "Keyboard",
    "Mouse",
    "Monitor"
]

print("Kafka Order Producer Started...")

while True:
    order_event = {
        "order_id": f"ORD{random.randint(1000, 9999)}",
        "user_id": f"U{random.randint(100, 999)}",
        "product": random.choice(products),
        "amount": random.randint(500, 60000),
        "payment_status": "SUCCESS",
        "timestamp": datetime.utcnow().isoformat()
    }

    producer.send("orders_stream", order_event)
    producer.flush()

    print("Sent:", order_event)

    time.sleep(2)
