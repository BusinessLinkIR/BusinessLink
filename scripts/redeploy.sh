#!/bin/bash
# HamAfza redeploy — full site incl. SEO/GEO files & logo assets
set -e
CF_TOKEN="${CF_TOKEN:?need CF_TOKEN}"
export CLOUDFLARE_API_TOKEN="$CF_TOKEN"
export CLOUDFLARE_ACCOUNT_ID="30d821e10d31d5a0b4b4cb517c524843"

D=/home/z/my-project/download
SITE=/tmp/hamafza-site
rm -rf "$SITE" && mkdir -p "$SITE/logo"

cp "$D"/index.html "$D"/knowledge.html "$D"/admin.html "$D"/robots.txt \
   "$D"/sitemap.xml "$D"/llms.txt "$D"/manifest.json \
   "$D"/favicon.svg "$D"/favicon-16.png "$D"/favicon-32.png "$D"/favicon-192.png \
   "$D"/apple-touch-icon.png "$D"/og-image.png "$SITE"/
cp "$D"/logo/logo-mark-512.png "$SITE"/logo/

cd /home/z/my-project/tools
./node_modules/.bin/wrangler pages deploy "$SITE" --project-name hamafza --branch main --commit-dirty=true 2>&1 | tail -4

echo "=== verify ==="
sleep 8
for u in "https://hamafza-am8.pages.dev/" "https://hamafza-am8.pages.dev/knowledge.html" \
         "https://hamafza-am8.pages.dev/robots.txt" "https://hamafza-am8.pages.dev/sitemap.xml" \
         "https://hamafza-am8.pages.dev/llms.txt" "https://hamafza-am8.pages.dev/manifest.json" \
         "https://hamafza-am8.pages.dev/favicon.svg" "https://hamafza-am8.pages.dev/og-image.png" \
         "https://hamafza-am8.pages.dev/logo/logo-mark-512.png" \
         "https://businesslink.ir/" "https://businesslink.ir/llms.txt"; do
  printf "%-55s -> " "$u"
  curl -s -o /dev/null -w "%{http_code}\n" "$u"
done
# quick content checks
curl -s https://hamafza-am8.pages.dev/ | grep -c "application/ld+json" | xargs echo "JSON-LD blocks on homepage:"
curl -s https://hamafza-am8.pages.dev/knowledge.html | grep -c "amirmotefaker.ir" | xargs echo "author links on knowledge:"
curl -s https://hamafza-am8.pages.dev/ | grep -o "امیر متفکر</a>" | head -1 | xargs echo "footer credit anchor found:"
curl -s https://hamafza-am8.pages.dev/ | grep -c "favicon.svg" | xargs echo "favicon refs:"
