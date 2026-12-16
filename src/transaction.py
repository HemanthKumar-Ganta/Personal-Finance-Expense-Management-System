from decimal import Decimal


class Transaction:
    """Represents a single income or expense transaction."""

    def __init__(self, transaction_id, transaction_type, amount,
                 category, date, description):
        self.transaction_id = transaction_id
        self.transaction_type = transaction_type
        self.amount = amount if isinstance(amount, Decimal) else Decimal(str(amount))
        self.category = category
        self.date = date
        self.description = description

    def update(self, transaction_type, amount, category, date, description):
        self.transaction_type = transaction_type
        self.amount = amount
        self.category = category
        self.date = date
        self.description = description

    def to_dict(self):
        return {
            "transaction_id": self.transaction_id,
            "transaction_type": self.transaction_type,
            "amount": str(self.amount),
            "category": self.category,
            "date": self.date,
            "description": self.description,
        }

    @classmethod
    def from_dict(cls, record):
        required = {
            "transaction_id", "transaction_type", "amount",
            "category", "date", "description"
        }
        missing = required - record.keys()
        if missing:
            raise ValueError(f"Transaction record is missing fields: {', '.join(sorted(missing))}")
        try:
            amount = Decimal(str(record["amount"]))
        except Exception as error:
            raise ValueError("Transaction amount in JSON is invalid.") from error
        return cls(
            record["transaction_id"], record["transaction_type"], amount,
            record["category"], record["date"], record["description"]
        )

    def __repr__(self):
        return f"Transaction({self.transaction_id!r}, {self.transaction_type!r}, {self.amount!r})"
