# Day 10 - Task 5: Count Total Words in a File

from pathlib import Path

folder = Path(__file__).resolve().parent
file_path = folder / "my_story.txt"

with open(file_path, "r", encoding="utf-8") as file:
    content = file.read()

words = content.split()

print("File Name:", file_path.name)
print("Total Words:", len(words))
print("All Words:", words)