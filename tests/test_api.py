import os
import pytest
from fastapi.testclient import TestClient

os.environ["DATA_FILE"] = "test_expenses.json"

from src.main import app

client = TestClient(app)

EXPENSE = {"title": "Lunch", "amount": 12.50, "category": "Food", "date": "2024-06-01"}


@pytest.fixture(autouse=True)
def clean_storage():
    yield
    if os.path.exists("test_expenses.json"):
        os.remove("test_expenses.json")


def _add(data=None):
    return client.post("/expenses", json=data or EXPENSE)


def test_add_expense():
    r = _add()
    assert r.status_code == 201
    body = r.json()
    assert body["title"] == "Lunch"
    assert body["amount"] == 12.50
    assert "id" in body


def test_add_expense_invalid_amount():
    r = _add({**EXPENSE, "amount": -5})
    assert r.status_code == 422


def test_list_all_expenses():
    _add()
    _add({**EXPENSE, "title": "Coffee", "category": "Drinks"})
    r = client.get("/expenses")
    assert r.status_code == 200
    assert len(r.json()) == 2


def test_filter_by_category():
    _add()
    _add({**EXPENSE, "title": "Coffee", "category": "Drinks"})
    r = client.get("/expenses?category=Food")
    assert r.status_code == 200
    items = r.json()
    assert len(items) == 1
    assert items[0]["category"] == "Food"


def test_filter_category_case_insensitive():
    _add()
    r = client.get("/expenses?category=food")
    assert len(r.json()) == 1


def test_totals_overall():
    _add()
    _add({**EXPENSE, "amount": 7.50, "category": "Drinks"})
    r = client.get("/expenses/totals")
    assert r.status_code == 200
    body = r.json()
    assert body["total"] == pytest.approx(20.0)
    assert body["by_category"]["Food"] == pytest.approx(12.50)
    assert body["by_category"]["Drinks"] == pytest.approx(7.50)


def test_totals_by_category():
    _add()
    _add({**EXPENSE, "amount": 8.0})
    r = client.get("/expenses/totals?category=Food")
    assert r.status_code == 200
    assert r.json()["total"] == pytest.approx(20.50)


def test_delete_expense():
    expense_id = _add().json()["id"]
    r = client.delete(f"/expenses/{expense_id}")
    assert r.status_code == 204
    assert client.get("/expenses").json() == []


def test_delete_nonexistent():
    r = client.delete("/expenses/nonexistent-id")
    assert r.status_code == 404
