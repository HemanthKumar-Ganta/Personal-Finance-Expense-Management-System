from datetime import date
from decimal import Decimal, InvalidOperation
from .categories import INCOME_CATEGORIES, EXPENSE_CATEGORIES


def validate_transaction_id(value):
    value = str(value).strip().upper()
    if not value.startswith("TXN") or not value[3:].isdigit():
        raise ValueError("Transaction ID must look like TXN0001.")
    return value


def validate_transaction_type(value):
    value = str(value).strip().lower()
    if value not in ("income", "expense"):
        raise ValueError("Type must be income or expense.")
    return value


def validate_amount(value):
    try:
        amount = Decimal(str(value).strip())
    except (InvalidOperation, ValueError):
        raise ValueError("Amount must be a valid number.")
    if not amount.is_finite() or amount <= 0:
        raise ValueError("Amount must be greater than zero.")
    if amount.as_tuple().exponent < -2:
        raise ValueError("Amount can have at most two decimal places.")
    return amount.quantize(Decimal("0.01"))


def validate_category(value, transaction_type):
    transaction_type = validate_transaction_type(transaction_type)
    value = str(value).strip()
    allowed = INCOME_CATEGORIES if transaction_type == "income" else EXPENSE_CATEGORIES
    for category in allowed:
        if value.casefold() == category.casefold():
            return category
    raise ValueError(f"Invalid {transaction_type} category. Choose: {', '.join(allowed)}")


def validate_date(value):
    value = str(value).strip()
    try:
        parsed = date.fromisoformat(value)
    except ValueError:
        raise ValueError("Date must be a valid date in YYYY-MM-DD format.")
    if parsed.isoformat() != value:
        raise ValueError("Date must use YYYY-MM-DD format.")
    return value


def validate_description(value):
    value = str(value).strip()
    if not value:
        raise ValueError("Description cannot be empty.")
    if len(value) > 200:
        raise ValueError("Description cannot exceed 200 characters.")
    return value
