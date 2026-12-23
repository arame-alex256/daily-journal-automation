# Daily Journal Automation

A local, Windows-only Python automation setup that rotates daily `%Y-%m-%d.txt` journal/log files once per day without keeping an application open or relying on cloud services.

## What It Does

* **Checks today's file:** Verifies whether a `%Y-%m-%d.txt` file exists for the current date and creates it if missing.
* **Archives the previous day's file:** Copies the prior day's `.txt` file into a separate archive directory and verifies the copy before removal. Supports more than one archive and stores them with (N+1) after the date. 
* **Clears active space & repeats:** Deletes the archived source file from the active directory after verification, then ensures the new day's `%Y-%m-%d.txt` file is ready for the next cycle.
* **Runs locally on a schedule:** Triggered once per day by **Windows Task Scheduler** (recommended slightly after midnight, e.g., `00:05` or `00:15`, with catch-up enabled for sleep/shutdown gaps).

## Prerequisites

* **OS:** Windows (tested with `taskschd.msc` and `Microsoft-Windows-TaskScheduler/Operational`).
* **Python:** A working local `python.exe` / `pythonw.exe` installation accessible in the task's execution context (avoid relying on unverified virtual environment shims or mapped network drives).
* **Script:** Your existing rotation script (e.g., `rotate_logs.py`) updated to handle previous-day targeting, copy verification, safe deletion, and logging.

## How to Run & Automate

### 1. Manual / Staging Verification

1. Create two temporary folders (`active_test` and `archive_test`) with sample `%Y-%m-%d.txt` files.
2. Run your Python script manually from a terminal and verify:
* Yesterday's file exists in `archive_test` with non-zero content.
* Yesterday's file is removed from `active_test`.
* Today's `%Y-%m-%d.txt` exists in `active_test`.



### 2. Configure Windows Task Scheduler

1. Open **Task Scheduler** (`Win + R` → `taskschd.msc`) → **Task Scheduler Library** → **Create Task…**.
2. **General:**
* Name: `daily-journal-automation`
* Choose an account/logon mode that matches your folder permissions (avoid mismatches between per-user `AppData` paths and `SYSTEM` / `S-1-5-18`).


3. **Triggers:**
* **Daily** starting at a post-midnight buffer (e.g., `00:05:00`).


4. **Actions:**
* **Action:** `Start a program`
* **Program/script:** Full path to `pythonw.exe` (windowless background runs) or `python.exe` (for debugging).
* **Add arguments:** Full path to your `.py` script (quoted if the path contains spaces).
* **Start in:** Leave blank during initial testing, or set to a valid local directory accessible to the task principal.


5. **Conditions & Settings:**
* Do not block on network availability.
* Enable **Allow task to be run on demand** and **Run task as soon as possible after a scheduled start is missed**.
* Prevent overlapping instances (`Do not start a new instance`).