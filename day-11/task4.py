
# Day 11 - Task 4: Create Backup Folder Using pathlib

from pathlib import Path

folder = Path(__file__).resolve().parent
backup_folder = folder / "backup"

if backup_folder.exists():
    print("Backup folder already exists.")
else:
    backup_folder.mkdir()
    print("Backup folder created successfully.")

print("Backup Folder Path:", backup_folder)