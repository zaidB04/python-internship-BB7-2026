# Day 9 - Task 3: Inventory Using __len__ and __getitem__

class Inventory:

    def __init__(self, items):
        self.__items = list(items)

    def __len__(self):
        return len(self.__items)

    def __getitem__(self, index):
        return self.__items[index]


inventory = Inventory([
    "Laptop",
    "Mobile",
    "Keyboard",
    "Mouse",
    "Monitor"
])

print("Total Items:", len(inventory))

print("First Item:", inventory[0])
print("Second Item:", inventory[1])
print("Third Item:", inventory[2])

print("\nAll Inventory Items:")

for item in inventory:
    print("-", item)