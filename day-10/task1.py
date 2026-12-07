# Day 10 - Task 1: Create and Write a Text File

from pathlib import Path

folder = Path(__file__).resolve().parent
file_path = folder / "my_story.txt"

story = [
    "I want to become a skilled Python developer.",
    "I want to build useful applications using Python.",
    "I want to create a PDF to Excel converter."
]

with open(file_path, "w", encoding="utf-8") as file:
    for line in story:
        file.write(line + "\n")

print("my_story.txt created successfully!")
print("Three lines written into the file.")