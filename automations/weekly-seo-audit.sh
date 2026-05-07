#!/bin/bash
# weekly-seo-audit.sh — Auditoría SEO semanal completa
# Programado: Sundays at 9:00 AM
# Log: ~/business/automations/logs/seo-audit.log

cd /home/edinsonmipc/midashboard
LOG="$HOME/business/automations/logs/seo-audit.log"
mkdir -p "$(dirname "$LOG")"

echo "[$(date '+%Y-%m-%d %H:%M')] 🔍 Weekly SEO Audit: Starting..." >> "$LOG"

# Run full SEO audit
python3 seo_agent.py >> "$LOG" 2>&1

EXIT_CODE=$?
if [ $EXIT_CODE -eq 0 ]; then
    echo "[$(date '+%Y-%m-%d %H:%M')] ✅ SEO Audit: Complete" >> "$LOG"
else
    echo "[$(date '+%Y-%m-%d %H:%M')] ❌ SEO Audit: Failed (code $EXIT_CODE)" >> "$LOG"
fi

# Regenerate dashboard
python3 generate.py >> "$LOG" 2>&1 || echo "generate.py warning" >> "$LOG"

# Git push
cd /home/edinsonmipc/midashboard
git add -A
git commit -m "auto: weekly seo audit $(date '+%Y-%m-%d')" >> "$LOG" 2>&1 || true
git push >> "$LOG" 2>&1 || (git pull --rebase >> "$LOG" 2>&1 && git push >> "$LOG" 2>&1) || true

echo "[$(date '+%Y-%m-%d %H:%M')] ✅ Weekly SEO Audit: Done" >> "$LOG"
