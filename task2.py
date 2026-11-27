class BankAccount:
    def __init__(self, account_holder, balance):
        self.account_holder = account_holder
        self._balance = balance

    def deposit(self, amount):
        self._balance += amount
        return f"New balance: ${self._balance}"

    def get_balance(self):
        return f"Balance: ${self._balance}"

account = BankAccount("Alice", 5000)
print(account.deposit(1500))
print(account.get_balance())