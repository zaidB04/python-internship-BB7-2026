# Day 6 - Task 9: Custom Exception - InvalidAgeError

class InvalidAgeError(Exception):
    pass


def register_user(age):

    if age < 0 or age > 120:
        raise InvalidAgeError(
            "Age must be between 0 and 120."
        )

    print("User registered successfully. Age:", age)


try:
    register_user(25)
    register_user(150)

except InvalidAgeError as error:
    print("Registration Error:", error)