
from openpyxl import load_workbook
from flask import Flask, render_template, request, send_file, redirect, url_for
from pathlib import Path
from werkzeug.utils import secure_filename

from src.generate_report import generate_report
from src.add_summary import add_summary
from src.add_department_report import add_department_report
from src.add_charts import add_charts

app = Flask(__name__)

BASE_DIR = Path(__file__).resolve().parent
UPLOAD_FOLDER = BASE_DIR / "uploads"
OUTPUT_FOLDER = BASE_DIR / "output"

UPLOAD_FOLDER.mkdir(exist_ok=True)
OUTPUT_FOLDER.mkdir(exist_ok=True)

REPORT_FILE = OUTPUT_FOLDER / "employee_report.xlsx"


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/upload", methods=["POST"])
def upload_file():

    if "file" not in request.files:
        return "No file selected!"

    file = request.files["file"]

    if file.filename == "":
        return "Please select an Excel file!"

    filename = secure_filename(file.filename)

    if not filename.lower().endswith(".xlsx"):
        return "Only .xlsx files are allowed!"

    input_file = UPLOAD_FOLDER / filename

    try:
        file.save(input_file)

        generate_report(input_file, REPORT_FILE)
        add_summary(REPORT_FILE)
        add_department_report(input_file, REPORT_FILE)
        add_charts(REPORT_FILE)

        return redirect(url_for("success"))

    except Exception as error:
        app.logger.exception("Report generation failed")
        return f"Report generation failed: {error}", 500



@app.route("/success")
def success():

    if not REPORT_FILE.exists():
        return redirect(url_for("home"))

    workbook = load_workbook(REPORT_FILE, data_only=True)
    sheet = workbook["Employee Report"]

    # Read employee data
    employees = []

    for row in range(3, sheet.max_row + 1):
        employee_id = sheet.cell(row, 1).value
        name = sheet.cell(row, 2).value
        department = sheet.cell(row, 3).value
        salary = sheet.cell(row, 4).value

        if employee_id is None:
            break

        employees.append({
            "id": employee_id,
            "name": name,
            "department": department,
            "salary": salary
        })

    # Read summary
    summary = {}

    for row in range(1, sheet.max_row + 1):
        if sheet.cell(row, 1).value == "EMPLOYEE SUMMARY":

            for current_row in range(row + 2, row + 7):
                label = sheet.cell(current_row, 1).value
                value = sheet.cell(current_row, 2).value

                if label:
                    summary[label] = value

            break

    # Read department analysis
    departments = []

    for row in range(1, sheet.max_row + 1):
        if sheet.cell(row, 1).value == "DEPARTMENT ANALYSIS":

            current_row = row + 2

            while sheet.cell(current_row, 1).value is not None:
                departments.append({
                    "name": sheet.cell(current_row, 1).value,
                    "salary": sheet.cell(current_row, 2).value
                })

                current_row += 1

            break

    workbook.close()

    return render_template(
        "success.html",
        summary=summary,
        employees=employees,
        departments=departments
    )



@app.route("/download")
def download_report():
    if not REPORT_FILE.exists():
        return redirect(url_for("home"))

    return send_file(
        REPORT_FILE,
        as_attachment=True,
        download_name="employee_report.xlsx"
    )


if __name__ == "__main__":
    app.run(debug=True)
