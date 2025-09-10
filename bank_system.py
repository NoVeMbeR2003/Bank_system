import time
import sys

# A function to print text slowly (typewriter effect)
def slow_print(text, delay=0.05):
    for char in text:
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(delay)
    print()  # Move to next line after printing


# BankAccount class to handle basic banking operations
class BankAccount:
    def __init__(self, owner, balance=0):
        self.owner = owner               # Owner's name
        self.balance = balance           # Current balance
        self.transactions = []           # Store transaction history

    # Deposit money
    def deposit(self, amount):
        if amount <= 0:
            raise Exception("Amount must be positive!")
        else:
            self.balance += amount
            self.transactions.append(f"Deposit: {amount}")
            print("Your current balance is", self.balance)

    # Withdraw money
    def withdraw(self, amount):
        if amount <= 0:
            raise Exception("Amount must be positive!")
        elif amount > self.balance:
            raise ValueError("Insufficient balance.")
        else:
            self.balance -= amount
            self.transactions.append(f"Withdrawal: {amount}")
            print("Your current balance is", self.balance)

    # Check current balance
    def check_balance(self):
        print("Your current account balance is:", self.balance)

    # Show all transactions
    def show_transactions(self):
        print("Transaction history:", self.transactions)


# ---------------- Main Program ---------------- #

# Create an account with initial balance
account = BankAccount("Srijit", 50000)

slow_print("WELCOME SIR")
time.sleep(0.2)

while True:
    slow_print("What do you want to do? (withdraw / check / deposit / transactions / exit)")
    action = input(":- ").lower()

    try:
        if action == "withdraw":
            amt = float(input("Enter the amount you want to withdraw: "))
            account.withdraw(amt)

        elif action == "transactions":
            account.show_transactions()

        elif action == "deposit":
            amt = float(input("Enter the amount you want to deposit: "))
            account.deposit(amt)

        elif action == "check":
            account.check_balance()

        elif action == "exit":
            slow_print("THANK YOU SIR")
            slow_print("Please come again.")
            break

        else:
            slow_print("Invalid input, please try again.")

    except Exception as e:
        slow_print(f"ERROR: {e}")
