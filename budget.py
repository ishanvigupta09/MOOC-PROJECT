import json
from datetime import datetime
from storage import DATA_DIR
from expense import get_monthly_expenses

# Budget file location
BUDGET_FILE = DATA_DIR / "budget.json"


# Load saved budgets
def load_budgets():
    DATA_DIR.mkdir(exist_ok=True)

    if not BUDGET_FILE.exists():
        return {}

    with open(BUDGET_FILE, "r", encoding="utf-8") as file:
        return json.load(file)


# Save budgets
def save_budgets(budgets):
    DATA_DIR.mkdir(exist_ok=True)

    with open(BUDGET_FILE, "w", encoding="utf-8") as file:
        json.dump(budgets, file, indent=4)


# Set monthly budget
def set_budget(amount):
    budgets = load_budgets()

    current_month = datetime.now().strftime("%Y-%m")

    budgets[current_month] = float(amount)

    save_budgets(budgets)


# Get current month's budget
def get_budget():
    budgets = load_budgets()

    current_month = datetime.now().strftime("%Y-%m")

    return budgets.get(current_month, 0)


# Calculate remaining budget
def get_remaining_budget():
    return get_budget() - get_monthly_expenses()


# Calculate budget usage percentage
def get_budget_percentage():
    budget = get_budget()

    if budget == 0:
        return 0

    return (get_monthly_expenses() / budget) * 100