
import csv
import os
from datetime import datetime
from collections import defaultdict

FILE_NAME = "expenses.csv"

# Create CSV file with sample expenses if it does not exist
sample_expenses = [
    ["2026-12-01", "Food", 150],
    ["2026-12-01", "Travel", 80],
    ["2026-12-02", "Shopping", 500],
    ["2026-12-03", "Food", 200],
    ["2026-12-04", "Education", 1000],
    ["2026-12-05", "Travel", 120],
    ["2026-12-06", "Entertainment", 300],
    ["2026-12-07", "Food", 180],
    ["2026-12-08", "Shopping", 750],
    ["2026-12-09", "Travel", 100],
    ["2026-12-10", "Education", 400],
    ["2026-12-11", "Food", 250],
    ["2026-12-12", "Entertainment", 200],
    ["2026-12-13", "Shopping", 600],
    ["2026-12-14", "Food", 170]
]

if not os.path.exists(FILE_NAME):
    with open(FILE_NAME, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["Date", "Category", "Amount"])
        writer.writerows(sample_expenses)

print("Expense Tracker Started Successfully!")


# 1. Add a new expense
def add_expense():
    try:
        date = input("Enter date (YYYY-MM-DD): ")
        datetime.strptime(date, "%Y-%m-%d")

        category = input("Enter category: ").strip()

        if not category:
            print("Category cannot be empty.")
            return

        amount = float(input("Enter amount: "))

        if amount <= 0:
            print("Amount must be greater than zero.")
            return

        with open(FILE_NAME, "a", newline="") as file:
            writer = csv.writer(file)
            writer.writerow([date, category, amount])

        print("Expense added successfully!")

    except ValueError:
        print("Invalid date or amount. Please try again.")


# 2. View all expenses
def view_expenses():
    print("\nALL EXPENSES")
    print("-" * 50)

    with open(FILE_NAME, "r") as file:
        reader = csv.DictReader(file)

        for row in reader:
            print(
                f"Date: {row['Date']} | "
                f"Category: {row['Category']} | "
                f"Amount: Rs. {float(row['Amount']):.2f}"
            )


# 3. Category-wise summary
def category_summary():
    totals = defaultdict(float)

    with open(FILE_NAME, "r") as file:
        reader = csv.DictReader(file)

        for row in reader:
            totals[row["Category"]] += float(row["Amount"])

    print("\nCATEGORY-WISE EXPENSES")
    print("-" * 35)

    for category, amount in totals.items():
        print(f"{category}: Rs. {amount:.2f}")


# 4. Monthly expense summary
def monthly_summary():
    totals = defaultdict(float)
    daily_totals = defaultdict(float)
    total_spent = 0

    month = input("Enter month (YYYY-MM), or press Enter for 2026-12: ").strip()

    if not month:
        month = "2026-12"

    try:
        datetime.strptime(month, "%Y-%m")
    except ValueError:
        print("Invalid month format.")
        return

    with open(FILE_NAME, "r") as file:
        reader = csv.DictReader(file)

        for row in reader:
            if row["Date"].startswith(month):
                amount = float(row["Amount"])
                category = row["Category"]
                date = row["Date"]

                totals[category] += amount
                daily_totals[date] += amount
                total_spent += amount

    if not daily_totals:
        print("No expenses found for this month.")
        return

    highest_category = max(totals, key=totals.get)
    average_per_day = total_spent / len(daily_totals)

    print("\nMONTHLY EXPENSE SUMMARY")
    print("-" * 40)
    print("Month:", month)
    print(f"Total Spent: Rs. {total_spent:.2f}")
    print("Highest Spending Category:", highest_category)
    print(f"Average Per Day: Rs. {average_per_day:.2f}")


# 5. Main menu
def expense_tracker():
    while True:
        print("\n===== EXPENSE TRACKER =====")
        print("1. Add Expense")
        print("2. View All Expenses")
        print("3. Category-wise Summary")
        print("4. Monthly Summary")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_expense()
        elif choice == "2":
            view_expenses()
        elif choice == "3":
            category_summary()
        elif choice == "4":
            monthly_summary()
        elif choice == "5":
            print("Thank you for using Expense Tracker!")
            break
        else:
            print("Invalid choice. Try again.")


expense_tracker()
