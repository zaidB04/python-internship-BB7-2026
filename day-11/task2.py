
# Day 11 - Task 2: Filter Products by Price

import pandas as pd
from pathlib import Path

folder = Path(__file__).resolve().parent
file_path = folder / "products.csv"

df = pd.read_csv(file_path)

filtered_products = df[df["Price"] > 5000]

print("Products With Price Greater Than 5000:")
print(filtered_products)