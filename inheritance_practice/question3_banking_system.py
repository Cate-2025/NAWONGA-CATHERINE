"""
Question 3: Banking System
Demonstrates inheritance hierarchies, method specialization, and real-world business rules.
"""


class BankAccount:
    """Base class for bank accounts."""

    def __init__(self, account_number, balance=0.0):
        self.account_number = account_number
        self.balance = balance

    def deposit(self, amount):
        """Deposit money into the account."""
        if amount > 0:
            self.balance += amount
            print(f"Deposited ${amount:.2f}. New balance: ${self.balance:.2f}")
        else:
            print("Deposit amount must be positive.")

    def withdraw(self, amount):
        """Withdraw money from the account."""
        if amount > 0 and amount <= self.balance:
            self.balance -= amount
            print(f"Withdrew ${amount:.2f}. New balance: ${self.balance:.2f}")
            return True
        else:
            print("Invalid withdrawal amount or insufficient funds.")
            return False

    def display_balance(self):
        """Display account balance."""
        print(f"Account: {self.account_number} | Balance: ${self.balance:.2f}")


class SavingsAccount(BankAccount):
    """Savings account that earns interest."""

    def __init__(self, account_number, balance=0.0, interest_rate=0.02):
        super().__init__(account_number, balance)
        self.interest_rate = interest_rate

    def withdraw(self, amount):
        """Override withdrawal with minimum balance requirement."""
        min_balance = 100.0
        if amount > 0 and (self.balance - amount) >= min_balance:
            self.balance -= amount
            print(f"Withdrew ${amount:.2f}. New balance: ${self.balance:.2f}")
            return True
        else:
            print(f"Withdrawal denied. Minimum balance of ${min_balance:.2f} must be maintained.")
            return False

    def apply_interest(self):
        """Apply interest to the savings account."""
        interest = self.balance * self.interest_rate
        self.balance += interest
        print(f"Interest of ${interest:.2f} applied. New balance: ${self.balance:.2f}")

    def display_details(self):
        """Display savings account details."""
        print("=== Savings Account ===")
        self.display_balance()
        print(f"Interest Rate: {self.interest_rate * 100}%")


class CurrentAccount(BankAccount):
    """Current account that allows overdrafts."""

    def __init__(self, account_number, balance=0.0, overdraft_limit=500.0):
        super().__init__(account_number, balance)
        self.overdraft_limit = overdraft_limit

    def withdraw(self, amount):
        """Override withdrawal to allow overdraft."""
        available = self.balance + self.overdraft_limit
        if amount > 0 and amount <= available:
            self.balance -= amount
            print(f"Withdrew ${amount:.2f}. New balance: ${self.balance:.2f}")
            if self.balance < 0:
                print(f"Warning: Overdraft used. Available overdraft: ${self.overdraft_limit + self.balance:.2f}")
            return True
        else:
            print(f"Withdrawal denied. Overdraft limit exceeded.")
            return False

    def display_details(self):
        """Display current account details."""
        print("=== Current Account ===")
        self.display_balance()
        print(f"Overdraft Limit: ${self.overdraft_limit:.2f}")


if __name__ == "__main__":
    # Demonstrate banking system
    savings = SavingsAccount("SAV001", 1000.0, 0.03)
    current = CurrentAccount("CUR001", 500.0, 1000.0)

    savings.display_details()
    print()
    current.display_details()
    print()

    # Test withdrawals
    print("--- Testing Savings Account ---")
    savings.withdraw(200)
    savings.withdraw(950)  # Should fail - below minimum balance
    savings.apply_interest()
    print()

    print("--- Testing Current Account ---")
    current.withdraw(300)
    current.withdraw(800)  # Should use overdraft
    current.withdraw(1000)  # Should fail - exceeds overdraft