from core.user import User
from core.transaction import Transaction
from core.report import Report
from database.db_manager import DBManager


def main():
    db = DBManager("User.json")
    user_system = User(db)
    transaction_system = Transaction()
    report_system = None  # Will be initialized when user logs in
    
    while True:
        print("\n==== Personal Finance Tracker ====")
        print("1. Sign up")
        print("2. Log in")
        print("3. Transaction Operations")
        print("4. Generate Report")
        print("5. Delete account")
        print("6. Log out")
        print("7. Exit")
        
        try:
            option = int(input("Enter your option (1 - 7): "))
        except ValueError:
            print("Enter a valid number.")
            continue
        
        if option == 1:
            user_system.signup()

        elif option == 2:
            user_system.login()

        elif option == 3:
            if not user_system.current_user:
                print("You must log in first!")
                continue
            
            while True:
                print("\n==== Transaction Operations ====")
                print("1. Add Transaction")
                print("2. View Transactions")
                print("3. Edit Transaction")
                print("4. Delete Transaction")
                print("5. View Balance")
                print("6. Back")
                
                try:
                    t_opt = int(input("Choose an option (1 - 6): "))
                except ValueError:
                    print("Invalid number.")
                    continue
                
                user_id = user_system.current_user
                
                if t_opt == 1:
                    transaction_system.add_transaction(user_id)
                elif t_opt == 2:
                    transaction_system.view_transactions(user_id)
                elif t_opt == 3:
                    transaction_system.edit_transaction(user_id)
                elif t_opt == 4:
                    transaction_system.delete_transaction(user_id)
                elif t_opt == 5:
                    if user_system.current_user:
                        balance = transaction_system.get_balance(user_system.current_user)
                        print(f"\nYour current balance: ₦{balance}")
                    else:
                        print("You must log in first!")
                elif t_opt == 6:
                    break
                else:
                    print("Invalid option.")

        elif option == 4:
            if user_system.current_user:
                if report_system is None or report_system.user_id != user_system.current_user:
                    report_system = Report(user_system.current_user)
                report_system.generate_report()
            else:
                print("You must log in first!")

        elif option == 5:
            if user_system.current_user:
                user_system.delete()
            else:
                print("You must log in first!")

        elif option == 6:
            if user_system.current_user:
                user_system.logout()
            else:
                print("You must log in first!")

        elif option == 7:
            print("Exiting system...")
            break
        
        else:
            print("Invalid option. Try again.")
