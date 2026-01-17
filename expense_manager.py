import csv
import os

FILE_PATH = "data/expenses.csv"


def add_expense():
    print("\n--- Add New Expense ---")

    date = input("Enter date (DD-MM-YYYY): ")
    category = input("Enter category (Food/Travel/etc): ")
    amount = input("Enter amount: ")
    note = input("Enter note: ")

    file_exists = os.path.isfile(FILE_PATH)

    with open(FILE_PATH, mode="a", newline="") as file:
        writer = csv.writer(file)

        if not file_exists:
            writer.writerow(["date", "category", "amount", "note"])

        writer.writerow([date, category, amount, note])

    print("\n✅ Expense saved successfully!")
    
def view_expenses():
    print("\n--- All Expenses ---")

    try:
        with open(FILE_PATH, mode="r") as file:
            reader = csv.reader(file)
            header = next(reader)

            for row in reader:
                date, category, amount, note = row
                print(f"Date: {date} | Category: {category} | Amount: {amount} | Note: {note}")

    except FileNotFoundError:
        print("No expenses found. Please add expenses first.")

