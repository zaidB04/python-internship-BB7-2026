# Day 6 - Task 3: Independent Counters Using Closures

def make_counter():

    count = 0

    def counter():
        nonlocal count
        count += 1
        return count

    return counter


counter_one = make_counter()
counter_two = make_counter()

counter_one()
counter_one()
counter_one()

counter_two()
counter_two()

print("Counter One:", counter_one())
print("Counter Two:", counter_two())