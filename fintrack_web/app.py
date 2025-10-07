# app.py - Flask server for FinTrack v2
from flask import Flask, jsonify, request, render_template
from expense_func import (
    add_expense, list_expenses, delete_expense,
    update_expenses, set_budget, filter_expenses, summary_expense, csv_export
)

app = Flask(__name__, static_folder="static", template_folder="templates")

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/api/add", methods=["POST"])
def api_add():
    data = request.json or {}
    description = data.get("description")
    amount = data.get("amount")
    currency = data.get("currency", "DKK")
    res = add_expense(description=description, amount=amount, currency=currency)
    return jsonify(res)

@app.route("/api/list", methods=["GET"])
def api_list():
    res = list_expenses()
    return jsonify(res)

@app.route("/api/delete/<int:expense_id>", methods=["DELETE"])
def api_delete(expense_id):
    res = delete_expense(expense_id)
    return jsonify(res)

@app.route("/api/update/<int:expense_id>", methods=["POST"])
def api_update(expense_id):
    data = request.json or {}
    res = update_expenses(expense_id_val=expense_id, description=data.get("description"), amount=data.get("amount"), currency=data.get("currency"))
    return jsonify(res)

@app.route("/api/filter", methods=["GET"])
def api_filter():
    q = request.args
    res = filter_expenses(description=q.get("description"), month=int(q["month"]) if "month" in q else None, year=int(q["year"]) if "year" in q else None, amount=float(q["amount"]) if "amount" in q else None)
    return jsonify(res)

@app.route("/api/summary", methods=["GET"])
def api_summary():
    q = request.args
    month = int(q["month"]) if "month" in q else None
    year = int(q["year"]) if "year" in q else None
    res = summary_expense(month=month, year=year)
    return jsonify(res)

@app.route("/api/budget", methods=["POST"])
def api_budget():
    data = request.json or {}
    res = set_budget(budget_amount=data.get("amount"), month=data.get("month"), currency=data.get("currency", "DKK"))
    return jsonify(res)

@app.route("/api/export", methods=["GET"])
def api_export():
    res = csv_export()
    return jsonify(res)

if __name__ == "__main__":
    app.run(debug=True, port=5000)
