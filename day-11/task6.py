
# Day 11 - Task 6: Get Absolute File Path

from pathlib import Path

folder = Path(__file__).resolve().parent

relative_path = Path("data") / "raw_data.txt"

absolute_path = (folder / relative_path).resolve()

print("Relative Path:", relative_path)
print("Absolute Path:", absolute_path)