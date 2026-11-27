import csv
import os
from datetime import datetime

TRANSACTION_FILE = "transactions.csv"
BUDGET_FILE = "budget.csv"


def create_files():
    """Create the CSV files if they do not exist."""
    if not os.path.exists(TRANSACTION_FILE):
        with open(TRANSACTION_FILE, "w", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(["Date", "Type", "Category", "Amount", "Description"])

    if not os.path.exists(BUDGET_FILE):
        with open(BUDGET_FILE, "w", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(["Month", "Budget"])


def read_transactions():
    transactions = []
    with open(TRANSACTION_FILE, "r", newline="") as file:
        reader = csv.DictReader(file)
        for row in reader:
            transactions.append(row)
    return transactions


def get_amount():
    """Ask for a positive amount and handle invalid input."""
    try:
        amount = float(input("Enter amount (Rs.): "))
        if amount <= 0:
            print("Amount must be greater than zero.")
            return None
        return amount
    except ValueError:
        print("Invalid amount. Please enter a number, for example 250 or 250.50.")
        return None


def save_transaction(transaction_type, category, amount, description):
    date = datetime.now().strftime("%Y-%m-%d")
    with open(TRANSACTION_FILE, "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([date, transaction_type, category, amount, description])


def add_income():
    print("\n--- Add Income ---")
    category = input("Income source (Pocket Money/Allowance/Other): ").strip()
    if category == "":
        print("Income source cannot be empty.")
        return

    description = input("Description: ").strip()
    amount = get_amount()
    if amount is None:
        return

    save_transaction("Income", category.title(), amount, description)
    print("Income added successfully!")


def add_expense():
    print("\n--- Add Expense ---")
    print("Categories: Food, Travel, Shopping, Education, Entertainment, Other")
    category = input("Expense category: ").strip()
    if category == "":
        print("Category cannot be empty.")
        return

    description = input("Description: ").strip()
    amount = get_amount()
    if amount is None:
        return

    save_transaction("Expense", category.title(), amount, description)
    print("Expense added successfully!")


def get_totals(transactions):
    total_income = 0
    total_expenses = 0

    for transaction in transactions:
        amount = float(transaction["Amount"])
        if transaction["Type"] == "Income":
            total_income += amount
        elif transaction["Type"] == "Expense":
            total_expenses += amount

    return total_income, total_expenses


def view_balance():
    transactions = read_transactions()
    total_income, total_expenses = get_totals(transactions)

    print("\n--- Current Balance ---")
    print(f"Total Income:   Rs. {total_income:.2f}")
    print(f"Total Expenses: Rs. {total_expenses:.2f}")
    print(f"Remaining:      Rs. {total_income - total_expenses:.2f}")


def transaction_history():
    transactions = read_transactions()
    print("\n--- All Transaction History ---")

    if len(transactions) == 0:
        print("No transactions found.")
        return

    for number, transaction in enumerate(transactions, start=1):
        print_transaction(number, transaction)


def print_transaction(number, transaction):
    print(
        f"{number}. {transaction['Date']} | {transaction['Type']} | "
        f"{transaction['Category']} | Rs. {float(transaction['Amount']):.2f} | "
        f"{transaction['Description']}"
    )


def monthly_transactions():
    month = input("Enter month (YYYY-MM), or press Enter for current month: ").strip()
    if month == "":
        month = datetime.now().strftime("%Y-%m")

    # Check that the month has the correct format and is a real month.
    try:
        datetime.strptime(month, "%Y-%m")
    except ValueError:
        print("Invalid month. Use the format YYYY-MM, for example 2026-11.")
        return

    transactions = read_transactions()
    selected = []

    for transaction in transactions:
        if transaction["Date"].startswith(month):
            selected.append(transaction)

    print(f"\n--- Transactions for {month} ---")
    if len(selected) == 0:
        print("No transactions found for this month.")
        return

    for number, transaction in enumerate(selected, start=1):
        print_transaction(number, transaction)

    income, expenses = get_totals(selected)
    print(f"\nMonthly income:   Rs. {income:.2f}")
    print(f"Monthly expenses: Rs. {expenses:.2f}")
    print(f"Monthly balance:  Rs. {income - expenses:.2f}")


def set_monthly_budget():
    print("\n--- Set Monthly Budget ---")
    budget = get_amount()
    if budget is None:
        return

    month = datetime.now().strftime("%Y-%m")
    budgets = {}

    with open(BUDGET_FILE, "r", newline="") as file:
        reader = csv.DictReader(file)
        for row in reader:
            budgets[row["Month"]] = row["Budget"]

    budgets[month] = budget

    with open(BUDGET_FILE, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["Month", "Budget"])
        for saved_month, saved_budget in budgets.items():
            writer.writerow([saved_month, saved_budget])

    print(f"Monthly budget for {month} saved successfully!")


def get_current_budget():
    month = datetime.now().strftime("%Y-%m")
    with open(BUDGET_FILE, "r", newline="") as file:
        reader = csv.DictReader(file)
        for row in reader:
            if row["Month"] == month:
                return float(row["Budget"])
    return None


def expense_analysis():
    transactions = read_transactions()
    month = datetime.now().strftime("%Y-%m")
    category_totals = {}
    monthly_expenses = 0

    for transaction in transactions:
        if transaction["Type"] == "Expense" and transaction["Date"].startswith(month):
            category = transaction["Category"]
            amount = float(transaction["Amount"])
            category_totals[category] = category_totals.get(category, 0) + amount
            monthly_expenses += amount

    print(f"\n--- Expense Analysis for {month} ---")
    if len(category_totals) == 0:
        print("No expenses recorded for this month.")
    else:
        for category, amount in category_totals.items():
            print(f"{category}: Rs. {amount:.2f}")

        highest_category = max(category_totals, key=category_totals.get)
        print(f"\nHighest spending category: {highest_category}")
        print(f"Total expenses this month: Rs. {monthly_expenses:.2f}")

    budget = get_current_budget()
    if budget is not None:
        remaining = budget - monthly_expenses
        print(f"Monthly budget: Rs. {budget:.2f}")
        print(f"Budget remaining: Rs. {remaining:.2f}")

        if remaining < 0:
            print("Budget alert: You have exceeded your budget.")
        elif remaining == 0:
            print("You have used your entire budget.")
        else:
            print("You are within your monthly budget.")
    else:
        print("No monthly budget has been set yet.")


def main():
    create_files()

    while True:
        print("\n================================")
        print("       STUDENT FINANCE MANAGER")
        print("================================")
        print("1. Add Income")
        print("2. Add Expense")
        print("3. View Balance")
        print("4. View All Transactions")
        print("5. View Transactions by Month")
        print("6. Set Monthly Budget")
        print("7. View Monthly Expense Analysis")
        print("8. Exit")

        choice = input("\nEnter your choice (1-8): ").strip()

        if choice == "1":
            add_income()
        elif choice == "2":
            add_expense()
        elif choice == "3":
            view_balance()
        elif choice == "4":
            transaction_history()
        elif choice == "5":
            monthly_transactions()
        elif choice == "6":
            set_monthly_budget()
        elif choice == "7":
            expense_analysis()
        elif choice == "8":
            print("Thank you for using Student Finance Manager!")
            break
        else:
            print("Invalid choice. Please enter a number from 1 to 8.")


if __name__ == "__main__":
    main()
