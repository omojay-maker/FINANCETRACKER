import json
from datetime import datetime
from database.db_manager import DBManager

class Report:
    def __init__(self, user_id):
        self.user_id = user_id
        self.db = DBManager("transactions.json")
        self.data = self.db.load_data()
        
        if user_id not in self.data:
            self.data[user_id] = []
            self.db.save_data(self.data)

    def _get_user_transactions(self):
        return self.data.get(self.user_id, [])

    def total_income(self):
        return sum(t["amount"] for t in self._get_user_transactions() if t["type"] == "income")

    def total_expenses(self):
        return sum(t["amount"] for t in self._get_user_transactions() if t["type"] == "expense")

    def net_balance(self):
        return self.total_income() - self.total_expenses()

    def category_breakdown(self):
        breakdown = {}
        for t in self._get_user_transactions():
            # Use transaction type as category since transactions don't have a category field
            cat = t.get("category", t.get("type", "uncategorized"))
            breakdown.setdefault(cat, 0)
            breakdown[cat] += t["amount"]
        return breakdown

    def transactions_by_date(self, start_date, end_date):
        start_date = datetime.strptime(start_date, "%Y-%m-%d")
        end_date = datetime.strptime(end_date, "%Y-%m-%d")

        results = []
        for t in self._get_user_transactions():
            # Handle both date formats: "%Y-%m-%d" and "%Y-%m-%d %H:%M:%S"
            date_str = t["date"]
            try:
                t_date = datetime.strptime(date_str, "%Y-%m-%d %H:%M:%S")
            except ValueError:
                try:
                    t_date = datetime.strptime(date_str, "%Y-%m-%d")
                except ValueError:
                    continue  # Skip invalid date formats
            if start_date <= t_date <= end_date:
                results.append(t)
        return results

    def generate_report(self, user_id=None):
        """Generate report - CLI mode"""
        if user_id:
            self.user_id = user_id
            self.data = self.db.load_data()
            if user_id not in self.data:
                self.data[user_id] = []
                self.db.save_data(self.data)
        
        print("\n=== Finance Report ===")
        print("Total Income: ₦", self.total_income())
        print("Total Expenses: ₦", self.total_expenses())
        print("Net Balance: ₦", self.net_balance())

        print("\nCategory Breakdown:")
        for cat, amount in self.category_breakdown().items():
            print(f" {cat}: ₦{amount}")

        print("\nDone generating report.")
    
    def get_report_data(self):
        """Get report data as dictionary - API mode"""
        # Reload data to get latest transactions
        self.data = self.db.load_data()
        if self.user_id not in self.data:
            self.data[self.user_id] = []
        
        return {
            'total_income': self.total_income(),
            'total_expenses': self.total_expenses(),
            'net_balance': self.net_balance(),
            'category_breakdown': self.category_breakdown()
        }
