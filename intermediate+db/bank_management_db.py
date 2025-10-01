import mysql.connector


class DBManager:
    def __init__(self, host, user, password, database):
        self.host = host
        self.user = user
        self.password = password
        self.database = database
        self.connection = None
        self.cursor = None
        self._connect()

    def _connect(self):
        try:
            self.connection = mysql.connector.connect(
                host=self.host,
                user=self.user,
                password=self.password,
                database=self.database
            )
            self.cursor = self.connection.cursor(dictionary=True)
            print("Database Successfully Connected!")
        except mysql.connector.Error as e:
            print(f"Error connecting to database: {e}")

    def execute_query(self, query, params=None, fetch_one=False, fetch_all=False, commit=False):
        if not self.connection or not self.connection.is_connected():
            self._connect()

        try:
            self.cursor.execute(query, params or ())
            if commit:
                self.connection.commit()
                return self.cursor.rowcount
            if fetch_one:
                return self.cursor.fetchone()
            if fetch_all:
                return self.cursor.fetchall()
            return True
        except mysql.connector.Error as err:
            print(f"Error executing query: {err}")
            self.connection.rollback()
            return None

    def close(self):
        if self.connection and self.connection.is_connected():
            self.cursor.close()
            self.connection.close()
            print("Database Disconnected.")


# ---------------- USER CLASS ----------------
class User:
    def __init__(self, user_id, username, role, db_manager):
        self.user_id = user_id
        self.username = username
        self.role = role
        self.db_manager = db_manager

    @staticmethod
    def create_user(username, pin, db_manager, role="user"):
        query = "INSERT INTO users (username, pin, role) VALUES (%s, %s, %s)"
        params = (username, pin, role)
        db_manager.execute_query(query, params, commit=True)

        # fetch the newly created user
        query = "SELECT * FROM users WHERE username=%s"
        return db_manager.execute_query(query, (username,), fetch_one=True)

    @staticmethod
    def login(username, pin, db_manager):
        query = "SELECT * FROM users WHERE username=%s AND pin=%s"
        params = (username, pin)
        user_data = db_manager.execute_query(query, params, fetch_one=True)
        if user_data:
            return User(user_data['user_id'], user_data['username'], user_data['role'], db_manager)
        else:
            return None


# ---------------- ACCOUNT CLASS ----------------
class Account:
    def __init__(self, account_no, balance, user_id, db_manager):
        self.account_no = account_no
        self.balance = balance
        self.user_id = user_id
        self.db_manager = db_manager

    @staticmethod
    def create_account(user_id, initial_deposit, db_manager):
        query = "INSERT INTO accounts (balance, user_id) VALUES (%s, %s)"
        params = (initial_deposit, user_id)
        db_manager.execute_query(query, params, commit=True)

        query = "SELECT * FROM accounts WHERE user_id=%s"
        acc_data = db_manager.execute_query(query, (user_id,), fetch_one=True)
        return Account(
            acc_data['account_no'],
            float(acc_data['balance']),  # Convert Decimal to float
            acc_data['user_id'],
            db_manager
        )

    @staticmethod
    def get_account(user_id, db_manager):
        query = "SELECT * FROM accounts WHERE user_id=%s"
        acc_data = db_manager.execute_query(query, (user_id,), fetch_one=True)
        if acc_data:
            return Account(
                acc_data['account_no'],
                float(acc_data['balance']),  # Convert Decimal to float
                acc_data['user_id'],
                db_manager
            )
        else:
            return None

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            query = "UPDATE accounts SET balance=%s WHERE account_no=%s"
            self.db_manager.execute_query(query, (self.balance, self.account_no), commit=True)
            print(f"Deposit successful. New balance: {self.balance}")
        else:
            print("Invalid amount.")

    def withdraw(self, amount):
        if 0 < amount <= self.balance:
            self.balance -= amount
            query = "UPDATE accounts SET balance=%s WHERE account_no=%s"
            self.db_manager.execute_query(query, (self.balance, self.account_no), commit=True)
            print(f"Withdrawal successful. New balance: {self.balance}")
        else:
            print("Insufficient balance.")

    def check_balance(self):
        print(f"Current Balance: {self.balance}")


# ---------------- BANK CLASS ----------------
class Bank:
    def __init__(self, bank_name, db_manager):
        self.bank_name = bank_name
        self.db = db_manager

    def list_all_accounts(self):
        query = """SELECT a.account_no, u.username, a.balance, u.role
                   FROM accounts a
                   JOIN users u ON a.user_id = u.user_id
                   ORDER BY a.account_no"""
        accounts = self.db.execute_query(query, fetch_all=True)
        if accounts:
            print("\n---- All Accounts ----")
            for acc in accounts:
                print(f"AccNo: {acc['account_no']} | User: {acc['username']} | Balance: {acc['balance']:.2f} | Role: {acc['role']}")
        else:
            print("No accounts found.")


# ---------------- MAIN APP ----------------
def main():
    db_manager = DBManager(
        host="localhost",
        user="root",
        password="your_password_here",
        database="bank_db"
    )

    bank = Bank("DB Bank", db_manager)

    while True:
        print("\n====== Welcome to Bank Management System ======")
        print("1. Register User")
        print("2. Login")
        print("3. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            username = input("Enter username: ")
            pin = input("Set a 4-digit PIN: ")
            try:
                deposit = float(input("Enter initial deposit: "))
            except ValueError:
                deposit = 0.0

            # Create user
            user_data = User.create_user(username, pin, db_manager, role="user")
            if user_data:
                # Create linked account
                Account.create_account(user_data['user_id'], deposit, db_manager)
                print(f"Account created successfully for {username}!")
            else:
                print("User creation failed.")

        elif choice == "2":
            username = input("Enter username: ")
            pin = input("Enter PIN: ")
            user = User.login(username, pin, db_manager)
            if not user:
                print("Invalid login.")
                continue

            print(f"\nWelcome {user.username} ({user.role})")

            if user.role == "admin":
                # Admin menu
                while True:
                    print("\n---- Admin Menu ----")
                    print("1. List All Accounts")
                    print("2. Logout")
                    admin_choice = input("Choose option: ")

                    if admin_choice == "1":
                        bank.list_all_accounts()
                    elif admin_choice == "2":
                        print("Logged out.")
                        break
                    else:
                        print("Invalid choice.")

            else:
                # Normal user menu
                account = Account.get_account(user.user_id, db_manager)
                if not account:
                    print("No account found for this user.")
                    continue

                while True:
                    print("\n---- Account Menu ----")
                    print("1. Deposit")
                    print("2. Withdraw")
                    print("3. Check Balance")
                    print("4. Logout")
                    acc_choice = input("Choose option: ")

                    if acc_choice == "1":
                        try:
                            amt = float(input("Enter amount to deposit: "))
                            account.deposit(amt)
                        except ValueError:
                            print("Invalid amount.")
                    elif acc_choice == "2":
                        try:
                            amt = float(input("Enter amount to withdraw: "))
                            account.withdraw(amt)
                        except ValueError:
                            print("Invalid amount.")
                    elif acc_choice == "3":
                        account.check_balance()
                    elif acc_choice == "4":
                        print("Logged out.")
                        break
                    else:
                        print("Invalid option.")

        elif choice == "3":
            print("Thank you for using our Bank System!")
            db_manager.close()
            break
        else:
            print("Invalid choice!")


if __name__ == "__main__":
    main()
