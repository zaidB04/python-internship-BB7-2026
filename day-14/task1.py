# Day 14 - Task 1: Extract Link Destinations from HTML

from bs4 import BeautifulSoup

html_menu = """
<ul class="nav-links">
    <li><a href="/home">Home</a></li>
    <li><a href="/about">About Us</a></li>
    <li><a href="/contact">Contact</a></li>
</ul>
"""

soup = BeautifulSoup(html_menu, "html.parser")

links = soup.find_all("a")

print("Navigation URLs:")
for link in links:
    print(link.get("href"))
