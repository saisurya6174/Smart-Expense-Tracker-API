from fastapi import FastAPI, HTTPException, Query
from typing import List, Optional
from src.models import Expense, ExpenseCreate
import src.storage as storage

app = FastAPI(title="Smart Expense Tracker API")


@app.post("/expenses", response_model=Expense, status_code=201)
def add_expense(payload: ExpenseCreate):
    return storage.add(Expense(**payload.model_dump()))


@app.get("/expenses", response_model=List[Expense])
def list_expenses(category: Optional[str] = Query(default=None)):
    expenses = storage.get_all()
    if category:
        expenses = [e for e in expenses if e.category.lower() == category.lower()]
    return expenses


@app.get("/expenses/totals")
def totals(category: Optional[str] = Query(default=None)):
    expenses = storage.get_all()
    if category:
        expenses = [e for e in expenses if e.category.lower() == category.lower()]
        return {"category": category, "total": sum(e.amount for e in expenses)}
    by_category: dict = {}
    for e in expenses:
        by_category[e.category] = by_category.get(e.category, 0) + e.amount
    return {"total": sum(e.amount for e in expenses), "by_category": by_category}


@app.delete("/expenses/{expense_id}", status_code=204)
def delete_expense(expense_id: str):
    if not storage.delete(expense_id):
        raise HTTPException(status_code=404, detail="Expense not found")
