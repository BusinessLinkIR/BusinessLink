#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Create v2.7 and v2.8 releases on BusinessLinkIR/BusinessLink."""
import json, sys, urllib.request
from pathlib import Path

GH_TOKEN = sys.argv[1].strip()
API = 'https://api.github.com/repos/BusinessLinkIR/BusinessLink'
H = {'Authorization': f'token {GH_TOKEN}', 'Accept': 'application/vnd.github+json',
     'Content-Type': 'application/json'}

def req(path, data=None, method='POST'):
    r = urllib.request.Request(API + path, method=method,
        data=json.dumps(data).encode() if data else None, headers=H)
    with urllib.request.urlopen(r) as res:
        return json.loads(res.read() or b'{}')

SHAS = {'v2.7.0': 'aadc901', 'v2.8.0': '5390022'}  # commit prefixes; resolved below
import subprocess
for tag, prefix in SHAS.items():
    full = subprocess.check_output(['git', 'rev-parse', prefix], text=True).strip()[:10]
    SHAS[tag] = full

V27 = """## نسخهٔ ۲٫۷ — ویدئوی معرفی جدید و بهبودهای بصری

### ⭐ ویژگی‌های اصلی
- **ویدئوی معرفی جدید (۳۰ ثانیه)**: متن فارسی RTL خوانا روی ویدئو، تصاویر اختصاصی تولیدشده، موسیقی متن — جایگزین ویدئوی قبلی
- **هیرو تمام‌صفحه در همهٔ صفحات**: صفحهٔ هر بخش با تصویر هیرو بزرگ و لودینگ تدریجی باز می‌شود
- **واترمارک BusinessLink.ir روی همهٔ تصاویر**: تمام تصاویر سایت تولید خودمان است و واترمارک دارد
- **حذف کامل خط تیره از متن‌های فارسی**: به‌جای «—» در متن فارسی، «،» استفاده شد؛ در متن انگلیسی خط تیره باقی است
- **فارسی‌سازی آمارها**: همهٔ اعداد بخش آمار فارسی شدند

### 🛠 زیرساخت
- اسکریپت واترمارک (watermark.py) به خط تولید اضافه شد
- بازبینی بصری صفحه‌به‌صفحه با اسکرین‌شات انجام شد
"""

V28 = """## نسخهٔ ۲٫۸ — بوم مدل کسب‌وکار، بیزینس پلن نهایی ۸ گامی و انتشار مقالهٔ ۰۲

### 🎨 صفحهٔ جدید: بوم مدل کسب‌وکار (canvas.html)
- بوم گرافیکی ۹ بلوکی (Business Model Canvas) با چیدمان کلاسیک ۵ ستونه RTL
- هر بلوک با رنگ، آیکون، شماره و انیمیشن هاور اختصاصی
- منوی جدید «بوم مدل کسب‌وکار» در بخش منابع + ورود به sitemap
- تصویر هیرو اختصاصی تولیدشده با واترمارک BusinessLink.ir
- دوزبانهٔ کامل (fa/en) و ریسپانسیو (موبایل تک‌ستونه)

### 📊 بازنویسی بیزینس پلن طبق نسخهٔ نهایی (۸ گام)
1. **گام ۱ — خلاصهٔ اجرایی**: موتور تطبیق و پیگیری، نه رویداد (جدید)
2. **گام ۲ — تناسب مسئله و راه‌حل (PSF)**
3. **گام ۳ — تحلیل بازار و رقبا**: ردیف‌های دقیق بی‌ان‌آی، کافه ارتباط، استارتاپ استیم + USP
4. **گام ۴ — PMF**: آزمون شون الیس ≥۴۰٪، نگهداشت ≥۷۰٪، ۱۰ قرارداد مستند، اثبات success fee
5. **گام ۵ — استراتژی ورود به بازار**: قیف چهارمرحله‌ای + موتور ارجاع با پاداش (جدید)
6. **گام ۶ — برنامهٔ عملیاتی**: جلسهٔ ۹۰ دقیقه‌ای، تیم همیار (۱ الگوریتم + ۱ نیروی انسانی)، پیگیری CRM (جدید)
7. **گام ۷ — مدل مالی**: اشتراک سه‌سطح (شروع/رشد/پیشرو)، success fee ۱ تا ۳٪، اسپانسری، مشاوره + ساختار هزینه
8. **گام ۸ — مدیریت ریسک**: سه ریسک/سه پاسخ مشخص (جدید)
- بلاک پیتچ با جملهٔ آغازین رسمی + لینک مستقیم به بوم مدل کسب‌وکار

### 📰 انتشار مقالهٔ ۰۲
- «اقتصاد ارجاع» — شنبه ۱۴ آذر ۰۸:۰۰ تهران، طبق تقویم انتشار خودکار
- رفع باگ کرش مقالات زمان‌بندی‌شده در build_site (فیلد body رشته‌ای)

### 🌐 خلوص زبان دوطرفه (ممیزی خودکار)
- **صفحات فارسی: صفر کلمه و عدد لاتین** — ۲۱ مورد مخفی پیدا و رفع شد (FAQ صفحهٔ اصلی، امتیاز تحریریه، برچسب‌های نمودار بودجه، کپشن SVG)
- **حالت انگلیسی: صفر کلمهٔ فارسی** — ممیزی دوطرفهٔ جدید به خط تولید اضافه شد

### ⚙️ زیرساخت CI
- workflow دیپلوی خودکار Cloudflare Pages (push → deploy) بازسازی شد
- workflow انتشار زمان‌بندی‌شدهٔ مقالات (شنبه/دوشنبه/چهارشنبه ۰۸:۰۵ تهران): cron چهار روزانه + commit خودکار + دیپلوی زنجیره‌ای
- همگام‌سازی کامل پوشهٔ generator با نسخهٔ v2.8 + سازگاری build_site با محیط CI
"""

for tag, sha, notes in [('v2.7.0', SHAS['v2.7.0'], V27), ('v2.8.0', SHAS['v2.8.0'], V28)]:
    rel = req('/releases', {
        'tag_name': tag,
        'target_commitish': sha,
        'name': f'HamAfza / BusinessLink {tag}',
        'body': notes,
        'draft': False, 'prerelease': False,
    })
    print(tag, '->', rel.get('html_url', rel.get('message')))
