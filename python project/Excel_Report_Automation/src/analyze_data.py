
from openpyxl import load_workbook
from pathlib import Path

# Locate Excel file
project_path = Path(__file__).resolve().parent.parent
file_path = project_path / "data" / "sample" / "employees.xlsx"

# Load workbook
workbook = load_workbook(file_path)
sheet = workbook["Employee Data"]

# Store salaries
salaries = []

for row in sheet.iter_rows(min_row=2, values_only=True):
    salary = row[3]
    if isinstance(salary, (int, float)):
        salaries.append(salary)

# Calculate statistics
total_salary = sum(salaries)
average_salary = total_salary / len(salaries)
highest_salary = max(salaries)
lowest_salary = min(salaries)
total_employees = len(salaries)

# Display results
print("EMPLOYEE SALARY REPORT")
print("----------------------")
print("Total Employees:", total_employees)
print("Total Salary:", total_salary)
print("Average Salary:", average_salary)
print("Highest Salary:", highest_salary)
print("Lowest Salary:", lowest_salary)

workbook.close()
