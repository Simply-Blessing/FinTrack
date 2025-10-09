# FinTrack Web
![alt text](image.png)

## Mini Description
FinTrack Web is a modern, cute, and user-friendly web interface for managing personal expenses and budgets. Built with a soft pastel theme and intuitive UI, it helps users track, filter, and summarise expenses in multiple currencies.

---

## What is FinTrack Web?
FinTrack Web is the web version of the FinTrack expense tracker. It allows users to add, update, delete, list, filter, and summarise expenses directly from a browser. Designed with simplicity and cuteness in mind, it makes financial tracking fun and visually appealing.

---

## Features
- **Add Expenses**: Quickly log new expenses with description, amount, and currency.
- **Update & Delete Expenses**: Modify or remove existing expense entries.
- **List & Filter Expenses**: View all expenses and filter by description, month, year, or amount.
- **Budget Management**: Set monthly budgets and get warnings when exceeded.
- **Summary View**: See total expenses per month, year, or currency.
- **Export CSV**: Export all expenses and budgets to CSV files for backup or analysis.
- **Modern UI**: Horizontal tab bar, pastel-themed interface, cute coin animation upon adding expenses.
- **Multi-Currency Support**: Handles a variety of global currencies.

---

## How It's Built
- **Frontend**: HTML, CSS, JavaScript (Vanilla) with tabbed navigation and interactive forms.
- **Backend**: Python, Flask, integrated with your existing FinTrack Python functions.
- **Data Storage**: JSON files (`expense_tracker.json` and `budget.json`) for persistent storage.
- **Extras**: PIL (Pillow) for image handling, pandas for CSV export.

---

## Installation
1. **Clone or download the repository**  
```bash
git clone https://github.com/Simply-Blessing/fintrack/fintrack_web
cd fintrack_web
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
1. **Run the web app**
```bash
python app.py 
```
2. **Open the app in your browser** 
Go to http://127.0.0.1:5000/
3. **Navigate using the tabs**
Add, Update, Delete, List, Filter, Summary, Budget, Export
Fill in the forms and view results instantly

---

## Notes 
- The app uses JSON files for storing data; ensure the folder is writable 
- CSV export requires pandas (pip install pandas) to generate files 
- UI is designed to be cute and intuitive with soft pastel colours and a coin animation upon adding expenses 

---

## Contributing 
Contributions are welcome! Feel free to:
- submit issues, feature requests or bug reports
- Create pull requests for enhancements 
- Suggest UI/UX improvements 

---

## License

This project is open-source and free to use under the MIT License
