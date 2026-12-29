# هم‌افزا v2.20.0 — یادداشت انتشار (۸ دی ۱۴۰۵ / ۲۹ دسامبر ۲۰۲۶)

[BusinessLink.ir](https://businesslink.ir) · [پایگاه دانش](https://businesslink.ir/knowledge) · [به‌روزرسانی‌ها](https://businesslink.ir/updates) · [اعتبارسنجی](https://businesslink.ir/validation)

---

## ★ ویژگی‌های اصلی این نسخه

### ۱) پایگاه دانش: مخزن مقالات از ۱۵ به ۲۳ رسید
هشت مقالهٔ جامع جدید روی تقویم رسمی **شنبه / دوشنبه / چهارشنبه — ساعت ۰۸:۰۰ تهران** نشستند و به‌صورت خودکار منتشر می‌شوند:

| # | تاریخ | مقاله |
|---|---|---|
| ۱۶ | چهارشنبه ۱۶ دی (Jan 6) | [اعتبارسنجی اعضا: سپر اعتمادی که هر معامله را ارزان‌تر می‌کند](https://businesslink.ir/member-validation-trust) |
| ۱۷ | شنبه ۱۹ دی (Jan 9) | [اول بده: اقتصادی که در آن کسی که اول می‌دهد برنده می‌شود](https://businesslink.ir/give-first-economics) |
| ۱۸ | دوشنبه ۲۱ دی (Jan 11) | [قانون یک: هر هفته، هر عضو، یک ارجاع](https://businesslink.ir/power-of-one-rule) |
| ۱۹ | چهارشنبه ۲۳ دی (Jan 13) | [دفتر ارجاع: CRM ساده‌ای که هیچ ارجاعی را گم نمی‌کند](https://businesslink.ir/referral-ledger-crm) |
| ۲۰ | شنبه ۲۶ دی (Jan 16) | [از نمایشگاه تا فصل: تبدیل کارت ویزیت به ارجاع واقعی](https://businesslink.ir/events-to-referrals) |
| ۲۱ | دوشنبه ۲۸ دی (Jan 18) | [شبکه‌سازی دیجیتال برای بازار ایران](https://businesslink.ir/digital-networking-iran) |
| ۲۲ | چهارشنبه ۳۰ دی (Jan 20) | [صفر تا صد فصل: نقشهٔ راه عملیاتی ۱۲ هفته](https://businesslink.ir/chapter-launch-12-weeks) |
| ۲۳ | شنبه ۳ بهمن (Jan 23) | [داشبورد شبکه‌سازی: هشت عددی که هر هفته باید ببینید](https://businesslink.ir/networking-dashboard) |

هر مقاله: خلاصهٔ مدیریتی (TL;DR)، ۵ بخش، اینفوگرافیک SVG با واترمارک BusinessLink.ir، نقل‌قول، منابع بیرونی (گالوپ، نیلسن، Wharton، BNI)، FAQ دوزبانه با FAQPage JSON-LD و شبکهٔ کامل بک‌لینک داخلی به [اعتبارسنجی](https://businesslink.ir/validation)، [صفر تا صد](https://businesslink.ir/zero-to-hundred)، [گام‌های ساخت فصل](https://businesslink.ir/zero-to-hundred)، [آکادمی](https://businesslink.ir/academy) و [رشد منطقه‌ای](https://businesslink.ir/regional).

### ۲) رفع خرابی‌های متن — فارسی، کاملاً فارسی
- ممیزی خودکار کل ژنراتور برای نویسه‌های غیرفارسی/غیرانگلیسی (CJK و سیریلیک)
- رفع دو خرابی در مقالهٔ «سرمایهٔ اجتماعی» (عنوان و متن)
- نتیجه: متن فارسی مقالات ۱۰۰٪ فارسی، متن انگلیسیِ متناظر کامل

### ۳) رفع باگ آیکن زیرمنو در حالت انگلیسی
آیکن ▾ داخل برچسبِ قابل‌تعویض زبان بود و در حالت انگلیسی حذف می‌شد؛ حالا خارج از برچسب زبانی رندر می‌شود و در **هر دو زبان** نشان می‌دهد کدام منو زیرمنو دارد.

### ۴) اتوماسیون Release در گیت‌هاب
Workflow جدید `.github/workflows/release.yml`: با هر push تگ `v*` یک **GitHub Release** با یادداشت کامل نسخه ساخته (یا به‌روزرسانی) می‌شود — صفحهٔ [Releases](https://github.com/BusinessLinkIR/BusinessLink/releases) از این به بعد همیشه هم‌گام است.

### ۵) زنجیرهٔ انتشار و کش
- مقالهٔ دوشنبه ۷ دی («سرمایهٔ اجتماعی») در چرخهٔ انتشار خودکار منتشر شد
- فوتر: لینک «صفر تا صد» به ستون سازمان اضافه شد
- `SITE_VER` به **۲٫۲۰** bumped — کش مرورگر بازدیدکنندگان قدیمی تازه می‌شود
- صفحهٔ [به‌روزرسانی‌ها](https://businesslink.ir/updates) با ۲ رخداد جدید این نسخه، دوزبانه و JSON-LD

---

## ♦ ساختار انتشار (بدون تغییر)
- میزبانی: **Cloudflare Pages** (پروژهٔ `hamafza`) — دامنهٔ رسمی [businesslink.ir](https://businesslink.ir)
- انتشار مقالات: GitHub Actions (`publish.yml`) هر روز بررسی می‌کند چه مقاله‌ای سررسیده و منتشرشده‌ها را کامیت می‌کند؛ push سپس deploy.yml را برای انتشار روی Pages اجرا می‌کند
- SEO/GEO/AIO: Schema.org JSON-LD (Organization، WebSite، FAQPage، Article، BreadcrumbList، HowTo)، Open Graph، Twitter Cards، `sitemap.xml`، `rss.xml`، `llms.txt` و `llms-full.txt` به‌روز

**ساخته شده با ❤️ برای شبکه‌سازی ایران توسط [امیر متفکر](https://amirmotefaker.ir)**
