
# Day 11 - Task 5: File Size and Suffix

from pathlib import Path

folder = Path(__file__).resolve().parent
file_path = folder / "notes.txt"

if not file_path.exists():
    file_path.write_text(
        "These are my Python internship notes.\n",
        encoding="utf-8"
    )

print("File Name:", file_path.name)
print("File Size:", file_path.stat().st_size, "bytes")
print("File Suffix:", file_path.suffix)