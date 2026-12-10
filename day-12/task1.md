# Day 12 - Task 1: Virtual Environment and pip

## 1. Create a virtual environment

```bash
python -m venv test_env
```

## 2. Activate the environment

**Windows (Command Prompt):**
```bat
test_env\Scripts\activate
```

**Windows (PowerShell):**
```powershell
.\test_env\Scripts\Activate.ps1
```

**Linux / macOS:**
```bash
source test_env/bin/activate
```

## 3. Check installed packages

```bash
pip list
```

## 4. Install Colorama

```bash
pip install colorama
```

## 5. Export installed packages

```bash
pip freeze > my_packages.txt
```

## 6. Deactivate and remove the environment

```bash
deactivate
```

After deactivation, manually delete the `test_env` folder.

> Note: These are terminal-based steps. Run them on a computer when one is available.