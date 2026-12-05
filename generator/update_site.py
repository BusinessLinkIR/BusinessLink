#!/usr/bin/env python3
"""HamAfza site update: new logo, author byline/link, footer credit, SEO+GEO head, JSON-LD."""
import re, os, json

D = '/home/z/my-project/download'
SITE = 'https://businesslink.ir'
AUTHOR_URL = 'https://amirmotefaker.ir'
RED = '#E5484D'

NEW_MARK = '''<svg width="{w}" height="{w}" viewBox="0 0 64 64" aria-hidden="true"><path d="M29 13 A19 19 0 1 0 29 51" fill="none" stroke="#fff" stroke-width="8.5" stroke-linecap="round"/><path d="M35 13 A19 19 0 1 1 35 51" fill="none" stroke="#fff" stroke-width="8.5" stroke-linecap="round"/><path d="M32 21.5 L38.5 32 L32 42.5 L25.5 32 Z" fill="#fff"/></svg>'''

OLD_MARK_RE = re.compile(
    r'<svg width="(?P<w>\d+)" height="\d+" viewBox="0 0 24 24" fill="none">\s*'
    r'<circle cx="5" cy="12" r="2\.4" fill="#04121C"/><circle cx="19" cy="6" r="2\.4" fill="#04121C"/>'
    r'<circle cx="19" cy="18" r="2\.4" fill="#04121C"/>\s*'
    r'<path d="M7 11 16\.8 6\.7M7 13 16\.8 17\.3" stroke="#04121C" stroke-width="1\.8"/>\s*</svg>')

AUTHOR_CSS = '''
/* ---------- author / credit ---------- */
.author-link{color:RED;text-decoration:none;border-bottom:1.5px solid rgba(229,72,77,.45);font-weight:800;transition:border-color .2s}
.author-link:hover{border-bottom-color:RED}
.credit{color:var(--dim);font-size:.8rem}
.credit .heart{color:#E5484D}
'''.replace('RED', RED)

FAVICON_HEAD = '''<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="icon" href="/favicon-32.png" sizes="32x32" type="image/png">
<link rel="icon" href="/favicon-16.png" sizes="16x16" type="image/png">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<meta name="theme-color" content="#070B14">
'''

OG_BLOCK = '''<meta name="robots" content="index, follow, max-image-preview:large, max-snippet:-1, max-video-preview:-1">
<meta name="author" content="امیر متفکر">
<meta name="geo.region" content="IR">
<link rel="canonical" href="{site}{path}">
<link rel="manifest" href="/manifest.json">
<meta property="og:site_name" content="هم‌افزا | HamAfza">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{site}{path}">
<meta property="og:image" content="{site}/og-image.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="لوگوی هم‌افزا — شبکهٔ توسعهٔ کسب‌وکار ایران">
<meta property="og:locale" content="fa_IR">
<meta property="og:locale:alternate" content="en_US">
<meta property="og:type" content="{ogtype}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{title}">
<meta name="twitter:description" content="{desc}">
<meta name="twitter:image" content="{site}/og-image.png">
'''

def load(fn):
    with open(os.path.join(D, fn), encoding='utf-8') as f: return f.read()

def save(fn, s):
    with open(os.path.join(D, fn), 'w', encoding='utf-8') as f: f.write(s)

def replace_once(s, old, new, label, fn):
    n = s.count(old)
    assert n == 1, f'{fn}: {label} found {n} times (need exactly 1)'
    return s.replace(old, new)

# ================= index.html =================
idx = load('index.html')
idx, n1 = OLD_MARK_RE.subn(lambda m: NEW_MARK.format(w=m.group('w')), idx)
print('index: replaced', n1, 'old logo marks')

idx = replace_once(idx,
    '<meta name="description" content="هم‌افزا (HamAfza) اولین شبکه تخصصی توسعه کسب‌وکار ایران: جامعه حرفه‌ای اعتبارسنجی‌شده، مرکز فرصت‌های B2B و خدمات تطبیق و معرفی هدفمند انسانی برای SMEها。">'
    if '。' in idx else
    '<meta name="description" content="هم‌افزا (HamAfza) اولین شبکه تخصصی توسعه کسب‌وکار ایران: جامعه حرفه‌ای اعتبارسنجی‌شده، مرکز فرصت‌های B2B و خدمات تطبیق و معرفی هدفمند انسانی برای SMEها.">',
    '<meta name="description" content="هم‌افزا (HamAfza) اولین شبکه تخصصی توسعه کسب‌وکار ایران: جامعه حرفه‌ای اعتبارسنجی‌شده، مرکز فرصت‌های B2B و خدمات تطبیق و معرفی هدفمند انسانی برای SMEها.">\n'
    + FAVICON_HEAD
    + OG_BLOCK.format(site=SITE, path='/', ogtype='website',
        title='هم‌افزا | شبکه توسعه کسب‌وکار ایران — BusinessLink.ir',
        desc='هم‌افزا (HamAfza) اولین شبکه تخصصی توسعه کسب‌وکار ایران: جامعه حرفه‌ای اعتبارسنجی‌شده، مرکز فرصت‌های B2B و خدمات تطبیق و معرفی هدفمند انسانی برای SMEها.'),
    'index head block', 'index.html')

