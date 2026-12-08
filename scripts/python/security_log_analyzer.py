

#!/usr/bin/env python3

import re
import sys
from collections import Counter
from pathlib import Path

def analyze_logs(log_file):
    path = Path(log_file)

    if not path.is_file():
        print(f"[ERROR] Log file not found: {path}")
        return

    categories = Counter()
    source_ips = Counter()

    with path.open("r", errors="ignore") as file:
        for line in file:

            if "sshd[" in line and re.search(
                r"Failed password|Invalid user", line, re.I
            ):
                categories["SSH authentication failures"] += 1

            elif "pam_unix(" in line and "authentication failure" in line:
                categories["PAM authentication failures"] += 1

            else:
                continue

            match = re.search(r"from\s+(\d{1,3}(?:\.\d{1,3}){3})", line)

            if match:
                source_ips[match.group(1)] += 1

    print("\n========== SECURITY LOG ANALYSIS ==========")

    for category, count in categories.items():
        print(f"{category}: {count}")

    print(f"Total suspicious authentication events: {sum(categories.values())}")

    print("\nSource IP addresses:")

    if source_ips:
        for ip, count in source_ips.most_common():
            print(f"{ip}: {count} attempts")
    else:
        print("No source IP addresses identified.")

    print("\nAnalysis completed.")
    print("===========================================\n")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python3 security_log_analyzer.py <log_file>")
    else:
        analyze_logs(sys.argv[1])
