# Day 10 - Task 3: Append a Fourth Line

from pathlib import Path

folder = Path(__file__).resolve().parent
file_path = folder / "my_story.txt"

with open(file_path, "a", encoding="utf-8") as file:
    file.write("2026-07-22\n")

print("Fourth line appended successfully!")

print("\nUpdated File Content:")

with open(file_path, "r", encoding="utf-8") as file:
    print(file.read())