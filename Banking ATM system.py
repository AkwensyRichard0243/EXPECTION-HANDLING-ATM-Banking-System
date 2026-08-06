# Custom Exception
class InsufficientFundsError(Exception):
    """Raised when withdrawal exceeds available balance."""
    pass


class BankAccount:
    def __init__(self, balance=0):
        self.balance = balance

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Negative deposit is not allowed.")

        self.balance += amount
        print(f"Deposited: ${amount:.2f}")

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Invalid withdrawal amount.")

        if amount > self.balance:
            raise InsufficientFundsError("Insufficient funds.")

        self.balance -= amount
        print(f"Withdrawn: ${amount:.2f}")

    def check_balance(self):
        print(f"Current Balance: ${self.balance:.2f}")


# Driver Program
account = BankAccount(1000)

while True:
    print("\n===== ATM MENU =====")
    print("1. Deposit")
    print("2. Withdraw")
    print("3. Check Balance")
    print("4. Exit")

    choice = input("Enter your choice: ")

    try:
        if choice == "1":
            amount = float(input("Enter deposit amount: "))
            account.deposit(amount)

        elif choice == "2":
            amount = float(input("Enter withdrawal amount: "))
            account.withdraw(amount)

        elif choice == "3":
            account.check_balance()

        elif choice == "4":
            print("Thank you for using the ATM!")
            break

        else:
            print("Invalid choice. Please try again.")

    except ValueError as e:
        print("Error:", e)

    except InsufficientFundsError as e:
        print("Error:", e)