IDX_JSONLD = '''<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@graph": [
    {
      "@type": "Organization",
      "@id": "https://businesslink.ir/#org",
      "name": "هم‌افزا (HAMAFZA)",
      "alternateName": ["HamAfza", "BusinessLink.ir", "هم‌افزا"],
      "url": "https://businesslink.ir/",
      "logo": "https://businesslink.ir/logo/logo-mark-512.png",
      "image": "https://businesslink.ir/og-image.png",
      "description": "شبکهٔ تخصصی توسعهٔ کسب‌وکار ایران: جامعهٔ حرفه‌ای اعتبارسنجی‌شده، مرکز فرصت‌های B2B و خدمات تطبیق و معرفی هدفمند انسانی برای کسب‌وکارهای کوچک و متوسط.",
      "foundingLocation": {"@type": "Place", "address": {"@type": "PostalAddress", "addressCountry": "IR"}},
      "founder": {"@id": "https://amirmotefaker.ir/#person"},
      "contactPoint": {
        "@type": "ContactPoint",
        "telephone": "+98-912-789-3644",
        "contactType": "customer service",
        "availableLanguage": ["fa", "en"]
      },
      "sameAs": ["https://t.me/AmirMotefaker", "https://amirmotefaker.ir"]
    },
    {
      "@type": "WebSite",
      "@id": "https://businesslink.ir/#website",
      "url": "https://businesslink.ir/",
      "name": "هم‌افزا | شبکه توسعه کسب‌وکار ایران",
      "alternateName": "HamAfza — BusinessLink.ir",
      "inLanguage": ["fa-IR", "en"],
      "publisher": {"@id": "https://businesslink.ir/#org"}
    },
    {
      "@type": "FAQPage",
      "@id": "https://businesslink.ir/#faq",
      "mainEntity": [
        {"@type": "Question", "name": "چرا برای چیزی که در گروه‌های تلگرامی رایگان است، پرداخت کنم؟", "acceptedAnswer": {"@type": "Answer", "text": "گروه‌های تلگرامی رایگان اما بدون ساختار، پر از نویز تبلیغاتی و بدون پیگیری نتیجه‌اند. در هم‌افزا، اعضا اعتبارسنجی می‌شوند، فرصت‌ها ساختارمند ثبت می‌شوند، تطبیق توسط تیم متخصص انجام می‌شود و هر معرفی تا رسیدن به نتیجه پیگیری می‌شود. شما هزینهٔ «نتیجه» را می‌دهید، نه هزینهٔ «عضویت در یک گروه دیگر»."}},
        {"@type": "Question", "name": "اعضای هم‌افزا چگونه اعتبارسنجی می‌شوند؟", "acceptedAnswer": {"@type": "Answer", "text": "در نسل اول، عضویت فقط از مسیر دعوت شخصی و شبکهٔ حرفه‌ای موجود انجام می‌شود — نه ثبت‌نام باز. از ماه ششم به بعد، سیستم اعتبارسنجی رسمی (تطابق پروانهٔ کسب، هویت صاحبان، سابقهٔ فعالیت) فعال می‌شود تا کیفیت شبکه حفظ بماند."}},
        {"@type": "Question", "name": "مدل درآمدی هم‌افزا چگونه کار می‌کند؟", "acceptedAnswer": {"@type": "Answer", "text": "در ۱۲ ماه اول، تمرکز روی خدمات تطبیق و معرفی هدفمند بر پایهٔ قرارداد پروژه‌ای یا موفقیت‌محور است — چون سریع‌ترین ارزش قابل اثبات را دارد. اشتراک حرفه‌ای از ماه ششم، با اثبات ارزش از طریق نمونه‌های موفق واقعی، فعال می‌شود. در فاز پایلوت، خدمات تطبیق برای اعضای مؤسس رایگان است."}},
        {"@type": "Question", "name": "چه زمانی باید اولین نتیجهٔ واقعی را ببینم؟", "acceptedAnswer": {"@type": "Answer", "text": "هدف اعلام‌شدهٔ MVP ما روشن است: تولید اولین معرفی هدفمند منجر به قرارداد تجاری واقعی، در کمتر از ۶۰ روز پس از راه‌اندازی. اگر در پایلوت ۹۰ روزه این اتفاق نیفتد، مدل بازنگری می‌شود — نه اینکه بی‌تفاوت ادامه یابد."}},
        {"@type": "Question", "name": "آیا اطلاعات کسب‌وکار من محفوظ می‌ماند؟", "acceptedAnswer": {"@type": "Answer", "text": "بله. فرصت‌ها فقط با رضایت هر دو طرف به طرف مقابل معرفی می‌شوند؛ هیچ فرصتی بدون اجازهٔ شما منتشر نمی‌شود. سیاست حریم خصوصی و قوانین پلتفرم از روز اول با نظر مشاور حقوقی تدوین شده است."}},
        {"@type": "Question", "name": "شرط عضویت در نسل اول چیست؟", "acceptedAnswer": {"@type": "Answer", "text": "ظرفیت نسل اول ۱۰۰ عضو مؤسس است و اولویت با کسب‌وکارهای B2B خدماتی ۱۰ تا ۵۰ نفره در تهران، اصفهان و فارس است. اعضای نسل اول از خدمات تطبیق رایگان در ماه‌های ۱ تا ۳ بهره می‌برند و در شکل‌گیری فرهنگ و استانداردهای شبکه نقش مستقیم دارند."}}
      ]
    }
  ]
}
</script>'''
idx = replace_once(idx, '</head>', IDX_JSONLD + '\n</head>', 'index json-ld', 'index.html')
idx = replace_once(idx, '</style>', AUTHOR_CSS + '</style>', 'index author css', 'index.html')
idx = replace_once(idx,
    '<span data-en="Official domain: BusinessLink.ir">دامنهٔ رسمی: BusinessLink.ir</span>',
    '<span data-en="Official domain: BusinessLink.ir">دامنهٔ رسمی: BusinessLink.ir</span>\n      <span class="credit">ساخته شده با <span class="heart">❤️</span> برای ایران توسط <a class="author-link" href="https://amirmotefaker.ir" target="_blank" rel="noopener">امیر متفکر</a></span>',
    'index footer credit', 'index.html')
