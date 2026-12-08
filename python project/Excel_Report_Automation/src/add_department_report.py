
from openpyxl import load_workbook
from openpyxl.styles import Font, PatternFill, Border, Side, Alignment
from pathlib import Path


def add_department_report(input_file, report_file):

    input_file = Path(input_file)
    report_file = Path(report_file)

    # Read uploaded employee data
    source_workbook = load_workbook(input_file)
    source_sheet = source_workbook["Employee Data"]

    department_salary = {}

    for row in source_sheet.iter_rows(min_row=2, values_only=True):
        employee_id, name, department, salary = row

        if department and isinstance(salary, (int, float)):
            department_salary[department] = (
                department_salary.get(department, 0) + salary
            )

    source_workbook.close()

    # Open existing report
    workbook = load_workbook(report_file)
    sheet = workbook["Employee Report"]

    # Remove previous department report if present
    for row in range(1, sheet.max_row + 1):
        if sheet.cell(row=row, column=1).value == "DEPARTMENT ANALYSIS":
            sheet.delete_rows(row, sheet.max_row - row + 1)
            break

    # Find new section position
    start_row = sheet.max_row + 3

    # Add heading
    sheet.merge_cells(
        start_row=start_row,
        start_column=1,
        end_row=start_row,
        end_column=2
    )

    title = sheet.cell(start_row, 1)
    title.value = "DEPARTMENT ANALYSIS"
    title.font = Font(bold=True, size=14, color="FFFFFF")
    title.fill = PatternFill("solid", fgColor="1F4E78")
    title.alignment = Alignment(horizontal="center")

    # Add column headings
    sheet.cell(start_row + 1, 1, "Department")
    sheet.cell(start_row + 1, 2, "Total Salary")

    for cell in sheet[start_row + 1]:
        if cell.column <= 2:
            cell.font = Font(bold=True, color="FFFFFF")
            cell.fill = PatternFill("solid", fgColor="4472C4")

    # Add department data
    for index, (department, total) in enumerate(
        department_salary.items(), start=start_row + 2
    ):
        sheet.cell(index, 1, department)
        salary_cell = sheet.cell(index, 2, total)
        salary_cell.number_format = '₹#,##0.00'

    # Add borders
    border = Border(
        left=Side(style="thin"),
        right=Side(style="thin"),
        top=Side(style="thin"),
        bottom=Side(style="thin")
    )

    for row in sheet.iter_rows(
        min_row=start_row + 1,
        max_row=start_row + 1 + len(department_salary),
        min_col=1,
        max_col=2
    ):
        for cell in row:
            cell.border = border

    sheet.column_dimensions["A"].width = 24
    sheet.column_dimensions["B"].width = 20

    # Save report
    workbook.save(report_file)
    workbook.close()

    return report_file
