import pytest
from CSVExpenseTracker import total_expenses, spending_by_category, add_expense

@pytest.fixture()
def expenses():
    return [
        {"description" : "rent", "amount" : 500.0, "category" : "accommodation"},
        {"description": "lunch", "amount": 12.5, "category": "food"},
        {"description": "dinner", "amount": 20.0, "category": "food"}
    ]

def test_total_expenses(expenses):
    assert total_expenses(expenses) == pytest.approx(532.5)

def test_total_spending_by_category_groups_same_category(expenses):
    res = spending_by_category(expenses)
    assert res["food"] == pytest.approx(32.5)
    assert res["accommodation"] == pytest.approx(500.0)

def test_total_expenses_is_zero():
    assert total_expenses([]) == 0

def test_spending_category_returns_two_categories(expenses):
    res = spending_by_category(expenses)
    assert len(res) == 2

def test_spending_category_ignores_capitalization(expenses):
    expenses.append({"description" : "breakfast", "amount" : 5.0, "category" : "Food"})
    expenses.append({"description": "breakfast", "amount": 5.0, "category": "fOOd"})
    res = spending_by_category(expenses)
    assert len(res) == 2
    assert res["food"] == pytest.approx(42.5)


