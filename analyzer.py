import csv

FILE_PATH = "data/expenses.csv"


def category_wise_analysis():
    totals = {}

    try:
        with open(FILE_PATH, mode="r") as file:
            reader = csv.DictReader(file)

            for row in reader:
                category = row["category"]
                amount = float(row["amount"])

                totals[category] = totals.get(category, 0) + amount

        print("\n--- Category Wise Expense ---")
        for category, total in totals.items():
            print(f"{category}: ₹{total}")

    except FileNotFoundError:
        print("No expense data found.")


def monthly_expense_analysis():
    monthly_totals = {}

    try:
        with open(FILE_PATH, mode="r") as file:
            reader = csv.DictReader(file)

            for row in reader:
                date = row["date"]      # DD-MM-YYYY
                amount = float(row["amount"])

                month = date[3:10]      # MM-YYYY

                monthly_totals[month] = monthly_totals.get(month, 0) + amount

        print("\n--- Monthly Expense Summary ---")
        for month, total in monthly_totals.items():
            print(f"{month}: ₹{total}")

    except FileNotFoundError:
        print("No expense data found.")


