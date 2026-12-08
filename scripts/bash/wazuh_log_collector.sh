
#!/bin/bash

LOG_FILE="/var/ossec/logs/archives/archives.json"

PROJECT_HOME=$(getent passwd "${SUDO_USER:-$USER}" | cut -d: -f6)
OUTPUT_DIR="$PROJECT_HOME/SOC-Project/reports"

OUTPUT_FILE="$OUTPUT_DIR/wazuh_security_events_$(date +%Y%m%d_%H%M%S).json"

if [ ! -f "$LOG_FILE" ]; then
    echo "[ERROR] Wazuh archives file not found."
    exit 1
fi

mkdir -p "$OUTPUT_DIR"

echo "========== WAZUH LOG COLLECTOR =========="

sudo grep -Ei '"event_type":"alert"|"level":[5-9]|"level":1[0-5]' "$LOG_FILE" > "$OUTPUT_FILE"

EVENT_COUNT=$(wc -l < "$OUTPUT_FILE")

echo "Source: $LOG_FILE"
echo "Collected security events: $EVENT_COUNT"
echo "Report saved: $OUTPUT_FILE"

echo ""
echo "Collection completed."
echo "========================================="
