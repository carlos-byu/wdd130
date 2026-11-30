import pytest
from expenses import calculate_total, calculate_average, find_largest_expense, filter_by_category

def test_calculate_total():
    expenses = [
        {"category": "alimentacao", "amount": 100.0},
        {"category": "transporte", "amount": 50.0},
        {"category": "lazer", "amount": 25.0}
    ]
    assert calculate_total(expenses) == pytest.approx(175.0)

def test_calculate_average():
    expenses = [
        {"category": "alimentacao", "amount": 100.0},
        {"category": "transporte", "amount": 50.0}
    ]
    assert calculate_average(expenses) == pytest.approx(75.0)

def test_find_largest_expense():
    expenses = [
        {"description": "mercado", "amount": 100.0},
        {"description": "aluguel", "amount": 1200.0},
        {"description": "cinema", "amount": 60.0}
    ]
    largest = find_largest_expense(expenses)
    assert largest["description"] == "aluguel"
    assert largest["amount"] == pytest.approx(1200.0)

def test_filter_by_category():
    expenses = [
        {"category": "alimentacao", "amount": 100.0},
        {"category": "transporte", "amount": 50.0},
        {"category": "alimentacao", "amount": 30.0}
    ]
    filtered = filter_by_category(expenses, "alimentacao")
    assert len(filtered) == 2
    assert filtered[0]["amount"] == pytest.approx(100.0)