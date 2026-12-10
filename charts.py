import matplotlib.pyplot as plt
from expense import get_expenses


# Calculate category-wise expenses
def get_category_totals():
    expenses = get_expenses()
    category_totals = {}

    for expense in expenses:
        category = expense["category"]
        amount = float(expense["amount"])

        category_totals[category] = (
            category_totals.get(category, 0) + amount
        )

    return category_totals


# Display pie chart
def show_pie_chart():
    totals = get_category_totals()

    if not totals:
        return False

    plt.figure(figsize=(7, 6))

    plt.pie(
        totals.values(),
        labels=totals.keys(),
        autopct="%1.1f%%",
        startangle=90
    )

    plt.title("Category-wise Expense Distribution")
    plt.tight_layout()
    plt.show()

    return True


# Display bar chart
def show_bar_chart():
    totals = get_category_totals()

    if not totals:
        return False

    plt.figure(figsize=(9, 5))

    plt.bar(
        totals.keys(),
        totals.values(),
        color="steelblue"
    )

    plt.title("Category-wise Expenses")
    plt.xlabel("Category")
    plt.ylabel("Amount (INR)")
    plt.xticks(rotation=30)
    plt.tight_layout()
    plt.show()

    return True