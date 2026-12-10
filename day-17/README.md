# Day 17 - Iterators and Generators

## Task 1: Concepts

A normal function using `return` sends back a result and finishes its execution. A generator function uses `yield` to produce values one at a time and can continue from where it paused when the next value is requested.

Generators are memory-efficient because they do not need to store all values in memory at once. They calculate and provide each value only when it is needed.

## Tasks included in task1.py

1. **EvenNumbers iterator:** A custom iterator that produces the first `n` even numbers, beginning at 2.
2. **filter_positive():** A generator that yields only positive values from a list.
3. **Cube generator expression:** Creates the first five cube values and converts them into a list.
4. **natural_numbers():** An infinite generator; the example consumes only the first eight values.

## Run

```bash
python task1.py
```

Note: The code has been committed to GitHub but has not yet been executed locally. Verify its output when a computer is available.
