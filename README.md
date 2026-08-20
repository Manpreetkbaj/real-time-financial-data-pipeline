# Real-Time Financial Data Pipeline

A portfolio-grade streaming data engineering project that simulates market trades, publishes them to Kafka, validates and enriches events, and loads analytics-ready data into Snowflake-compatible tables.

## Architecture

Producer (Python) -> Kafka -> Stream Processor -> Snowflake/Local Analytics Store

## Highlights
- Python event producer with realistic synthetic trade data
- Kafka-based streaming architecture
- Schema validation and data-quality checks
- Idempotent event IDs and retry-friendly processing
- SQL analytics models for trade volume and notional exposure
- Docker Compose for local Kafka
- Pytest unit tests and GitHub Actions CI

## Tech Stack
Python, Kafka, Docker, SQL, Snowflake-ready SQL, Pytest, GitHub Actions

## Quick Start
```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\\Scripts\\activate
pip install -r requirements.txt
python src/generate_trades.py --count 10
pytest
```

## Example Event
```json
{"trade_id":"TRD-100001","symbol":"AAPL","side":"BUY","quantity":250,"price":221.42,"currency":"USD"}
```

## Portfolio Value
This project demonstrates streaming ingestion, event design, data quality, reproducible local development, analytics modeling, and CI practices used in production data platforms.
