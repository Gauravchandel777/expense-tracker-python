import csv
import matplotlib.pyplot as plt

FILE_PATH = "data/expenses.csv"


def category_pie_chart():
    categories = {}
    
    with open(FILE_PATH, mode="r") as file:
        reader = csv.DictReader(file)
        for row in reader:
            category = row["category"]
            amount = float(row["amount"])
            categories[category] = categories.get(category, 0) + amount

    if not categories:
        print("No data to display.")
        return

    plt.figure()
    plt.pie(categories.values(), labels=categories.keys(), autopct="%1.1f%%")
    plt.title("Category-wise Expense Distribution")
    plt.show()


def monthly_bar_chart():
    months = {}

    with open(FILE_PATH, mode="r") as file:
        reader = csv.DictReader(file)
        for row in reader:
            date = row["date"]          # DD-MM-YYYY
            month = date[3:10]          # MM-YYYY
            amount = float(row["amount"])
            months[month] = months.get(month, 0) + amount

    if not months:
        print("No data to display.")
        return

    plt.figure()
    plt.bar(months.keys(), months.values())
    plt.xlabel("Month")
    plt.ylabel("Amount")
    plt.title("Monthly Expense Analysis")
    plt.show()