save('index.html', idx)
print('index.html updated OK')

# ================= knowledge.html =================
kn = load('knowledge.html')
kn, n2 = OLD_MARK_RE.subn(lambda m: NEW_MARK.format(w=m.group('w')), kn)
print('knowledge: replaced', n2, 'old logo marks')

kn = replace_once(kn,
    '<meta name="description" content="مقالات هفتگی هم‌افزا دربارهٔ توسعهٔ کسب‌وکار، شبکه‌سازی B2B و رشد فروش در بازار ایران.">',
    '<meta name="description" content="مقالات هفتگی هم‌افزا دربارهٔ توسعهٔ کسب‌وکار، شبکه‌سازی B2B و رشد فروش در بازار ایران.">\n'
    + FAVICON_HEAD
    + OG_BLOCK.format(site=SITE, path='/knowledge.html', ogtype='article',
        title='پایگاه دانش هم‌افزا — توسعهٔ کسب‌وکار و شبکه‌سازی B2B',
        desc='مقالات هفتگی هم‌افزا دربارهٔ توسعهٔ کسب‌وکار، شبکه‌سازی B2B و رشد فروش در بازار ایران؛ نوشتهٔ امیر متفکر.'),
    'knowledge head block', 'knowledge.html')

KN_JSONLD = '''<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@graph": [
    {
      "@type": "Article",
      "@id": "https://businesslink.ir/knowledge.html#article",
      "headline": "چرا در بازار B2B ایران مشتری خوب پیدا نمی‌شود؟ راهنمای عملی شبکه‌سازی ساختارمند برای SMEها",
      "description": "تحلیل هزینهٔ پنهان جست‌وجوی فرصت در بازار B2B ایران و راهنمای عملی تبدیل معرفی‌های شانسی به یک فرایند ساختارمند؛ اولین مقاله از سری هفتگی پایگاه دانش هم‌افزا.",
      "image": "https://businesslink.ir/og-image.png",
      "inLanguage": "fa-IR",
      "datePublished": "2026-11-22",
      "dateModified": "2026-12-02",
      "author": {"@id": "https://amirmotefaker.ir/#person"},
      "publisher": {"@id": "https://businesslink.ir/#org"},
      "isPartOf": {"@id": "https://businesslink.ir/#website"},
      "mainEntityOfPage": "https://businesslink.ir/knowledge.html"
    },
    {
      "@type": "BreadcrumbList",
      "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "هم‌افزا", "item": "https://businesslink.ir/"},
        {"@type": "ListItem", "position": 2, "name": "پایگاه دانش", "item": "https://businesslink.ir/knowledge.html"}
      ]
    }
  ]
}
</script>
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Person",
  "@id": "https://amirmotefaker.ir/#person",
  "name": "امیر متفکر",
  "url": "https://amirmotefaker.ir",
  "sameAs": ["https://t.me/AmirMotefaker"],
  "jobTitle": "بنیان‌گذار هم‌افزا (BusinessLink.ir)",
  "knowsLanguage": ["fa", "en"]
}
</script>'''
kn = replace_once(kn, '</head>', KN_JSONLD + '\n</head>', 'knowledge json-ld', 'knowledge.html')

