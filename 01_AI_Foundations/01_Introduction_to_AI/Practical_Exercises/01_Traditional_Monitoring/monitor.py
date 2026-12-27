from collections import Counter
from pathlib import Path

import sys

# Configuration
LOG_FILE = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("pipeline.log")

def analyze_pipeline_logs():

    print("=" * 55)
    print("       TRADITIONAL CI/CD PIPELINE MONITOR")
    print("=" * 55)

    if not LOG_FILE.exists():
        print("ERROR: Pipeline log file not found.")
        return

    log_levels = Counter()
    error_messages = []
    warning_messages = []
    total_lines = 0

    # Read pipeline logs
    with LOG_FILE.open("r", encoding="utf-8") as file:

        for line_number, line in enumerate(file, start=1):

            line = line.strip()

            if not line:
                continue

            total_lines += 1

            parts = line.split(" | ", 2)

            if len(parts) != 3:
                print(f"Invalid log format at line {line_number}")
                continue

            timestamp, level, message = parts

            level = level.upper()

            log_levels[level] += 1

            # Detect errors using predefined rules
            if level == "ERROR":
                error_messages.append(message)

            # Detect warnings
            elif level == "WARNING":
                warning_messages.append(message)

    # Generate monitoring report
    print("\nPIPELINE MONITORING REPORT")
    print("-" * 55)

    print(f"Total log entries : {total_lines}")
    print(f"INFO messages     : {log_levels['INFO']}")
    print(f"WARNING messages  : {log_levels['WARNING']}")
    print(f"ERROR messages    : {log_levels['ERROR']}")

    print("\nDETECTED WARNINGS")
    print("-" * 55)

    if warning_messages:
        for message in warning_messages:
            print(f"[WARNING] {message}")
    else:
        print("No warnings detected.")

    print("\nDETECTED ERRORS")
    print("-" * 55)

    if error_messages:
        for message in error_messages:
            print(f"[ERROR] {message}")

        print("\nPIPELINE STATUS: FAILED")
        print("ACTION: Manual investigation required.")

    else:
        print("\nPIPELINE STATUS: SUCCESS")
        print("No errors detected.")

    print("\n" + "=" * 55)
    print("Monitoring completed.")
    print("=" * 55)


if __name__ == "__main__":
    analyze_pipeline_logs()

