import csv
from datetime import datetime


# Create CSV file
def initialize_file():
    try:
        with open("expenses.csv", "x", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(["Date", "Category", "Amount", "Description"])

    except FileExistsError:
        pass


# Add expense
def add_expense():

    date = datetime.now().strftime("%Y-%m-%d")

    category = input("Enter category: ")
    amount = float(input("Enter amount: "))
    description = input("Enter description: ")

    with open("expenses.csv", "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([date, category, amount, description])

    print("Expense added successfully!")


# View expenses
def view_expenses():

    with open("expenses.csv", "r") as file:
        reader = csv.reader(file)

        for row in reader:
            print(row)


# Monthly analysis
def monthly_analysis():

    total = 0

    with open("expenses.csv", "r") as file:
        reader = csv.DictReader(file)

        for row in reader:
            total += float(row["Amount"])

    print(f"\nTotal Expense: ₹{total}")


# Category analysis
def category_analysis():

    categories = {}

    with open("expenses.csv", "r") as file:
        reader = csv.DictReader(file)

        for row in reader:

            category = row["Category"]
            amount = float(row["Amount"])

            if category in categories:
                categories[category] += amount
            else:
                categories[category] = amount

    print("\nCategory-wise Spending:")

    for category, total in categories.items():
        print(category, ":", total)


# Menu
def menu():

    initialize_file()

    while True:

        print("\n===== Expense Tracker =====")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Monthly Analysis")
        print("4. Category Analysis")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_expense()

        elif choice == "2":
            view_expenses()

        elif choice == "3":
            monthly_analysis()

        elif choice == "4":
            category_analysis()

        elif choice == "5":
            print("Goodbye!")
            break

        else:
            print("Invalid choice")


# Run program
menu()