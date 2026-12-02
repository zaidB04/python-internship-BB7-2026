from pathlib import Path

from openpyxl import load_workbook
from openpyxl.chart import BarChart, Reference
from openpyxl.chart.label import DataLabelList


project_path = Path(__file__).resolve().parent.parent
report_file = project_path / "output" / "employee_report.xlsx"

workbook = load_workbook(report_file)
sheet = workbook.active

# Department Analysis section dhoondo
title_row = None
for row in range(1, sheet.max_row + 1):
    if sheet.cell(row=row, column=1).value == "DEPARTMENT ANALYSIS":
        title_row = row
        break

if title_row is None:
    raise ValueError("DEPARTMENT ANALYSIS section nahi mila.")

header_row = title_row + 1
first_data_row = header_row + 1
last_data_row = first_data_row

while sheet.cell(last_data_row, column=1).value is not None:
    last_data_row += 1

last_data_row -= 1

if last_data_row < first_data_row:
    raise ValueError("Department data nahi mila.")

# Purane charts hatao
sheet._charts = []

# Department-wise salary chart banao
chart = BarChart()
chart.type = "col"
chart.style = 10
chart.title = "Department-wise Total Salary"
chart.title.overlay = False
chart.height = 8
chart.width = 15

data = Reference(
    sheet,
    min_col=2,
    min_row=header_row,
    max_row=last_data_row,
)
categories = Reference(
    sheet,
    min_col=1,
    min_row=first_data_row,
    max_row=last_data_row,
)

chart.add_data(data, titles_from_data=True)
chart.set_categories(categories)
chart.legend = None

chart.dataLabels = DataLabelList()
chart.dataLabels.showVal = True
chart.dataLabels.showLegendKey = False
chart.dataLabels.showSerName = False
chart.dataLabels.showCatName = False
chart.x_axis.tickLblPos = "nextTo"
chart.x_axis.delete = False
chart.y_axis.delete = False
sheet.add_chart(chart, "F2")

workbook.save(report_file)
workbook.close()

print("Department chart updated successfully!")