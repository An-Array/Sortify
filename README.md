# Sortify | File System Orchestration Tool

## Problem Statement
As data volume grows, directories like `Downloads` or `Temporary_Work` become "digital swamps"—unstructured environments where critical files are lost among thousands of unorganized assets. Manual organization is:
1. **Inefficient:** Consumes human cognitive bandwidth.
2. **Error-Prone:** Subject to accidental overwrites and lost metadata.
3. **Inconsistent:** Naming conventions and folder structures vary over time.

## The Solution: Orchestrated Automation
**AutoSort** is a Python-based system utility that treats file organization as an orchestrated workflow. It replaces manual moving with a logic-driven engine that scans, classifies, and routes files based on a hierarchy of metadata and user-defined business rules.

---

## Technical Architecture & Library Reasoning
Unlike basic scripts, AutoSort was built using standard libraries to ensure **zero dependencies** and maximum compatibility across Linux/Unix environments.

### 1. `pathlib` (The Modern Interface)
*   **Reasoning:** Replaced the legacy `os.path` with `pathlib`. 
*   **Benefit:** Provides an object-oriented approach to filesystem paths, ensuring the code is readable and cross-platform compatible (handling `/` vs `\` automatically).

### 2. `shutil` (High-Level Operations)
*   **Reasoning:** Used for the core `move` and `copy` operations.
*   **Benefit:** Unlike lower-level calls, `shutil` handles metadata preservation and is optimized for batch file transfers across different mount points.

### 3. `os` (System-Level Calls)
*   **Reasoning:** Used specifically for interacting with the environment (fetching environment variables and hidden file flags).
*   **Benefit:** Allows the script to respect OS-level "Ignore" rules for hidden system files.

### 4. `datetime` (Temporal Logic)
*   **Reasoning:** Extracts timestamps from file inodes.
*   **Benefit:** Enables chronological sorting (Year/Month), allowing for automatic "Archiving" of legacy files.

### 5. `logging` (The Audit Trail)
*   **Reasoning:** Replaced simple `print` statements with a structured logging framework.
*   **Benefit:** Vital for **System Reliability**. It creates a persistent record of every transaction, enabling the **Undo System** and troubleshooting.

---

## Orchestration Strategy
The program follows a specific execution pipeline to ensure **Atomicity** (the operation either completes fully or not at all):

1.  **Scan Phase:** Recursively identifies all files in the target directory.
2.  **Filter Phase:** Excludes files based on safety rules (Hidden files, Active downloads, or files >1GB).
3.  **Classification Phase:** 
    *   Checks `rules.txt` for keyword matches (highest priority).
    *   Checks File Extension map.
    *   Defaults to Temporal (Date) sorting.
4.  **Transaction Phase:** Executes the move while simultaneously writing to the **State Log**.
5.  **Validation Phase:** Verifies the destination file exists before finalizing the log entry.

---

## Key Features
*   **Keyword Routing:** Route files like `Invoice_2026.pdf` to `/Finance` based on custom strings.
*   **Conflict Resolution:** Automatically renames duplicates to prevent data loss.
*   **Undo/Rollback:** Use the `--undo` flag to revert the last batch operation using the State Log.
*   **Dry-Run Mode:** Preview movements without writing to the disk.

## Usage
```bash
# Basic organization
python3 organizer.py --path ~/Downloads

# Preview only (Safety Mode)
python3 organizer.py --path ~/Downloads --dry-run

# Revert previous action
python3 organizer.py --undo
```
## Interface Preview
![preview-img](image.png)