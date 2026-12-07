# Day 6 - Task 12: Process Order Using try-except-else-finally

def process_order(order):

    try:
        item = order["item"]
        price = order["price"]

    except KeyError as error:
        print("Error: Missing order detail:", error)

    else:
        print("Order Details:")
        print("Item:", item)
        print("Price:", price)

    finally:
        print("Processing complete")


print("First Order:")
process_order({
    "item": "Laptop",
    "price": 55000
})

print("\nSecond Order:")
process_order({
    "item": "Mobile"
})