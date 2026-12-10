import csv
from pathlib import Path

# Storage location
DATA_DIR = Path(__file__).parent / "data"
EXPENSE_FILE = DATA_DIR / "expenses.csv"

# CSV column names
FIELDS = ["id", "date", "category", "description", "amount"]


# Initialize storage
def initialize_storage():
    DATA_DIR.mkdir(exist_ok=True)

    if not EXPENSE_FILE.exists() or EXPENSE_FILE.stat().st_size == 0:
        save_expenses([])


# Read all expenses
def load_expenses():
    initialize_storage()

    with open(EXPENSE_FILE, "r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        return list(reader)


# Save all expenses
def save_expenses(expenses):
    DATA_DIR.mkdir(exist_ok=True)

    with open(EXPENSE_FILE, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(expenses)