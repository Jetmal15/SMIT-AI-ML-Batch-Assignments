
import csv

FILE_NAME = "expenses.csv"


def add_expense():
    date = input("Enter Date: ")
    category = input("Enter Category: ")

    try:
        amount = float(input("Enter Amount: "))

        if amount <= 0:
            print("Amount must be greater than zero!")
            return

        with open(FILE_NAME, "a", newline="") as file:
            writer = csv.writer(file)

            if file.tell() == 0:
                writer.writerow(["Date", "Category", "Amount"])

            writer.writerow([date, category, amount])

        print("Expense added successfully!")

    except ValueError:
        print("Invalid amount!")


def view_expenses():
    print("\n--- All Expenses ---")

    try:
        with open(FILE_NAME, "r", newline="") as file:
            reader = csv.reader(file)

            next(reader, None)
            found = False

            for row in reader:
                if len(row) == 3:
                    print("Date:", row[0])
                    print("Category:", row[1])
                    print("Amount:", row[2])
                    print("----------------")

                    found = True

            if not found:
                print("No expenses found!")

    except FileNotFoundError:
        print("No expense file found! Add an expense first.")


def total_expense():
    total = 0

    try:
        with open(FILE_NAME, "r", newline="") as file:
            reader = csv.reader(file)
            next(reader, None)

            for row in reader:
                if len(row) == 3:
                    total += float(row[2])

        print("\nTotal Expense:", total)

    except FileNotFoundError:
        print("No expenses found!")

    except ValueError:
        print("Invalid data in CSV file!")


def search_category():
    category = input("Enter Category: ").strip()

    try:
        with open(FILE_NAME, "r", newline="") as file:
            reader = csv.reader(file)
            next(reader, None)

            found = False

            print("\n--- Search Results ---")

            for row in reader:
                if len(row) == 3 and row[1].lower() == category.lower():
                    print("Date:", row[0])
                    print("Category:", row[1])
                    print("Amount:", row[2])
                    found = True

            if not found:
                print("No matching expenses found!")

    except FileNotFoundError:
        print("No expense file found!")


def main():

    while True:

        print("\n===== PERSONAL EXPENSE TRACKER =====")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Total Expense")
        print("4. Search by Category")
        print("5. Exit")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            add_expense()

        elif choice == "2":
            view_expenses()

        elif choice == "3":
            total_expense()

        elif choice == "4":
            search_category()

        elif choice == "5":
            print("Thank you for using Expense Tracker!")
            break

        else:
            print("Invalid choice! Enter 1-5.")


main()
