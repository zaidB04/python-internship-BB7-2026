# Day 12 - Task 3: Fetch and Display First Five Todos

import requests

url = "https://jsonplaceholder.typicode.com/todos"

try:
    response = requests.get(url, timeout=10)
    response.raise_for_status()

    todos = response.json()

    for todo in todos[:5]:
        print("ID:", todo["id"])
        print("Title:", todo["title"])
        print("Completed:", todo["completed"])
        print("-" * 40)

except requests.exceptions.RequestException as error:
    print("Unable to fetch todos:", error)
