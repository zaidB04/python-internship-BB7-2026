# Day 14 - Task 1: Extract Title and Link from a Live Website

import requests
from bs4 import BeautifulSoup

url = "https://example.com"

try:
    response = requests.get(url, timeout=10)
    response.raise_for_status()

    soup = BeautifulSoup(response.text, "html.parser")

    # Extract the page title
    title = soup.title.get_text(strip=True) if soup.title else "Title not found"
    print("Page Title:", title)

    # Extract the first link destination
    link = soup.find("a")
    if link and link.get("href"):
        print("Link URL:", link["href"])
    else:
        print("No link found on the page.")

except requests.exceptions.RequestException as error:
    print("Unable to fetch website:", error)