kn = replace_once(kn, '<span>✍️ <b>تیم هم‌افزا</b></span>',
    '<span>✍️ <b><a class="author-link" href="https://amirmotefaker.ir" target="_blank" rel="noopener">امیر متفکر</a></b></span>',
    'knowledge byline', 'knowledge.html')

AUTHOR_BOX_CSS = '''
/* ---------- author box ---------- */
.author-box{display:flex;gap:16px;align-items:flex-start;border:1px solid var(--line);border-radius:14px;background:rgba(45,212,168,.05);padding:18px 20px;margin-top:30px}
.ab-avatar{width:52px;height:52px;flex:none;border-radius:14px;background:linear-gradient(135deg,#2DD4A8,#4FA8F8,#8B7CF8);display:grid;place-items:center;font-weight:900;font-size:1.2rem;color:#04121C}
.ab-name{font-weight:800;margin-bottom:6px}
.author-box p{margin:0;font-size:.9rem;color:var(--muted);text-align:justify}
'''
kn = replace_once(kn, '</style>', AUTHOR_BOX_CSS + AUTHOR_CSS + '</style>', 'knowledge author css', 'knowledge.html')

kn = replace_once(kn, '</article>', '''
<div class="author-box">
  <div class="ab-avatar">ام</div>
  <div>
    <div class="ab-name">نوشته از <a class="author-link" href="https://amirmotefaker.ir" target="_blank" rel="noopener">امیر متفکر</a></div>
    <p>بنیان‌گذار هم‌افزا و شبکهٔ BusinessLink.ir؛ فعال حوزهٔ توسعهٔ کسب‌وکار B2B و شبکه‌سازی ساختارمند. این نوشته بخشی از سری هفتگی پایگاه دانش هم‌افزاست. ارتباط مستقیم: <a class="author-link" href="https://amirmotefaker.ir" target="_blank" rel="noopener">amirmotefaker.ir</a></p>
  </div>
</div>
</article>''', 'knowledge author box', 'knowledge.html')

kn = replace_once(kn, '<span>دامنهٔ رسمی: BusinessLink.ir</span>',
    '<span>دامنهٔ رسمی: BusinessLink.ir</span>\n    <span class="credit">ساخته شده با <span class="heart">❤️</span> برای ایران توسط <a class="author-link" href="https://amirmotefaker.ir" target="_blank" rel="noopener">امیر متفکر</a></span>',
    'knowledge footer credit', 'knowledge.html')
save('knowledge.html', kn)
print('knowledge.html updated OK')

# ================= admin.html =================
ad = load('admin.html')
ad, n3 = OLD_MARK_RE.subn(lambda m: NEW_MARK.format(w=m.group('w')), ad)
print('admin: replaced', n3, 'old logo marks')
ad = replace_once(ad, '<title>پنل مدیریت هم‌افزا — CRM</title>',
    '<title>پنل مدیریت هم‌افزا — CRM</title>\n'
    + FAVICON_HEAD
    + '<meta name="robots" content="noindex, nofollow">\n',
    'admin head block', 'admin.html')
save('admin.html', ad)
print('admin.html updated OK')

# ================= verify JSON-LD parses =================
for fn in ['index.html', 'knowledge.html']:
    s = load(fn)
    for i, m in enumerate(re.finditer(r'<script type="application/ld\+json">(.*?)</script>', s, re.S)):
        json.loads(m.group(1))
    print(fn, 'JSON-LD blocks parse OK')

print('\nauthor mentions:', {fn: load(fn).count('امیر متفکر') for fn in ['index.html','knowledge.html','admin.html']})
print('author-link count:', {fn: load(fn).count('class="author-link"') for fn in ['index.html','knowledge.html','admin.html']})
