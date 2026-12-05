import json, os, urllib.request
T=os.environ['GH_TOKEN']; B='https://api.github.com/repos/BusinessLinkIR/BusinessLink'
H={'Authorization':'Bearer '+T,'Accept':'application/vnd.github+json','User-Agent':'hamafza','Content-Type':'application/json'}
def call(m,p,d=None):
    r=urllib.request.Request(B+p,method=m,headers=H,data=json.dumps(d).encode() if d else None)
    try:
        with urllib.request.urlopen(r) as x: return json.load(x) if x.status!=204 else {}
    except urllib.error.HTTPError as e: return {'err':e.code,'msg':e.read().decode()[:200]}

body = """## نسخهٔ ۲.۱

- **رنگ برند جدید #85ced1** در کل سایت و لوگو + لوگوی BL ساده‌تر و حرفه‌ای‌تر (tile teal + BL سرمه‌ای)
- **دو صفحهٔ جدید**: [بیزینس پلن](https://businesslink.ir/business) — پیچ دک آنلاین کامل سرمایه‌گذاری با اعداد سه‌ساله و تخصیص سرمایه · [مارکتینگ پلن](https://businesslink.ir/marketing) + دانلود سند Word/PDF
- **CRM نسخهٔ ۲**: داشبورد KPI + قیف، پایپ‌لاین ۵ مرحله‌ای فرصت‌ها، دفتر ارجاع‌ها، رویدادها با RSVP، اکسپورت CSV/JSON، مهاجرت خودکار دادهٔ نسخهٔ قبل
- **رفع کامل باگ سوییچ fa/en**: همهٔ منوها، فوتر، آمارها و حتی اعداد فارسی → انگلیسی؛ تست‌شده در مرورگر واقعی

**ساخته شده با ❤️ برای ایران توسط [امیر متفکر](https://amirmotefaker.ir)**"""
r=call('POST','/releases',{'tag_name':'v2.1.0','name':'v2.1.0 — رنگ برند جدید، بیزینس پلن، CRM نسخهٔ ۲، سوییچ دوزبانه','body':body,'draft':False,'prerelease':False})
print('release:',r.get('html_url',r))
