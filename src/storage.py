import json
import os
from typing import List
from src.models import Expense

DATA_FILE = os.environ.get("DATA_FILE", "expenses.json")


def _load() -> List[dict]:
    if not os.path.exists(DATA_FILE):
        return []
    with open(DATA_FILE, "r") as f:
        return json.load(f)


def _save(data: List[dict]) -> None:
    with open(DATA_FILE, "w") as f:
        json.dump(data, f, default=str, indent=2)


def get_all() -> List[Expense]:
    return [Expense(**e) for e in _load()]


def add(expense: Expense) -> Expense:
    data = _load()
    data.append(expense.model_dump())
    _save(data)
    return expense


def delete(expense_id: str) -> bool:
    data = _load()
    new_data = [e for e in data if e["id"] != expense_id]
    if len(new_data) == len(data):
        return False
    _save(new_data)
    return True
