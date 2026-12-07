# Day 9 - Task 7: Timer Context Manager

import time

class Timer:

    def __enter__(self):
        self.start_time = time.perf_counter()
        print("Timer Started.")
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        end_time = time.perf_counter()
        elapsed_time = end_time - self.start_time

        print("Timer Finished.")
        print("Time Taken:", round(elapsed_time, 4), "seconds")

        return False


with Timer():
    total = 0

    for number in range(1, 1000001):
        total += number

    print("Sum:", total)