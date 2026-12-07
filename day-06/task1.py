# Day 6 - Task 1: Global Variable

call_count = 0

def count_calls():
    global call_count
    call_count += 1
    print("Function Called:", call_count)

count_calls()
count_calls()
count_calls()
count_calls()

print("Final Call Count:", call_count)