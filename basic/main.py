# Account Class

class Account:
    unique_id = 1

    def __init__(self, name, pin, initial_deposit=0):
        self.name = name
        self.pin = pin
        self.balance = initial_deposit
        self.account_no = Account.unique_id
        Account.unique_id += 1


    def deposit(self, amount):
        if amount >= 0:
            self.balance += amount
            print(self.balance)
        else:
            print("Enter valid Amount...")

    def withdraw(self, amount):
        if amount < 0:
            print("Enter valid amount")
        elif amount > self.balance:
            print("No such Balance available in your Account")
        else:
            self.balance -= amount

    def check_balance(self):
        print("Balance in your account : ", self.balance)

    def get_account_info(self):
        print("Name : ", self.name)
        print("Account number : ", self.account_no)
        print("Balance : ", self.balance)


# Bank Class

class Bank:

    def __init__(self, bank_name):
        self.bank_name = bank_name
        self.accounts = {}

    def create_account(self, name, pin, initial_deposit=0):
        account = Account(name, pin, initial_deposit)
        self.accounts[account.account_no] = account
        return account.account_no

    def get_account(self, account_number, pin):
        account = self.accounts.get(account_number)
        if account and account.pin == pin:
            return account
        else:
            print("Invalid Account Number")
            return None

    def list_all_account(self):
        print(self.bank_name, " - All Accounts")
        for acc in self.accounts.values():
            print(f"{acc.account_number} - {acc.name} - Balance : {acc.balance}")


def main():
    bank = Bank("Bank")
    while True:
        print("\n====== Welcome to Bank Management System ======")
        print("1. Create Account")
        print("2. Login to Account")
        print("3. List All Accounts (Admin)")
        print("4. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            name = input("Enter your name: ")
            pin = input("Set a 4-digit PIN: ")
            deposits = float(input("Enter initial deposit: "))
            acc_num = bank.create_account(name, pin, deposits)
            print(f"Your account Number is {acc_num}")

        elif choice == "2":
            acc_num = int(input("Enter Account Number: "))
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
                        amt = float(input("Enter amount to deposit: "))
                        account.deposit(amt)
                    elif acc_choice == "2":
                        amt = float(input("Enter amount to withdraw: "))
                        account.withdraw(amt)
                    elif acc_choice == "3":
                        account.check_balance()
                    elif acc_choice == "4":
                        account.get_account_info()
                    elif acc_choice == "5":
                        print("👋 Logged out.")
                        break
                    else:
                        print("❌ Invalid option!")

        elif choice == "3":
            bank.list_all_account()

        elif choice == "4":
            print("👋 Thank you for using our Bank System!")
            break
        else:
            print("❌ Invalid choice!")


if __name__ == "__main__":
    main()
