from functools import wraps


# Task 2: Decorator to print function output in uppercase
def shout(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        # Capture the text printed by the decorated function.
        import io
        from contextlib import redirect_stdout

        buffer = io.StringIO()
        with redirect_stdout(buffer):
            result = func(*args, **kwargs)

        output = buffer.getvalue()
        print(output.upper(), end="")
        return result

    return wrapper


@shout
def greet():
    print("hello world")


print("Task 2:")
greet()


# Task 3: Decorator to count function calls
def count_calls(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        wrapper.calls += 1
        print(f"Call count: {wrapper.calls}")
        return func(*args, **kwargs)

    wrapper.calls = 0
    return wrapper


@count_calls
def display_menu():
    print("1. Start")
    print("2. Exit")


print("\nTask 3:")
display_menu()
display_menu()
display_menu()


# Task 4: Allow only non-negative inputs
def only_positive(func):
    @wraps(func)
    def wrapper(a, b):
        if a < 0 or b < 0:
            print("Negative input not allowed")
            return None
        return func(a, b)

    return wrapper


@only_positive
def add(a, b):
    return a + b


print("\nTask 4:")
print("Addition result:", add(10, 20))
print("Addition result:", add(10, -5))


# Task 5: Decorator factory with a custom name
def greet_with(name):
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            print(f"Hello, {name}! Before execution")
            result = func(*args, **kwargs)
            print(f"Goodbye, {name}! After execution")
            return result

        return wrapper

    return decorator


@greet_with("Student")
def show_report():
    print("Generating report...")


print("\nTask 5:")
show_report()
