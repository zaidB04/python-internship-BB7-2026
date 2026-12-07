# Day 10 - Task 4: Copy File Contents

from pathlib import Path

folder = Path(__file__).resolve().parent

input_file = folder / "input.txt"
copy_file = folder / "copy.txt"

with open(input_file, "r", encoding="utf-8") as source:
    content = source.read()

with open(copy_file, "w", encoding="utf-8") as destination:
    destination.write(content)

print("File copied successfully!")
print("Source File:", input_file.name)
print("Destination File:", copy_file.name)

print("\nCopied Content:")

with open(copy_file, "r", encoding="utf-8") as file:
    print(file.read())