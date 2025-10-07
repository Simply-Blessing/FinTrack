# expense_func.py
import json
import os
from datetime import datetime, date
import calendar
try:
    import pandas as pd
except Exception:
    pd = None

BASE_FILE = "expense_tracker.json"
BUDGET_FILE = "budget.json"

CURRENCY_SYMBOLS = {
    "DKK": "kr",
    "USD": "$",
    "EUR": "€",
    "CHF": "CHF",
    "PLN": "zł",
    "QAR": "QAR",
    "QATARI RIYALS": "QAR",
    "GBP": "£",
    "JPY": "¥",
    "INR": "₹",
    "CAD": "$",
    "AUD": "$",
    "SEK": "kr",
    "NOK": "kr",
    "CZK": "Kč",
    "HUF": "Ft",
    "ZAR": "R",
    "TRY": "₺",
    "CNY": "¥"
}

def get_currency_symbol(currency_code):
    if not currency_code:
        return "kr"
    code = currency_code.strip().upper()
    return CURRENCY_SYMBOLS.get(code, code)

def _path(p):
    return os.path.join(os.path.dirname(__file__), p)

def load_expenses():
    path = _path(BASE_FILE)
    if os.path.exists(path):
        with open(path, "r") as file:
            try:
                expenses = json.load(file)
                for expense in expenses:
                    expense["date"] = datetime.strptime(expense["date"], "%Y-%m-%d").date()
                    expense["amount"] = float(expense["amount"])
                    if "currency" not in expense:
                        expense["currency"] = "DKK"
                return expenses
            except json.JSONDecodeError:
                return []
    return []

def save_expenses(expenses):
    path = _path(BASE_FILE)
    expenses_to_save = []
    for expense in expenses:
        expenses_to_save.append({
            "id": expense["id"],
            "date": expense["date"].strftime("%Y-%m-%d"),
            "description": expense["description"],
            "amount": expense["amount"],
            "currency": expense.get("currency", "DKK")
        })
    with open(path, "w") as file:
        json.dump(expenses_to_save, file, indent=4)

def load_budgets():
    path = _path(BUDGET_FILE)
    if os.path.exists(path):
        with open(path, "r") as file:
            try:
                return json.load(file)
            except json.JSONDecodeError:
                return {}
    return {}

def save_budget(budgets):
    path = _path(BUDGET_FILE)
    with open(path, "w") as file:
        json.dump(budgets, file, indent=4)

def expense_id(expenses):
    max_id = 0
    for expense in expenses:
        if expense["id"] > max_id:
            max_id = expense["id"]
    return max_id + 1

def add_expense(description, amount, expense_date=None, currency="DKK"):
    if amount is None or amount <= 0:
        return {"error": "Invalid amount: must be greater than zero."}
    if not description or description.strip() == "":
        return {"error": "Description cannot be empty."}
    if not isinstance(currency, str):
        return {"error": "Invalid currency: must be a string."}
    currency = currency.strip().upper() if currency else "DKK"
    expenses = load_expenses()
    new_id = expense_id(expenses)
    if expense_date is None:
        expense_date = date.today()
    new_expense = {
        "id": new_id,
        "date": expense_date,
        "description": description.strip(),
        "amount": float(amount),
        "currency": currency
    }
    expenses.append(new_expense)
    save_expenses(expenses)
    budgets = load_budgets()
    month_key = str(expense_date.month)
    month_budget_info = budgets.get(month_key)
    warning_message = ""
    if month_budget_info:
        budget_amount = float(month_budget_info.get("amount", 0))
        budget_currency = month_budget_info.get("currency", "DKK")
        total_expense = 0
        for e in expenses:
            if e["date"].month == expense_date.month and e.get("currency", "DKK") == budget_currency:
                total_expense += e["amount"]
        if total_expense > budget_amount:
            exceeded = total_expense - budget_amount
            warning_message = f"Budget for {calendar.month_name[expense_date.month]} exceeded by {get_currency_symbol(budget_currency)}{exceeded:.2f}"
    return {"expense": {"id": new_expense["id"], "date": new_expense["date"].strftime("%Y-%m-%d"), "description": new_expense["description"], "amount": new_expense["amount"], "currency": new_expense["currency"]}, "warning": warning_message}

