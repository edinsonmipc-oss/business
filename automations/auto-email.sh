#!/bin/bash
# auto-email.sh — Envía batch diario de outreach emails (5-10 por día)
# Programado: todos los días a las 10:00 AM
# Log: ~/business/automations/logs/email-send.log

cd /home/edinsonmipc/midashboard
LOG="$HOME/business/automations/logs/email-send.log"
mkdir -p "$(dirname "$LOG")"

echo "[$(date '+%Y-%m-%d %H:%M')] 🚀 Auto-Email: Starting daily outreach..." >> "$LOG"

# Try to send (if password is configured)
python3 auto_send.py >> "$LOG" 2>&1

EXIT_CODE=$?
if [ $EXIT_CODE -eq 0 ]; then
    echo "[$(date '+%Y-%m-%d %H:%M')] ✅ Auto-Email: Completed successfully" >> "$LOG"
else
    echo "[$(date '+%Y-%m-%d %H:%M')] ❌ Auto-Email: Failed (code $EXIT_CODE)" >> "$LOG"
fi

# Git push changes (contacted status updates)
cd /home/edinsonmipc/midashboard
git add -A
git commit -m "auto: email outreach $(date '+%Y-%m-%d %H:%M')" >> "$LOG" 2>&1 || true
git push >> "$LOG" 2>&1 || (git pull --rebase >> "$LOG" 2>&1 && git push >> "$LOG" 2>&1) || true

echo "[$(date '+%Y-%m-%d %H:%M')] ✅ Auto-Email: Done" >> "$LOG"
