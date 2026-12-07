# Day 6 - Task 11: Validate User Input

class NumberOutOfRangeError(Exception):
    pass


while True:

    try:
        number = int(input("Enter a number between 1 and 10: "))

        if number < 1 or number > 10:
            raise NumberOutOfRangeError(
                "Number must be between 1 and 10."
            )

        print("Valid Number:", number)
        break

    except ValueError:
        print("Error: Please enter a numeric value.")

    except NumberOutOfRangeError as error:
        print("Error:", error)