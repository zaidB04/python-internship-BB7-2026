# Day 9 - Task 6: Money Class Using Comparison Operators

class Money:

    def __init__(self, amount, currency):
        self.amount = amount
        self.currency = currency

    def __lt__(self, other):
        if not isinstance(other, Money):
            return NotImplemented

        if self.currency != other.currency:
            raise ValueError("Cannot compare different currencies.")

        return self.amount < other.amount

    def __gt__(self, other):
        if not isinstance(other, Money):
            return NotImplemented

        if self.currency != other.currency:
            raise ValueError("Cannot compare different currencies.")

        return self.amount > other.amount

    def __str__(self):
        return f"{self.amount} {self.currency}"


money1 = Money(500, "INR")
money2 = Money(1000, "INR")

print("Money 1:", money1)
print("Money 2:", money2)

print("Money 1 < Money 2:", money1 < money2)
print("Money 1 > Money 2:", money1 > money2)

money3 = Money(500, "USD")

print("\nTesting Different Currencies:")

try:
    print(money1 < money3)
except ValueError as error:
    print("Error:", error)