
from openpyxl import load_workbook
from pathlib import Path

# Locate Excel file
project_path = Path(__file__).resolve().parent.parent

file_path = project_path / "data" / "sample" / "employees.xlsx"

# Load workbook
workbook = load_workbook(file_path)

# Select worksheet
sheet = workbook["Employee Data"]

# Read all rows
for row in sheet.iter_rows(values_only=True):
    print(row)

workbook.close()
