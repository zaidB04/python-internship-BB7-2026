
# Excel Report Automation

A Python-based Excel automation web application built using Flask and OpenPyXL.

Upload an employee Excel file and automatically generate a professional report with employee summaries, department-wise salary analysis, and charts.

## Features

- Upload Excel files (.xlsx)
- Automatic employee report generation
- Employee salary summary
- Total, average, highest and lowest salary
- Department-wise salary analysis
- Department salary visualization
- Employee details dashboard
- Download generated Excel report

## Technologies Used

- Python
- Flask
- OpenPyXL
- HTML
- CSS

## Project Structure

```text
Excel_Report_Automation/
│
├── src/
│   ├── generate_report.py
│   ├── add_summary.py
│   ├── add_department_report.py
│   ├── add_charts.py
│   └── __init__.py
│
├── templates/
│   ├── index.html
│   └── success.html
│
├── data/
├── output/
├── uploads/
├── web_app.py
├── requirements.txt
├── README.md
└── .gitignore
```

## Installation

Clone the repository:

```bash
git clone https://github.com/zaidB04/python-internship-BB7-2026.git
```

Open the project folder:

```bash
cd "python project/Excel_Report_Automation"
```

Create virtual environment:

```bash
python -m venv .venv
```

Activate on Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Run Application

```bash
python web_app.py
```

Open in browser:

```text
http://127.0.0.1:5000
```

## How It Works

1. Upload an employee Excel file.
2. Flask receives the uploaded file.
3. OpenPyXL processes employee records.
4. Employee summary and department analysis are generated.
5. A salary chart is added.
6. View the dashboard and download the Excel report.

## Author

Developed as a Python Excel Automation Project.
