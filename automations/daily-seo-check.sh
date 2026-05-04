#!/bin/bash
# Daily SEO check for all sites
DATE=$(date '+%Y-%m-%d %H:%M')
LOG="$HOME/business/automations/logs/seo-check.log"
mkdir -p $(dirname "$LOG")

echo "[$DATE] Running daily SEO check..." >> "$LOG"

# Check antoniopaving.com
HTTP_CODE=$(curl -s -o /dev/null -w '%{http_code}' https://antoniopaving.com 2>/dev/null || echo "FAIL")
echo "  antoniopaving.com: HTTP $HTTP_CODE" >> "$LOG"

# Check sitemap
SITEMAP_COUNT=$(curl -s https://antoniopaving.com/sitemap.xml 2>/dev/null | grep -c '<loc>' || echo "0")
echo "  Sitemap URLs: $SITEMAP_COUNT" >> "$LOG"

# Check prime property maintenance
HTTP_CODE2=$(curl -s -o /dev/null -w '%{http_code}' https://primepropertymaintenance.au 2>/dev/null || echo "FAIL")
echo "  primepropertymaintenance.au: HTTP $HTTP_CODE2" >> "$LOG"

# Check toolshubpro
HTTP_CODE3=$(curl -s -o /dev/null -w '%{http_code}' https://toolshubpro.com.au 2>/dev/null || echo "FAIL")
echo "  toolshubpro.com.au: HTTP $HTTP_CODE3" >> "$LOG"

# Check dashboard
HTTP_CODE4=$(curl -s -o /dev/null -w '%{http_code}' https://edinsonmipc-oss.github.io/midashboard/ 2>/dev/null || echo "FAIL")
echo "  dashboard: HTTP $HTTP_CODE4" >> "$LOG"

echo "--- Done ---" >> "$LOG"

# Check for 404s
if [ "$HTTP_CODE" = "FAIL" ] || [ "$HTTP_CODE2" = "FAIL" ] || [ "$HTTP_CODE3" = "FAIL" ] || [ "$HTTP_CODE4" = "FAIL" ]; then
    echo "WARNING: Some sites are down!" >> "$LOG"
fi
