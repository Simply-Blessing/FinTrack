# FinTrack CLI
---

## Description

FinTrack CLI is a lightweight, terminal-based personal expense tracker. It allows users to manage their expenses, budgets, and summaries directly from the command line using intuitive commands. Multi-currency support, CSV export, and budget warnings are included.

---

## What is FinTrack CLI?

FinTrack CLI is the command-line version of the FinTrack expense tracker. It is designed for users who prefer working in a terminal environment. With FinTrack CLI, you can:

- Add, update, and delete expenses
- List and filter expenses
- Set monthly budgets
- Get summaries of expenses by month, year, or currency
- Export data to CSV files for further analysis

---

## Features

- **Add Expenses**: Quickly log new expenses with description, amount, and currency.
- **Update & Delete Expenses**: Modify or remove existing entries by ID.
- **List & Filter Expenses**: View all expenses or filter by description, month, year, or amount.
- **Budget Management**: Set monthly budgets with warnings when exceeded.
- **Summary View**: Get totals by month, year, or currency.
- **Export CSV**: Export expenses and budgets to CSV for backup or reporting.
- **Multi-Currency Support**: Supports a wide range of global currencies (DKK, USD, EUR, GBP, JPY, etc.).

---



## How It's Built

- **Backend**: Python 3, organized into `expense_func.py` (core functions) and `fintrack.py` (CLI interface).
- **Data Storage**: JSON files (`expense_tracker.json` and `budget.json`) for persistent storage.
- **Extras**: `pandas` for CSV export, `tabulate` for formatted tables.

---

## Installation

1. **Clone or download the repository**

```bash
git clone https://github.com/simply-blessing/fintrack.git
cd fintrack

```

2. **Set up Python virtual environment**
```bash
python3 -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
```

---

## Usage 
**Run the CLI using Python**
```bash
python fintrack.py <commands> [options] 
```
**Add an expense**
```bash
python fintrack.py add --description "Coffee" --amount 3.5 --currency USD
```
**Update an expense**
```bash
python fintrack.py update --expense_id 1 --description "Latte" --amount 4.0 --currency USD
```
**Delete an expense**
```bash
python fintrack.py delete --expense_id 1
```
**List all expenses**
```bash
python fintrack.py list
```
**Filter expenses**
```bash
python fintrack.py filter --description "coffee" --month 10
```
**Set a budget**
```bash
python fintrack.py budget --budget 500 --month 10 --currency USD
```
** Summary of expenses**
```bash
python fintrack.py summary --month 10 --year 2025
```
**Export CSV**
```bash
python fintrack.py csv_export
```

---

## Notes 
- Expenses and budgets are stored in JSON files in the project folder.
- CSV export requires pandas to be installed.
- The CLI uses tabulate for nicely formatted tables.

---

## Contributing 
Contributions are welcome! Feel free to: 
- submit issues, features requests or bug reports
- Create pull requests for enhancements 
- Suggest enhancements for the CLI/GUI experience

---

## Project URL
https://roadmap.sh/projects/expense-tracker

---

## OpenAI
Portions of the code were assisted and designed with the help of ChatGPT, providing guidance on Tkinter dialogs, subprocess integration and UI layout.
The web development of the main code was done using ChatGPT.

---
## License

This project is open-source and free to use under the MIT License
