# Day 6 - Task 4: Using nonlocal

def update_status():

    status = "pending"

    def complete_task():
        nonlocal status
        status = "completed"

    complete_task()

    print("Final Status:", status)


update_status()