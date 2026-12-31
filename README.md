# Finance API

A personal finance and expense tracking REST API built with **FastAPI** and **SQLite**.

## Features
- Track and manage income and expense records
- Input validation with Pydantic schemas
- Persistent storage with SQLite
- Interactive API documentation via Swagger UI

## Project Structure
```text
finance_api/
├── app/
│   ├── __init__.py
│   ├── database.py   # SQLite database connection and session setup
│   ├── main.py       # FastAPI app and route definitions
│   └── schemas.py    # Pydantic request/response models
├── .gitignore
└── requirements.txt
