import pytest
from _pytest import monkeypatch
from expense_tracker.cli import main

from expense_tracker.reports import total_expenses, spending_by_category
from expense_tracker.storage import save_expenses, load_expenses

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

def test_save_then_load_round_trip(tmp_path):
    file = tmp_path / "expenses.csv"
    expenses = [{"description": "lunch", "amount": 12.5, "category":"food"}]
    save_expenses(expenses,file)
    assert load_expenses(file) == expenses

def test_amount_returns_as_float(tmp_path):
    file = tmp_path / "expenses.csv"
    expenses = [{"description": "lunch", "amount": 12.5, "category":"food"}]
    save_expenses(expenses,file)
    load_expenses(file)
    assert expenses[0]["amount"] == float(12.5)

def test_missing_file_returns_empty_array(tmp_path):
    file = tmp_path / "not.csv"
    assert not file.exists()
    assert load_expenses(file) == []

def test_saving_empty_list_returns_empty_list(tmp_path):
    file = tmp_path / "nothing.csv"
    expenses = []
    save_expenses(expenses,file)
    assert load_expenses(file) == []

def test_load_empty_file_returns_empty_list(tmp_path):
     file = tmp_path / "empty.csv"
     file.write_text("")
     assert load_expenses(file) == []
     assert file.stat().st_size == 0

def test_save_does_not_touch_default_file(tmp_path,monkeypatch):
    monkeypatch.chdir(tmp_path)
    save_expenses([],tmp_path/"x.csv")
    assert not (tmp_path/"expenses.csv").exists()

def test_total_on_empty_file_then_quit(monkeypatch, capsys, tmp_path):
    answers = iter(["6", "0"])
    monkeypatch.setattr("builtins.input", lambda prompt="": next(answers))

    main(tmp_path / "expenses.csv")

    assert "0.00" in capsys.readouterr().out

def test_add_expense(tmp_path, monkeypatch):
    file = tmp_path/"nothing.csv"
    expenses = [{"description": "lunch", "amount": 12.5, "category":"food"}]
    save_expenses(expenses,file)
    load_expenses(file)
    assert (tmp_path/"nothing.csv").exists()
    monkeypatch.chdir(tmp_path)

def test_non_numeric_menu_choice_prints_message_then_quits(monkeypatch, capsys,tmp_path):
    answers = iter(["abc","0"])
    monkeypatch.setattr("builtins.input", lambda prompt="": next(answers))

    main(tmp_path/"nothing.csv")

    out = capsys.readouterr().out
    assert "Invalid" in out

