# Day 7 - Task 2: Class Attribute and Class Method

class Counter:

    total_count = 0

    def __init__(self):
        Counter.total_count += 1

    @classmethod
    def get_total_count(cls):
        return cls.total_count


counter1 = Counter()
counter2 = Counter()
counter3 = Counter()
counter4 = Counter()
counter5 = Counter()

print("Total Counter Objects Created:", Counter.get_total_count())