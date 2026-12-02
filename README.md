# هم‌افزا | HamAfza — BusinessLink.ir

<div dir="rtl">

**هم‌افزا** اولین شبکهٔ تخصصی توسعهٔ کسب‌وکار ایران است: جامعهٔ حرفه‌ای اعتبارسنجی‌شده، مرکز فرصت‌های B2B و خدمات تطبیق و معرفی هدفمند انسانی برای کسب‌وکارهای کوچک و متوسط.

🌐 سایت زنده: [businesslink.ir](https://businesslink.ir)
✍️ بنیان‌گذار و نویسنده: [امیر متفکر](https://amirmotefaker.ir)

## ساختار پروژه

| فایل | توضیح |
|---|---|
| `index.html` | صفحهٔ اصلی (دو زبانه fa/en، دو تم تیره/روشن، بدون وابستگی بیلد) |
| `knowledge.html` | پایگاه دانش — سری مقالات هفتگی توسعهٔ کسب‌وکار B2B |
| `admin.html` | پنل CRM داخلی (رمز هش SHA-256 در مرورگر — عمومی نیست) |
| `robots.txt` | مجاز برای موتورهای جست‌وجو و ربات‌های هوش مصنوعی (GEO) |
| `sitemap.xml` / `llms.txt` / `manifest.json` | فایل‌های SEO و GEO |
| `favicon.*` و `og-image.png` | آیکون‌ها و تصویر اشتراک‌گذاری |
| `logo/` | بستهٔ لوگو (SVG + PNG) — mark فلت دو‌رنگ با الماس مرکزی |
| `scripts/` | اسکریپت‌های تولید لوگو و استقرار |
| `.github/workflows/deploy.yml` | استقرار خودکار روی Cloudflare Pages با هر push |

## فناوری

بدون فریم‌ورک و بدون مرحلهٔ build — سه فایل HTML مستقل با CSS/JS درون‌خطی، فونت وزیرمتن از CDN، میزبانی Cloudflare Pages با SSL و دامنهٔ اختصاصی. SEO با Schema.org JSON-LD (Organization، WebSite، FAQPage، Article، BreadcrumbList، Person) و بهینه‌سازی برای موتورهای مولد هوش مصنوعی (llms.txt + robots.txt دوستانه با GPTBot/ClaudeBot/PerplexityBot و…).

## استقرار

```bash
npm i wrangler
wrangler pages deploy . --project-name=hamafza --branch=main
```

Secrets موردنیاز GitHub Actions: `CLOUDFLARE_API_TOKEN` و `CLOUDFLARE_ACCOUNT_ID`.

## مجوز

MIT — استفاده آزاد با ذکر منبع.

ساخته شده با ❤️ برای ایران توسط [امیر متفکر](https://amirmotefaker.ir)

</div>
