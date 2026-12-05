#!/usr/bin/env python3
"""Sync v2 multi-page site to GitHub repo + Release v2.0.0."""
import os, subprocess, json, urllib.request

T = os.environ.get('GH_TOKEN', '')
OWNER, REPO = 'BusinessLinkIR', 'BusinessLink'
R = '/home/z/my-project/github-repo'
D = '/home/z/my-project/download'

def call(method, path, data=None, base=None):
    req = urllib.request.Request((base or f'https://api.github.com/repos/{OWNER}/{REPO}') + path, method=method,
        headers={'Authorization': 'Bearer ' + T, 'Accept': 'application/vnd.github+json', 'User-Agent': 'hamafza',
                 'Content-Type': 'application/json'},
        data=json.dumps(data).encode() if data else None)
    try:
        with urllib.request.urlopen(req) as r:
            return json.load(r) if r.status != 204 else {}
    except urllib.error.HTTPError as e:
        return {'err': e.code, 'msg': e.read().decode()[:200]}

# verify token
me = call('GET', '', base='https://api.github.com/user') if T else {'err': 'no token'}
print('token:', me.get('login', me))

# copy new site files
os.system(f'cp {D}/*.html {D}/robots.txt {D}/sitemap.xml {D}/llms.txt {D}/manifest.json {D}/favicon.svg '
          f'{D}/favicon-16.png {D}/favicon-32.png {D}/favicon-192.png {D}/apple-touch-icon.png {D}/og-image.png {R}/')
os.system(f'mkdir -p {R}/assets && cp {D}/assets/* {R}/assets/')
os.system(f'cp {D}/logo/* {R}/logo/')

# README structure update
readme_path = f'{R}/README.md'
readme = open(readme_path, encoding='utf-8').read()
old_struct_start = readme.find('```text')
old_struct_end = readme.find('```', old_struct_start + 10) + 3
new_struct = '''```text
├── index.html            # صفحهٔ اصلی — دو زبانه (fa/en)، دو تم (تیره/روشن)
├── why.html              # چرا هم‌افزا — مقایسهٔ شفاف با تلگرام/لینکدین/رویداد/کافه ارتباط
├── features.html         # ۱۰ امکان: مرکز فرصت، تطبیق انسانی، جلسات ارجاع، GAINS و…
├── events.html           # رویدادها، نشست‌های تخصصی صنایع و گفتگوهای تخصصی
├── knowledge.html        # پایگاه دانش — سری مقالات هفتگی B2B
├── article-1.html        # مقالهٔ هفتهٔ اول (نویسنده: امیر متفکر)
├── join.html             # سطوح عضویت: مؤسس / حرفه‌ای / سازمانی
├── about.html            # چشم‌انداز، ارزش‌ها و بنیان‌گذار
├── contact.html          # تماس + فرم درخواست عضویت
├── admin.html            # پنل CRM ادمین (رمز SHA-256 محلی — عمومی نیست)
├── 404.html              # صفحهٔ خطا
├── assets/               # style.css + app.js (تم، زبان، ریویل)
├── robots.txt            # دوستانه با جست‌وجوگرها و ۱۵+ ربات هوش مصنوعی (GEO)
├── sitemap.xml           # ۹ URL
├── llms.txt              # راهنمای مدل‌های زبانی
├── manifest.json         # PWA-lite
├── favicon.* / og-image.png  # آیکون‌ها و تصویر اشتراک‌گذاری
├── logo/                 # بستهٔ لوگوی BL مونوگرام (SVG وکتور + PNG)
└── scripts/              # تولید لوگو (HarfBuzz) و استقرار
```'''
readme = readme[:old_struct_start] + new_struct + readme[old_struct_end:]
open(readme_path, 'w', encoding='utf-8').write(readme)

os.chdir(R)
subprocess.run(['git', 'add', '-A'])
c = subprocess.run(['git', 'commit', '-q', '-m',
  'feat: نسخهٔ ۲ — سایت چندصفحه‌ای دوزبانه: ۹ صفحهٔ اختصاصی منو، لوگوی BL مونوگرام، رویدادها و نشست‌های تخصصی، چرا هم‌افزا با مقایسهٔ رقبا، sitemap جدید، CSS/JS مشترک'])
print('commit:', 'created' if c.returncode == 0 else 'nothing new')

if me.get('login'):
    url = f'https://x-access-token:{T}@github.com/{OWNER}/{REPO}.git'
    r = subprocess.run(['git', 'push', url, 'main:main'], capture_output=True, text=True)
    print('push:', 'OK' if r.returncode == 0 else r.stderr[-400:])
    # tag + push tag
    subprocess.run(['git', 'tag', '-f', '-a', 'v2.0.0', '-m', 'نسخهٔ ۲.۰ — سایت چندصفحه‌ای دوزبانه با لوگوی BL'])
    subprocess.run(['git', 'push', '-f', url, 'v2.0.0'], capture_output=True, text=True)
    rel = call('POST', '/releases', {
        'tag_name': 'v2.0.0', 'name': 'v2.0.0 — سایت چندصفحه‌ای دوزبانه + لوگوی BL',
        'body': '''## نسخهٔ ۲.۰ — بازطراحی کامل به یک سایت چندصفحه‌ای حرفه‌ای

- **۹ صفحهٔ اختصاصی دوزبانه (fa/en)**: خانه، چرا هم‌افزا، امکانات، رویدادها، پایگاه دانش، مقاله، عضویت، درباره، تماس + 404
- **لوگوی جدید BL مونوگرام**: ترکیب Business + Link با نوار اتصال فیروزه‌ای (SVG وکتور)
- **رویدادها و نشست‌ها**: ایونت ماهانه، نشست تخصصی صنایع، گفتگوی تخصصی، جلسهٔ هفتگی با دستور جلسهٔ ۶۰ دقیقه‌ای به سبک BNI
- **چرا هم‌افزا**: مقایسهٔ فیچربه‌فیچر با گروه‌های تلگرامی، لینکدین، رویدادهای حضوری و کافه ارتباط (Deal)
- **SEO + GEO**: JSON-LD در هر صفحه (FAQPage، BreadcrumbList)، sitemap با ۹ URL، robots دوستانه با ۱۵+ ربات AI، llms.txt
- **معماری**: CSS/JS مشترک، بدون build، دو تم تیره/روشن

**ساخته شده با ❤️ برای ایران توسط [امیر متفکر](https://amirmotefaker.ir)**''',
        'draft': False, 'prerelease': False})
    print('release:', rel.get('html_url', rel))
else:
    print('token invalid — repo synced locally only')
