#!/usr/bin/env python3
"""Push BusinessLink repo to GitHub, create Release v1.0.0, set topics + Actions secrets."""
import json, os, subprocess, base64, urllib.request

T = os.environ['GH_TOKEN']
OWNER, REPO = 'BusinessLinkIR', 'BusinessLink'
API = f'https://api.github.com/repos/{OWNER}/{REPO}'
H = {'Authorization': 'Bearer ' + T, 'Accept': 'application/vnd.github+json', 'User-Agent': 'hamafza'}

def call(method, path, data=None, base=API):
    req = urllib.request.Request(base + path, method=method,
        headers={**H, 'Content-Type': 'application/json'},
        data=json.dumps(data).encode() if data else None)
    try:
        return json.load(urllib.request.urlopen(req))
    except urllib.error.HTTPError as e:
        print('ERR', method, path, e.code, json.load(e))
        return {}

# 1) commit README update
os.chdir('/home/z/my-project/github-repo')
subprocess.run(['git', 'add', 'README.md'])
c = subprocess.run(['git', 'commit', '-q', '-m', 'docs: README رسمی با گرافیک کامل — بنر، badges، جدول امکانات، نقشهٔ راه'])
print('readme commit:', 'created' if c.returncode == 0 else 'already committed')

# 2) push main + tags
env = dict(os.environ)
url = f'https://x-access-token:{T}@github.com/{OWNER}/{REPO}.git'
r = subprocess.run(['git', 'push', '--tags', url, 'main:main'], capture_output=True, text=True)
print('push:', 'OK' if r.returncode == 0 else r.stderr[-800:])
print('branches/commits pushed')

# 3) Release v1.0.0
rel = call('POST', '/releases', {
    'tag_name': 'v1.0.0',
    'name': 'v1.0.0 — اولین انتشار عمومی هم‌افزا',
    'body': '''## 🚀 اولین انتشار عمومی هم‌افزا (HamAfza) — BusinessLink.ir

### شامل:
- **سایت دوزبانه (fa/en)** با دو تم تیره/روشن — بدون build، بدون وابستگی
- **پایگاه دانش:** اولین مقالهٔ سری هفتگی توسعهٔ کسب‌وکار B2B به قلم [امیر متفکر](https://amirmotefaker.ir)
- **پنل CRM ادمین** با هش SHA-256 محلی
- **لوگوی فلت اختصاصی** (SVG وکتور + PNG) — رینگ دو‌رنگ با الماس مرکزی
- **SEO کامل:** Schema.org JSON-LD (Organization، WebSite، FAQPage، Article، BreadcrumbList، Person) + Open Graph + Twitter Cards + sitemap
- **GEO:** llms.txt + robots.txt باز برای ۱۶+ ربات هوش مصنوعی

### استقرار:
- میزبانی: Cloudflare Pages (پهنای‌باند نامحدود، SSL خودکار)
- دامنهٔ رسمی: [businesslink.ir](https://businesslink.ir)

**ساخته شده با ❤️ برای ایران توسط [امیر متفکر](https://amirmotefaker.ir)**''',
    'draft': False, 'prerelease': False})
print('release:', rel.get('html_url', 'FAILED'))

# 4) topics
call('PUT', '/topics', {'names': ['hamafza', 'businesslink', 'business-development', 'b2b',
     'iran', 'networking', 'sme', 'cloudflare-pages', 'static-site', 'schema-org',
     'seo', 'geo', 'persian', 'rtl']})
print('topics set')

# 5) Actions secrets (encrypt with libsodium sealed box via PyNaCl)
try:
    import nacl.public, nacl.encoding
    info = call('GET', '/actions/secrets/public-key')
    if info.get('key'):
        from nacl import public
        pk = public.PublicKey(info['key'].encode(), nacl.encoding.Base64Encoder())
        sealed = public.SealedBox(pk)
        for k, v in [('CLOUDFLARE_API_TOKEN', os.environ.get('CF_TOKEN', '')),
                     ('CLOUDFLARE_ACCOUNT_ID', '30d821e10d31d5a0b4b4cb517c524843')]:
            if v:
                enc = base64.b64encode(sealed.encrypt(v.encode())).decode()
                r = call('PUT', f'/actions/secrets/{k}', {'encrypted_value': enc, 'key_id': info['key_id']})
                print('secret', k, '->', 'set' if not r.get('message') else r)
    else:
        print('no public key for secrets')
except ImportError:
    print('PyNaCl missing — secrets skipped')
