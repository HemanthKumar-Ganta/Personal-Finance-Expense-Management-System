# Personal Finance & Expense Management

A command-line Python application for recording and managing personal income and expenses. It stores transaction records locally in a JSON file.

## Features

- Add income and expense transactions
- View all transactions or filter by income/expense
- Search by transaction ID, category, date, or description
- Update and delete transactions
- Validate transaction type, amount, category, date, and description
- Generate financial summary, category-wise expense report, monthly report, and highest-expense report
- Persist data in `data/transactions.json`

## Project structure

```text
Personal-Finance-Expense-Management/
├── main.py
├── README.md
├── .gitignore
├── data/
│   └── transactions.json
├── src/
│   ├── __init__.py
│   ├── finance_manager.py
│   ├── transaction.py
│   ├── validators.py
│   ├── categories.py
│   └── reports.py
├── tests/
│   ├── __init__.py
│   └── test_finance_manager.py
└── __pycache__/
```

`__pycache__` is created automatically by Python when modules are run; it does not need to be created manually and is excluded from Git.

## Requirements

- Python 3.9 or later
- No third-party packages are required

## Run the application

Open a terminal in the project root (the folder containing `main.py`) and run:

```bash
python main.py
```

## Run tests

From the project root:

```bash
python -m unittest discover -s tests -v
```

## Data storage

Transactions are stored in `data/transactions.json`. The application creates the data folder and JSON file if they do not exist. Keep the JSON file valid; an empty transaction store should contain:

```json
[]
```

## Validation rules

- Transaction type must be `income` or `expense`.
- Amount must be greater than zero and have at most two decimal places.
- Category must belong to the selected transaction type.
- Date must be a valid date in `YYYY-MM-DD` format.
- Description must not be empty and must not exceed 200 characters.

## Concepts used

- Object-oriented programming and classes
- Encapsulation of transaction-management responsibilities
- Functions and modular programming
- Lists, dictionaries, loops, and conditional statements
- File handling with `pathlib`
- JSON serialization and deserialization
- Exception handling
- Input validation
- `Decimal` for monetary calculations
- Unit testing with `unittest`

## Limitations

- Data is stored locally in a JSON file, not a database.
- The command-line interface is intended for one local user.
- There is no authentication, cloud synchronization, or multi-user access.
