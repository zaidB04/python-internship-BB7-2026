
from openpyxl import load_workbook
from openpyxl.chart import BarChart, Reference
from pathlib import Path


def add_charts(report_file):

    report_file = Path(report_file)

    workbook = load_workbook(report_file)
    sheet = workbook["Employee Report"]

    # Find Department Analysis section
    title_row = None

    for row in range(1, sheet.max_row + 1):
        if sheet.cell(row=row, column=1).value == "DEPARTMENT ANALYSIS":
            title_row = row
            break

    if title_row is None:
        workbook.close()
        raise ValueError("Department Analysis section not found!")

    header_row = title_row + 1
    first_data_row = header_row + 1

    last_data_row = first_data_row

    while (
        last_data_row <= sheet.max_row
        and sheet.cell(last_data_row, 1).value is not None
    ):
        last_data_row += 1

    last_data_row -= 1

    if last_data_row < first_data_row:
        workbook.close()
        raise ValueError("No department data found!")

    # Remove old charts
    sheet._charts = []

    # Create chart
    chart = BarChart()
    chart.title = "Department Wise Salary"
    chart.x_axis.title = "Department"
    chart.y_axis.title = "Total Salary"

    data = Reference(
        sheet,
        min_col=2,
        min_row=header_row,
        max_row=last_data_row
    )

    categories = Reference(
        sheet,
        min_col=1,
        min_row=first_data_row,
        max_row=last_data_row
    )

    chart.add_data(data, titles_from_data=True)
    chart.set_categories(categories)

    chart.height = 8
    chart.width = 15

    sheet.add_chart(chart, "F2")

    workbook.save(report_file)
    workbook.close()

    return report_file
