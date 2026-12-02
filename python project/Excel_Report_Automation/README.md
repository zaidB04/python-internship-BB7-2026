# Excel Report Automation

A Python project that reads employee data from an Excel workbook, checks and analyzes the data, and generates a formatted Excel report.

## Technologies Used

- Python 3
- OpenPyXL

## Features

- Read employee data from an Excel workbook
- Validate employee IDs, names, departments, and salaries
- Calculate employee salary statistics
- Summarize salary totals by department
- Generate a formatted Excel report with a department chart
- Export invalid employee records

## Project Structure

```text
Excel_Report_Automation/
├── data/
│   └── sample/
│       ├── create_sample.py
│       └── employees.xlsx
├── output/                     # Generated reports
├── src/
│   ├── add_charts.py
│   ├── add_department_report.py
│   ├── add_summary.py
│   ├── analyze_data.py
│   ├── app.py
│   ├── department_analysis.py
│   ├── export_invalid.py
│   ├── generate_report.py
│   ├── read_excel.py
│   └── validate_data.py
├── requirements.txt
└── README.md
```

## Setup

From the project folder, install the dependencies:

```powershell
pip install -r requirements.txt
```

## Generate the Report

Run the complete report workflow with one command:

```powershell
python src/app.py
```

The generated report is saved here:

```text
output/employee_report.xlsx
```

## Run Individual Utilities

These scripts can also be run separately from the project folder:

```powershell
python src/read_excel.py
python src/validate_data.py
python src/analyze_data.py
python src/department_analysis.py
python src/export_invalid.py
```

The sample workbook is located at `data/sample/employees.xlsx`. To recreate it, run:

```powershell
python data/sample/create_sample.py
```