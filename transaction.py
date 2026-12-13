from decimal import Decimal, InvalidOperation


class Transaction:
    """Represents one income or expense transaction."""

    def __init__(self, transaction_id, transaction_type, amount, category, date, description):
        self.transaction_id = transaction_id
        self.transaction_type = transaction_type
        self.amount = amount
        self.category = category
        self.date = date
        self.description = description

    @property
    def transaction_id(self):
        return self.__transaction_id

    @transaction_id.setter
    def transaction_id(self, value):
        if not isinstance(value, str) or not value.strip():
            raise ValueError("Transaction ID cannot be empty.")
        self.__transaction_id = value.strip()

    @property
    def transaction_type(self):
        return self.__transaction_type

    @transaction_type.setter
    def transaction_type(self, value):
        value = str(value).strip().lower()
        if value not in ("income", "expense"):
            raise ValueError("Transaction type must be income or expense.")
        self.__transaction_type = value

    @property
    def amount(self):
        return self.__amount

    @amount.setter
    def amount(self, value):
        try:
            amount = Decimal(str(value))
        except (InvalidOperation, ValueError, TypeError):
            raise ValueError("Amount must be a valid number.") from None
        if not amount.is_finite() or amount <= 0:
            raise ValueError("Amount must be greater than zero.")
        self.__amount = amount.quantize(Decimal("0.01"))

    @property
    def category(self):
        return self.__category

    @category.setter
    def category(self, value):
        if not isinstance(value, str) or not value.strip():
            raise ValueError("Category cannot be empty.")
        self.__category = value.strip().title()

    @property
    def date(self):
        return self.__date

    @date.setter
    def date(self, value):
        if not isinstance(value, str) or not value.strip():
            raise ValueError("Date cannot be empty.")
        self.__date = value.strip()

    @property
    def description(self):
        return self.__description

    @description.setter
    def description(self, value):
        if not isinstance(value, str) or not value.strip():
            raise ValueError("Description cannot be empty.")
        self.__description = value.strip()

    def update(self, transaction_type=None, amount=None, category=None,
               date=None, description=None):
        if transaction_type is not None:
            self.transaction_type = transaction_type
        if amount is not None:
            self.amount = amount
        if category is not None:
            self.category = category
        if date is not None:
            self.date = date
        if description is not None:
            self.description = description

    def to_dict(self):
        return {
            "transaction_id": self.transaction_id,
            "type": self.transaction_type,
            "amount": str(self.amount),
            "category": self.category,
            "date": self.date,
            "description": self.description
        }

    @classmethod
    def from_dict(cls, data):
        return cls(
            data["transaction_id"], data["type"], data["amount"],
            data["category"], data["date"], data["description"]
        )

    def display(self):
        print(
            f"{self.transaction_id:<12} {self.transaction_type:<9} "
            f"₹{self.amount:>10.2f} {self.category:<15} "
            f"{self.date:<12} {self.description}"
        )
