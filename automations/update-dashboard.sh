#!/bin/bash
# Update the auto-dashboard with latest stats
DATE=$(date '+%Y-%m-%d')
LOG="$HOME/business/automations/logs/dashboard-update.log"
mkdir -p $(dirname "$LOG")

echo "[$DATE] Updating dashboard..." >> "$LOG"

DASH_DIR="$HOME/business/dashboard"
mkdir -p "$DASH_DIR"/data

# Read current stats
ANTONIO_STATUS=$(curl -s -o /dev/null -w '%{http_code}' https://antoniopaving.com 2>/dev/null || echo "down")
TOOLSHUB_STATUS=$(curl -s -o /dev/null -w '%{http_code}' https://toolshubpro.com.au 2>/dev/null || echo "down")

# Write status data
cat > "$DASH_DIR/data/status.json" << EOF
{
  "updated": "$DATE",
  "sites": {
    "antoniopaving": {"status": "$ANTONIO_STATUS", "url": "https://antoniopaving.com"},
    "toolshubpro": {"status": "$TOOLSHUB_STATUS", "url": "https://toolshubpro.com.au"},
    "primeproperty": {"status": null, "url": "https://primepropertymaintenance.au"}
  },
  "leads": {},
  "notes": "Auto-generated daily at 8 AM"
}
EOF

echo "Dashboard status updated" >> "$LOG"
echo "--- Done ---" >> "$LOG"
