
#!/usr/bin/env python3

import re
import sys
from collections import Counter
from pathlib import Path

THRESHOLD = 5

def detect_suspicious_ips(log_file):
    path = Path(log_file)

    if not path.is_file():
        print(f"[ERROR] Log file not found: {path}")
        return

    failed_attempts = Counter()

    with path.open("r", errors="ignore") as file:
        for line in file:

            if "sshd[" not in line:
                continue

            if not re.search(r"Failed password", line, re.I):
                continue

            match = re.search(
                r"from\s+(\d{1,3}(?:\.\d{1,3}){3})",
                line
            )

            if match:
                ip = match.group(1)
                failed_attempts[ip] += 1

    print("\n========== SUSPICIOUS IP DETECTOR ==========")
    print(f"Detection threshold: {THRESHOLD} failed attempts")

    suspicious = {
        ip: count
        for ip, count in failed_attempts.items()
        if count >= THRESHOLD
    }

    if suspicious:
        print("\nSuspicious IP addresses detected:")

        for ip, count in suspicious.items():
            print(f"[ALERT] {ip} - {count} failed attempts")
    else:
        print("\nNo suspicious IP addresses detected.")

    print(f"\nUnique source IPs: {len(failed_attempts)}")
    print("Analysis completed.")
    print("============================================\n")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python3 suspicious_ip_detector.py <log_file>")
    else:
        detect_suspicious_ips(sys.argv[1])
