#!/bin/bash
# setup-crons.sh — Configura todos los crons para la automatización completa
# Se ejecuta UNA VEZ para instalar

NEW_CRONS='
# ==========================================
# AUTO-SEND EMAIL OUTREACH (10:00 AM daily)
# ==========================================
0 10 * * * /home/edinsonmipc/business/automations/auto-email.sh

# ==========================================
# WEEKLY SEO AUDIT (Sunday 9:00 AM)
# ==========================================
0 9 * * 0 /home/edinsonmipc/business/automations/weekly-seo-audit.sh
'

# Merge with existing crontab
(crontab -l 2>/dev/null; echo "$NEW_CRONS") | crontab -

echo "✅ Crons instalados correctamente:"
crontab -l | grep -E "auto-email|seo-audit|weekly-seo"
