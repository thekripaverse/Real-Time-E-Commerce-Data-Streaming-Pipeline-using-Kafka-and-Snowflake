from kafka import KafkaConsumer
import json
import snowflake.connector
from datetime import datetime
import os
# Kafka Consumer
consumer = KafkaConsumer(
    'orders_stream',
    bootstrap_servers='localhost:9092',
    value_deserializer=lambda m: json.loads(m.decode('utf-8')),
    auto_offset_reset='latest',
    enable_auto_commit=True
)

# Snowflake Connection
conn = snowflake.connector.connect(
    user=os.getenv("SNOWFLAKE_USER"),
    password=os.getenv("SNOWFLAKE_PASSWORD"),
    account=os.getenv("SNOWFLAKE_ACCOUNT"),
    warehouse="STREAM_WH",
    database="ECOMMERCE_DB",
    schema="STREAMING"
)

cursor = conn.cursor()

print("Kafka → Snowflake Consumer Started...")

for message in consumer:
    order = message.value

    insert_sql = """
    INSERT INTO ORDERS_RAW
    (order_id, user_id, product, amount, payment_status, timestamp)
    VALUES (%s, %s, %s, %s, %s, %s)
    """

    cursor.execute(
        insert_sql,
        (
            order['order_id'],
            order['user_id'],
            order['product'],
            order['amount'],
            order['payment_status'],
            order['timestamp']
        )
    )

    print("Inserted:", order)
