
# Day 11 - Task 3: Calculate Average and Find Topper

import pandas as pd
from pathlib import Path

folder = Path(__file__).resolve().parent
file_path = folder / "marks.csv"

df = pd.read_csv(file_path)

average_marks = df["Maths"].mean()

print("Average Maths Marks:", average_marks)

topper_index = df["Maths"].idxmax()
topper = df.loc[topper_index]

print("\nMaths Topper:")
print("Name:", topper["Student"])
print("Maths Marks:", topper["Maths"])