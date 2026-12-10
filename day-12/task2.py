# Day 12 - Task 2: HTTP and Requests Basics

import requests

# Part 1: Request a URL that returns a 404 status code
url = "https://httpbin.org/status/404"

try:
    response = requests.get(url, timeout=10)
    print("Status Code:", response.status_code)

    if response.status_code == 404:
        print("Error: Page not found (404).")
    elif response.status_code == 200:
        print("Request successful.")
    else:
        print("Request returned status:", response.status_code)

except requests.exceptions.RequestException as error:
    print("Request failed:", error)


# Part 2: Check whether a website is online
website_url = input("\nEnter website URL (example: https://www.github.com): ").strip()

if not website_url.startswith(("http://", "https://")):
    website_url = "https://" + website_url

try:
    website_response = requests.get(website_url, timeout=10)

    if website_response.status_code == 200:
        print("Website is Online")
    else:
        print("Website is Offline")

except requests.exceptions.RequestException:
    print("Website is Offline")
