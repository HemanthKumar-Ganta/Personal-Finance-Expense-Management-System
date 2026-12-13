import json
from pathlib import Path
from decimal import Decimal

from transaction import Transaction
from validators import (
    validate_transaction_id, validate_transaction_type, validate_amount,
    validate_category, validate_date, validate_description
)


class FinanceManager:
    """Stores transactions and performs finance-management operations."""

    def __init__(self, file_path="transactions.json"):
        self.file_path = Path(file_path)
        self.transactions = []
        self.load_transactions()

    def load_transactions(self):
        if not self.file_path.exists():
            self.transactions = []
            self.save_transactions()
            return

        try:
            with self.file_path.open("r", encoding="utf-8") as file:
                records = json.load(file)
        except json.JSONDecodeError as error:
            raise ValueError(f"Transaction file contains invalid JSON: {error}") from error
        except OSError as error:
            raise OSError(f"Could not read transaction file: {error}") from error

        if not isinstance(records, list):
            raise ValueError("Transaction file must contain a JSON list.")

        loaded = []
        seen_ids = set()
        for record in records:
            if not isinstance(record, dict):
                raise ValueError("Every transaction record must be a JSON object.")
            transaction = Transaction.from_dict(record)
            transaction.transaction_id = validate_transaction_id(transaction.transaction_id)
            transaction.transaction_type = validate_transaction_type(transaction.transaction_type)
            transaction.amount = validate_amount(transaction.amount)
            transaction.date = validate_date(transaction.date)
            transaction.category = validate_category(
                transaction.category, transaction.transaction_type
            )
            transaction.description = validate_description(transaction.description)
            if transaction.transaction_id in seen_ids:
                raise ValueError(f"Duplicate transaction ID in file: {transaction.transaction_id}")
            seen_ids.add(transaction.transaction_id)
            loaded.append(transaction)

        self.transactions = loaded

    def save_transactions(self):
        records = [transaction.to_dict() for transaction in self.transactions]
        try:
            with self.file_path.open("w", encoding="utf-8") as file:
                json.dump(records, file, indent=4, ensure_ascii=False)
        except OSError as error:
            raise OSError(f"Could not save transaction records: {error}") from error

    def generate_transaction_id(self):
        highest = 0
        for transaction in self.transactions:
            match = transaction.transaction_id.removeprefix("TXN")
            if match.isdigit():
                highest = max(highest, int(match))
        return f"TXN{highest + 1:04d}"

    def find_transaction(self, transaction_id):
        transaction_id = validate_transaction_id(transaction_id)
        for transaction in self.transactions:
            if transaction.transaction_id == transaction_id:
                return transaction
        return None

    def add_transaction(self, transaction_type, amount, category, date, description):
        transaction_type = validate_transaction_type(transaction_type)
        amount = validate_amount(amount)
        category = validate_category(category, transaction_type)
        date = validate_date(date)
        description = validate_description(description)

        transaction = Transaction(
            self.generate_transaction_id(), transaction_type, amount,
            category, date, description
        )
        self.transactions.append(transaction)
        self.save_transactions()
        return transaction

    def view_transactions(self, transaction_type=None):
        if transaction_type is None:
            return self.transactions.copy()
        transaction_type = validate_transaction_type(transaction_type)
        return [
            transaction for transaction in self.transactions
            if transaction.transaction_type == transaction_type
        ]

    def search_transactions(self, keyword):
        keyword = str(keyword).strip().lower()
        if not keyword:
            raise ValueError("Search keyword cannot be empty.")
        return [
            transaction for transaction in self.transactions
            if keyword in transaction.transaction_id.lower()
            or keyword in transaction.category.lower()
            or keyword in transaction.description.lower()
            or keyword in transaction.date
        ]

    def update_transaction(self, transaction_id, transaction_type=None, amount=None,
                           category=None, date=None, description=None):
        transaction = self.find_transaction(transaction_id)
        if transaction is None:
            return False

        new_type = (
            validate_transaction_type(transaction_type)
            if transaction_type is not None else transaction.transaction_type
        )
        new_amount = validate_amount(amount) if amount is not None else transaction.amount
        new_category = (
            validate_category(category, new_type)
            if category is not None or transaction_type is not None
            else transaction.category
        )
        new_date = validate_date(date) if date is not None else transaction.date
        new_description = (
            validate_description(description)
            if description is not None else transaction.description
        )

        # Validate all proposed values before changing the existing record.
        transaction.update(
            transaction_type=new_type,
            amount=new_amount,
            category=new_category,
            date=new_date,
            description=new_description
        )
        self.save_transactions()
        return True

    def delete_transaction(self, transaction_id):
        transaction = self.find_transaction(transaction_id)
        if transaction is None:
            return False
        self.transactions.remove(transaction)
        self.save_transactions()
        return True

    def total_income(self):
        return sum(
            (t.amount for t in self.transactions if t.transaction_type == "income"),
            Decimal("0.00")
        )

    def total_expenses(self):
        return sum(
            (t.amount for t in self.transactions if t.transaction_type == "expense"),
            Decimal("0.00")
        )

    def current_balance(self):
        return self.total_income() - self.total_expenses()

    def category_wise_expenses(self):
        totals = {}
        for transaction in self.transactions:
            if transaction.transaction_type == "expense":
                totals[transaction.category] = (
                    totals.get(transaction.category, Decimal("0.00")) + transaction.amount
                )
        return totals

    def monthly_transactions(self, year, month):
        year = str(year).strip()
        if not (year.isdigit() and len(year) == 4):
            raise ValueError("Year must contain four digits.")
        month = str(month).strip()
        if not (month.isdigit() and 1 <= int(month) <= 12):
            raise ValueError("Month must be between 01 and 12.")
        month = f"{int(month):02d}"
        prefix = f"{year}-{month}-"
        return [t for t in self.transactions if t.date.startswith(prefix)]

    def monthly_summary(self, year, month):
        records = self.monthly_transactions(year, month)
        income = sum(
            (t.amount for t in records if t.transaction_type == "income"),
            Decimal("0.00")
        )
        expenses = sum(
            (t.amount for t in records if t.transaction_type == "expense"),
            Decimal("0.00")
        )
        return {
            "transactions": records,
            "income": income,
            "expenses": expenses,
            "balance": income - expenses
        }

    def highest_expense(self):
        expenses = [t for t in self.transactions if t.transaction_type == "expense"]
        return max(expenses, key=lambda t: t.amount) if expenses else None
