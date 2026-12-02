import subprocess
import sys
from pathlib import Path

import openpyxl


def main():
    project_path = Path(__file__).resolve().parent.parent

    print("Excel Report Automation")
    print("-----------------------")
    print("OpenPyXL Version:", openpyxl.__version__)
    print("Project Location:", project_path)

    scripts = [
        "generate_report.py",
        "add_summary.py",
        "add_department_report.py",
        "add_charts.py",
    ]

    for script_name in scripts:
        script_path = project_path / "src" / script_name

        if not script_path.is_file():
            raise FileNotFoundError(f"Script nahi mila: {script_path}")

        print(f"\nRunning {script_name}...")
        subprocess.run(
            [sys.executable, str(script_path)],
            cwd=project_path,
            check=True,
        )

    print("\nComplete report successfully generated!")


if __name__ == "__main__":
    main()