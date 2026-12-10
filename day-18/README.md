# Day 18 - Decorators

## Task 1: Concepts

Decorators let us add behavior to an existing function without changing that function's original code. This avoids repeating the same extra logic in many functions and keeps code reusable.

The syntax `@decorator` is shorthand for `func = decorator(func)`. Both apply the decorator to the function.

## Tasks included in task1.py

1. **shout:** Captures printed output from the decorated function and displays it in uppercase.
2. **count_calls:** Tracks and prints the number of times a function is called.
3. **only_positive:** Blocks the decorated function if either input number is negative.
4. **greet_with(name):** A decorator factory that prints a personalized message before and after function execution.

## Run

```bash
python task1.py
```

Note: The code has been committed to GitHub but has not yet been run locally. Verify the output when a computer is available.
