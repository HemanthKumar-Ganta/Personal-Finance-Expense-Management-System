import json
import tempfile
import unittest
from pathlib import Path
from decimal import Decimal

from src.finance_manager import FinanceManager


class FinanceManagerTests(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.file_path = Path(self.temp_dir.name) / "transactions.json"
        self.manager = FinanceManager(self.file_path)

    def tearDown(self):
        self.temp_dir.cleanup()

    def test_add_and_persist_transaction(self):
        transaction = self.manager.add_transaction(
            "income", "25000", "Salary", "2026-12-01", "Monthly salary"
        )
        self.assertEqual(transaction.transaction_id, "TXN0001")
        reloaded = FinanceManager(self.file_path)
        self.assertEqual(len(reloaded.view_transactions()), 1)
        self.assertEqual(reloaded.total_income(), Decimal("25000.00"))

    def test_reject_zero_amount(self):
        with self.assertRaises(ValueError):
            self.manager.add_transaction(
                "expense", "0", "Food", "2026-12-01", "Lunch"
            )

    def test_update_transaction(self):
        transaction = self.manager.add_transaction(
            "expense", "100", "Food", "2026-12-01", "Lunch"
        )
        result = self.manager.update_transaction(transaction.transaction_id, amount="150")
        self.assertTrue(result)
        self.assertEqual(self.manager.total_expenses(), Decimal("150.00"))

    def test_delete_transaction(self):
        transaction = self.manager.add_transaction(
            "expense", "100", "Food", "2026-12-01", "Lunch"
        )
        self.assertTrue(self.manager.delete_transaction(transaction.transaction_id))
        self.assertEqual(self.manager.view_transactions(), [])

    def test_search_transaction(self):
        self.manager.add_transaction(
            "income", "25000", "Salary", "2026-12-01", "Monthly salary"
        )
        self.assertEqual(len(self.manager.search_transactions("salary")), 1)

    def test_json_is_a_list(self):
        self.assertEqual(json.loads(self.file_path.read_text(encoding="utf-8")), [])


if __name__ == "__main__":
    unittest.main()
