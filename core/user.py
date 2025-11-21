import getpass
import bcrypt


class User:
    def __init__(self, db):
        self.db = db
        self.user = self.db.load_data()
        self.current_user = None
        
        
    def signup(self, username=None, password=None, confirm_password=None):
        """Signup method that can work with CLI or API"""
        is_cli = username is None
        
        if is_cli:  # CLI mode
            print("\n==== User Signup ====")
            username = input("Enter username: ").strip()
            password = getpass.getpass("Enter Password: ")
            confirm_password = getpass.getpass("Confirm password: ")
        
        if username in self.user:
            if is_cli:
                print("User already exist. Try another!")
            return {'success': False, 'message': 'User already exists. Try another!'}
        
        if password != confirm_password:
            if is_cli:
                print("Password do not match!")
            return {'success': False, 'message': 'Passwords do not match!'}
        
        hashed_password = bcrypt.hashpw(password.encode(), bcrypt.gensalt())
        self.user[username] = hashed_password.decode()
        self.db.save_data(self.user)

        if is_cli:
            print("Signup successful! You can now log in.")
        return {'success': True, 'message': 'Signup successful! You can now log in.'}
        
    def login(self, username=None, password=None):
        """Login method that can work with CLI or API"""
        is_cli = username is None
        
        if is_cli:  # CLI mode
            print("\n=== User Login ===")
            username = input("Username: ").strip()
            password = getpass.getpass("Password: ")

        if username not in self.user:
            if is_cli:
                print("User not found.")
            return {'success': False, 'message': 'User not found.'}

        stored_hash = self.user[username].encode()

        if bcrypt.checkpw(password.encode(), stored_hash):
            self.current_user = username
            if is_cli:
                print(f"Welcome back, {username}!")
            return {'success': True, 'message': f'Welcome back, {username}!'}
        else:
            if is_cli:
                print(" Incorrect password.")
            return {'success': False, 'message': 'Incorrect password.'}
            
    def logout(self):
        print("\n==== User Logout ====")
        
        password = getpass.getpass("Enter password to confirm log out: ")
        
        stored_hash = self.user[self.current_user].encode()
        
        if bcrypt.checkpw(password.encode(), stored_hash):
            print(f"Logout successful. Goodbye {self.current_user}!")
            self.current_user = None
            
        else:
            print("Incorrect password. Logout denied.")
            
    def delete(self, user_id=None, password=None, confirm=None):
        """Delete account method that can work with CLI or API"""
        is_cli = user_id is None
        
        if is_cli:  # CLI mode
            print("\n==== Delete Account ====")
            password = getpass.getpass("Enter your password to confirm deletion: ")
            user_id = self.current_user
            confirm = input("Are you *sure* you want to delete your account? (y/n): ").strip().lower()
        else:
            # API mode - confirm is assumed to be True
            confirm = confirm if confirm is not None else "y"

        if user_id not in self.user:
            return {'success': False, 'message': 'User not found.'}

        stored_hash = self.user[user_id].encode()

        if bcrypt.checkpw(password.encode(), stored_hash):
            if confirm == "y":
                del self.user[user_id]
                self.db.save_data(self.user)
                if is_cli:
                    print(f"Account for '{user_id}' has been permanently deleted.")
                if self.current_user == user_id:
                    self.current_user = None
                return {'success': True, 'message': f"Account for '{user_id}' has been permanently deleted."}
            else:
                if is_cli:
                    print("Account deletion cancelled.")
                return {'success': False, 'message': 'Account deletion cancelled.'}
        else:
            if is_cli:
                print("Incorrect password. Deletion denied.")
            return {'success': False, 'message': 'Incorrect password. Deletion denied.'}