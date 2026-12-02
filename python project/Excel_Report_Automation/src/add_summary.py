
from openpyxl import load_workbook
from openpyxl.styles import Font, PatternFill, Border, Side, Alignment
from pathlib import Path

# Project location
project_path = Path(__file__).resolve().parent.parent

report_file = project_path / "output" / "employee_report.xlsx"

# Open existing report
workbook = load_workbook(report_file)
sheet = workbook["Employee Report"]

# Read employee salaries
salaries = []

for row in range(3, sheet.max_row + 1):
    salary = sheet.cell(row=row, column=4).value

    if isinstance(salary, (int, float)):
        salaries.append(salary)

# Calculate summary
total_employees = len(salaries)
total_salary = sum(salaries)
average_salary = total_salary / total_employees
highest_salary = max(salaries)
lowest_salary = min(salaries)


# Remove previous summary if it exists
for row in range(1, sheet.max_row + 1):
    if sheet.cell(row=row, column=1).value == "EMPLOYEE SUMMARY":
        sheet.delete_rows(row, sheet.max_row - row + 1)
        break

# Summary position
start_row = sheet.max_row + 3

# Summary heading
sheet.merge_cells(
    start_row=start_row,
    start_column=1,
    end_row=start_row,
    end_column=2
)

title = sheet.cell(start_row, 1)
title.value = "EMPLOYEE SUMMARY"
title.font = Font(bold=True, size=14, color="FFFFFF")
title.fill = PatternFill("solid", fgColor="1F4E78")
title.alignment = Alignment(horizontal="center")

# Summary headings
sheet.cell(start_row + 1, 1, "Metric")
sheet.cell(start_row + 1, 2, "Value")

summary = [
    ("Total Employees", total_employees),
    ("Total Salary", total_salary),
    ("Average Salary", average_salary),
    ("Highest Salary", highest_salary),
    ("Lowest Salary", lowest_salary)
]

for cell in sheet[start_row + 1]:
    if cell.column <= 2:
        cell.font = Font(bold=True, color="FFFFFF")
        cell.fill = PatternFill("solid", fgColor="4472C4")

# Add summary data
for index, (label, value) in enumerate(
    summary, start=start_row + 2
):
    sheet.cell(index, 1, label)
    sheet.cell(index, 2, value)

    if label != "Total Employees":
        sheet.cell(index, 2).number_format = '₹#,##0.00'

# Add borders
border = Border(
    left=Side(style="thin"),
    right=Side(style="thin"),
    top=Side(style="thin"),
    bottom=Side(style="thin")
)

for row in sheet.iter_rows(
    min_row=start_row + 1,
    max_row=start_row + 6,
    min_col=1,
    max_col=2
):
    for cell in row:
        cell.border = border

# Save updated report
# Adjust summary column width
sheet.column_dimensions["A"].width = 24
sheet.column_dimensions["B"].width = 20
workbook.save(report_file)
workbook.close()

print("Employee Summary Added Successfully!")
print("Report Updated:", report_file)
