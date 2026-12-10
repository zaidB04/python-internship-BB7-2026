# Day 13 - Task 1: Parse Profile Details Using BeautifulSoup

from bs4 import BeautifulSoup

html_content = """
<div class="profile-card">
    <h2 id="name">Aman Gupta</h2>
    <p class="role">Software Engineer</p>
    <p class="location">Pune, India</p>
</div>
"""

soup = BeautifulSoup(html_content, "html.parser")

# Find the name using its ID
name = soup.find(id="name").get_text(strip=True)

# Find the role using its class name
role = soup.find(class_="role").get_text(strip=True)

print("Name:", name)
print("Role:", role)
