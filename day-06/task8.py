# Day 6 - Task 8: Safe List Index Access

def get_value(items, index):

    try:
        return items[index]

    except IndexError:
        print("Error: Index does not exist.")
        return None


numbers = [10, 20, 30, 40, 50]

print("Valid Index:", get_value(numbers, 2))
print("Invalid Index:", get_value(numbers, 10))