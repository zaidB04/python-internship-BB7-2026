
from openpyxl import load_workbook
from pathlib import Path

project_path = Path(__file__).resolve().parent.parent
file_path = project_path / "data" / "sample" / "employees.xlsx"

workbook = load_workbook(file_path)
sheet = workbook["Employee Data"]

valid_rows = 0
invalid_rows = 0

for row_number, row in enumerate(
    sheet.iter_rows(min_row=2, values_only=True),
    start=2
):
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
        invalid_rows += 1
        print(f"Row {row_number}: {', '.join(errors)}")
    else:
        valid_rows += 1

print("\nDATA VALIDATION REPORT")
print("----------------------")
print("Valid Rows:", valid_rows)
print("Invalid Rows:", invalid_rows)

workbook.close()
