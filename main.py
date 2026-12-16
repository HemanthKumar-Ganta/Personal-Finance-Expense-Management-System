from src.finance_manager import FinanceManager
from src.reports import (
    display_transactions,
    display_financial_summary,
    display_category_report,
    display_monthly_report,
    display_highest_expense,
)
from src.validators import (
    validate_amount, validate_date, validate_category,
    validate_description, validate_transaction_id,
    validate_transaction_type,
)
from src.categories import INCOME_CATEGORIES, EXPENSE_CATEGORIES


def read_non_empty(prompt):
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("Input cannot be empty. Please try again.")


def read_transaction_type():
    while True:
        try:
            return validate_transaction_type(
                input("Enter type (income/expense): ").strip().lower()
            )
        except ValueError as error:
            print(error)


def read_amount():
    while True:
        try:
            return validate_amount(input("Enter amount: ").strip())
        except ValueError as error:
            print(error)


def read_category(transaction_type):
    allowed = INCOME_CATEGORIES if transaction_type == "income" else EXPENSE_CATEGORIES
    print("Available categories:", ", ".join(allowed))
    while True:
        try:
            return validate_category(input("Enter category: ").strip(), transaction_type)
        except ValueError as error:
            print(error)


def read_date():
    while True:
        try:
            return validate_date(input("Enter date (YYYY-MM-DD): ").strip())
        except ValueError as error:
            print(error)


def read_description():
    while True:
        try:
            return validate_description(input("Enter description: ").strip())
        except ValueError as error:
            print(error)


def read_transaction_id():
    while True:
        try:
            return validate_transaction_id(input("Enter transaction ID (e.g. TXN0001): ").strip())
        except ValueError as error:
            print(error)


def add_transaction(manager):
    print("\n========== ADD TRANSACTION ==========")
    transaction_type = read_transaction_type()
    amount = read_amount()
    category = read_category(transaction_type)
    date = read_date()
    description = read_description()
    transaction = manager.add_transaction(
        transaction_type, amount, category, date, description
    )
    print(f"Transaction added successfully. ID: {transaction.transaction_id}")


def view_menu(manager):
    print("\n1. View all transactions\n2. View income transactions\n3. View expense transactions")
    choice = input("Enter choice: ").strip()
    if choice == "1":
        display_transactions(manager.view_transactions())
    elif choice == "2":
        display_transactions(manager.view_transactions("income"))
    elif choice == "3":
        display_transactions(manager.view_transactions("expense"))
    else:
        print("Invalid menu choice.")


def search_transaction(manager):
    keyword = read_non_empty("Enter ID, category, date, or description keyword: ")
    display_transactions(manager.search_transactions(keyword))


def update_transaction(manager):
    transaction_id = read_transaction_id()
    transaction = manager.find_transaction(transaction_id)
    if transaction is None:
        print("Transaction not found.")
        return

    print("Press Enter to keep the current value.")
    print(f"Current type: {transaction.transaction_type}")
    print(f"Current amount: {transaction.amount}")
    print(f"Current category: {transaction.category}")
    print(f"Current date: {transaction.date}")
    print(f"Current description: {transaction.description}")

    try:
        type_input = input("New type (income/expense): ").strip().lower()
        new_type = validate_transaction_type(type_input) if type_input else None
        effective_type = new_type or transaction.transaction_type

        amount_input = input("New amount: ").strip()
        new_amount = validate_amount(amount_input) if amount_input else None

        category_input = input("New category: ").strip()
        new_category = (
            validate_category(category_input, effective_type)
            if category_input else (
                transaction.category if effective_type == transaction.transaction_type else None
            )
        )

        date_input = input("New date (YYYY-MM-DD): ").strip()
        new_date = validate_date(date_input) if date_input else None

        description_input = input("New description: ").strip()
        new_description = validate_description(description_input) if description_input else None

        updated = manager.update_transaction(
            transaction_id, transaction_type=new_type, amount=new_amount,
            category=new_category, date=new_date, description=new_description
        )
        print("Transaction updated successfully." if updated else "Transaction not found.")
    except ValueError as error:
        print(f"Update cancelled: {error}")


def delete_transaction(manager):
    transaction_id = read_transaction_id()
    transaction = manager.find_transaction(transaction_id)
    if transaction is None:
        print("Transaction not found.")
        return
    confirmation = input(
        f"Delete {transaction_id} ({transaction.transaction_type}, ₹{transaction.amount})? (y/n): "
    ).strip().lower()
    if confirmation == "y":
        print("Transaction deleted successfully." if manager.delete_transaction(transaction_id)
              else "Transaction not found.")
    else:
        print("Deletion cancelled.")


def monthly_report(manager):
    year = read_non_empty("Enter year (YYYY): ")
    month = read_non_empty("Enter month (01-12): ")
    display_monthly_report(manager, year, month)


def show_menu():
    print("\n========== PERSONAL FINANCE & EXPENSE MANAGEMENT ==========")
    for line in (
        "1. Add transaction", "2. View transactions", "3. Search transaction",
        "4. Update transaction", "5. Delete transaction", "6. Financial summary",
        "7. Category-wise expense report", "8. Monthly summary report",
        "9. Highest expense", "10. Exit"
    ):
        print(line)


def main():
    try:
        manager = FinanceManager()
    except (OSError, ValueError, KeyError, TypeError) as error:
        print(f"Unable to start the application: {error}")
        return

    actions = {
        "1": lambda: add_transaction(manager),
        "2": lambda: view_menu(manager),
        "3": lambda: search_transaction(manager),
        "4": lambda: update_transaction(manager),
        "5": lambda: delete_transaction(manager),
        "6": lambda: display_financial_summary(manager),
        "7": lambda: display_category_report(manager),
        "8": lambda: monthly_report(manager),
        "9": lambda: display_highest_expense(manager),
    }

    while True:
        show_menu()
        choice = input("Enter your choice: ").strip()
        if choice == "10":
            print("Thank you for using the Personal Finance & Expense Management System.")
            break
        action = actions.get(choice)
        if action is None:
            print("Invalid menu choice. Please select 1-10.")
            continue
        try:
            action()
        except (ValueError, OSError, KeyError, TypeError) as error:
            print(f"Operation could not be completed: {error}")


if __name__ == "__main__":
    main()
