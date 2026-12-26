import csv
import os
from datetime import datetime

FILE = "expenses.csv"

FIELDS = ["date", "category", "description", "amount"]


def create_file():
    if not os.path.exists(FILE):
        with open(FILE, "w", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=FIELDS)
            writer.writeheader()


def load_expenses():
    create_file()
    with open(FILE, "r", newline="") as f:
        return list(csv.DictReader(f))


def add_expense():
    try:
        date = input("Enter date (YYYY-MM-DD): ")
        datetime.strptime(date, "%Y-%m-%d")

        category = input("Enter category: ").strip()
        description = input("Enter description: ").strip()
        amount = float(input("Enter amount: "))

        if not category or not description:
            print("Category and description cannot be empty.")
            return

        if amount <= 0:
            print("Amount must be positive.")
            return

        expense = {
            "date": date,
            "category": category,
            "description": description,
            "amount": amount
        }

        create_file()

        with open(FILE, "a", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=FIELDS)
            writer.writerow(expense)

        print("Expense added successfully!")

    except ValueError:
        print("Invalid date or amount!")


def view_expenses():
    expenses = load_expenses()

    if not expenses:
        print("No expenses found.")
        return

    print("\nDATE | CATEGORY | DESCRIPTION | AMOUNT")

    for e in expenses:
        print(
            e["date"], "|",
            e["category"], "|",
            e["description"], "|",
            e["amount"]
        )


def filter_expenses():
    expenses = load_expenses()

    print("1. Filter by category")
    print("2. Filter by month")

    choice = input("Choose filter: ")

    if choice == "1":
        category = input("Enter category: ").lower()

        results = [
            e for e in expenses
            if e["category"].lower() == category
        ]

    elif choice == "2":
        month = input("Enter month (YYYY-MM): ")

        results = [
            e for e in expenses
            if e["date"].startswith(month)
        ]

    else:
        print("Invalid choice!")
        return

    if results:
        for e in results:
            print(e)
    else:
        print("No matching expenses found.")


def show_summary():
    expenses = load_expenses()

    if not expenses:
        print("No expenses available.")
        return

    totals = {}

    for e in expenses:
        category = e["category"]
        amount = float(e["amount"])

        totals[category] = totals.get(category, 0) + amount

    print("\nCATEGORY SUMMARY")

    for category, total in totals.items():
        print(category, ":", round(total, 2))

    grand_total = sum(totals.values())

    print("Grand Total:", round(grand_total, 2))


def main():
    create_file()

    while True:
        print("\n===== PERSONAL EXPENSE TRACKER =====")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Filter Expenses")
        print("4. Category Summary")
        print("5. Quit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_expense()

        elif choice == "2":
            view_expenses()

        elif choice == "3":
            filter_expenses()

        elif choice == "4":
            show_summary()

        elif choice == "5":
            print("Thank you!")
            break

        else:
            print("Invalid choice!")


if __name__ == "__main__":
    main()
