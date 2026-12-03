# Insurance API

Production ready Python project built as part of an assignment. The application imports customer, policy, and claim information from CSV files, validates the data, stores valid records in a SQLite database, and provides reporting and search APIs.

---

# Technology Stack

- Python 3.11+
- FastAPI
- SQLAlchemy
- SQLite
- Pandas
- Pydantic
- Alembic
- Pytest
- Black

---

# Features

- CSV Upload API
- Data Cleaning using Pandas
- Business Rule Validation
- Duplicate Detection
- Customer, Policy & Claim Relationship Validation
- Search Claims API
- Claim Details API
- Top Customers API
- State Report API
- City Report API
- Cause Report API
- Health Check API
- Swagger Documentation
- Logging Middleware
- Global Exception Handling

---

# Project Structure

```
InsuranceAPI/

│

├── alembic/

├── app/

│   ├── api/

│   ├── core/

│   ├── database/

│   ├── exceptions/

│   ├── middleware/

│   ├── models/

│   ├── repositories/

│   ├── schemas/

│   ├── services/

│   ├── validators/

│   └── main.py

│

├── tests/

├── requirements.txt

├── README.md

└── alembic.ini
```

---

# Installation

## Clone Repository

```bash
git clone <repository_url>

cd InsuranceAPI
```

---

## Create Virtual Environment

Windows

```bash
python -m venv venv

venv\Scripts\activate
```

Linux / Mac

```bash
python3 -m venv venv

source venv/bin/activate
```

---

## Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Run Database Migration

```bash
alembic upgrade head
```

---

## Run Application

```bash
uvicorn app.main:app --reload
```

Application

```
http://127.0.0.1:8000
```

Swagger

```
http://127.0.0.1:8000/docs
```

ReDoc

```
http://127.0.0.1:8000/redoc
```

---

# Upload API

## Health Check

```
GET /health
```

---

```
POST /upload
```

Upload three CSV files:

- customer.csv
- policy.csv
- claims.csv

Returns

- Total Records
- Inserted Records
- Rejected Records
- Validation Errors

---

# APIs

## Upload

```
POST /upload
```

---

## Get Claim

```
GET /claims/{claim_id}
```

---

## Search Claims

```
GET /claims
```

Supports

- City
- State
- Cause
- Date Range
- Minimum Payout
- Maximum Payout
- Sorting

---

## Top Customers

```
GET /customers/top?n=10
```

---

## State Report

```
GET /reports/state
```

---

## Top Cities

```
GET /reports/cities
```

---

## Cause Report

```
GET /reports/causes
```

---

# Business Rules Implemented

- Loss amount cannot be negative.
- Loss date cannot be in the future.
- Claim date cannot be earlier than policy issue date.
- Final payout cannot exceed policy coverage.
- Final payout cannot be negative.
- Customer age below 18 receives 50% payout.
- California flood claims include an additional 10% deductible.
- Customers with more than 5 claims are flagged as Potential Fraud.
- Duplicate Claim IDs are rejected.
- Duplicate Customer IDs are rejected.
- Duplicate Policy IDs are rejected.
- Policies referencing non-existing customers are rejected.
- Claims exceeding the remaining policy coverage are rejected.

---

# Data Cleaning

Pandas is used for:

- Reading CSV files
- Standardizing column names
- Trimming whitespace
- Removing duplicates
- Parsing dates
- Numeric conversion
- Null handling
- Invalid row identification

---

# Logging

The application logs:

- Incoming requests
- API responses
- Upload summary
- Validation failures
- Exceptions

Sensitive information is not logged.

---

# Error Handling

Standardized API error format:

```json
{
    "error": "ValidationError",
    "message": "Policy ID does not exist"
}
```

---

# Design Decisions

- Repository Pattern
- Service Layer Architecture
- Separation of Concerns
- SQLAlchemy ORM
- Raw SQL for reporting
- Transaction-based uploads
- Middleware-based logging
- Centralized exception handling

---

# Assumptions

- Customer IDs, Policy IDs, and Claim IDs are unique strings.
- CSV headers must exactly match the required column names.
- CSV files are uploaded together in a single request.
- SQLite is used as the default database.
- Duplicate records already present in the database are rejected.

---

# Testing

Run tests:

```bash
pytest
```

---

# Code Formatting

```bash
black .
```

---

# Database Migration

```bash
alembic revision --autogenerate -m "Initial Migration"

alembic upgrade head
```

---

# Author

Nadeem Shah