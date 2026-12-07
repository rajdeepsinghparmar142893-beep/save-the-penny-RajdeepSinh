"""ExpenseTracker class: data storage, CSV handling, and reports."""

import os

import matplotlib.pyplot as plt
import pandas as pd

from utils import CATEGORIES, current_date, format_money


class ExpenseTracker:
    """Stores expenses as a list of dictionaries and manages reports."""

    def __init__(self, budget, csv_file="expenses.csv"):
        self.budget = budget
        self.csv_file = csv_file
        self.expenses = []  # Required list of dictionaries
        self.load_expenses()

    def load_expenses(self):
        """Load old expenses. A missing file is normal on the first run."""
        try:
            data = pd.read_csv(self.csv_file)
            required_columns = {"Date", "Amount", "Category", "Note"}
            if not required_columns.issubset(data.columns):
                raise ValueError("CSV columns do not match this project.")
            self.expenses = data.to_dict("records")
            # Pandas may read Amount as strings in a manually edited CSV.
            for expense in self.expenses:
                expense["Amount"] = float(expense["Amount"])
                expense["Note"] = "" if pd.isna(expense["Note"]) else str(expense["Note"])
            print(f"[OK] Loaded {len(self.expenses)} previous expense(s).")
        except FileNotFoundError:
            print("[i] No saved expense file found. Starting with an empty tracker.")
        except (ValueError, pd.errors.EmptyDataError) as error:
            print(f"[!] Could not load saved expenses: {error}")
            print("[i] Starting with an empty tracker.")

    def add_expense(self, amount, category, note):
        """Validate and add one expense. Returns a friendly status message."""
        try:
            amount = float(amount)
            if amount <= 0:
                raise ValueError("Amount must be greater than zero.")
        except (TypeError, ValueError):
            raise ValueError("Amount must be a number greater than zero.")

        # Accept category typing without making the user worry about capitals.
        matching_category = next(
            (item for item in CATEGORIES if item.lower() == str(category).strip().lower()),
            None,
        )
        if matching_category is None:
            raise ValueError("Invalid category. Please choose one of the listed categories.")

        expense = {
            "Date": current_date(),
            "Amount": amount,
            "Category": matching_category,
            "Note": str(note).strip(),
        }
        self.expenses.append(expense)
        return expense

    def total_spent(self):
        return sum(float(expense["Amount"]) for expense in self.expenses)

    def remaining_balance(self):
        return self.budget - self.total_spent()

    def percentage_used(self):
        return (self.total_spent() / self.budget) * 100

    def piggy_mood(self):
        """Return Piggy's mood, emoji, and spending advice."""
        percent = self.percentage_used()
        if percent < 50:
            return "Happy", "😊", "Great going!"
        if percent < 80:
            return "Okay", "🙂", "Keep an eye on it."
        if percent <= 100:
            return "Worried", "😟", "Slow down!"
        return "Broke", "🐷", "Piggy is empty!"

    def earned_badges(self):
        badges = []
        count = len(self.expenses)
        if count >= 1:
            badges.append(("First Step", "You added your first expense."))
        if count >= 10:
            badges.append(("Record Keeper", "You recorded 10 or more expenses."))
        if count >= 10 and self.percentage_used() < 80:
            badges.append(("Smart Saver", "10+ expenses and less than 80% of budget used."))
        return badges

    def save_expenses(self):
        """Save all list-of-dictionary records to CSV using Pandas."""
        columns = ["Date", "Amount", "Category", "Note"]
        pd.DataFrame(self.expenses, columns=columns).to_csv(self.csv_file, index=False)

    def show_pie_chart(self):
        """Display a pie chart of total spending by category."""
        if not self.expenses:
            print("[i] Add an expense before creating a pie chart.")
            return False

        data = pd.DataFrame(self.expenses)
        category_totals = data.groupby("Category")["Amount"].sum()
        plt.figure(figsize=(7, 5))
        plt.pie(
            category_totals,
            labels=category_totals.index,
            autopct="%1.1f%%",
            startangle=90,
        )
        plt.title("Save the Penny: Expenses by Category")
        plt.axis("equal")
        plt.tight_layout()
        plt.show()
        return True

    def expense_rows(self):
        """Provide ready-to-print rows for the menu interface."""
        return [
            (item["Date"], format_money(float(item["Amount"])), item["Category"], item["Note"])
            for item in self.expenses
        ]
