import json
import os
from datetime import datetime

class Transaction:
    def __init__(self, file_path="transactions.json"):
        self.file_path = file_path

        if not os.path.exists(self.file_path):
            with open(self.file_path, "w") as f:
                json.dump({}, f)

        self.transactions = self.load_transactions()

    def load_transactions(self):
        with open(self.file_path, "r") as f:
            return json.load(f)

    def save_transactions(self):
        with open(self.file_path, "w") as f:
            json.dump(self.transactions, f, indent=4)


    def add_transaction(self, user_id, t_type=None, amount=None, description=None):
        """Add transaction - works with CLI or API"""
        is_cli = t_type is None
        
        if is_cli:  # CLI mode
            print("\n--- Add Transaction ---")
            t_type = input("Enter type (income/expense): ").strip().lower()
            amount = float(input("Enter amount: ").strip())
            description = input("Enter description: ").strip()

        data = {
            "type": t_type,
            "amount": amount,
            "description": description,
            "date": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }

        if user_id not in self.transactions:
            self.transactions[user_id] = []

        self.transactions[user_id].append(data)
        self.save_transactions()
        
        if is_cli:
            print("Transaction added successfully.")
        return {'success': True, 'message': 'Transaction added successfully.', 'transaction': data}

    def view_transactions(self, user_id):
        """View transactions - CLI mode"""
        print("\n--- Your Transactions ---")

        if user_id not in self.transactions or len(self.transactions[user_id]) == 0:
            print("No transactions found.")
            return

        for t in self.transactions[user_id]:
            print(f"{t['date']} | {t['type']} | ₦{t['amount']} | {t['description']}")
    
    def get_transactions(self, user_id):
        """Get transactions as list - API mode"""
        if user_id not in self.transactions:
            return []
        return self.transactions[user_id]

    def edit_transaction(self, user_id, index=None, t_type=None, amount=None, description=None):
        """Edit transaction - works with CLI or API"""
        is_cli = index is None
        
        if is_cli:  # CLI mode
            print("\n--- Edit Transaction ---")

            if user_id not in self.transactions or len(self.transactions[user_id]) == 0:
                print("No transactions to edit.")
                return

            self.view_transactions(user_id)
            index = int(input("Enter transaction number to edit (starting from 1): ")) - 1

            if index < 0 or index >= len(self.transactions[user_id]):
                print("Invalid transaction number.")
                return

            print("Enter new values:")
            t_type = input("Type (income/expense): ").strip().lower()
            amount = float(input("Amount: ").strip())
            description = input("Description: ").strip()

        if user_id not in self.transactions or index < 0 or index >= len(self.transactions[user_id]):
            return {'success': False, 'message': 'Invalid transaction index.'}

        self.transactions[user_id][index] = {
            "type": t_type,
            "amount": amount,
            "description": description,
            "date": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }

        self.save_transactions()
        
        if is_cli:
            print("Transaction updated successfully.")
        return {'success': True, 'message': 'Transaction updated successfully.', 'transaction': self.transactions[user_id][index]}
    
    def update_transaction(self, user_id, index, t_type, amount, description):
        """Update transaction - API mode"""
        return self.edit_transaction(user_id, index, t_type, amount, description)

    def delete_transaction(self, user_id, index=None):
        """Delete transaction - works with CLI or API"""
        if index is None:  # CLI mode
            print("\n--- Delete Transaction ---")

            if user_id not in self.transactions or len(self.transactions[user_id]) == 0:
                print("No transactions to delete.")
                return

            self.view_transactions(user_id)
            index = int(input("Enter transaction number to delete (starting from 1): ")) - 1

            if index < 0 or index >= len(self.transactions[user_id]):
                print("Invalid transaction number.")
                return

        if user_id not in self.transactions or len(self.transactions[user_id]) == 0:
            return {'success': False, 'message': 'No transactions to delete.'}

        if index < 0 or index >= len(self.transactions[user_id]):
            return {'success': False, 'message': 'Invalid transaction index.'}

        self.transactions[user_id].pop(index)
        self.save_transactions()
        
        if index is None:  # CLI mode
            print("Transaction deleted successfully.")
        return {'success': True, 'message': 'Transaction deleted successfully.'}

    #CALCULATE BALANCE

    def get_balance(self, user_id):
        if user_id not in self.transactions:
            return 0

        income = sum(t["amount"] for t in self.transactions[user_id] if t["type"] == "income")
        expenses = sum(t["amount"] for t in self.transactions[user_id] if t["type"] == "expense")
        return income - expenses
