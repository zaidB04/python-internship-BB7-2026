
from openpyxl import load_workbook
from pathlib import Path

project_path = Path(__file__).resolve().parent.parent

input_file = project_path / "data" / "sample" / "employees.xlsx"

workbook = load_workbook(input_file)
sheet = workbook["Employee Data"]

department_salary = {}

for row in sheet.iter_rows(min_row=2, values_only=True):

    employee_id, name, department, salary = row

    if department and isinstance(salary, (int, float)):

        if department not in department_salary:
            department_salary[department] = 0

        department_salary[department] += salary

print("DEPARTMENT-WISE SALARY REPORT")
print("-----------------------------")

for department, total in department_salary.items():
    print(department, ":", total)

workbook.close()
