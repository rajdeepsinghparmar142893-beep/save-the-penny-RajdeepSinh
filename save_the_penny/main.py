"""Save the Penny – Personal Expense Tracker."""

import sys

# This keeps the required emoji output working in older Windows terminals too.
try:
    sys.stdout.reconfigure(encoding="utf-8")
except AttributeError:
    pass

from expense_tracker import ExpenseTracker
from utils import CATEGORIES, format_money, get_valid_budget, line


def show_menu():
    print("\n========== SAVE THE PIGGY ==========")
    print("1. Add Expense")
    print("2. Show All Expenses")
    print("3. Expense Summary")
    print("4. Piggy's Mood")
    print("5. My Badges")
    print("6. Pie Chart")
    print("7. Save and Exit")
    line("=")


def add_expense_screen(tracker):
    print("\n--- Add an Expense ---")
    try:
        amount = float(input("Amount (Rs.): "))
        print("Categories:", ", ".join(CATEGORIES))
        category = input("Category: ")
        note = input("Note: ")
        expense = tracker.add_expense(amount, category, note)
        print(f"[OK] {format_money(expense['Amount'])} added under {expense['Category']}.")
    except ValueError as error:
        print(f"[!] Expense not added: {error}")


def show_all_expenses(tracker):
    print("\n--- All Recorded Expenses ---")
    if not tracker.expenses:
        print("[i] No expenses recorded yet.")
        return
    print(f"{'No.':<5}{'Date':<13}{'Amount':<16}{'Category':<12}Note")
    line()
    for number, row in enumerate(tracker.expense_rows(), start=1):
        date, amount, category, note = row
        print(f"{number:<5}{date:<13}{amount:<16}{category:<12}{note}")


def show_summary(tracker):
    print("\n--- Expense Summary ---")
    print("Monthly budget:  ", format_money(tracker.budget))
    print("Total spent:     ", format_money(tracker.total_spent()))
    print("Remaining:       ", format_money(tracker.remaining_balance()))
    print(f"Budget used:      {tracker.percentage_used():.1f}%")


def show_mood(tracker):
    mood, emoji, message = tracker.piggy_mood()
    print("\n--- Piggy's Mood ---")
    print(f"Piggy is {mood}! {emoji}")
    print(message)


def show_badges(tracker):
    print("\n--- My Badges ---")
    badges = tracker.earned_badges()
    if not badges:
        print("[i] Add your first expense to earn a badge!")
        return
    for title, description in badges:
        print(f"🏅 {title}: {description}")


def main():
    print("\nWelcome to Save the Penny! Piggy will help you track spending. 🐷")
    budget = get_valid_budget()
    tracker = ExpenseTracker(budget)

    while True:  # Required menu loop
        show_menu()
        choice = input("Choose an option (1-7): ").strip()

        if choice == "1":
            add_expense_screen(tracker)
        elif choice == "2":
            show_all_expenses(tracker)
        elif choice == "3":
            show_summary(tracker)
        elif choice == "4":
            show_mood(tracker)
        elif choice == "5":
            show_badges(tracker)
        elif choice == "6":
            tracker.show_pie_chart()
        elif choice == "7":
            tracker.save_expenses()
            print("[OK] Expenses saved. Goodbye from Piggy! 🐷")
            break
        else:
            print("[!] Please choose a number from 1 to 7.")


if __name__ == "__main__":
    main()
