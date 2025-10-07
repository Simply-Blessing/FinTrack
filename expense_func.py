import json
import os
from datetime import datetime, date
import calendar
import pandas as pd
from tabulate import tabulate

# --------------------JSON File Paths -------------------- #

BASE_FILE = "expense_tracker.json"
BUDGET_FILE = "budget.json"


# -------------------- Currency Used -------------------- #

CURRENCY_SYMBOLS = {
    "DKK": "kr",
    "USD": "$",
    "EUR": "€",
    "CHF": "CHF",
    "PLN": "zł",
    "QAR": "QAR",          # Standard ISO code for Qatari Riyal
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
    """
    Return the appropriate symbol for the given currency code or name.
    Defaults to 'kr' for DKK. If unknown, returns the currency code itself.
    """
    if not currency_code:
        return "kr"

    code = currency_code.strip().upper()
    return CURRENCY_SYMBOLS.get(code, code) # look up the key for the currency_code , if it exists in there then it will return it's value else set to the default


# -------------------- Load / Save Functions -------------------- #

def load_expenses():
    """
    Load all expenses from the JSON file.
    If the file does not exist or is invalid, return an empty list.
    """
    if os.path.exists(BASE_FILE):
        with open(BASE_FILE, "r") as file:
            try:
                expenses = json.load(file)

                for expense in expenses:
                    # Convert date from string to datetime.date
                    expense["date"] = datetime.strptime(expense["date"], "%Y-%m-%d").date()

                    # Convert amount to float
                    expense["amount"] = float(expense["amount"])

                    # Default to DKK if currency is missing
                    if "currency" not in expense:
                        expense["currency"] = "DKK"

                return expenses

            except json.JSONDecodeError:
                return []

    return []


def save_expenses(expenses):
    """
    Save all expenses to the JSON file with clean formatting.
    """
    expenses_to_save = []

    for expense in expenses:
        expenses_to_save.append({
            "id": expense["id"],
            "date": expense["date"].strftime("%Y-%m-%d"),
            "description": expense["description"],
            "amount": expense["amount"],
            "currency": expense.get("currency", "DKK")
        })

    with open(BASE_FILE, "w") as file:
        json.dump(expenses_to_save, file, indent=4)


def load_budgets():
    """
    Load all budgets from the JSON file.
    If file not found or invalid, return empty dictionary.
    """
    if os.path.exists(BUDGET_FILE):
        with open(BUDGET_FILE, "r") as file:
            try:
                return json.load(file)
            except json.JSONDecodeError:
                return {}
    return {}


def save_budget(budgets):
    """
    Save all budget data to JSON file.
    """
    with open(BUDGET_FILE, "w") as file:
        json.dump(budgets, file, indent=4)


# -------------------- Utility Functions -------------------- #

def expense_id(expenses):
    """
    Generate the next available ID number for a new expense.
    """
    max_id = 0

    for expense in expenses:
        if expense["id"] > max_id:
            max_id = expense["id"]

    return max_id + 1


# -------------------- Tabulate Functions -------------------- #

def tabulate_expenses(expense_list):
    """
    Display expenses in a formatted table with currency symbols.
    """
    columns = ["ID", "Date", "Description", "Amount"]
    rows = []

    for expense in expense_list:
        symbol = get_currency_symbol(expense.get("currency", "DKK"))

        rows.append([
            expense["id"],
            expense["date"].strftime("%Y-%m-%d"),
            expense["description"],
            f"{symbol}{expense['amount']:.2f}"
        ])

    return tabulate(
        rows,
        headers=columns,
        tablefmt="grid",
        maxcolwidths=[None, None, 25, None]
    )


def tabulate_budget(budgets):
    """
    Display budgets in a formatted table.
    """
    rows = [[month, amount] for month, amount in budgets.items()]
    return tabulate(rows, headers=["Month", "Budget"], tablefmt="grid")


# -------------------- Expense Functions -------------------- #
def add_expense(description, amount, expense_date=None, currency="DKK"):
    """
    Add a new expense and check if it exceeds the budget.
    """
    if amount is None or amount <= 0:
        return "Invalid amount: must be greater than zero."

    if not description or description.strip() == "":
        return "Description cannot be empty."

    if not isinstance(currency, str): #used isinstance to check if the variable is a string or not
        return "Invalid currency: must be a string."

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

    # --- Check budget for this month and currency ---
    '''
    If the newly added expenses exceeds the budget for the month we give a warning sign 
    '''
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
            warning_message = f"\n⚠️ Budget for {calendar.month_name[expense_date.month]} exceeded by {get_currency_symbol(budget_currency)}{exceeded:.2f}"

    result_table = tabulate_expenses([new_expense])

    if warning_message:
        return result_table + warning_message
    else:
        return result_table


def update_expenses(expense_id, description=None, amount=None, currency=None):
    """
    Update an existing expense by ID and check if it exceeds the budget.
    """
    if amount is not None and amount <= 0:
        return "Invalid amount: must be greater than zero."

    if description is not None and description.strip() == "":
        return "Description cannot be empty."

    if currency is not None and (not isinstance(currency, str) or not currency.strip()):
        return "Invalid currency."

    expenses = load_expenses()
    found = False

    for expense in expenses:
        if expense["id"] == expense_id:
            found = True

            if description is not None:
                expense["description"] = description.strip()

            if amount is not None:
                expense["amount"] = float(amount)

            if currency is not None:
                expense["currency"] = currency.strip().upper()

            save_expenses(expenses)

            # --- Check budget for this month and currency ---
            budgets = load_budgets()
            month_key = str(expense["date"].month)
            month_budget_info = budgets.get(month_key)

            warning_message = ""

            if month_budget_info:
                budget_amount = float(month_budget_info.get("amount", 0))
                budget_currency = month_budget_info.get("currency", "DKK")

                total_expense = 0
                for e in expenses:
                    if e["date"].month == expense["date"].month and e.get("currency", "DKK") == budget_currency:
                        total_expense += e["amount"]

                if total_expense > budget_amount:
                    exceeded = total_expense - budget_amount
                    warning_message = f"\n⚠️ Budget for {calendar.month_name[expense['date'].month]} exceeded by {get_currency_symbol(budget_currency)}{exceeded:.2f}"

            result_table = tabulate_expenses([expense])

            if warning_message:
                return result_table + warning_message
            else:
                return result_table

    if not found:
        return f"Invalid expense ID: {expense_id}"

def delete_expense(expense_id):
    """
    Delete an expense record by ID.
    """
    expenses = load_expenses()

    for expense in expenses:
        if expense["id"] == expense_id:
            expenses.remove(expense)
            save_expenses(expenses)

            if expenses:
                return f"Expense {expense_id} removed.\n" + tabulate_expenses(expenses)
            else:
                return f"Expense {expense_id} removed. No more expenses to show."

    return f"Invalid expense ID: {expense_id}"


def list_expenses():
    """
    List all expenses.
    """
    expenses = load_expenses()
    return tabulate_expenses(expenses)


# -------------------- Budget Functions -------------------- #
def set_budget(budget_amount, month, currency="DKK"):
    """
    Set the budget for a month with a specific currency.
    """
    if budget_amount is None:
        return "Budget amount must be provided"
    if month is None:
        return "Month must be provided"
    if budget_amount <= 0:
        return "Invalid budget: must be greater than zero."
    if month < 1 or month > 12:
        return "Invalid month: must be between 1 and 12"

    budgets = load_budgets()
    budgets[str(month)] = {
        "amount": float(budget_amount),
        "currency": currency.strip().upper() if currency else "DKK"
    }

    save_budget(budgets)

    return f"Budget for {calendar.month_name[month]} set to {get_currency_symbol(currency)}{budget_amount}"


# -------------------- Filtering and Summaries -------------------- #

def filter_expenses(description=None, month=None, year=None, amount=None):
    """
    The user can filter their expenses table using the description (full or just words in the description),
    Using the month or year or the amount. 
    Or even all filter combined. 
    """
    expenses = load_expenses()

    # Validate inputs first
    if month is not None:
        if month < 1 or month > 12:
            return "Invalid month: must be between 1 and 12."
    if amount is not None:
        if amount <= 0:
            return "Invalid amount: must be greater than zero."
    if year is not None:
        if year < 1:
            return "Invalid year."

    filtered_expenses = []

    for expense in expenses:
        match = True

        # Filter by description
        if description is not None:
            if description.lower() not in expense["description"].lower():
                match = False

        # Filter by month
        if month is not None:
            if expense["date"].month != month:
                match = False

        # Filter by year
        if year is not None:
            if expense["date"].year != year:
                match = False

        # Filter by amount
        if amount is not None:
            if expense["amount"] != float(amount):
                match = False

        # If all filters match, add to result
        if match:
            filtered_expenses.append(expense)

    if not filtered_expenses:
        return "No expenses found for the given filters."

    # Format the filtered expenses for display
    rows = []
    for e in filtered_expenses:
        # Get currency symbol; default to DKK ("kr")
        currency_symbol = CURRENCY_SYMBOLS.get(e.get("currency", "DKK"), "kr")
        rows.append([
            e["id"],
            e["date"].strftime("%Y-%m-%d"),
            e["description"],
            f"{currency_symbol}{e['amount']:.2f}"
        ])

    return tabulate(rows, headers=["ID", "Date", "Description", "Amount"], tablefmt="grid")


def summary_expense(month=None, year=None):
    """
    Generate a summary of total expenses by month or year or neither of them.
    """
    if month is not None and (month < 1 or month > 12):
        return "Invalid month: must be between 1 and 12."

    if year is not None and year < 1:
        return "Invalid year."

    expenses = load_expenses()

    if not expenses:
        return "No expenses found."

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
        return "No expenses found for the specified filters."

    lines = []

    for currency, total in totals_by_currency.items():
        symbol = get_currency_symbol(currency)

        if month and year:
            lines.append(f"Total for {calendar.month_name[month]} {year}: {symbol}{total:.2f} ({currency})")
        elif month:
            lines.append(f"Total for {calendar.month_name[month]}: {symbol}{total:.2f} ({currency})")
        elif year:
            lines.append(f"Total for {year}: {symbol}{total:.2f} ({currency})")
        else:
            lines.append(f"Total: {symbol}{total:.2f} ({currency})")

    return "\n".join(lines)


# -------------------- Export Functions -------------------- #

def csv_export():
    """
    Export all expenses and budgets to CSV files.
    """
    expenses = load_expenses()

    if expenses:
        df_expenses = pd.DataFrame(expenses)
        df_expenses["date"] = df_expenses["date"].apply(lambda d: d.strftime("%Y-%m-%d"))
        df_expenses.to_csv("expense_tracker.csv", index=False)

    budgets = load_budgets()

    if budgets:
        budget_list = [{"Month": m, "Budget": a} for m, a in budgets.items()]
        df_budgets = pd.DataFrame(budget_list)
        df_budgets.to_csv("budget_tracker.csv", index=False)

    return "Expenses and budgets exported successfully to CSV files."



        
 
