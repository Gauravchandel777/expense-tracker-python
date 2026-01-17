from expense_manager import add_expense, view_expenses
from analyzer import category_wise_analysis, monthly_expense_analysis
from visualizer import category_pie_chart, monthly_bar_chart


def show_menu():
    print("\n===== EXPENSE TRACKER =====")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Category-wise Analysis")
    print("4. Monthly Expense Analysis")
    print("5. Category Pie Chart")
    print("6. Monthly Bar Chart")
    print("7. Exit")


def main():
    while True:
        show_menu()
        choice = input("Enter your choice (1-7): ")

        if choice == "1":
            add_expense()

        elif choice == "2":
            view_expenses()

        elif choice == "3":
            category_wise_analysis()

        elif choice == "4":
            monthly_expense_analysis()

        elif choice == "5":
            category_pie_chart()

        elif choice == "6":
            monthly_bar_chart()

        elif choice == "7":
            print("Exiting program. Thank you!")
            break

        else:
            print("Invalid choice. Please try again.")


main()








