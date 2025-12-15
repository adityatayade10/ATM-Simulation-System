# ===============================
# ATM Simulation System
# Core Python | Placement Ready
# ===============================

ACCOUNT_FILE = "accounts.txt"
TRANSACTION_FILE = "transactions.txt"


# ---------- Account Class ----------
class Account:
    def __init__(self, acc_no, name, pin, balance):
        self.acc_no = acc_no
        self.name = name
        self.pin = pin
        self.balance = balance

    def to_string(self):
        return f"{self.acc_no},{self.name},{self.pin},{self.balance}\n"


# ---------- ATM Class ----------
class ATM:
    def __init__(self):
        self.accounts = self.load_accounts()

    # -------- Load Accounts --------
    def load_accounts(self):
        accounts = []
        try:
            with open(ACCOUNT_FILE, "r") as file:
                for line in file:
                    acc_no, name, pin, bal = line.strip().split(",")
                    accounts.append(Account(acc_no, name, pin, float(bal)))
        except FileNotFoundError:
            pass
        return accounts

    # -------- Save Accounts --------
    def save_accounts(self):
        with open(ACCOUNT_FILE, "w") as file:
            for acc in self.accounts:
                file.write(acc.to_string())

    # -------- Save Transactions --------
    def save_transaction(self, record):
        with open(TRANSACTION_FILE, "a") as file:
            file.write(record + "\n")

    # -------- Create Account --------
    def create_account(self):
        acc_no = input("Enter Account Number: ")
        name = input("Enter Name: ")
        pin = input("Set 4-digit PIN: ")
        balance = float(input("Enter Initial Balance: "))

        self.accounts.append(Account(acc_no, name, pin, balance))
        self.save_accounts()
        print("Account created successfully.")

    # -------- Login --------
    def authenticate(self):
        acc_no = input("Enter Account Number: ")
        pin = input("Enter PIN: ")

        for acc in self.accounts:
            if acc.acc_no == acc_no and acc.pin == pin:
                print(f"\nWelcome {acc.name}")
                return acc
        print("Invalid Account Number or PIN.")
        return None

    # -------- ATM Operations --------
    def check_balance(self, acc):
        print(f"Current Balance: ₹{acc.balance}")

    def deposit(self, acc):
        amount = float(input("Enter amount to deposit: "))
        if amount > 0:
            acc.balance += amount
            self.save_accounts()
            self.save_transaction(f"{acc.acc_no} Deposited ₹{amount}")
            print("Deposit successful.")
        else:
            print("Invalid amount.")

    def withdraw(self, acc):
        amount = float(input("Enter amount to withdraw: "))
        if amount <= 0:
            print("Invalid amount.")
        elif amount > acc.balance:
            print("Insufficient balance.")
        else:
            acc.balance -= amount
            self.save_accounts()
            self.save_transaction(f"{acc.acc_no} Withdrawn ₹{amount}")
            print("Please collect your cash.")

    def transaction_history(self, acc):
        print("\nTransaction History:")
        try:
            with open(TRANSACTION_FILE, "r") as file:
                found = False
                for line in file:
                    if line.startswith(acc.acc_no):
                        print(line.strip())
                        found = True
                if not found:
                    print("No transactions found.")
        except FileNotFoundError:
            print("No transaction records available.")


# ---------- Main Program ----------
def main():
    atm = ATM()

    while True:
        print("\n====== ATM SIMULATION SYSTEM ======")
        print("1. Create Account")
        print("2. Login")
        print("3. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            atm.create_account()

        elif choice == "2":
            account = atm.authenticate()
            if account:
                while True:
                    print("\n----- ATM MENU -----")
                    print("1. Balance Enquiry")
                    print("2. Deposit")
                    print("3. Withdraw")
                    print("4. Transaction History")
                    print("5. Logout")

                    ch = input("Enter choice: ")

                    if ch == "1":
                        atm.check_balance(account)
                    elif ch == "2":
                        atm.deposit(account)
                    elif ch == "3":
                        atm.withdraw(account)
                    elif ch == "4":
                        atm.transaction_history(account)
                    elif ch == "5":
                        print("Logged out successfully.")
                        break
                    else:
                        print("Invalid choice.")

        elif choice == "3":
            print("Thank you for using ATM.")
            break
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()
