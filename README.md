# Real-Time E-Commerce Data Streaming Pipeline using Kafka and Snowflake

## Overview
This project demonstrates a real-time data streaming architecture for an e-commerce platform.  
Order events are generated continuously, streamed through Apache Kafka running in Docker, and ingested into Snowflake using a streaming consumer for near real-time analytics.

The project focuses on event-driven architecture, real-time processing, and cloud-based data warehousing.

---

## Architecture
```

Python Producer → Kafka (Docker) → Python Streaming Consumer → Snowflake

```

- **Kafka** handles real-time event streaming  
- **Docker** provides local, reproducible infrastructure  
- **Snowflake** serves as the analytical data warehouse  

---

## Features
- Real-time order event generation
- Apache Kafka topic-based streaming
- Dockerized Kafka and Zookeeper setup
- Continuous ingestion into Snowflake
- Near real-time analytical querying
- Secure credential handling using environment variables

---

## Technology Stack
- Apache Kafka
- Docker & Docker Compose
- Python
- Snowflake
- Kafka Python Client
- Snowflake Python Connector

---

## Project Structure
```

kafka-snowflake-realtime/
│
├── docker-compose.yml
├── producer/
│   └── orders_producer.py
├── consumer/
│   └── snowflake_consumer.py
├── .gitignore
└── README.md

```

---

## Data Flow
1. A Python producer simulates live e-commerce orders.
2. Events are published to a Kafka topic in real time.
3. A continuously running Kafka consumer reads events.
4. Events are inserted into Snowflake with minimal latency.
5. Analytics queries reflect live incoming data.

---

## Setup Instructions

### Prerequisites
- Docker & Docker Compose
- Python 3.x
- Snowflake account

### Steps
1. Start Kafka and Zookeeper using Docker Compose  
2. Create the Kafka topic  
3. Run the Python producer to generate events  
4. Configure Snowflake credentials as environment variables  
5. Run the Python consumer to ingest data into Snowflake  

---

## Security Considerations
- No credentials are hardcoded
- Sensitive values are managed using environment variables
- `.env` and local configuration files are excluded via `.gitignore`

---

## Use Cases
- Real-time sales analytics
- Streaming data ingestion pipelines
- Event-driven system demonstrations
- Data engineering academic projects

---

## Learning Outcomes
- Understanding of real-time streaming systems
- Hands-on experience with Kafka and Snowflake
- Practical exposure to Dockerized infrastructure
- Secure handling of cloud credentials
- Designing resilient data pipelines

---

## Disclaimer
This project is intended for educational and demonstration purposes.
```

