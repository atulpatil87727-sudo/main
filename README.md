# SentinelStream – Week 1

SentinelStream is a FastAPI-based backend prototype for real-time fraud detection in financial transactions.

## Features
- REST API for transaction processing
- Basic rule-based fraud detection
- Input validation using Pydantic
- API testing using Swagger UI

## Tech Stack
- Python
- FastAPI
- Pydantic
- Uvicorn

## How to Run
```bash
uvicorn app:app --reload


Got it 👍 — let’s keep this **simple, clean, and professional**, exactly what trainers expect.
Below is a **short Week-2 section** you can paste **directly under Week-1** in the same `README.md`.

---

## 🔹 Week 2 – Database & Caching Integration

### Objective

Extend the fraud detection backend by adding **PostgreSQL** for data storage and **Redis (Memurai)** for caching to improve performance.

### Tech Stack

* **FastAPI** – REST API framework
* **PostgreSQL** – Store transaction data
* **SQLAlchemy (Async)** – Database ORM
* **Redis (Memurai)** – Cache transaction status
* **Uvicorn** – ASGI server

### What Was Implemented

* Connected FastAPI with PostgreSQL using async SQLAlchemy
* Created `transactions` table using `init_db.py`
* Implemented rule-based fraud detection (amount > 10000)
* Added Redis caching for faster fraud status lookup
* Exposed APIs with Swagger UI

### API Endpoints

* `POST /transaction` – Create and analyze a transaction
* `GET /health` – Service health check
* `GET /docs` – Swagger API documentation

### Learning Outcomes

* Understood async database operations
* Learned Redis caching concepts
* Designed a relational data schema
* Practiced real-world Git workflow
 
 ## Week 3 – Intelligence Layer (ML & Rules)

In Week 3, the project was extended with an intelligence layer for advanced fraud detection.

### Implemented Features
- Rule Engine for threshold-based fraud detection
- Machine Learning integration using Isolation Forest
- Real-time risk scoring (0.0 – 1.0)
- Combined ML + Rule decision logic
- PostgreSQL for permanent storage
- Redis (Memurai) for caching fraud decisions

### Technologies Used
- FastAPI
- PostgreSQL
- Redis (Memurai)
- SQLAlchemy AsyncIO
- Scikit-learn (Isolation Forest)

### Outcome
The system can now detect suspicious transactions using both static rules and ML-based anomaly detection in real time.

# SentinelStream – Fraud Detection System (Week 4 – Final)

## Overview
SentinelStream is a production-style fraud detection system built using FastAPI.  
It combines **rule-based validation** and **machine learning–based risk scoring** to detect suspicious financial transactions in real time.  

The project is developed incrementally from **Week 1 to Week 4**, moving from basic APIs to a production-ready, containerized system.

---

## Architecture
FastAPI (API Layer)  
PostgreSQL (Persistent Transaction Ledger)  
Redis (Caching & Rate Control)  
Scikit-learn (ML Risk Scoring)  
Docker & Docker Compose (Deployment)

---

## Tech Stack
- FastAPI
- PostgreSQL
- Redis
- SQLAlchemy (Async)
- Scikit-learn
- Docker
- PyTest

---

## Features

### Core Features (Week 1)
- Transaction creation API
- Secure transaction logging
- Health check endpoint

### Production Enhancements (Week 2)
- Redis caching for faster access
- Async PostgreSQL integration
- Clean service-layer separation

### Intelligence Layer (Week 3)
- Rule Engine for fraud rules
- Machine Learning risk scoring (Isolation Forest)
- Risk score range: **0.0 – 1.0**
- Combined decision logic (Rules + ML)

### Finalization & Deployment (Week 4)
- Dockerized application
- Environment-based configuration (`.env`)
- API authentication using headers
- Automated testing with PyTest
- Production-ready folder structure

---

## Fraud Detection Logic

1. **Rule Engine**
   - Example: High transaction amount triggers suspicion.
   - Fast, deterministic checks.

2. **ML Risk Scoring**
   - Pre-trained Isolation Forest model.
   - Returns a probability-like risk score between **0.0 and 1.0**.

3. **Final Decision**
   - If rule = `SUSPICIOUS` OR risk score > `0.7`
   - Transaction is marked as `HIGH_RISK`
   - Otherwise `NORMAL`

---

## API Security
All protected endpoints require an API key.

 
