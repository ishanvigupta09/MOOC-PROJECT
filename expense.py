import uuid
from datetime import datetime
from storage import load_expenses, save_expenses


# Add a new expense
def add_expense(date, category, description, amount):
    expenses = load_expenses()

    expense = {
        "id": str(uuid.uuid4()),
        "date": date,
        "category": category,
        "description": description,
        "amount": float(amount)
    }

    expenses.append(expense)
    save_expenses(expenses)


# Get all expenses
def get_expenses():
    return load_expenses()


# Delete an expense
def delete_expense(expense_id):
    expenses = load_expenses()

    expenses = [
        expense for expense in expenses
        if expense["id"] != expense_id
    ]

    save_expenses(expenses)


# Update an existing expense
def update_expense(expense_id, date, category, description, amount):
    expenses = load_expenses()

    for expense in expenses:
        if expense["id"] == expense_id:
            expense["date"] = date
            expense["category"] = category
            expense["description"] = description
            expense["amount"] = float(amount)
            break

    save_expenses(expenses)


# Search expenses
def search_expenses(keyword):
    expenses = load_expenses()
    keyword = keyword.lower()

    return [
        expense for expense in expenses
        if keyword in expense["category"].lower()
        or keyword in expense["description"].lower()
        or keyword in expense["date"]
    ]


# Calculate total expenses
def get_total_expenses():
    expenses = load_expenses()

    return sum(float(expense["amount"]) for expense in expenses)


# Calculate current month's expenses
def get_monthly_expenses():
    expenses = load_expenses()
    current_month = datetime.now().strftime("%Y-%m")

    return sum(
        float(expense["amount"])
        for expense in expenses
        if expense["date"].startswith(current_month)
    )