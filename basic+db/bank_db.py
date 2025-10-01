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
            print(f"Error connecting to database: {err}")
            self.connection.rollback()
            return None

    def close(self):
        if self.connection and self.connection.is_connected():
            self.cursor.close()
            self.connection.close()
            print("Database is successfully Disconnected...")


class Account:
    unique_id = 1

    def __init__(self, name, pin, initial_deposit=0, db_manager=None, account_no=None):
        self.name = name
        self.pin = pin
        self.balance = initial_deposit
        self.db_manager = db_manager

        if account_no:
            self.account_no = account_no
        else:
            self.account_no = Account.unique_id
            Account.unique_id += 1

    def _update_balance_in_db(self):
        query = "UPDATE accounts SET balance = %s WHERE account_no = %s"
        params = (self.balance, self.account_no)
        self.db_manager.execute_query(query, params, commit=True)

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            self._update_balance_in_db()
            print(f"Deposit successful. New balance: {self.balance}")
        else:
            print("Enter valid Amount...")

    def withdraw(self, amount):
        if 0 < amount <= self.balance:
            self.balance -= amount
            self._update_balance_in_db()
            print(f"Withdrawal successful. New balance: {self.balance}")
        else:
            print("Insufficient Balance...")

    def check_balance(self):
        print("Balance in your account : ", self.balance)

    def get_account_info(self):
        print("Name : ", self.name)
        print("Account number : ", self.account_no)
        print("Balance : ", self.balance)


class Bank:

    def __init__(self, bank_name, db_manager):
        self.bank_name = bank_name
        self.db = db_manager
        self._initialize_unique_id()

    def _initialize_unique_id(self):
        query = "SELECT MAX(account_no) as max_id from account_no"
        result = self.db.execute_query(query, fetch_one=True)
        max_id = result.get('max_id') if result else 0
        Account.unique_id = max_id + 1
        print(f"Next Account ID will be: {Account.unique_id}")

    def create_account(self, name, pin, initial_deposit=0):
        account = Account(name, pin, initial_deposit, db_manager=self.db)

        query = 'INSERT INTO accounts (account_no, name, pin, balance) VALUES (%s, %s, %s, %s)'
        params = (account.account_no, account.name, account.pin, account.balance)

        if self.db.execute_query(query, params, commit=True):
            return account.account_no
        else:
            return None

    def get_account(self, account_no, pin):
        query = "SELECT * from accounts WHERE account_no = %s"
        params = (account_no,)

        account_data = self.db.execute_query(query, params, fetch_one=True)

        if account_data and str(account_data['pin']) == str(pin):
            account = Account(
                name=account_data['name'],
                pin=account_data['pin'],
                initial_deposit=float(account_data['balance']),
                db_manager=self.db,
                account_no=account_data['account_no']
            )
            return account
        else:
            print("Invalid Account Number or PIN.")
            return None

    def list_all_account(self):
        print(self.bank_name, " - All Accounts")
        query = "SELECT account_no, name, balance FROM accounts ORDER BY account_no"
        all_accounts = self.db.execute_query(query, fetch_all=True)

        if all_accounts:
            for acc in all_accounts:
                print(f"{acc['account_no']} - {acc['name']} - Balance : {acc['balance']:.2f}")
        else:
            print("No accounts found.")

def main():
    db_manager = DBManager(
        host="localhost",
        user="root",
        password="your_password_here",
        database="bank_db"
    )

    if not db_manager.connection or not db_manager.connection.is_connected():
        print("Cannot start system without a database connection. Exiting.")
        return

    bank = Bank("DB Bank", db_manager)

    while True:
        print("\n====== Welcome to Bank Management System ======")
        print("1. Create Account")
        print("2. Login to Account")
        print("3. List All Accounts")
        print("4. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            name = input("Enter your name: ")
            pin = input("Set a 4-digit PIN: ")
            try:
                deposits = float(input("Enter initial deposit: "))
            except ValueError:
                print("Invalid amount entered. Setting initial deposit to 0.")
                deposits = 0.0

            acc_num = bank.create_account(name, pin, deposits)
            if acc_num:
                print(f"Your account Number is {acc_num}")
            else:
                print("Account creation failed.")

        elif choice == "2":
            try:
                acc_num = int(input("Enter Account Number: "))
            except ValueError:
                print("Invalid account number.")
                continue

            pin = input("Enter PIN: ")
            account = bank.get_account(acc_num, pin)
            if account:
                while True:
                    print("\n---- Account Menu ----")
                    print("1. Deposit")
                    print("2. Withdraw")
                    print("3. Check Balance")
                    print("4. Account Info")
                    print("5. Logout")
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
                        account.get_account_info()
                    elif acc_choice == "5":
                        print("Logged out.")
                        break
                    else:
                        print("Invalid option!")

        elif choice == "3":
            bank.list_all_account()

        elif choice == "4":
            print("Thank you for using our Bank System!")
            db_manager.close()
            break
        else:
            print("Invalid choice!")


if __name__ == "__main__":
    main()