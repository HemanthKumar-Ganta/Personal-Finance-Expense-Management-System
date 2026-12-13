import re
from datetime import datetime
from decimal import Decimal, InvalidOperation

from categories import INCOME_CATEGORIES, EXPENSE_CATEGORIES


TRANSACTION_ID_PATTERN = re.compile(r"^TXN\d{4,}$")
MONTH_PATTERN = re.compile(r"^(0[1-9]|1[0-2])$")


def validate_transaction_id(value):
    value = str(value).strip().upper()
    if not TRANSACTION_ID_PATTERN.fullmatch(value):
        raise ValueError("Transaction ID must look like TXN0001.")
    return value


def validate_amount(value):
    try:
        amount = Decimal(str(value).strip())
    except (InvalidOperation, ValueError, TypeError):
        raise ValueError("Enter a valid numeric amount.") from None
    if not amount.is_finite() or amount <= 0:
        raise ValueError("Amount must be greater than zero.")
    return amount.quantize(Decimal("0.01"))


def validate_transaction_type(value):
    value = str(value).strip().lower()
    if value not in ("income", "expense"):
        raise ValueError("Type must be income or expense.")
    return value


def validate_date(value):
    value = str(value).strip()
    try:
        datetime.strptime(value, "%Y-%m-%d")
    except ValueError:
        raise ValueError("Date must be a valid date in YYYY-MM-DD format.") from None
    return value


def validate_month(value):
    value = str(value).strip()
    if not MONTH_PATTERN.fullmatch(value):
        raise ValueError("Month must be between 01 and 12.")
    return value


def validate_category(value, transaction_type):
    value = str(value).strip()
    if not value:
        raise ValueError("Category cannot be empty.")

    allowed = INCOME_CATEGORIES if transaction_type == "income" else EXPENSE_CATEGORIES
    for category in allowed:
        if category.lower() == value.lower():
            return category
    raise ValueError(
        f"Invalid {transaction_type} category. Choose from: {', '.join(allowed)}"
    )


def validate_description(value):
    if not isinstance(value, str) or not value.strip():
        raise ValueError("Description cannot be empty.")
    return value.strip()
