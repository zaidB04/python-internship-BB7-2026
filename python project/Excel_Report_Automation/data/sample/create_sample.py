
from openpyxl import Workbook
from pathlib import Path

# Create workbook
workbook = Workbook()

# Select active worksheet
sheet = workbook.active
sheet.title = "Employee Data"

# Add headings
sheet.append(["Employee ID", "Name", "Department", "Salary"])

# Add employee records
sheet.append([101, "Aarif", "IT", 25000])
sheet.append([102, "Rahul", "HR", 30000])
sheet.append([103, "Aman", "Sales", 22000])
sheet.append([104, "Zaid", "IT", 35000])

# Save Excel file
file_path = Path(__file__).parent / "employees.xlsx"
workbook.save(file_path)

print("Excel file created successfully!")
print("Saved at:", file_path)
