# Day 14 - Task 2: Send a Custom User-Agent Header

import requests

url = "https://httpbin.org/headers"

headers = {
    "User-Agent": "MyStudyBot/1.0"
}

try:
    response = requests.get(url, headers=headers, timeout=10)
    response.raise_for_status()

    data = response.json()
    received_headers = data.get("headers", {})

    print("Server received User-Agent:")
    print(received_headers.get("User-Agent", "User-Agent not found"))

except requests.exceptions.RequestException as error:
    print("Request failed:", error)
