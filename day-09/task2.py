# Day 9 - Task 2: Fraction Addition Using __add__

class Fraction:

    def __init__(self, numerator, denominator):
        if denominator == 0:
            raise ValueError("Denominator cannot be zero.")

        self.numerator = numerator
        self.denominator = denominator

    def __add__(self, other):
        if not isinstance(other, Fraction):
            return NotImplemented

        new_numerator = (
            self.numerator * other.denominator
            + other.numerator * self.denominator
        )

        new_denominator = self.denominator * other.denominator

        return Fraction(new_numerator, new_denominator)

    def __str__(self):
        return f"{self.numerator}/{self.denominator}"


fraction1 = Fraction(1, 2)
fraction2 = Fraction(1, 3)

result = fraction1 + fraction2

print("First Fraction:", fraction1)
print("Second Fraction:", fraction2)
print("Addition Result:", result)