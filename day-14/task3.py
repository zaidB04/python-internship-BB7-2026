# Day 14 - Task 2: Scraping Etiquette and Request Delays

import requests
import time

# robots.txt tells web crawlers which parts of a website
# its owner allows or disallows them to access.
# time.sleep() adds a delay between requests so we do not
# send too many requests too quickly and overload a server.

urls = [
    "https://jsonplaceholder.typicode.com/posts/1",
    "https://jsonplaceholder.typicode.com/posts/2",
    "https://jsonplaceholder.typicode.com/posts/3"
]

for url in urls:
    try:
        response = requests.get(url, timeout=10)
        print("URL:", url)
        print("Status Code:", response.status_code)
    except requests.exceptions.RequestException as error:
        print("Request failed:", error)

    # Wait exactly 2 seconds before the next request
    time.sleep(2)
