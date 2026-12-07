"""Reusable helpers for the Save the Penny project."""

from datetime import datetime


# A tuple is used because the list of allowed categories should not change.
CATEGORIES = ("Food", "Travel", "Study", "Fun", "Other")


def line(char="-", width=48):
    """Print a small separator to keep the console output tidy."""
    print(char * width)


def current_date():
    """Return today's date in a CSV-friendly format."""
    return datetime.now().strftime("%Y-%m-%d")


def get_valid_budget():
    """Keep asking until the user enters a positive monthly budget."""
    while True:
        try:
            budget = float(input("Enter your monthly budget (Rs.): "))
            if budget <= 0:
                raise ValueError
            return budget
        except ValueError:
            print("[!] Please enter a budget greater than zero.")


def format_money(amount):
    """Format a number consistently for display."""
    return f"Rs. {amount:,.2f}"
