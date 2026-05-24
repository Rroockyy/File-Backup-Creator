import shutil
import time
import os

def trimPath(path):
    if path.endswith("\""):
        path = path[:-1]
    if path.startswith("\""):
        path = path[1:]
    return path

print("Enter the file name to backup (full path, separated with backslashes \\):")
file_path = input()
if file_path == "":
    print("No file path provided. Exiting.")
    exit()
else:
    file_path = trimPath(file_path)

print("Enter the destination path to backup the file (same directory by default, also full path to the folder):")
dest_path = input()
if dest_path == "":
    dest_path = file_path.rsplit("\\", 1)[0] + "\\"

dest_path = trimPath(dest_path)

print("Time interval between backups in seconds (Can't be less than 3):")
try:
    interval = int(input())
    if interval < 3:
        print("Interval must be at least 3 seconds. Exiting.")
        exit()
except ValueError:
    print("Invalid input. Exiting.")
    exit()

MAX = 5

while True:
    time.sleep(interval)

    try:
        original_name = os.path.basename(file_path)
        name, ext = os.path.splitext(original_name)

        existing = []
        for i in range(1, MAX + 1):
            path = os.path.join(dest_path, f"backup_{name}{i}{ext}")
            if os.path.exists(path):
                existing.append(i)

        if len(existing) < MAX:
            new_index = len(existing) + 1
            backup_name = f"backup_{name}{new_index}{ext}"
            full_backup_path = os.path.join(dest_path, backup_name)

            shutil.copy(file_path, full_backup_path)
            print("Saved at:", full_backup_path)

        else:
            for i in range(1, MAX):
                src = os.path.join(dest_path, f"backup_{name}{i+1}{ext}")
                dst = os.path.join(dest_path, f"backup_{name}{i}{ext}")
                os.replace(src, dst)

            backup_name = f"backup_{name}{MAX}{ext}"
            full_backup_path = os.path.join(dest_path, backup_name)

            shutil.copy(file_path, full_backup_path)
            print("Saved at:", full_backup_path)

    except Exception as e:
        print("Error:", str(e))