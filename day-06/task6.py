# Day 6 - Task 6: Closure Based Validator

def make_validator(min_value):

    def validate(number):
        return number >= min_value

    return validate


validate_10 = make_validator(10)
validate_50 = make_validator(50)

numbers = [5, 10, 25, 50, 75]

print("Validator Minimum: 10")
for number in numbers:
    print(number, ":", validate_10(number))

print("\nValidator Minimum: 50")
for number in numbers:
    print(number, ":", validate_50(number))