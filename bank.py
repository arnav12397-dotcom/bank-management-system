from abc import ABC, abstractmethod
class Bank(ABC):
    bname = 'SBI'
    branch = 'Mohali'
    def __init__(self, holder_name, account_number, balance):
        self.holder_name = self.verify_name(holder_name)
        self.account_number = self.verify_account_number(account_number)
        self.__balance = balance

    @staticmethod
    def verify_name(holder_name):
        if holder_name.replace(" ", "").isalpha():
            return holder_name
        else:
            raise ValueError("Data Error: Account holder name must contain only letters.")

    @staticmethod
    def verify_account_number(acc_no):
        if len(str(acc_no)) == 10 and str(acc_no).isdigit():
            return acc_no
        else:
            raise ValueError("Data Error: Account number must be exactly 10 digits.")

    @classmethod
    def change_branch(cls, new_branch):
        cls.branch = new_branch
        print(f"\nSystem Notice: All accounts migrated to the {cls.branch} branch.")

    def display_details(self):
        print('\n--- Account Profile ---')
        print(f'Customer Name : {self.holder_name}')
        print(f'Account Type  : {self.account_type}')
        print(f'AC No         : {self.account_number}')
        print(f'Branch        : {self.branch}')
        print(f'Balance       : {self.__balance}')
        print('-----------------------')

    def get_balance(self):
        return self.__balance

    def update_balance(self, amount):
        self.__balance += amount

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            print(f"\nSuccess: Deposited {amount}. Updated Balance: {self.__balance}")
        else:
            print("\nTransaction Failed: Invalid deposit amount.")

    def withdraw(self, amount):
        if amount <= self.__balance:
            self.__balance -= amount
            print(f"\nSuccess: Withdrawn {amount}. Remaining Balance: {self.__balance}")
        else:
            print("\nTransaction Failed: Insufficient funds.")

    @abstractmethod
    def add_interest(self):
        pass

class SavingAccount(Bank):
    def __init__(self, holder_name, account_number, balance):
        super().__init__(holder_name, account_number, balance)
        self.account_type = "Savings Account"

    def add_interest(self):
        interest = self.get_balance() * 0.05
        self.update_balance(interest)
        print(f"\nSuccess: 5% Interest Added ({interest}). New Balance: {self.get_balance()}")


class SalaryAccount(Bank):
    def __init__(self, holder_name, account_number, balance):
        super().__init__(holder_name, account_number, balance)
        self.account_type = "Salary Account"

    def add_interest(self):
        print("\nNotice: Salary Accounts do not accrue interest, Gawarooo......")

    def deposit(self, amount):
        if amount < 20000:
            print("\nTransaction Denied: Deposit should be more than 20,000.")
        else:
            super().deposit(amount)

    def withdraw(self, amount):
        if amount < 10000:
            print("\nTransaction Denied: Withdrawal should be more than 10,000.")
        else:
            super().withdraw(amount)
bank_database = {}

def add_account():
    print("\n--- Register New Client ---")

    try:
        acc_type = int(input("Select Account Type (1 for Savings, 2 for Salary): "))
        name = input("Enter Account Holder Name: ")
        acc_no = input("Enter 10-Digit Account Number: ")
        if acc_no in bank_database:
            print("\nSystem Error: Account number already active in the database.")
            return
        balance = float(input("Enter Initial Deposit: "))
        if acc_type == 1:
            new_account = SavingAccount(name, acc_no, balance)
        elif acc_type == 2:
            new_account = SalaryAccount(name, acc_no, balance)
        else:
            print("\nSystem Error: Invalid account type selected. Please enter 1 or 2.")
            return
        bank_database[acc_no] = new_account
        print(f"\nSuccess: {new_account.account_type} established for {name}.")

    except ValueError as e:
        if "invalid literal" in str(e) or "could not convert" in str(e):
            print("\nInput Error: A numerical value was expected, but text was provided.")
        else:
            print(f"\nValidation Error: {e}")

    except Exception as e:
        print(f"\nUnexpected System Error: {e}")
while True:
    print("\n===== BANK TERMINAL =====")
    print("1. Register New Account")
    print("2. View Account Details")
    print("3. Process Deposit")
    print("4. Process Withdrawal")
    print("5. Apply Account Interest")
    print("6. Update Branch Location")
    print("7. Terminate Session")

    try:
        choice = int(input("Select operation (1-7): "))
    except ValueError:
        print("\nInput Error: Numerical value required.")
        continue

    if choice == 1:
        add_account()

    elif choice == 6:
        new_branch_name = input("Enter the new branch designation: ")
        Bank.change_branch(new_branch_name)

    elif choice == 7:
        print("\nSession terminated. System shutting down.")
        break

    elif choice in [2, 3, 4, 5]:
        search_acc = input("Enter 10-Digit Account Number: ")

        if search_acc not in bank_database:
            print("\nLookup Failed: Account not found in current database.")
            continue

        current_account = bank_database[search_acc]

        if choice == 2:
            current_account.display_details()
        elif choice == 3:
            try:
                amt = float(input("Enter deposit amount: "))
                current_account.deposit(amt)
            except ValueError:
                print("\nInput Error: Valid monetary amount required.")
        elif choice == 4:
            try:
                amt = float(input("Enter withdrawal amount: "))
                current_account.withdraw(amt)
            except ValueError:
                print("\nInput Error: Valid monetary amount required.")
        elif choice == 5:
            current_account.add_interest()

    else:
        print("\nInvalid operation. Select a valid menu option.")
