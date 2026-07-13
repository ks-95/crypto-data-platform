# Real-Time Crypto Data Engineering Pipeline

## Overview

This project is a production-style data engineering pipeline that ingests real-time cryptocurrency data from the CoinGecko API using a Medallion Architecture (Bronze, Silver, Gold).

The pipeline is orchestrated using Apache Airflow, containerized with Docker, stored in PostgreSQL, and visualized in Power BI.

---

## Architecture

```text
CoinGecko API
      ↓
Bronze Layer (Raw JSON)
      ↓
Silver Layer (Cleaned Data)
      ↓
Gold Layer (Business Metrics)
      ↓
PostgreSQL Warehouse
      ↓
Apache Airflow
      ↓
Power BI Dashboard
```

---

## Tech Stack

- Python
- PostgreSQL
- Apache Airflow
- Docker
- Power BI
- Pandas
- SQLAlchemy
- CoinGecko API

---

## Features

- Real-time API ingestion
- Medallion Architecture
- Automated Airflow scheduling
- Dockerized orchestration
- PostgreSQL data warehouse
- Power BI dashboard visualization

---

## Project Structure

```text
crypto-data-platform/
│
├── dags/
├── scripts/
├── data/
├── docs/
├── Dockerfile
├── docker-compose.yaml
├── requirements.txt
└── README.md
```

---

## Run Locally

```bash
docker compose up --build
```

Then open:

```text
http://localhost:8080
```

---

## Power BI Dashboard

![Dashboard](docs/crypto_pipeline-1.png)


## Airflow DAG
![Airflow DAG](docs/airflow.png)
