# Takaada Integration Engineer Take‑Home

## Overview
Service that integrates with an external accounting system to fetch:

- Customers
- Invoices
- Payments

Data is stored locally and APIs expose financial insights like:

- Outstanding balances
- Overdue invoices

## Tech Stack
FastAPI  
SQLAlchemy ORM  
PostgreSQL / SQLite  
Docker support  

## Architecture

External API -> Integration Service -> Database -> Insight APIs

## APIs

POST /sync
Sync external accounting data

GET /customers/{customer_id}/balance
Outstanding balance for customer

GET /overdue
List overdue invoices

## Run Locally

pip install -r requirements.txt

uvicorn app.main:app --reload

Open docs:
http://localhost:8000/docs

## Docker

docker-compose up --build