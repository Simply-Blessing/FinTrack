import argparse
from expense_func import (
    add_expense, update_expenses, delete_expense,
    list_expenses, summary_expense, filter_expenses,
    set_budget, csv_export
)

def main():

    # -------------------- Argument Parser -------------------- #
    parser = argparse.ArgumentParser(description='Expense Tracker CLI')
    subparsers = parser.add_subparsers(dest='command')

    # -------------------- ADD -------------------- #
    add_parser = subparsers.add_parser('add', help='Add a new expense')
    add_parser.add_argument('--description', type=str, nargs='+', required=True, help='Description of the expense')
    add_parser.add_argument('--amount', type=float, required=True, help='Amount of the expense')
    add_parser.add_argument('--currency', type=str, default='DKK', help='Currency (default: DKK)')

    # -------------------- UPDATE -------------------- #
    update_parser = subparsers.add_parser('update', help='Update an existing expense')
    update_parser.add_argument('--expense_id', type=int, required=True, help='ID of the expense to update')
    update_parser.add_argument('--description', type=str, nargs='+', help='Updated description')
    update_parser.add_argument('--amount', type=float, help='Updated amount')
    update_parser.add_argument('--currency', type=str, help='Updated currency')

    # -------------------- DELETE -------------------- #
    delete_parser = subparsers.add_parser('delete', help='Delete an expense by ID')
    delete_parser.add_argument('--expense_id', type=int, required=True, help='ID of the expense to delete')

    # -------------------- LIST -------------------- #
    subparsers.add_parser('list', help='List all expenses')

    # -------------------- SUMMARY -------------------- #
    summary_parser = subparsers.add_parser('summary', help='View total expenses')
    summary_parser.add_argument('--month', type=int, help='Filter by month (1-12)')
    summary_parser.add_argument('--year', type=int, help='Filter by year')

    # -------------------- FILTER -------------------- #
    filter_parser = subparsers.add_parser('filter', help='Filter expenses')
    filter_parser.add_argument('--description', type=str, nargs='+', help='Filter by description')
    filter_parser.add_argument('--month', type=int, help='Filter by month (1-12)')
    filter_parser.add_argument('--year', type=int, help='Filter by year')
    filter_parser.add_argument('--amount', type=float, help='Filter by amount')

    # -------------------- BUDGET -------------------- #
    budget_parser = subparsers.add_parser('budget', help='Set a budget for a month')
    budget_parser.add_argument('--budget', type=float, required=True, help='Budget amount')
    budget_parser.add_argument('--month', type=int, required=True, help='Month (1-12)')
    budget_parser.add_argument('--currency', type=str, default='DKK', help='Currency (default: DKK)')

    # -------------------- CSV EXPORT -------------------- #
    subparsers.add_parser('csv_export', help='Export expenses and budgets to CSV')

    # -------------------- Parse Arguments -------------------- #
    args = parser.parse_args()

    result = None

    # -------------------- HANDLE COMMANDS -------------------- #

    if args.command == 'add':

        if args.description:
            description_text = " ".join(args.description)
        else:
            description_text = None

        result = add_expense(
            description=description_text,
            amount=args.amount,
            currency=args.currency
        )

    elif args.command == 'update':

        if args.description:
            description_text = " ".join(args.description)
        else:
            description_text = None

        result = update_expenses(
            expense_id=args.expense_id,
            description=description_text,
            amount=args.amount,
            currency=args.currency
        )

    elif args.command == 'delete':

        result = delete_expense(expense_id=args.expense_id)

    elif args.command == 'list':

        result = list_expenses()

    elif args.command == 'summary':

        result = summary_expense(month=args.month, year=args.year)

    elif args.command == 'filter':

        if args.description:
            description_text = " ".join(args.description)
        else:
            description_text = None

        result = filter_expenses(
            description=description_text,
            month=args.month,
            year=args.year,
            amount=args.amount
        )

    elif args.command == 'budget':

        result = set_budget(
            budget_amount=args.budget,
            month=args.month,
            currency=args.currency
        )

    elif args.command == 'csv_export':

        result = csv_export()

    else:
        parser.print_help()
        return

    # -------------------- PRINT RESULT -------------------- #
    if result:
        print(result)


if __name__ == "__main__":
    main()


