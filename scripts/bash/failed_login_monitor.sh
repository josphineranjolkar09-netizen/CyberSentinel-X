
#!/bin/bash

LOG_FILE="/var/log/auth.log"
THRESHOLD=5

if [ ! -r "$LOG_FILE" ]; then
    echo "[ERROR] Cannot read $LOG_FILE"
    echo "Run the script with sudo."
    exit 1
fi

echo "========== FAILED LOGIN MONITOR =========="

FAILED_COUNT=$(grep -cE 'sshd.*Failed password' "$LOG_FILE")

echo "Total SSH failed login attempts: $FAILED_COUNT"
echo "Detection threshold: $THRESHOLD"

echo ""
echo "Failed login attempts by source IP:"

grep -E 'sshd.*Failed password' "$LOG_FILE" |
grep -oE 'from ([0-9]{1,3}\.){3}[0-9]{1,3}' |
awk '{print $2}' |
sort |
uniq -c |
while read count ip; do
    echo "$ip : $count attempts"

    if [ "$count" -ge "$THRESHOLD" ]; then
        echo "[ALERT] Repeated failed logins from $ip"
    fi
done

echo ""
echo "Monitoring completed."
echo "=========================================="
