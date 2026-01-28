# Real-Time-Fraud-Detection-System-Streaming-ML-
A production-style real-time fraud detection system that simulates how fintech companies detect fraudulent transactions using streaming data pipelines.

The system ingests live transactions via Apache Kafka, processes them using Spark Structured Streaming, applies ML-based fraud logic, and visualizes results on a real-time Streamlit dashboard.
All services are Dockerized for easy deployment.

📌 Key Features

Real-time transaction streaming using Kafka

Streaming ML inference using Spark Structured Streaming

Fraud detection logic (rule-based, ML-ready)

Live Streamlit dashboard with charts & metrics

Fully containerized using Docker & Docker Compose

Production-style, fault-tolerant architecture

🧠 System Architecture
Kafka Producer (Python)
        │
        ▼
Kafka Topic (transactions)
        │
        ├── Spark Structured Streaming (Fraud Detection ML)
        │
        └── Streamlit Dashboard (Live Visualization)

🛠️ Tech Stack
Technology	Purpose
Python	Core programming language
Apache Kafka	Real-time data ingestion
Apache Spark	Streaming data processing
Spark Structured Streaming	Micro-batch streaming ML
Streamlit	Real-time dashboard
Docker & Docker Compose	Containerization & orchestration
📂 Project Structure
fraud_streaming_system/
│
├── docker-compose.yml
│
├── producer/
│   ├── Dockerfile
│   └── producer.py
│
├── spark/
│   ├── Dockerfile
│   └── stream_processor.py
│
└── dashboard/
    ├── Dockerfile
    └── app.py

🚀 How to Run the Project
✅ Prerequisites

Docker Desktop (WSL enabled on Windows)

Minimum 8 GB RAM recommended

🔹 Step 1: Clone Repository
git clone <your-repository-url>
cd fraud_streaming_system

🔹 Step 2: Clean Old Containers (Important)
docker compose down -v
docker system prune -af

🔹 Step 3: Build All Services
docker compose build --no-cache

🔹 Step 4: Start the System
docker compose up

🔹 Step 5: Verify Containers
docker ps


Expected services:

Kafka

Zookeeper

Producer

Spark

Dashboard

🔹 Step 6: Open Dashboard
http://localhost:8501

📊 Dashboard Capabilities

📦 Total transaction count

🚨 Fraud vs Safe transaction count

📈 Transaction amount over time

📊 Fraud distribution bar chart

📋 Live transaction table with fraud highlighting

🧪 Sample Output
Producer Logs
📤 SENT → {'tx_id': 18, 'amount': 15432, 'is_foreign': 1}

Spark Logs
===== BATCH 18 | rows=1 =====
🚨 ML FRAUD DETECTED → tx=18, amount=15432, foreign=1

🧠 Fraud Detection Logic

Current fraud logic (ML-ready):

if amount > 7000 or is_foreign == 1:
    FRAUD
else:
    SAFE

Why this approach?

Rule-based logic is common in early fraud systems

Easy to replace with ML models (XGBoost, Logistic Regression)

Hybrid rule + ML systems are industry standard
