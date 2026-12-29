<div align="center">

<img src="logo/logo-mark-512.png" width="130" alt="لوگوی هم‌افزا" />

# هم‌افزا | HamAfza

**سازمان شبکه‌سازی کسب‌وکار ایران — BusinessLink.ir**

از هر صنعت، یک نفر · فصل‌های هفتگی · موتور ارجاع با ردیابی واقعی · پایگاه دانش دوزبانه

[🌐 سایت لایو](https://businesslink.ir) · [📖 پایگاه دانش](https://businesslink.ir/knowledge.html) · [🛡 اعتبارسنجی](https://businesslink.ir/validation.html) · [🗺 صفر تا صد](https://businesslink.ir/zero-to-hundred.html) · [🚀 به‌روزرسانی‌ها](https://businesslink.ir/updates.html)

</div>

---

## هم‌افزا چیست؟ | What is HamAfza?

هم‌افزا یک **سازمان حرفه‌ای شبکه‌سازی B2B** برای بازار ایران است — نه یک گروه چت. اعضای اعتبارسنجی‌شده هر هفته در فصل‌های شهری با دستور جلسهٔ استاندارد جهانی جلسه می‌سازند، هر صنعت در هر فصل فقط **یک صندلی انحصاری** دارد و هر ارجاع در موتور ارجاع ثبت و تا قرارداد ردیابی می‌شود.

HamAfza is a professional **B2B networking organization** for the Iranian market — city chapters with exclusive industry seats, structured weekly meetings benchmarked on the world's largest referral network, and a referral engine that logs and tracks every referral to the contract. Software-first, bilingual (FA/EN), privacy by design.

**این ریپو «منبع حقیقت» است:** تولید محتوا، صفحات، مقالات، اپ assets و انتشار خودکار — همه از همین‌جا build می‌شود.

## 🚀 ویژگی‌های کلیدی سایت

| بخش | توضیح |
| --- | --- |
| 🏛 فصل‌های شهری | صندلی انحصاری صنعت، جلسهٔ ۶۰ دقیقه‌ای ساختارمند، دستور جلسهٔ استاندارد جهانی |
| ⚙️ موتور ارجاع | فرم ارجاع واجد شرایط ۳۰ ثانیه‌ای، ردیابی ۴ وضعیتی (ثبت→تماس→جلسه→قرارداد)، TYFCB و تراز فصل |
| 🧑‍💼 پورتال عضو | پروفایل GAINS، مسیر هفت‌گام ورود، چراغ فعالیت (سبز/زرد/قرمز)، PWA + نوتیفیکیشن |
| 🎓 آکادمی | مسیر چهار سطحی از مهمان تا اتصال‌گر ارشد + MSP |
| 🛡 اعتبارسنجی | پنج لایهٔ بررسی پیش از عضویت (فرم، مصاحبهٔ GAINS، حضور در جلسه، هیئت مؤسسین، تعهدنامهٔ کتبی) + اعتبارسنجی رسمی از ماه ششم + مکانیزم‌های مستمر پس از عضویت |
| 📖 پایگاه دانش | **۲۳ مقالهٔ جامع دوزبانه** — هر **شنبه، دوشنبه و چهارشنبه ساعت ۰۸:۰۰** یک مقاله؛ مخزن تا ۳ بهمن ۱۴۰۵ تقویم‌شده — انتشار کاملاً خودکار |
| 🗺 صفر تا صد | نقشهٔ کامل راه‌اندازی فصل + **۷ صفحهٔ اختصاصی گام‌ها** با چک‌لیست و FAQ |
| 🌍 رشد منطقه‌ای | برنامهٔ National Director — دوزبانه + نسخهٔ عربی و ترکی |
| 🌐 دوزبانه | toggle فارسی/انگلیسی روی همهٔ صفحات و مقالات + تبدیل خودکار اعداد |
| 📡 GEO/AIO | llms.txt و llms-full.txt، hreflang سه‌گانه، HowTo/FAQ/Event JSON-LD، sitemap پویا |

## 🏗 معماری و ساختار ریپو

```
github-repo/
├── generator/              ← موتور تولید سایت (Python، بدون وابستگی سنگین)
│   ├── build_site.py       ← نقطهٔ ورود: SITE_OUT=<dir> python generator/build_site.py
│   ├── site_lib.py         ← head/فوتر/هدر/CSS/app.js/JSON-LD + SITE_VER (بامپ با هر ریلیز!)
│   ├── articles_reg.py     ← رجیستری مقالات + تقویم انتشار (شنبه/دوشنبه/چهارشنبه ۰۸:۰۰ تهران)
│   ├── article_lib.py      ← قالب مقاله: hero، TL;DR، FAQ JSON-LD، امتیازدهی، بک‌لینک
│   ├── site_pages*.py      ← صفحات ایستا (about، regional، zero-to-hundred، گام‌های ۷گانه، updates و…)
│   ├── fa_text.py          ← پاک‌سازی متن فارسی + آدیت لاتین‌های خام
│   └── sw.js               ← Service Worker (PWA) — نسخهٔ CACHE باید با SITE_VER بامپ شود
├── assets/                 ← خروجی build (style.css، app.js، تصاویر واترمارک‌خورده)
├── logo/                   ← هویت بصری (mark رنگی + mark سفید برای دارک‌مود)
├── docs/                   ← بیزینس پلن و مارکتینگ پلن (دانلودی)
└── .github/workflows/      ← CI: انتشار خودکار مقالات + دیپلوی
```

**خروجی build** مستقیماً در ریشهٔ ریپو نوشته می‌شود و همان است که روی Cloudflare Pages سرو می‌شود.

## 📅 انتشار خودکار مقالات

- کادنس: **شنبه / دوشنبه / چهارشنبه — ۰۸:۰۰ تهران** (هر بار یک مقالهٔ جامع، کامل و مرتبط با هم‌افزا)
- `.github/workflows/publish.yml` روزانه ۰۴:۳۵ و ۰۶:۵۵ UTC اجرا می‌شود؛ ژنراتور خودش تصمیم می‌گیرد چه مقاله‌ای «سررسیده» است؛ خروجی به ریشهٔ ریپو sync و کامیت می‌شود (`auto: publish scheduled articles`) و این کامیت دیپلوی را فعال می‌کند.
- مقالات زمان‌بندی‌شده در سایت با برچسب ⏳ و تاریخ شمسی نمایش داده می‌شوند تا لحظهٔ انتشار.
- **مخزن را پر نگه دارید:** مقالات جدید را در `generator/site_pages2*.py` بنویسید و در `articles_reg.py` با تاریخ دقیق (datetime با tz تهران) ثبت کنید؛ اگر مخزن خالی شود، هیچ مقاله‌ای منتشر نمی‌شود.

## 🏷 انتشار خودکار Release

- `.github/workflows/release.yml`: با هر push تگ `v*` (مثل `v2.20.0`) یک **GitHub Release** با عنوان و یادداشت کامل ساخته می‌شود؛ متن یادداشت از `docs/RELEASE_NOTES-latest.md` خوانده می‌شود — قبل از تگ‌زدن، همین فایل را برای نسخهٔ جدید به‌روز کنید.
- اگر Release با همان تگ از قبل موجود باشد، یادداشت‌ها به‌روزشده (edit) می‌شوند.
- جریان کامل نسخه: بامپ `SITE_VER` → بامپ `CACHE` در sw.js → به‌روزرسانی `docs/RELEASE_NOTES-latest.md` → کامیت → تگ `v2.x.y` → push تگ → Release خودکار.

## 🔖 نسخه‌گذاری و کش — قانون طلایی

1. با هر تغییر در CSS/JS/PWA: در `generator/site_lib.py` مقدار `SITE_VER` را بامپ کن (`?v=` روی style.css و app.js و لوگوها می‌نشیند).
2. اگر فایل‌های precache در `generator/sw.js` تغییر می‌کنند، `var CACHE` را هم بامپ کن — وگرنه کاربرانِ بازگشتی نسخهٔ کهنه می‌گیرند.
3. کلاس‌های جدید را با نام‌های منحصربه‌فرد بساز (تجربهٔ ما: `.lg-c` قبلاً در CSS بود و تداخل ساخت!).

## 🧪 تست‌های پیش از پوش

```bash
# بیلد کامل (خروجی → ریشهٔ ریپو)
SITE_OUT=$PWD python3 generator/build_site.py

# آدیت‌ها
python3 scripts/latin_leak_check2.py $PWD   # لاتین‌های خام در متن فارسی
python3 scripts/site_audit.py $PWD          # لینک‌های شکسته، تصاویر، سئو
node --check assets/app.js                  # سینتکس JS
```

بعد از هر دیپلوی با مرورگر سربر: toggle زبان (EN باید همهٔ کارت‌های پایگاه دانش را نشان دهد)، فیلتر تگ، تم دارک/لایت و لوگوی هر دو تم.

## 🌐 دیپلوی

- **Cloudflare Pages** — پروژهٔ `hamafza`، برنچ `main`، دامنهٔ اختصاصی `businesslink.ir`.
- دیپلوی دستی: `npx wrangler pages deploy . --project-name=hamafza --branch=main`
- CI در `.github/workflows/deploy.yml` نیز روی هر پوش اجرا می‌شود (توکن در GitHub Secrets).

## 📈 تاریخچهٔ نسخه‌ها

تاریخچهٔ کامل و با تاریخ همهٔ تغییرات — از **۵ فروردین ۱۴۰۴** (تولد ایده) تا امروز — در صفحهٔ [به‌روزرسانی‌ها](https://businesslink.ir/updates.html) نگهداری می‌شود (دیتا: `generator/site_pages20.py` — برای افزودن نسخهٔ جدید، فقط یک dict به `RELEASES` اضافه کنید). یادداشت‌های نسخه‌های منتشرشده در [Releases گیت‌هاب](https://github.com/BusinessLinkIR/BusinessLink/releases) هم به‌صورت خودکار با هر تگ `v*` ثبت می‌شوند.

## 📜 هویت

- لوگوی رسمی: `logo/logo-mark-512.png` (روی زمینهٔ روشن) و `logo/logo-mark-white-512.png` (روی زمینهٔ تیره)
- کیت رسانه‌ای: [businesslink.ir/media.html](https://businesslink.ir/media.html)
- بنیان‌گذار: [امیر متفکر](https://amirmotefaker.ir)
- ساخته شده با ❤️ برای شبکه‌سازی ایران

<div align="center"><sub>© ۱۴۰۵ هم‌افزا — BusinessLink.ir · MIT برای کد، محتوا تمام‌حقوق‌محفوظ</sub></div>
