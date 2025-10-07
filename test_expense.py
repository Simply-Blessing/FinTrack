import pytest
from expense_func import (
    add_expense,
    update_expenses,
    delete_expense,
    list_expenses,
    summary_expense,
    filter_expenses,
    set_budget,
    csv_export,
    load_expenses,
    save_expenses
)
from datetime import date

# -------------------- Fixture: Isolate Tests -------------------- #
@pytest.fixture
def empty_expenses(monkeypatch):
    """Provides an isolated expense list for each test."""
    data = []

    def fake_load():
        return data

    def fake_save(expenses):
        nonlocal data
        data = expenses

    monkeypatch.setattr("expense_func.load_expenses", fake_load)
    monkeypatch.setattr("expense_func.save_expenses", fake_save)

    return data


# -------------------- Add Expense Tests -------------------- #
def test_add_expense_valid(empty_expenses):
    result = add_expense("Coffee", 3.5, currency="DKK")
    assert "Coffee" in result
    assert "kr3.50" in result

def test_add_expense_invalid_amount(empty_expenses):
    result = add_expense("Coffee", -2, currency="DKK")
    assert result == "Invalid amount: must be greater than zero."

def test_add_expense_empty_description(empty_expenses):
    result = add_expense("", 2, currency="DKK")
    assert result == "Description cannot be empty."


# -------------------- Update Expense Tests -------------------- #
def test_update_expense(empty_expenses):
    add_expense("Coffee", 3.5, currency="DKK")
    result = update_expenses(1, description="Tea", amount=4, currency="DKK")
    assert "Tea" in result
    assert "kr4.00" in result

def test_update_invalid_id(empty_expenses):
    result = update_expenses(99, description="Nothing", currency="DKK")
    assert result == "Invalid expense ID: 99"

def test_update_invalid_amount(empty_expenses):
    add_expense("Coffee", 3.5, currency="DKK")
    result = update_expenses(1, amount=-5, currency="DKK")
    assert result == "Invalid amount: must be greater than zero."

def test_update_empty_description(empty_expenses):
    add_expense("Coffee", 3.5, currency="DKK")
    result = update_expenses(1, description="", currency="DKK")
    assert result == "Description cannot be empty."


# -------------------- Delete Expense Tests -------------------- #
def test_delete_expense(empty_expenses):
    add_expense("Coffee", 3.5, currency="DKK")
    result = delete_expense(1)
    assert "removed" in result

def test_delete_invalid_id(empty_expenses):
    result = delete_expense(99)
    assert "Invalid expense ID" in result

def test_delete_empty_list(empty_expenses):
    result = delete_expense(1)
    assert "Invalid expense ID" in result


# -------------------- List Expenses Tests -------------------- #
def test_list_expenses(empty_expenses):
    add_expense("Coffee", 3, currency="DKK")
    result = list_expenses()
    assert "Coffee" in result
    assert "kr3.00" in result


# -------------------- Summary Expense Tests -------------------- #
def test_summary_no_filters(empty_expenses):
    add_expense("Coffee", 3, currency="DKK")
    add_expense("Tea", 2, currency="DKK")
    result = summary_expense()
    assert "kr5.00" in result

def test_summary_by_month(empty_expenses):
    add_expense("Coffee", 3, expense_date=date(2025, 5, 15), currency="DKK")
    month = 5  # May
    result = summary_expense(month=month)
    assert "May" in result
    assert "kr3.00" in result

def test_summary_invalid_month(empty_expenses):
    result = summary_expense(month=13)
    assert result == "Invalid month: must be between 1 and 12."

def test_summary_invalid_year(empty_expenses):
    result = summary_expense(year=-1)
    assert result == "Invalid year."


# -------------------- Filter Expense Tests -------------------- #
def test_filter_description(empty_expenses):
    add_expense("Coffee", 3, currency="DKK")
    result = filter_expenses(description="Coffee")
    assert "Coffee" in result
    assert "kr3.00" in result

def test_filter_invalid_month(empty_expenses):
    result = filter_expenses(month=13)
    assert result == "Invalid month: must be between 1 and 12."

def test_filter_invalid_amount(empty_expenses):
    result = filter_expenses(amount=-5)
    assert result == "Invalid amount: must be greater than zero."


# -------------------- Budget Tests -------------------- #
def test_set_budget_valid(empty_expenses):
    add_expense("Coffee", 3, expense_date=date(2025, 5, 6), currency="DKK")
    result = set_budget(10, 5, currency="DKK")
    assert "Budget for May set to kr10" in result

def test_set_budget_exceed(empty_expenses):
    add_expense("Coffee", 15, expense_date=date(2025, 5, 6), currency="DKK")
    result = set_budget(10, 5, currency="DKK")
    assert "Budget for May set to kr10" in result  

def test_set_budget_invalid_amount(empty_expenses):
    result = set_budget(-5, 5, currency="DKK")
    assert "Invalid budget" in result

def test_set_budget_invalid_month(empty_expenses):
    result = set_budget(10, 13, currency="DKK")
    assert "Invalid month" in result

def test_set_budget_missing_amount_or_month(empty_expenses):
    result1 = set_budget(None, 5, currency="DKK")
    result2 = set_budget(10, None, currency="DKK")
    assert "must be provided" in result1
    assert "must be provided" in result2


# -------------------- CSV Export Tests -------------------- #
def test_csv_export_creates_files(empty_expenses, tmp_path, monkeypatch):
    """Ensure CSV files are created successfully."""
    monkeypatch.setattr("expense_func.BASE_FILE", tmp_path / "expense_tracker.json")
    monkeypatch.setattr("expense_func.BUDGET_FILE", tmp_path / "budget.json")

    add_expense("Coffee", 3, expense_date=date(2025, 5, 6), currency="DKK")
    set_budget(10, 5, currency="DKK")
    result = csv_export()
    assert "successfully" in result

