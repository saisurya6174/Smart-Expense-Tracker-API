# Smart Expense Tracker API

A REST API to manage personal expenses, built with Python and FastAPI.

## Stack

- Python 3.11+
- FastAPI
- Pydantic v2
- Data stored in a local `expenses.json` file (no database required)

## Endpoints

| Method | Path | Description |
|--------|------|-------------|
| POST | `/expenses` | Add an expense |
| GET | `/expenses` | List all expenses (optional `?category=` filter) |
| GET | `/expenses/totals` | Total spend overall and by category (optional `?category=` filter) |
| DELETE | `/expenses/{id}` | Delete an expense |

Interactive docs available at `http://localhost:8000/docs` once the server is running.

## Install

```bash
pip install -r requirements.txt
```

## Run the server

```bash
uvicorn src.main:app --reload
```

The API will be available at `http://localhost:8000`.

## Run the tests

```bash
pytest tests/
```

## Example requests

```bash
# Add an expense
curl -X POST http://localhost:8000/expenses \
  -H "Content-Type: application/json" \
  -d '{"title":"Lunch","amount":12.50,"category":"Food","date":"2024-06-01"}'

# List all expenses
curl http://localhost:8000/expenses

# Filter by category
curl "http://localhost:8000/expenses?category=Food"

# Get totals
curl http://localhost:8000/expenses/totals

# Delete an expense
curl -X DELETE http://localhost:8000/expenses/<id>
```
