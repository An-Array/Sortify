import os
import shutil
from pathlib import Path
from datetime import datetime

LOG_FILE = "log.txt"
RULES_FILE = "rules.txt"
MAX_SIZE = 1 * 1024 * 1024 * 1024 # 1GB

KNOWN_FOLDERS = {"Documents", "Images", "Videos", "Audio",
    "Archives", "Apps", "Others",
    "Career", "College", "Games" }

FILE_TYPES = {
  "Documents": [".pdf", ".docx", ".doc" ".txt", ".ppt", ".pptx", ".xlsx"],
  "Images": [".jpg", ".png", ".jpeg", ".gif", ".webp"],
  "Videos": [".mp4", ".mkv", ".avi", ".mov"],
  "Audio":  [".mp3", ".wav", ".aac"],
  "Archives": [".zip", ".rar", ".7z", ".tar"],
  "Apps": [".exe"]
}

def load_rules():
  rules = []
  if not Path(RULES_FILE).exists():
    return rules
  with open(RULES_FILE, "r") as f:
    for line in f:
      if "->" in line:
        key, path = line.strip().split("->")
        rules.append((key.strip().lower(), path.strip()))
      return rules

def log_move(old, new):
  with open(LOG_FILE, "a") as f:
    f.write(f"{old}|{new}\n")

def undo_last_run():
  if not Path(LOG_FILE).exists():
    print("No logfile found.")
    return
  with open(LOG_FILE, "r") as f:
    lines = f.readlines()
  
  if not lines:
    print("Nothing to undo.")
    return

  for line in reversed(lines):
    old, new = line.strip().split("|")
    if Path(new).exists():
      shutil.move(new, old)
      print(f"Restored: {Path(old).name}")

  open(LOG_FILE, "w").close()
  print("Undo completed.")

def should_ignore(file):
  if file.name.startswith("."):
    return True

  if file.stat().st_size > MAX_SIZE:
    return True
  return False

def get_type_category(ext):
  for cat, exts in FILE_TYPES.items():
    if ext in exts:
      return cat
  return "Others"

def organize_by_type(folder):
  for file in folder.iterdir():
    if not file.is_file() or should_ignore(file):
      continue
    cat = get_type_category(file.suffix.lower())
    move_file(file, folder / cat)

def organize_by_date(folder):
  for file in folder.iterdir():
    if not file.is_file() or should_ignore(file):
      continue
    date = datetime.fromtimestamp(file.stat().st_mtime)
    year = str(date.year)
    month = date.strftime("%m_%B")
    move_file(file, folder / year / month)

def move_unknown_folders(folder):
    others = folder / "Others"
    others.mkdir(exist_ok=True)

    for item in folder.iterdir():
        if item.is_dir() and item.name not in KNOWN_FOLDERS:
            try:
              target = others / item.name
              count = 1
              while target.exists():
                  target = others / f"{item.name}_{count}"
                  count += 1
              shutil.move(str(item), str(target))
              print(f"Moved folder: {item.name} → Others/")
            except PermissionError:
              print(f"Skipped (permission denied): {item.name}")
            except Exception as e:
              print(f"Skipped {item.name}: {e}")


def organize_by_rules(folder):
  rules = load_rules()
  for file in folder.iterdir():
    if not file.is_file() or should_ignore(file):
      continue
    name = file.name.lower()
    for key, path in rules:
      if key in name:
        move_file(file, folder / path)
        break

def move_file(file, target_folder):
  target_folder.mkdir(parents=True, exist_ok=True)
  target = target_folder / file.name

  count = 1
  while target.exists():
    target = target_folder / f"{file.stem}_{count}{file.suffix}"
    count += 1

  shutil.move(str(file), str(target))
  log_move(str(file), str(target))
  print(f"Moved: {file.name} -. {target_folder}")

def main():
  folder_path = input("Enter folder path:").strip()
  folder = Path(folder_path)

  if not folder.exists():
    print("Invalid folder")
    return
  
  while True:
    print("\nChoose Mode:")
    print("1. Organize by file type")
    print("2. Organize by date (Year/Month)")
    print("3. Organize by custom rules")
    print("4. Undo last run")
    print("5. Exit")

    choice = input("Enter choice: ").strip()

    if choice == "1":
      organize_by_type(folder)
      move_unknown_folders(folder)
    elif choice == "2":
      organize_by_date(folder)
      move_unknown_folders(folder)
    elif choice == "3":
      organize_by_rules(folder)
      move_unknown_folders(folder)
    elif choice == "4":
      undo_last_run()
    elif choice == "5":
        print("Exiting program.")
        break
    else:
      print("Invalid choice.")

if __name__ == "__main__":
  main()