def update_expenses(expense_id_val, description=None, amount=None, currency=None):
    if amount is not None and amount <= 0:
        return {"error": "Invalid amount: must be greater than zero."}
    if description is not None and description.strip() == "":
        return {"error": "Description cannot be empty."}
    if currency is not None and (not isinstance(currency, str) or not currency.strip()):
        return {"error": "Invalid currency."}
    expenses = load_expenses()
    found = False
    for expense in expenses:
        if expense["id"] == expense_id_val:
            found = True
            if description is not None:
                expense["description"] = description.strip()
            if amount is not None:
                expense["amount"] = float(amount)
            if currency is not None:
                expense["currency"] = currency.strip().upper()
            save_expenses(expenses)
            return {"expense": {"id": expense["id"], "date": expense["date"].strftime("%Y-%m-%d"), "description": expense["description"], "amount": expense["amount"], "currency": expense["currency"]}}
    if not found:
        return {"error": f"Invalid expense ID: {expense_id_val}"}

def delete_expense(expense_id_val):
    expenses = load_expenses()
    for expense in expenses:
        if expense["id"] == expense_id_val:
            expenses.remove(expense)
            save_expenses(expenses)
            return {"deleted": expense_id_val}
    return {"error": f"Invalid expense ID: {expense_id_val}"}

def list_expenses():
    expenses = load_expenses()
    for e in expenses:
        e["date"] = e["date"].strftime("%Y-%m-%d")
    return {"expenses": expenses}

def set_budget(budget_amount, month, currency="DKK"):
    if budget_amount is None:
        return {"error":"Budget amount must be provided"}
    if month is None:
        return {"error":"Month must be provided"}
    if budget_amount <= 0:
        return {"error":"Invalid budget: must be greater than zero."}
    if month < 1 or month > 12:
        return {"error":"Invalid month: must be between 1 and 12"}
    budgets = load_budgets()
    budgets[str(month)] = {
        "amount": float(budget_amount),
        "currency": currency.strip().upper() if currency else "DKK"
    }
    save_budget(budgets)
    return {"budget_set": True}

def filter_expenses(description=None, month=None, year=None, amount=None):
    expenses = load_expenses()
    if month is not None:
        if month < 1 or month > 12:
            return {"error":"Invalid month: must be between 1 and 12."}
    if amount is not None:
        if amount <= 0:
            return {"error":"Invalid amount: must be greater than zero."}
    if year is not None:
        if year < 1:
            return {"error":"Invalid year."}
    filtered_expenses = []
    for expense in expenses:
        match = True
        if description is not None:
            if description.lower() not in expense["description"].lower():
                match = False
        if month is not None:
            if expense["date"].month != month:
                match = False
        if year is not None:
            if expense["date"].year != year:
                match = False
        if amount is not None:
            if expense["amount"] != float(amount):
                match = False
        if match:
            filtered_expenses.append(expense)
    if not filtered_expenses:
        return {"expenses": []}
    for e in filtered_expenses:
        e["date"] = e["date"].strftime("%Y-%m-%d")
    return {"expenses": filtered_expenses}

def summary_expense(month=None, year=None):
    if month is not None and (month < 1 or month > 12):
        return {"error":"Invalid month: must be between 1 and 12."}
    if year is not None and year < 1:
        return {"error":"Invalid year."}
    expenses = load_expenses()
    if not expenses:
        return {"error":"No expenses found."}
    totals_by_currency = {}
    for expense in expenses:
        match = True
        if month is not None and expense["date"].month != month:
            match = False
        if year is not None and expense["date"].year != year:
            match = False
        if match:
            currency = expense.get("currency", "DKK")
            totals_by_currency[currency] = totals_by_currency.get(currency, 0) + expense["amount"]
    if not totals_by_currency:
        return {"error":"No expenses found for the specified filters."}
    lines = []
    for currency, total in totals_by_currency.items():
        symbol = get_currency_symbol(currency)
        lines.append(f"{symbol}{total:.2f} ({currency})")
    return {"summary": lines}

def csv_export():
    expenses = load_expenses()
    if expenses and pd is not None:
        df_expenses = pd.DataFrame(expenses)
        df_expenses["date"] = df_expenses["date"].apply(lambda d: d.strftime("%Y-%m-%d"))
        df_expenses.to_csv(_path("expense_tracker.csv"), index=False)
    budgets = load_budgets()
    if budgets and pd is not None:
        budget_list = [{"Month": m, "Budget": a} for m, a in budgets.items()]
        df_budgets = pd.DataFrame(budget_list)
        df_budgets.to_csv(_path("budget_tracker.csv"), index=False)
    return {"exported": True}
