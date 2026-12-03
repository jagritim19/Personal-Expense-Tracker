import csv
from datetime import datetime
from collections import defaultdict
from pathlib import Path

FILE = Path(__file__).with_name("expenses.csv")
FIELDS = ["date", "category", "description", "amount"]


def create_file_if_missing():
    """Create the CSV file with its header if it does not already exist."""
    if not FILE.exists():
        with open(FILE, "w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=FIELDS)
            writer.writeheader()


def load_expenses():
    """Read all saved expenses from the CSV file."""
    create_file_if_missing()
    with open(FILE, "r", newline="", encoding="utf-8") as file:
        return list(csv.DictReader(file))


def save_expense(expense):
    """Add one expense to the end of the CSV file."""
    create_file_if_missing()
    with open(FILE, "a", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=FIELDS)
        writer.writerow(expense)


def get_valid_date():
    while True:
        date_text = input("Enter date (YYYY-MM-DD): ").strip()
        try:
            datetime.strptime(date_text, "%Y-%m-%d")
            return date_text
        except ValueError:
            print("Invalid date. Please use YYYY-MM-DD, for example 2026-12-03.")


def get_valid_amount():
    while True:
        amount_text = input("Enter amount: ").strip()
        try:
            amount = float(amount_text)
            if amount < 0:
                print("Amount cannot be negative. Try again.")
                continue
            if amount == 0:
                print("Amount must be greater than zero. Try again.")
                continue
            return f"{amount:.2f}"
        except ValueError:
            print("Please enter a valid number, for example 125 or 125.50.")


def add_expense():
    print("\n--- Add Expense ---")
    date = get_valid_date()

    category = input("Enter category (Food/Travel/Study/Bills/Fun etc.): ").strip()
    while not category:
        print("Category cannot be empty.")
        category = input("Enter category: ").strip()

    description = input("Enter description: ").strip()
    while not description:
        print("Description cannot be empty.")
        description = input("Enter description: ").strip()

    amount = get_valid_amount()

    expense = {
        "date": date,
        "category": category.title(),
        "description": description,
        "amount": amount
    }
    save_expense(expense)
    print("Expense saved successfully!")


def display_expenses(expenses):
    if not expenses:
        print("No expenses found.")
        return

    print("\n" + "-" * 78)
    print(f"{'DATE':<13}{'CATEGORY':<15}{'DESCRIPTION':<30}{'AMOUNT':>12}")
    print("-" * 78)

    for item in expenses:
        print(
            f"{item['date']:<13}"
            f"{item['category']:<15}"
            f"{item['description'][:28]:<30}"
            f"{float(item['amount']):>12.2f}"
        )
    print("-" * 78)


def view_all_expenses():
    print("\n--- All Expenses ---")
    display_expenses(load_expenses())


def filter_expenses():
    expenses = load_expenses()
    print("\n--- Filter Expenses ---")
    print("1. Filter by category")
    print("2. Filter by month")
    choice = input("Choose a filter: ").strip()

    if choice == "1":
        category = input("Enter category: ").strip().lower()
        filtered = [
            item for item in expenses
            if item["category"].strip().lower() == category
        ]
        print(f"\nExpenses in category: {category.title()}")
        display_expenses(filtered)

    elif choice == "2":
        month = input("Enter month (YYYY-MM), for example 2026-12: ").strip()
        try:
            datetime.strptime(month, "%Y-%m")
            filtered = [item for item in expenses if item["date"][:7] == month]
            print(f"\nExpenses for month: {month}")
            display_expenses(filtered)
        except ValueError:
            print("Invalid month. Please use YYYY-MM.")

    else:
        print("Invalid filter choice.")


def show_summary():
    expenses = load_expenses()
    if not expenses:
        print("\nNo expenses available for summary.")
        return

    totals = defaultdict(float)
    grand_total = 0.0
    biggest = None

    for item in expenses:
        amount = float(item["amount"])
        totals[item["category"]] += amount
        grand_total += amount

        if biggest is None or amount > float(biggest["amount"]):
            biggest = item

    print("\n--- Expense Summary ---")
    print("Total spending by category:")
    for category, total in sorted(totals.items()):
        print(f"{category:<15} : {total:.2f}")

    print("-" * 35)
    print(f"Grand Total      : {grand_total:.2f}")
    print(
        "Biggest Expense  : "
        f"{biggest['description']} ({biggest['category']}) - "
        f"{float(biggest['amount']):.2f} on {biggest['date']}"
    )


def main():
    create_file_if_missing()

    while True:
        print("\n========== PERSONAL EXPENSE TRACKER ==========")
        print("1. Add Expense")
        print("2. View All Expenses")
        print("3. Filter Expenses")
        print("4. Expense Summary")
        print("5. Quit")

        choice = input("Enter your choice (1-5): ").strip()

        if choice == "1":
            add_expense()
        elif choice == "2":
            view_all_expenses()
        elif choice == "3":
            filter_expenses()
        elif choice == "4":
            show_summary()
        elif choice == "5":
            print("Thank you for using Personal Expense Tracker. Goodbye!")
            break
        else:
            print("Invalid choice. Please enter a number from 1 to 5.")


if __name__ == "__main__":
    main()
