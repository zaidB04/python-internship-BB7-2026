
from openpyxl import load_workbook, Workbook
from pathlib import Path

project_path = Path(__file__).resolve().parent.parent

input_file = project_path / "data" / "sample" / "employees.xlsx"
output_file = project_path / "output" / "invalid_records.xlsx"

# Load original workbook
workbook = load_workbook(input_file)
sheet = workbook["Employee Data"]

# Create new workbook
invalid_workbook = Workbook()
invalid_sheet = invalid_workbook.active
invalid_sheet.title = "Invalid Records"

# Copy headings
invalid_sheet.append([
    "Employee ID", "Name", "Department", "Salary"
])

invalid_count = 0

# Validate rows
for row in sheet.iter_rows(min_row=2, values_only=True):
    employee_id, name, department, salary = row

    errors = []

    if employee_id is None:
        errors.append("Missing Employee ID")

    if not name:
        errors.append("Missing Employee Name")

    if not department:
        errors.append("Missing Department")

    if not isinstance(salary, (int, float)) or salary < 0:
        errors.append("Invalid Salary")

    if errors:
        invalid_sheet.append(list(row) + [", ".join(errors)])
        invalid_count += 1

# Add error heading
invalid_sheet["E1"] = "Validation Errors"

# Save output
output_file.parent.mkdir(parents=True, exist_ok=True)
invalid_workbook.save(output_file)

workbook.close()
invalid_workbook.close()

print("Invalid Records Export Completed!")
print("Invalid Rows:", invalid_count)
print("Saved At:", output_file)
