# Day 12 - Task 3: Fetch User Details

import requests

url = "https://jsonplaceholder.typicode.com/users/5"

try:
    response = requests.get(url, timeout=10)
    response.raise_for_status()

    user = response.json()

    print("User Name:", user["name"])
    print("Company Name:", user["company"]["name"])

except requests.exceptions.RequestException as error:
    print("Unable to fetch user details:", error)
