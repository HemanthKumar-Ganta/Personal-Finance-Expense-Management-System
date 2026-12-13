def display_transactions(transactions):
    if not transactions:
        print("\nNo transactions found.")
        return

    print("\n" + "-" * 105)
    print(f"{'ID':<12} {'TYPE':<9} {'AMOUNT':>11} {'CATEGORY':<15} {'DATE':<12} DESCRIPTION")
    print("-" * 105)
    for transaction in transactions:
        transaction.display()
    print("-" * 105)


def display_financial_summary(manager):
    print("\n========== FINANCIAL SUMMARY ==========")
    print(f"Total Income   : ₹{manager.total_income():.2f}")
    print(f"Total Expenses : ₹{manager.total_expenses():.2f}")
    print(f"Current Balance: ₹{manager.current_balance():.2f}")


def display_category_report(manager):
    categories = manager.category_wise_expenses()
    print("\n========== CATEGORY-WISE EXPENSES ==========")
    if not categories:
        print("No expense records available.")
        return
    for category, amount in sorted(categories.items()):
        print(f"{category:<18} ₹{amount:.2f}")


def display_monthly_report(manager, year, month):
    summary = manager.monthly_summary(year, month)
    print(f"\n========== MONTHLY REPORT: {year}-{int(month):02d} ==========")
    print(f"Income   : ₹{summary['income']:.2f}")
    print(f"Expenses : ₹{summary['expenses']:.2f}")
    print(f"Balance  : ₹{summary['balance']:.2f}")
    display_transactions(summary["transactions"])


def display_highest_expense(manager):
    transaction = manager.highest_expense()
    print("\n========== HIGHEST EXPENSE ==========")
    if transaction is None:
        print("No expense records available.")
    else:
        transaction.display()
