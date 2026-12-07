# Day 6 - Task 7: Safe Division with Exception Handling

def safe_division(a, b):

    try:
        return a / b

    except ZeroDivisionError:
        print("Error: Cannot divide by zero.")
        return None

    except TypeError:
        print("Error: Both values must be numeric.")
        return None


print("Normal Division:", safe_division(20, 5))
print("Zero Division:", safe_division(20, 0))
print("Type Error:", safe_division(20, "abc"))