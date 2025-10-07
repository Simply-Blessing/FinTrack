import tkinter as tk
from tkinter import simpledialog, ttk, messagebox
from PIL import Image, ImageTk
import subprocess

# -------------------- Supported Currencies -------------------- #
# Few currencies that can be used however, by default this is set to Danish Krone.
CURRENCIES = [
    "DKK", "USD", "EUR", "CHF", "PLN", "QAR", "GBP",
    "JPY", "INR", "CAD", "AUD", "SEK", "NOK", "CZK", "HUF", "ZAR", "TRY", "CNY"
]

# -------------------- Run Expense Tracker -------------------- #
def run_expense_tracker(args_list):
    """Run fintrack.py with given args and display results."""
    text_area.delete(1.0, tk.END)
    args = ["python", "fintrack.py"] + args_list

    process = subprocess.Popen(
        args,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        text=True,
        encoding='utf-8'
    )

    for line in process.stdout:
        text_area.insert(tk.END, line)
        text_area.see(tk.END)

    process.wait()


# -------------------- Command Handlers -------------------- #
def add_expense_ui():
    desc = simpledialog.askstring("Add Expense", "Description:")
    if not desc:
        return
    amount = simpledialog.askfloat("Add Expense", "Amount:")
    if amount is None:
        return

    # Currency dropdown
    currency_window = tk.Toplevel(root)
    currency_window.title("Select Currency")
    currency_window.geometry("250x100")
    tk.Label(currency_window, text="Currency:").pack(pady=5)
    currency_var = tk.StringVar(value="DKK")
    dropdown = ttk.Combobox(currency_window, textvariable=currency_var, values=CURRENCIES, state="readonly")
    dropdown.pack(pady=5)

    def confirm_currency():
        selected_currency = currency_var.get()
        currency_window.destroy()
        run_expense_tracker([
            "add", "--description", desc,
            "--amount", str(amount),
            "--currency", selected_currency
        ])

    tk.Button(currency_window, text="Confirm", command=confirm_currency).pack(pady=5)


def update_expense_ui():
    expense_id = simpledialog.askinteger("Update Expense", "Expense ID:")
    if expense_id is None:
        return
    desc = simpledialog.askstring("Update Expense", "New Description (leave blank to keep current):")
    amount = simpledialog.askfloat("Update Expense", "New Amount (leave blank to keep current):")

    # Currency selection
    currency_window = tk.Toplevel(root)
    currency_window.title("Select Currency")
    currency_window.geometry("250x100")
    tk.Label(currency_window, text="Currency (leave blank to keep current):").pack(pady=5)
    currency_var = tk.StringVar()
    dropdown = ttk.Combobox(currency_window, textvariable=currency_var, values=CURRENCIES)
    dropdown.pack(pady=5)

    def confirm_update():
        args = ["update", "--expense_id", str(expense_id)]
        if desc:
            args += ["--description", desc]
        if amount is not None:
            args += ["--amount", str(amount)]
        if currency_var.get():
            args += ["--currency", currency_var.get().upper()]
        currency_window.destroy()
        run_expense_tracker(args)

    tk.Button(currency_window, text="Confirm", command=confirm_update).pack(pady=5)


def delete_expense_ui():
    expense_id = simpledialog.askinteger("Delete Expense", "Expense ID:")
    if expense_id is None:
        return
    run_expense_tracker(["delete", "--expense_id", str(expense_id)])


def list_expenses_ui():
    run_expense_tracker(["list"])


def budget_ui():
    month = simpledialog.askinteger("Set Budget", "Month (1-12):")
    if month is None:
        return
    amount = simpledialog.askfloat("Set Budget", "Budget Amount:")
    if amount is None:
        return

    currency_window = tk.Toplevel(root)
    currency_window.title("Select Currency")
    currency_window.geometry("250x100")
    tk.Label(currency_window, text="Currency:").pack(pady=5)
    currency_var = tk.StringVar(value="DKK")
    dropdown = ttk.Combobox(currency_window, textvariable=currency_var, values=CURRENCIES, state="readonly")
    dropdown.pack(pady=5)

    def confirm_budget():
        run_expense_tracker([
            "budget", "--month", str(month),
            "--budget", str(amount),
            "--currency", currency_var.get().upper()
        ])
        currency_window.destroy()

    tk.Button(currency_window, text="Confirm", command=confirm_budget).pack(pady=5)


def csv_export_ui():
    run_expense_tracker(["csv_export"])


def summary_ui():
    month = simpledialog.askinteger("Summary", "Month (optional):")
    year = simpledialog.askinteger("Summary", "Year (optional):")
    args = ["summary"]
    if month:
        args += ["--month", str(month)]
    if year:
        args += ["--year", str(year)]
    run_expense_tracker(args)


def filter_ui():
    desc = simpledialog.askstring("Filter Expenses", "Description (optional):")
    month = simpledialog.askinteger("Filter Expenses", "Month (optional):")
    year = simpledialog.askinteger("Filter Expenses", "Year (optional):")
    amount = simpledialog.askfloat("Filter Expenses", "Amount (optional):")

    args = ["filter"]
    if desc:
        args += ["--description", desc]
    if month:
        args += ["--month", str(month)]
    if year:
        args += ["--year", str(year)]
    if amount:
        args += ["--amount", str(amount)]

    run_expense_tracker(args)


# -------------------- GUI Setup -------------------- #
root = tk.Tk()
root.title("💰FinTrack")
root.geometry("950x650")

# Background
original_bg = Image.open("bg.jpg")
bg_image = ImageTk.PhotoImage(original_bg)
canvas = tk.Canvas(root, width=950, height=650)
canvas.pack(fill="both", expand=True)
bg_id = canvas.create_image(0, 0, anchor="nw", image=bg_image)

# Text area
text_area = tk.Text(root, height=20, width=90)
text_window = canvas.create_window(475, 300, window=text_area)

# Buttons
button_frame = tk.Frame(root, bg="#f0f0f0", bd=2)
canvas.create_window(475, 580, window=button_frame)

buttons = [
    ("Add Expense", add_expense_ui, "#81C784"),     # soft green
    ("List Expenses", list_expenses_ui, "#64B5F6"), # soft blue
    ("Update Expense", update_expense_ui, "#4DB6AC"), # soft teal/mint
    ("Delete Expense", delete_expense_ui, "#E57373"), # soft red/pink
    ("Set Budget", budget_ui, "#BA68C8"),          # soft purple
    ("Export CSV", csv_export_ui, "#FF8A65"),      # soft orange
    ("Summary", summary_ui, "#4DD0E1"),            # soft cyan
    ("Filter", filter_ui, "#A1887F")               # soft brown/grey
]

for text, cmd, color in buttons:
    b = tk.Button(button_frame, text=text, width=15, command=cmd, bg=color, fg="white")
    b.pack(side="left", padx=5)

# Background resize
def resize_bg(event):
    new_width = event.width
    new_height = event.height
    resized = original_bg.resize((new_width, new_height), Image.ANTIALIAS)
    new_bg = ImageTk.PhotoImage(resized)
    canvas.itemconfig(bg_id, image=new_bg)
    canvas.image = new_bg

canvas.bind("<Configure>", resize_bg)

root.mainloop()
