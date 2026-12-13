# Personal Finance & Expense Management System

## 1. Project Overview

The **Personal Finance & Expense Management System** is a menu-driven, console-based Python application. It helps a user record and manage income and expense transactions, review their financial position, and generate simple financial reports.

The application supports transaction creation, viewing, searching, updating, and deletion. It calculates total income, total expenses, and the current balance. It also provides category-wise expense analysis, monthly summaries, and the highest expense record.

Transaction data is stored in a JSON file so that records remain available after the application is closed and restarted.

## 2. Project Objectives

- Build a console-based application using Python.
- Manage income and expense transactions.
- Perform Create, Read, Update, and Delete (CRUD) operations.
- Calculate total income, total expenses, and balance.
- Generate category-wise and monthly financial reports.
- Validate transaction details before saving them.
- Handle expected input and file errors.
- Store records permanently using JSON.
- Apply appropriate Object-Oriented Programming concepts.

## 3. Technologies and Python Concepts

**Programming language:** Python  
**Data storage:** JSON  
**Testing:** Python `unittest`

Python concepts used:
- Variables, data types, and operators.
- Conditional statements and loops.
- Functions and methods.
- Strings, lists, tuples, sets, and dictionaries where appropriate.
- Classes, objects, constructors, and encapsulation.
- Exception handling.
- File handling.
- Regular expressions.
- Input validation.

Inheritance is not forced into this project because there is no necessary parent-child relationship between the core project entities.

## 4. Main Features

### 4.1 Add Transaction
Add an income or expense transaction by entering its type, amount, category, date, and description. The application generates a unique transaction ID.

### 4.2 View Transactions
View all transactions, only income transactions, or only expense transactions.

### 4.3 Search Transaction
Search using a transaction ID, category, date, or a word in the description.

### 4.4 Update Transaction
Update the type, amount, category, date, or description of an existing transaction. Press Enter at a field prompt to retain its current value.

### 4.5 Delete Transaction
Delete an existing transaction after confirmation.

### 4.6 Financial Summary
Display:
- Total income.
- Total expenses.
- Current balance.

**Balance = Total Income - Total Expenses**

### 4.7 Category-Wise Expense Report
Calculate the total expense recorded under each expense category.

### 4.8 Monthly Summary Report
For a selected year and month, display the month's income, expenses, balance, and matching transactions.

### 4.9 Highest Expense
Identify and display the expense transaction with the highest amount.

## 5. Transaction Information

Each transaction contains:

| Attribute | Description |
|---|---|
| `transaction_id` | Unique transaction identifier, such as `TXN0001` |
| `type` | `income` or `expense` |
| `amount` | Positive transaction amount |
| `category` | Valid category for the transaction type |
| `date` | Transaction date in `YYYY-MM-DD` format |
| `description` | Short explanation of the transaction |

Example record:

```json
{
    "transaction_id": "TXN0001",
    "type": "income",
    "amount": "50000.00",
    "category": "Salary",
    "date": "2026-12-01",
    "description": "Monthly salary"
}
```

Amounts are stored as strings in JSON and handled as `Decimal` values in Python to avoid common floating-point rounding issues in financial calculations.

## 6. Categories

### Income Categories
- Salary
- Business
- Investment
- Freelance
- Gift
- Other

### Expense Categories
- Food
- Travel
- Rent
- Utilities
- Shopping
- Healthcare
- Education
- Entertainment
- Other

The category must match the selected transaction type.

## 7. Business Rules and Validation

1. Transaction IDs are generated in the `TXN0001` format and must be unique.
2. Transaction type must be `income` or `expense`.
3. Amount must be a valid number greater than zero.
4. Category must belong to the selected transaction type.
5. Date must be a valid date in `YYYY-MM-DD` format.
6. Description cannot be empty.
7. A transaction must exist before it can be updated or deleted.
8. Invalid input must not be saved as a transaction.
9. Financial totals are calculated from the stored transaction records.
10. Monthly reports include only transactions matching the selected year and month.

## 8. Project Structure

```text
Personal-Finance-Expense-Management/
│
├── main.py
├── transaction.py
├── finance_manager.py
├── validators.py
├── categories.py
├── reports.py
├── transactions.json
├── tests/
│   └── test_finance_manager.py
└── README.md
```

| File | Responsibility |
|---|---|
| `main.py` | Starts the application, displays menus, accepts input, and calls the required operations |
| `transaction.py` | Defines the `Transaction` class and its attributes, validation, update, and dictionary conversion methods |
| `finance_manager.py` | Loads and saves records and implements transaction management and financial calculations |
| `validators.py` | Validates IDs, amounts, transaction types, dates, months, categories, and descriptions |
| `categories.py` | Defines the permitted income and expense categories |
| `reports.py` | Displays transaction lists and financial reports |
| `transactions.json` | Stores transaction records permanently |
| `tests/test_finance_manager.py` | Tests important finance-management operations |
| `README.md` | Documents the project |

## 9. How to Run the Project

### Requirement
Install Python 3.

### Step 1: Open the project folder
Open the project folder in a terminal or command prompt.

### Step 2: Run the application

```bash
python main.py
```

### Step 3: Select an operation
Choose an option from the displayed menu and follow the prompts.

## 10. Main Menu

```text
========== PERSONAL FINANCE & EXPENSE MANAGEMENT ==========

1. Add transaction
2. View transactions
3. Search transaction
4. Update transaction
5. Delete transaction
6. Financial summary
7. Category-wise expense report
8. Monthly summary report
9. Highest expense
10. Exit
```

## 11. Data Persistence

The application stores records in `transactions.json`.

- When the application starts, it loads the saved records.
- When a transaction is added, updated, or deleted, the JSON file is updated.
- When the application is restarted, the saved records are loaded again.

If the JSON file does not exist, the application creates it with an empty list.

## 12. Exception Handling

The application handles expected errors, including:
- Invalid amounts and transaction types.
- Invalid dates, categories, and transaction IDs.
- Missing transaction records.
- File reading and writing errors.
- Invalid JSON content.
- Invalid menu choices.

Errors are handled at the relevant operation so that one invalid entry does not silently pass as a successful transaction.

## 13. Testing

Run the test suite from the project root folder:

```bash
python -m unittest discover -s tests -v
```

The tests cover:
- Adding income and expense transactions.
- Automatic transaction ID generation.
- Rejecting zero and negative amounts.
- Rejecting invalid transaction types, categories, and dates.
- Updating and deleting transactions.
- Loading saved records after restarting the manager.
- Monthly summaries and highest-expense calculation.

Manual testing should also include empty input, invalid menu choices, an empty data file, no matching records, and restarting the application after changing records.

## 14. Application Workflow

1. Start the application.
2. Load existing transactions from the JSON file.
3. Display the main menu.
4. Accept the user's selected operation.
5. Collect and validate the required information.
6. Perform the selected transaction or report operation.
7. Save changes to the JSON file when records are modified.
8. Return to the main menu until the user chooses Exit.

## 15. Conclusion

The Personal Finance & Expense Management System demonstrates how Python can be used to develop a practical, console-based application. It combines transaction management, financial calculations, reporting, validation, exception handling, Object-Oriented Programming, and JSON file persistence in a modular project.

The project is intended to demonstrate understanding of the code and design decisions, not simply to produce program output. The student should be able to explain the responsibility of each file, how transactions are validated, how the balance is calculated, and how records remain available after restarting the application.
