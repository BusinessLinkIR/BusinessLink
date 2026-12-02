<div align="center">

<img src="logo/logo-mark.svg" width="120" alt="لوگوی هم‌افزا" />

# هم‌افزا | HamAfza

**اولین شبکهٔ تخصصی توسعهٔ کسب‌وکار ایران — Iran's Business-Development Network**

[![Live Site](https://img.shields.io/badge/🌐_سایت_زنده-businesslink.ir-2DD4A8?style=for-the-badge&labelColor=070B14)](https://businesslink.ir)
[![Release](https://img.shields.io/github/v/release/BusinessLinkIR/BusinessLink?style=for-the-badge&labelColor=070B14&color=4FA8F8)](https://github.com/BusinessLinkIR/BusinessLink/releases)
[![License: MIT](https://img.shields.io/badge/📝_License-MIT-8B7CF8?style=for-the-badge&labelColor=070B14)](LICENSE)
[![Author](https://img.shields.io/badge/✍️_بنیان‌گذار-امیر_متفکر-E5484D?style=for-the-badge&labelColor=070B14)](https://amirmotefaker.ir)

<br />

<img src="og-image.png" width="100%" alt="هم‌افزا — شبکهٔ توسعهٔ کسب‌وکار ایران" />

<br />

[![No Build](https://img.shields.io/badge/build-none_|_zero_dependency-000?style=flat-square&labelColor=0B1220&color=2DD4A8)](#-همافزا-چیست)
[![Cloudflare Pages](https://img.shields.io/badge/hosting-Cloudflare_Pages-F38020?style=flat-square&labelColor=0B1220)](https://pages.cloudflare.com)
[![SEO](https://img.shields.io/badge/SEO-Schema.org_+_OG-4FA8F8?style=flat-square&labelColor=0B1220)](#-seo--geo)
[![GEO](https://img.shields.io/badge/GEO-llms.txt_|_AI_crawlers-8B7CF8?style=flat-square&labelColor=0B1220)](#-seo--geo)
[![i18n](https://img.shields.io/badge/lang-fa_·_en-9AA7BF?style=flat-square&labelColor=0B1220)](index.html)

</div>

---

<div dir="rtl">

## 💡 هم‌افزا چیست؟

**هم‌افزا** (به معنای *Synergy* — «۱+۱ > ۲») پلتفرمی است برای اینکه یافتن مشتری و شریک تجاری در بازار B2B ایران از یک **اتفاق شانسی** به یک **فرایند ساختارمند** تبدیل شود:

| | |
|---|---|
| 🎯 **مرکز فرصت** | فرصت‌های تجاری ساختارمند با نیاز عددی مشخص — نه پست‌های مبهم در گروه‌های تلگرامی |
| ✅ **اعتبارسنجی** | اعضای تأییدشده (نسل اول: فقط دعوت شخصی، ظرفیت ۱۰۰ عضو مؤسس) |
| 🤝 **تطبیق انسانی** | معرفی هدفمند توسط تیم متخصص + چرخهٔ پیگیری ۴ تماس تا رسیدن به نتیجه |
| 🛡️ **محرمانگی** | هیچ فرصتی بدون رضایت هر دو طرف معرفی نمی‌شود |
| 🧬 **دادهٔ ساختارمند** | از روز اول با استانداردهای Schema.org و آماده برای موتورهای مولد AI |

🌐 **سایت زنده:** [businesslink.ir](https://businesslink.ir) · ✍️ **بنیان‌گذار و نویسندهٔ محتوا:** [امیر متفکر](https://amirmotefaker.ir)

## 📁 ساختار پروژه

```text
├── index.html            # صفحهٔ اصلی — دو زبانه (fa/en)، دو تم (تیره/روشن)
├── knowledge.html        # پایگاه دانش — سری مقالات هفتگی B2B
├── admin.html            # پنل CRM ادمین (رمز SHA-256 محلی — عمومی نیست)
├── robots.txt            # دوستانه با جست‌وجوگرها و ربات‌های AI
├── sitemap.xml           # نقشهٔ سایت
├── llms.txt              # راهنمای مدل‌های زبانی (استاندارد GEO)
├── manifest.json         # PWA-lite
├── favicon.svg / *.png   # آیکون‌ها (SVG + PNG fallback)
├── og-image.png          # تصویر اشتراک‌گذاری 1200×630
├── logo/                 # بستهٔ کامل لوگو (SVG وکتور + PNG)
└── scripts/              # تولید لوگو (HarfBuzz) و استقرار
```

## 🚀 اجرا و استقرار

هیچ مرحلهٔ build و وابستگی‌ای وجود ندارد — کافی است فایل‌ها را باز کنید:

```bash
# استقرار روی Cloudflare Pages
npm i wrangler
wrangler pages deploy . --project-name=hamafza --branch=main
```

استقرار خودکار با هر push روی `main` از طریق [GitHub Actions](.github/workflows/deploy.yml) انجام می‌شود
(باگت‌های لازم: `CLOUDFLARE_API_TOKEN` و `CLOUDFLARE_ACCOUNT_ID`).

## 🔍 SEO + GEO

- **Schema.org JSON-LD:** `Organization` · `WebSite` · `FAQPage` · `Article` · `BreadcrumbList` · `Person`
- **Open Graph + Twitter Cards** کامل با تصویر اختصاصی و `og:locale` دوزبانه
- **GEO (Generative Engine Optimization):** `llms.txt` + `robots.txt` باز برای `GPTBot`، `OAI-SearchBot`، `ClaudeBot`، `PerplexityBot`، `Google-Extended` و ۱۲ ربات AI دیگر — تا ChatGPT و Perplexity هم‌افزا را در پاسخ‌ها ذکر کنند
- **E-E-A-T:** نویسندهٔ شفاف ([امیر متفکر](https://amirmotefaker.ir)) با لینک، تاریخ انتشار و ساختار مقالهٔ استاندارد

## 📌 نقشهٔ راه

- [x] نسخهٔ ۱.۰ — سایت دوزبانه + پایگاه دانش + پنل CRM + استقرار روی دامنهٔ اختصاصی
- [ ] مقالات هفتگی پایگاه دانش (هر هفته ۱ مقالهٔ جدید)
- [ ] سیستم اعتبارسنجی رسمی اعضا (ماه ۶)
- [ ] اشتراک حرفه‌ای (ماه ۶)
- [ ] اولین معرفی منجر به قرارداد واقعی (هدف: کمتر از ۶۰ روز پس از راه‌اندازی)

## 🤝 مشارکت

این ریپوی رسمی و عمومی است؛ برای پیشنهاد همکاری، فرصت تجاری یا مشارکت در محتوا از طریق [سایت](https://businesslink.ir#contact) یا [تلگرام](https://t.me/AmirMotefaker) در تماس باشید.

---

<div align="center">

ساخته شده با ❤️ برای ایران توسط [**امیر متفکر**](https://amirmotefaker.ir)

</div>

</div>
