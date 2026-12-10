# Day 17 - Iterators and Generators

# Task 2: Custom iterator class for the first n even numbers
class EvenNumbers:
    def __init__(self, n):
        self.n = n
        self.count = 0
        self.current = 2

    def __iter__(self):
        return self

    def __next__(self):
        if self.count >= self.n:
            raise StopIteration

        value = self.current
        self.current += 2
        self.count += 1
        return value


print("First 4 even numbers:")
for number in EvenNumbers(4):
    print(number)


# Task 3: Generator that yields only positive numbers
def filter_positive(numbers):
    for number in numbers:
        if number > 0:
            yield number


values = [3, -1, 7, -9, 0, 5, -2]

print("\nPositive numbers:")
for number in filter_positive(values):
    print(number)


# Task 4: Generator expression for the first 5 cubes
cubes = (x ** 3 for x in range(1, 6))
cube_list = list(cubes)

print("\nFirst 5 cube values:")
print(cube_list)


# Task 5: Infinite generator of natural numbers
def natural_numbers():
    number = 1
    while True:
        yield number
        number += 1


print("\nFirst 8 natural numbers:")
numbers = natural_numbers()

for _ in range(8):
    print(next(numbers))
