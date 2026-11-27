class BankAccount:
    def __init__(self, balance):
        self.balance = balance

    def __add__(self, other):
        return BankAccount(self.balance + other.balance)

account1 = BankAccount(5000)
account2 = BankAccount(3000)
total_balance = account1 + account2
print(f"Total Balance: P{total_balance.balance}")