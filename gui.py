import tkinter as tk
from tkinter import ttk, messagebox, simpledialog
from datetime import datetime
import math

from expense import (
    add_expense,
    get_expenses,
    delete_expense,
    update_expense,
    search_expenses,
    get_monthly_expenses
)

from budget import (
    set_budget,
    get_budget,
    get_remaining_budget
)

from charts import show_pie_chart, show_bar_chart


class ExpenseTrackerGUI:

    def __init__(self, root):

        self.root = root
        self.root.title("Personal Expense Tracker")
        self.root.geometry("1100x750")
        self.root.minsize(950, 650)
        self.root.configure(bg="#f1f5f9")

        self.selected_id = None

        self.create_widgets()
        self.refresh_table()
        self.refresh_dashboard()


    # Create application interface
    def create_widgets(self):

        # Application heading
        heading = tk.Label(
            self.root,
            text="PERSONAL EXPENSE TRACKER",
            font=("Arial", 22, "bold"),
            bg="#1e293b",
            fg="white",
            pady=18
        )
        heading.pack(fill="x")

        # Dashboard
        dashboard = tk.Frame(
            self.root,
            bg="#f1f5f9"
        )
        dashboard.pack(fill="x", padx=20, pady=15)

        self.budget_label = self.create_card(
            dashboard, "Monthly Budget", "#2563eb"
        )

        self.spent_label = self.create_card(
            dashboard, "Monthly Expenses", "#dc2626"
        )

        self.remaining_label = self.create_card(
            dashboard, "Remaining Budget", "#16a34a"
        )

        # Expense input form
        form = ttk.LabelFrame(
            self.root,
            text="Expense Details",
            padding=15
        )
        form.pack(fill="x", padx=20, pady=5)

        ttk.Label(form, text="Date (YYYY-MM-DD)").grid(
            row=0, column=0, padx=10, pady=5
        )

        ttk.Label(form, text="Category").grid(
            row=0, column=1, padx=10, pady=5
        )

        ttk.Label(form, text="Description").grid(
            row=0, column=2, padx=10, pady=5
        )

        ttk.Label(form, text="Amount (INR)").grid(
            row=0, column=3, padx=10, pady=5
        )

        self.date_entry = ttk.Entry(form, width=20)
        self.date_entry.grid(row=1, column=0, padx=10)
        self.date_entry.insert(
            0, datetime.now().strftime("%Y-%m-%d")
        )

        self.category_entry = ttk.Combobox(
            form,
            values=[
                "Food",
                "Travel",
                "Shopping",
                "Education",
                "Health",
                "Entertainment",
                "Bills",
                "Other"
            ],
            state="readonly",
            width=18
        )
        self.category_entry.grid(row=1, column=1, padx=10)
        self.category_entry.current(0)

        self.description_entry = ttk.Entry(form, width=30)
        self.description_entry.grid(row=1, column=2, padx=10)

        self.amount_entry = ttk.Entry(form, width=18)
        self.amount_entry.grid(row=1, column=3, padx=10)

        # Expense operation buttons
        buttons = ttk.Frame(self.root)
        buttons.pack(pady=12)

        ttk.Button(
            buttons,
            text="Add Expense",
            command=self.add_record
        ).grid(row=0, column=0, padx=5)

        ttk.Button(
            buttons,
            text="Update Expense",
            command=self.update_record
        ).grid(row=0, column=1, padx=5)

        ttk.Button(
            buttons,
            text="Delete Expense",
            command=self.delete_record
        ).grid(row=0, column=2, padx=5)

        ttk.Button(
            buttons,
            text="Clear Fields",
            command=self.clear_fields
        ).grid(row=0, column=3, padx=5)

        ttk.Button(
            buttons,
            text="Set Budget",
            command=self.set_monthly_budget
        ).grid(row=0, column=4, padx=5)

        # Search section
        search_frame = ttk.Frame(self.root)
        search_frame.pack(fill="x", padx=20, pady=5)

        ttk.Label(
            search_frame,
            text="Search Expenses:"
        ).pack(side="left", padx=5)

        self.search_entry = ttk.Entry(
            search_frame, width=35
        )
        self.search_entry.pack(side="left", padx=5)

        ttk.Button(
            search_frame,
            text="Search",
            command=self.search_records
        ).pack(side="left", padx=5)

        ttk.Button(
            search_frame,
            text="Show All",
            command=self.refresh_table
        ).pack(side="left", padx=5)

        # Expense records table
        table_frame = ttk.Frame(self.root)
        table_frame.pack(
            fill="both", expand=True, padx=20, pady=10
        )

        columns = (
            "id", "date", "category",
            "description", "amount"
        )

        self.table = ttk.Treeview(
            table_frame,
            columns=columns,
            displaycolumns=(
                "date", "category",
                "description", "amount"
            ),
            show="headings",
            selectmode="browse"
        )

        self.table.heading("date", text="Date")
        self.table.heading("category", text="Category")
        self.table.heading("description", text="Description")
        self.table.heading("amount", text="Amount (INR)")

        self.table.column("date", width=140, anchor="center")
        self.table.column("category", width=160, anchor="center")
        self.table.column("description", width=350)
        self.table.column("amount", width=140, anchor="center")

        scrollbar = ttk.Scrollbar(
            table_frame,
            orient="vertical",
            command=self.table.yview
        )

        self.table.configure(
            yscrollcommand=scrollbar.set
        )

        scrollbar.pack(side="right", fill="y")
        self.table.pack(fill="both", expand=True)

        self.table.bind(
            "<<TreeviewSelect>>",
            self.select_record
        )

        # Chart buttons
        chart_frame = ttk.Frame(self.root)
        chart_frame.pack(pady=12)

        ttk.Button(
            chart_frame,
            text="View Pie Chart",
            command=self.open_pie_chart
        ).grid(row=0, column=0, padx=10)

        ttk.Button(
            chart_frame,
            text="View Bar Chart",
            command=self.open_bar_chart
        ).grid(row=0, column=1, padx=10)

        ttk.Button(
            chart_frame,
            text="Exit",
            command=self.root.destroy
        ).grid(row=0, column=2, padx=10)


    # Create dashboard cards
    def create_card(self, parent, title, color):

        card = tk.Frame(
            parent,
            bg=color,
            padx=20,
            pady=15
        )

        card.pack(
            side="left",
            fill="both",
            expand=True,
            padx=5
        )

        tk.Label(
            card,
            text=title,
            font=("Arial", 12),
            bg=color,
            fg="white"
        ).pack()

        value = tk.Label(
            card,
            text="₹0.00",
            font=("Arial", 22, "bold"),
            bg=color,
            fg="white"
        )

        value.pack(pady=5)

        return value


    # Validate user input
    def validate_inputs(self):

        date = self.date_entry.get().strip()
        category = self.category_entry.get()
        description = self.description_entry.get().strip()

        try:
            date = datetime.strptime(
                date, "%Y-%m-%d"
            ).strftime("%Y-%m-%d")

        except ValueError:
            messagebox.showerror(
                "Invalid Date",
                "Enter date in YYYY-MM-DD format."
            )
            return None

        if not category or not description:
            messagebox.showerror(
                "Missing Information",
                "Please fill all fields."
            )
            return None

        try:
            amount = float(self.amount_entry.get())

            if not math.isfinite(amount) or amount <= 0:
                raise ValueError

        except ValueError:
            messagebox.showerror(
                "Invalid Amount",
                "Enter a valid positive amount."
            )
            return None

        return date, category, description, amount


    # Add expense
    def add_record(self):

        data = self.validate_inputs()

        if data is None:
            return

        add_expense(*data)

        self.refresh_table()
        self.refresh_dashboard()
        self.clear_fields()

        messagebox.showinfo(
            "Success",
            "Expense added successfully."
        )


    # Update expense
    def update_record(self):

        if self.selected_id is None:
            messagebox.showwarning(
                "Warning",
                "Select an expense to update."
            )
            return

        data = self.validate_inputs()

        if data is None:
            return

        update_expense(self.selected_id, *data)

        self.refresh_table()
        self.refresh_dashboard()
        self.clear_fields()

        messagebox.showinfo(
            "Success",
            "Expense updated successfully."
        )


    # Delete expense
    def delete_record(self):

        if self.selected_id is None:
            messagebox.showwarning(
                "Warning",
                "Select an expense to delete."
            )
            return

        confirm = messagebox.askyesno(
            "Confirm Delete",
            "Are you sure you want to delete this expense?"
        )

        if confirm:
            delete_expense(self.selected_id)

            self.refresh_table()
            self.refresh_dashboard()
            self.clear_fields()


    # Select an expense from the table
    def select_record(self, event):

        selected = self.table.selection()

        if not selected:
            return

        values = self.table.item(
            selected[0], "values"
        )

        self.selected_id = values[0]

        self.date_entry.delete(0, tk.END)
        self.date_entry.insert(0, values[1])

        self.category_entry.set(values[2])

        self.description_entry.delete(0, tk.END)
        self.description_entry.insert(0, values[3])

        self.amount_entry.delete(0, tk.END)
        self.amount_entry.insert(0, values[4])


    # Clear input fields
    def clear_fields(self):

        self.selected_id = None

        for item in self.table.selection():
            self.table.selection_remove(item)

        self.date_entry.delete(0, tk.END)
        self.date_entry.insert(
            0, datetime.now().strftime("%Y-%m-%d")
        )

        self.category_entry.current(0)

        self.description_entry.delete(0, tk.END)
        self.amount_entry.delete(0, tk.END)


    # Display expense records
    def refresh_table(self, expenses=None):

        self.selected_id = None

        for item in self.table.get_children():
            self.table.delete(item)

        if expenses is None:
            expenses = get_expenses()

        for expense in expenses:

            self.table.insert(
                "",
                tk.END,
                values=(
                    expense["id"],
                    expense["date"],
                    expense["category"],
                    expense["description"],
                    f'{float(expense["amount"]):.2f}'
                )
            )


    # Search expense records
    def search_records(self):

        keyword = self.search_entry.get().strip()

        results = search_expenses(keyword)

        self.refresh_table(results)


    # Set monthly budget
    def set_monthly_budget(self):

        amount = simpledialog.askfloat(
            "Monthly Budget",
            "Enter your monthly budget (INR):",
            minvalue=1
        )

        if amount is not None:

            if not math.isfinite(amount):
                messagebox.showerror(
                    "Error", "Enter a valid budget."
                )
                return

            set_budget(amount)

            self.refresh_dashboard()

            messagebox.showinfo(
                "Success",
                "Monthly budget saved."
            )


    # Refresh dashboard values
    def refresh_dashboard(self):

        self.budget_label.config(
            text=f"₹{get_budget():,.2f}"
        )

        self.spent_label.config(
            text=f"₹{get_monthly_expenses():,.2f}"
        )

        self.remaining_label.config(
            text=f"₹{get_remaining_budget():,.2f}"
        )


    # Open pie chart
    def open_pie_chart(self):

        if not show_pie_chart():
            messagebox.showwarning(
                "No Data",
                "Add expenses to generate a chart."
            )


    # Open bar chart
    def open_bar_chart(self):

        if not show_bar_chart():
            messagebox.showwarning(
                "No Data",
                "Add expenses to generate a chart."
            )