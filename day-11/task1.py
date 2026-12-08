
# Day 11 - Task 1: Read CSV Using Pandas

import pandas as pd
from pathlib import Path

folder = Path(__file__).resolve().parent
file_path = folder / "products.csv"

df = pd.read_csv(file_path)

print("First Two Rows:")
print(df.head(2))

print("\nTotal Dimensions:")
print(df.shape)