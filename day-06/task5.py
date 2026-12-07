# Day 6 - Task 5: LEGB Rule

mode = "Global Mode"

def outer_function():

    mode = "Enclosing Mode"

    def inner_function():

        mode = "Local Mode"

        print("Inside Inner Function:", mode)

    inner_function()

    print("Inside Outer Function:", mode)


outer_function()

print("Global Variable:", mode)