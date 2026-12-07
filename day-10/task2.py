# Day 10 - Task 2: Read File Line by Line

from pathlib import Path

folder = Path(__file__).resolve().parent
file_path = folder / "my_story.txt"

with open(file_path, "r", encoding="utf-8") as file:
    for line_number, line in enumerate(file, start=1):
        text = line.rstrip("\n")
        print(f"Line {line_number}: {text}")
        print("Character Count:", len(text))
        print()