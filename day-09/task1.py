# Day 9 - Task 1: Wallet Class

class Wallet:

    def __init__(self, balance=0):
        self.__balance = balance

    @property
    def balance(self):
        return self.__balance

    def deposit(self, amount):
        if amount <= 0:
            print("Error: Deposit amount must be positive.")
            return

        self.__balance += amount
        print("Deposited:", amount)

    def withdraw(self, amount):
        if amount <= 0:
            print("Error: Withdrawal amount must be positive.")
        elif amount > self.__balance:
            print("Error: Insufficient balance.")
        else:
            self.__balance -= amount
            print("Withdrawn:", amount)


wallet = Wallet(5000)

print("Initial Balance:", wallet.balance)

wallet.deposit(2000)
wallet.withdraw(1500)

print("Current Balance:", wallet.balance)

wallet.withdraw(-500)
wallet.deposit(-200)