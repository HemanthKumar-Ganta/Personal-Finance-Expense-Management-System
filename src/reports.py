def display_transactions(transactions):
    if not transactions:
        print("\nNo transactions found.")
        return
    print("\n" + "-" * 105)
    print(f"{'ID':<12}{'TYPE':<12}{'AMOUNT':>12}  {'CATEGORY':<16}{'DATE':<14}DESCRIPTION")
    print("-" * 105)
    for t in transactions:
        print(f"{t.transaction_id:<12}{t.transaction_type:<12}{'₹' + format(t.amount, ',.2f'):>12}  "
              f"{t.category:<16}{t.date:<14}{t.description}")
    print("-" * 105)


def display_financial_summary(manager):
    print("\n========== FINANCIAL SUMMARY ==========")
    print(f"Total income:   ₹{manager.total_income():,.2f}")
    print(f"Total expenses: ₹{manager.total_expenses():,.2f}")
    print(f"Current balance:₹{manager.current_balance():,.2f}")


def display_category_report(manager):
    report = manager.category_wise_expenses()
    print("\n========== CATEGORY-WISE EXPENSES ==========")
    if not report:
        print("No expense records found.")
        return
    for category, amount in sorted(report.items()):
        print(f"{category:<20} ₹{amount:,.2f}")


def display_monthly_report(manager, year, month):
    summary = manager.monthly_summary(year, month)
    print(f"\n========== MONTHLY REPORT: {year}-{int(month):02d} ==========")
    display_transactions(summary["transactions"])
    print(f"Income:   ₹{summary['income']:,.2f}")
    print(f"Expenses: ₹{summary['expenses']:,.2f}")
    print(f"Balance:  ₹{summary['balance']:,.2f}")


def display_highest_expense(manager):
    transaction = manager.highest_expense()
    print("\n========== HIGHEST EXPENSE ==========")
    if transaction is None:
        print("No expense records found.")
    else:
        print(f"ID: {transaction.transaction_id}")
        print(f"Amount: ₹{transaction.amount:,.2f}")
        print(f"Category: {transaction.category}")
        print(f"Date: {transaction.date}")
        print(f"Description: {transaction.description}")
