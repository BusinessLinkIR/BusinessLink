#!/bin/bash
# ===== HamAfza auto-deploy to Cloudflare Pages + custom domain =====
# Usage: CF_TOKEN=xxxx CF_ACCOUNT=30d821e10d31d5a0b4b4cb517c524843 bash deploy-cf.sh
set -e
CF_TOKEN="${CF_TOKEN:?need CF_TOKEN}"
CF_ACCOUNT="${CF_ACCOUNT:?need CF_ACCOUNT}"
API="https://api.cloudflare.com/client/v4"
AUTH=(-H "Authorization: Bearer $CF_TOKEN" -H "Content-Type: application/json")
J='python3 -c "import sys,json;d=json.load(sys.stdin);print(json.dumps(d,ensure_ascii=False)[:1200])"'
DIR=/home/z/my-project/download

echo "=== 1) verify token & account access ==="
ACC=$(curl -s -H "Authorization: Bearer $CF_TOKEN" "$API/accounts/$CF_ACCOUNT")
echo "$ACC" | python3 -c "import sys,json;d=json.load(sys.stdin);print('account ok:',d.get('success'),'-',(d.get('result') or {}).get('name') if d.get('success') else d.get('errors'))"

echo "=== 2) check zone businesslink.ir in this account ==="
ZONE=$(curl -s -H "Authorization: Bearer $CF_TOKEN" "$API/zones?name=businesslink.ir")
ZONE_ID=$(echo "$ZONE" | python3 -c "import sys,json;r=json.load(sys.stdin).get('result') or [];print(r[0]['id'] if r else '')")
if [ -n "$ZONE_ID" ]; then
  echo "zone found: $ZONE_ID"
else
  echo "!! zone businesslink.ir NOT in this account (domain not added to Cloudflare yet?) — will add Pages domain anyway, DNS must be set manually or zone added later"
fi

echo "=== 3) create Pages project 'hamafza' (if needed) ==="
PRJ=$(curl -s "${AUTH[@]}" -X POST "$API/accounts/$CF_ACCOUNT/pages/projects" \
  -d '{"name":"hamafza","production_branch":"main"}')
echo "$PRJ" | $J || true
# if project already exists, continue anyway

echo "=== 4) deploy files (direct upload) ==="
cd /home/z/my-project/tools
export CLOUDFLARE_API_TOKEN="$CF_TOKEN"
export CLOUDFLARE_ACCOUNT_ID="$CF_ACCOUNT"
mkdir -p /tmp/hamafza-site
cp "$DIR"/index.html "$DIR"/knowledge.html "$DIR"/admin.html "$DIR"/robots.txt /tmp/hamafza-site/
./node_modules/.bin/wrangler pages deploy /tmp/hamafza-site --project-name hamafza --branch main --commit-dirty=true 2>&1 | tail -5

echo "=== 5) attach custom domain businesslink.ir ==="
DOM=$(curl -s "${AUTH[@]}" -X POST "$API/accounts/$CF_ACCOUNT/pages/projects/hamafza/domains" -d '{"name":"businesslink.ir"}')
echo "$DOM" | $J || true
DOM2=$(curl -s "${AUTH[@]}" -X POST "$API/accounts/$CF_ACCOUNT/pages/projects/hamafza/domains" -d '{"name":"www.businesslink.ir"}')
echo "$DOM2" | $J || true

echo "=== 6) DNS records (if zone is in this account) ==="
if [ -n "$ZONE_ID" ]; then
  for R in 'businesslink.ir' 'www.businesslink.ir'; do
    REC=$(curl -s "${AUTH[@]}" -X POST "$API/zones/$ZONE_ID/dns_records" \
      -d "{\"type\":\"CNAME\",\"name\":\"$R\",\"content\":\"hamafza.pages.dev\",\"proxied\":true}")
    echo "$REC" | $J || true
  done
fi

echo "=== 7) verify live site ==="
sleep 10
echo -n "hamafza.pages.dev -> HTTP "; curl -s -o /dev/null -w "%{http_code}\n" "https://hamafza.pages.dev/"
echo -n "admin gate -> HTTP "; curl -s -o /dev/null -w "%{http_code}\n" "https://hamafza.pages.dev/admin.html"
echo "=== domain status ==="
curl -s "${AUTH[@]}" "$API/accounts/$CF_ACCOUNT/pages/projects/hamafza/domains" | $J || true
