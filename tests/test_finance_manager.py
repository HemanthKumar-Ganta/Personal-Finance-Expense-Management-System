import json
import tempfile
import unittest
from pathlib import Path
from decimal import Decimal

from finance_manager import FinanceManager


class TestFinanceManager(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.data_file = Path(self.temp_dir.name) / "transactions.json"
        self.manager = FinanceManager(self.data_file)

    def tearDown(self):
        self.temp_dir.cleanup()

    def test_add_income_and_expense_and_calculate_balance(self):
        self.manager.add_transaction("income", "50000", "Salary", "2026-12-01", "Monthly salary")
        self.manager.add_transaction("expense", "2500", "Food", "2026-12-02", "Groceries")
        self.assertEqual(self.manager.total_income(), Decimal("50000.00"))
        self.assertEqual(self.manager.total_expenses(), Decimal("2500.00"))
        self.assertEqual(self.manager.current_balance(), Decimal("47500.00"))

    def test_transaction_id_is_generated(self):
        first = self.manager.add_transaction("income", 1000, "Salary", "2026-12-01", "Pay")
        second = self.manager.add_transaction("expense", 100, "Food", "2026-12-02", "Lunch")
        self.assertEqual(first.transaction_id, "TXN0001")
        self.assertEqual(second.transaction_id, "TXN0002")

    def test_reject_zero_and_negative_amount(self):
        for amount in ("0", "-10"):
            with self.assertRaises(ValueError):
                self.manager.add_transaction("expense", amount, "Food", "2026-12-02", "Test")
        self.assertEqual(len(self.manager.transactions), 0)

    def test_reject_invalid_type_category_and_date(self):
        with self.assertRaises(ValueError):
            self.manager.add_transaction("transfer", 100, "Other", "2026-12-01", "Test")
        with self.assertRaises(ValueError):
            self.manager.add_transaction("expense", 100, "Salary", "2026-12-01", "Test")
        with self.assertRaises(ValueError):
            self.manager.add_transaction("income", 100, "Salary", "01-12-2026", "Test")

    def test_update_transaction(self):
        transaction = self.manager.add_transaction(
            "expense", 250, "Food", "2026-12-02", "Lunch"
        )
        result = self.manager.update_transaction(
            transaction.transaction_id, amount=300, description="Dinner"
        )
        self.assertTrue(result)
        updated = self.manager.find_transaction(transaction.transaction_id)
        self.assertEqual(updated.amount, Decimal("300.00"))
        self.assertEqual(updated.description, "Dinner")

    def test_delete_transaction(self):
        transaction = self.manager.add_transaction(
            "expense", 250, "Food", "2026-12-02", "Lunch"
        )
        self.assertTrue(self.manager.delete_transaction(transaction.transaction_id))
        self.assertEqual(len(self.manager.transactions), 0)

    def test_persistence_after_restart(self):
        self.manager.add_transaction("income", 50000, "Salary", "2026-12-01", "Salary")
        restarted_manager = FinanceManager(self.data_file)
        self.assertEqual(len(restarted_manager.transactions), 1)
        self.assertEqual(restarted_manager.total_income(), Decimal("50000.00"))

    def test_monthly_summary_and_highest_expense(self):
        self.manager.add_transaction("income", 50000, "Salary", "2026-12-01", "Salary")
        self.manager.add_transaction("expense", 250, "Food", "2026-12-02", "Lunch")
        self.manager.add_transaction("expense", 800, "Travel", "2026-12-03", "Bus pass")
        summary = self.manager.monthly_summary("2026", "12")
        self.assertEqual(summary["income"], Decimal("50000.00"))
        self.assertEqual(summary["expenses"], Decimal("1050.00"))
        self.assertEqual(self.manager.highest_expense().amount, Decimal("800.00"))


if __name__ == "__main__":
    unittest.main()
