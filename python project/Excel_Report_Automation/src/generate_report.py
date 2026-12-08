
from openpyxl import load_workbook, Workbook
from openpyxl.styles import Font, PatternFill, Border, Side, Alignment
from openpyxl.utils import get_column_letter
from pathlib import Path


def generate_report(input_file, output_file):

    input_file = Path(input_file)
    output_file = Path(output_file)

    # Read source Excel
    source_workbook = load_workbook(input_file)
    source_sheet = source_workbook["Employee Data"]

    # Create report workbook
    report_workbook = Workbook()
    report_sheet = report_workbook.active
    report_sheet.title = "Employee Report"

    # Add report title
    report_sheet.merge_cells("A1:D1")
    report_sheet["A1"] = "EMPLOYEE REPORT"

    report_sheet["A1"].font = Font(
        bold=True, size=16, color="FFFFFF"
    )
    report_sheet["A1"].fill = PatternFill(
        "solid", fgColor="1F4E78"
    )
    report_sheet["A1"].alignment = Alignment(
        horizontal="center"
    )

    # Copy employee data
    for row in source_sheet.iter_rows(values_only=True):
        report_sheet.append(row)

    # Format column headings
    for cell in report_sheet[2]:
        cell.font = Font(bold=True, color="FFFFFF")
        cell.fill = PatternFill("solid", fgColor="4472C4")
        cell.alignment = Alignment(horizontal="center")

    # Add borders
    thin_border = Border(
        left=Side(style="thin"),
        right=Side(style="thin"),
        top=Side(style="thin"),
        bottom=Side(style="thin")
    )

    for row in report_sheet.iter_rows(
        min_row=2,
        max_row=report_sheet.max_row,
        min_col=1,
        max_col=4
    ):
        for cell in row:
            cell.border = thin_border

    # Currency formatting
    for row in range(3, report_sheet.max_row + 1):
        report_sheet.cell(
            row=row, column=4
        ).number_format = '₹#,##0.00'

    # Automatic column width
    for column in report_sheet.columns:
        max_length = max(
            len(str(cell.value or "")) for cell in column
        )
        column_letter = get_column_letter(column[0].column)
        report_sheet.column_dimensions[column_letter].width = max_length + 4

    # Freeze heading rows
    report_sheet.freeze_panes = "A3"

    # Save report
    output_file.parent.mkdir(parents=True, exist_ok=True)
    report_workbook.save(output_file)

    source_workbook.close()
    report_workbook.close()

    return output_file
