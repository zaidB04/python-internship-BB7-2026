# Day 9 - Task 5: Stack Class

class Stack:

    def __init__(self):
        self.__items = []

    def push(self, item):
        self.__items.append(item)
        print("Pushed:", item)

    def pop(self):
        if not self.__items:
            print("Error: Stack is empty.")
            return None

        return self.__items.pop()

    def __str__(self):
        return f"Stack: {self.__items}"


stack = Stack()

stack.push("Python")
stack.push("Java")
stack.push("C++")

print(stack)

removed_item = stack.pop()
print("Popped Item:", removed_item)

print("Updated", stack)