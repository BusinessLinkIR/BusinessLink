#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""صفحهٔ «به‌روزرسانی» — تاریخچهٔ کامل نسخه‌ها و اتفاقات هم‌افزا از تولد ایده (۵ فروردین ۱۴۰۴) تا امروز.
سبک linkresan.ir/releases: تایم‌لاین عمودی، جدیدترین اول، سرصفحهٔ سال، تاریخ + عنوان + خلاصه + ریز تغییرات — دوزبانه."""

# tag: platform | content | chapter | brand | growth
RELEASES = [
 dict(y='1405', date_fa='۸ دی ۱۴۰۵', date_en='Dec 29, 2026', tag='platform',
      title_fa='نسخهٔ ۲٫۲۱ — خوانایی کامل در دارک‌مود: اعداد داخل میله‌ها، واترمارک یکپارچه و صفحهٔ اختصاصی کوکی',
      title_en='v2.21 — full dark-mode readability: numbers inside bars, a unified watermark and a dedicated cookie page',
      sum_fa='همهٔ نمودارها و جداول سایت برای هر دو تم بازطراحی شدند: اعداد روی خودِ میله‌ها نشستند (خوانا در دارک و لایت)، متن نمودارها رنگ تطبیقی با تم گرفت، نویسهٔ ناقص «Bu» حذف شد و واترمارک BusinessLink.ir روی همهٔ تصاویر محتوا یکدست شد. صفحهٔ اختصاصی سیاست کوکی، شمارهٔ تماس دوزبانه در فوتر و متن تازهٔ خبرنامه هم اضافه شد.',
      sum_en='Every chart and table now works in both themes: value numbers sit inside their bars (readable in dark and light), chart text follows the theme color, the clipped «Bu» artifact is gone and the BusinessLink.ir watermark covers all content images. A dedicated cookie-policy page, a bilingual phone number and the new newsletter line complete the release.',
      bullets=[
        ('اعداد همهٔ نمودارهای میله‌ای (۱۲ نمودار در ۱۲ صفحه) داخل خودِ میله‌ها، وسط‌چین و با جوهر تیرهٔ پرکنتراست قرار گرفت — دیگر عددی بیرون از میله شناور نیست و در دارک‌مود ناپدید نمی‌شود', 'All bar-chart values (12 charts across 12 pages) are now centered inside their bars in high-contrast ink — no more numbers floating outside bars or vanishing in dark mode'),
        ('رنگ متن‌های داخل نمودارهای SVG با متغیر تم (--txt) هم‌گام شد — عنوان‌ها، برچسب‌ها و یادداشت‌ها در دارک‌مود کاملاً خوانا؛ اعداد داخل دونات‌های گینز و برند شخصی هم روی خودِ حلقه نشست', 'SVG chart text now follows the theme variable (--txt) — titles, labels and captions are fully readable in dark mode; the GAINS and personal-branding donut rings now carry their numbers on the ring itself'),
        ('نویسهٔ ناقص «Bu» حذف شد: واترمارک داخل SVGها که با برش راست‌به‌چپ فقط «Bu» دیده می‌شد برداشته شد و واترمارک BusinessLink.ir فقط از لایهٔ CSS با رنگ تطبیقی در هر دو تم می‌آید', 'The clipped «Bu» artifact is gone: the in-SVG watermark (RTL-clipped to «Bu») was removed and BusinessLink.ir now renders once via the CSS overlay with a theme-adaptive color'),
        ('واترمارک BusinessLink.ir روی همهٔ تصاویر محتوا نشست — کارت‌های پایگاه دانش، گام‌های ساخت فصل، تصاویر مقالات و بندانگشتی‌های ویدیوها — و در دارک‌مود و تم روشن درست دیده می‌شود', 'BusinessLink.ir now watermarks all content images — knowledge cards, chapter steps, article images and video thumbnails — and displays correctly in both dark and light themes'),
        ('جدول داشبورد رئیس فصل (rep-table) با متغیرهای تم بازنویسی شد — در دارک‌مود دیگر بلوک سفید نیست و در چاپ همچنان سفید می‌ماند', 'The president-dashboard table (rep-table) now uses theme variables — no more white block in dark mode, while printing still keeps it white'),
        ('شمارهٔ تماس فوتر فارسی شد (+۹۸ ۹۱۲ ۷۸۹ ۳۶۴۴) و در حالت انگلیسی خودکار لاتین می‌شود؛ لینک «سیاست کوکی» فوتر به صفحهٔ اختصاصی cookies.html وصل شد؛ متن زیر «خبرنامهٔ هم‌افزا» دقیقاً یک جملهٔ رسمی است', 'The footer phone number is now Persian (+۹۸ ۹۱۲ ۷۸۹ ۳۶۴۴) and auto-converts to Latin in English mode; the footer cookie link points to the new cookies.html; the newsletter blurb is exactly one official sentence'),
      ]),
 dict(y='1405', date_fa='۸ دی ۱۴۰۵', date_en='Dec 29, 2026', tag='platform',
      title_fa='نسخهٔ ۲٫۲۰ — زنجیرهٔ انتشار مقالات تا ۳ بهمن تقویم شد + اتوماسیون Release',
      title_en='v2.20 — the article pipeline scheduled through Bahman 3 + release automation',
      sum_fa='مخزن پایگاه دانش از ۱۵ به ۲۳ مقاله رسید: هشت مقالهٔ جامع جدید با تاریخ دقیق روی تقویم شنبه/دوشنبه/چهارشنبه نشست، خرابی‌های متن (نویسه‌های غیرفارسی) ممیزی و رفع شد، آیکن زیرمنوی هدر در حالت انگلیسی هم می‌ماند و از این به بعد هر تگ نسخه، Release خودش را در گیت‌هاب می‌گیرد.',
      sum_en='The knowledge-base pool grew from 15 to 23 articles: eight new in-depth pieces dated on the Sat/Mon/Wed calendar, foreign-script text corruption audited and fixed, the header submenu icon now survives English mode, and every version tag now produces its own GitHub Release.',
      bullets=[
        ('۸ مقالهٔ جدید تقویم شد (مقالهٔ ۱۶ تا ۲۳): اعتبارسنجی اعضا، اول بده، قانون یک، دفتر ارجاع، رویدادها و نمایشگاه‌ها، شبکه‌سازی دیجیتال، صفر تا صد فصل و داشبورد شبکه‌سازی — انتشار خودکار از ۱۶ دی تا ۳ بهمن ۱۴۰۵', '8 new articles scheduled (16–23): member validation, give-first, the power of one, the referral ledger, events and expos, digital networking, the 12-week chapter roadmap and the networking dashboard — auto-publishing from Jan 6 to Jan 23, 2027'),
        ('ممیزی کامل ژنراتور برای نویسه‌های غیرفارسی/غیرانگلیسی و رفع دو خرابی در مقالهٔ «سرمایهٔ اجتماعی» (عنوان و متن) — متن فارسی مقالات ۱۰۰٪ فارسی و انگلیسیِ متناظر، کامل', 'A full foreign-script audit of the generator and two corruption fixes in the social-capital article (title and body) — Persian text is 100% Persian and the English counterpart is complete'),
        ('رفع باگ آیکن زیرمنو (▾): در حالت انگلیسی، جایگزینی متنِ data-en آیکن را حذف می‌کرد — حالا آیکن خارج از برچسب زبانی است و در هر دو زبان نشان داده می‌شود', 'Submenu-icon (▾) bug fixed: in English mode the data-en text swap wiped the icon — the icon now lives outside the language label and shows in both languages'),
        ('اتوماسیون Release: workflow جدید با هر push تگ v* یک GitHub Release با یادداشت کامل نسخه می‌سازد (docs/RELEASE_NOTES-latest.md) — صفحهٔ Releases گیت‌هاب همیشه به‌روز', 'Release automation: a new workflow turns every v* tag push into a GitHub Release with full notes (docs/RELEASE_NOTES-latest.md) — the Releases page stays current automatically'),
      ]),
 dict(y='1405', date_fa='۸ دی ۱۴۰۵', date_en='Dec 29, 2026', tag='content',
      title_fa='تقویت زنجیرهٔ انتشار و بک‌لینک‌های داخلی مقالات جدید',
      title_en='Stronger publishing chain and richer internal linking in the new articles',
      sum_fa='مقالهٔ دوشنبه (سرمایهٔ اجتماعی) در چرخهٔ انتشار خودکار منتشر شد و هشت مقالهٔ جدید با شبکهٔ بک‌لینک داخلی به صفحات اعتبارسنجی، صفر تا صد، گام‌های ساخت فصل، آکادمی و رشد منطقه‌ای وصل شدند — هر مقاله با TL;DR، اینفوگرافیک SVG و FAQ دوزبانه.',
      sum_en='Monday’s article (social capital) shipped through the auto-publish pipeline and the eight new articles link internally to the validation, zero-to-hundred, chapter-steps, academy and regional pages — each with a TL;DR, an SVG infographic and a bilingual FAQ.',
      bullets=[
        ('بک‌لینک داخلی جدید: مقالات ۱۶ تا ۲۳ به validation، zero-to-hundred، step-1، step-5، step-7، academy، regional و updates لینک می‌دهند — شبکهٔ لینک داخلی پایگاه دانش کامل‌تر شد', 'New internal backlinks: articles 16–23 link to validation, zero-to-hundred, step-1, step-5, step-7, academy, regional and updates — the knowledge base’s internal link web is denser'),
        ('ایفوگرافیک‌های SVG جدید با واترمارک BusinessLink.ir: پنج لایهٔ اعتبارسنجی، منوی دادن، اثر مرکب قانون یک، قیف دفتر ارجاع، قیف رویداد، نقشهٔ ۱۲ هفته و داشبورد ۸ سنجه‌ای', 'New SVG infographics with the BusinessLink.ir watermark: the five validation layers, the giving menu, the power-of-one compounding, the ledger funnel, the event funnel, the 12-week map and the 8-metric dashboard'),
        ('فوتر: لینک «صفر تا صد» به ستون سازمان اضافه شد؛ SITE_VER به ۲٫۲۰ bumped تا کش مرورگر بازدیدکنندگان قدیمی تازه شود', 'Footer: the “Zero to Hundred” link joined the Organization column; SITE_VER bumped to 2.20 so returning visitors get fresh assets'),
      ]),
 dict(y='1405', date_fa='۵ دی ۱۴۰۵', date_en='Dec 26, 2026', tag='platform',
      title_fa='نسخهٔ ۲٫۱۹ — صفحهٔ اختصاصی «اعتبارسنجی»؛ پنج لایهٔ اعتماد پیش و پس از عضویت',
      title_en='v2.19 — Dedicated Validation page; five trust layers before and after membership',
      sum_fa='شفاف‌سازی کامل مهم‌ترین دارایی هم‌افزا: یک صفحهٔ اختصاصی دوزبانه که دقیقاً توضیح می‌دهد برای اعتبارسنجی درست و دقیق چه کارهایی انجام می‌شود — از فرم ساختارمند و مصاحبهٔ ۲۰ دقیقه‌ای تا هیئت مؤسسین، تعهدنامهٔ کتبی و مکانیزم‌های مستمر پس از عضویت.',
      sum_en='Full transparency on HamAfza\'s core asset: a dedicated bilingual page explaining exactly how rigorous validation works — from the structured form and 20-minute interview to the board review, written commitments and the mechanisms that continue after joining.',
      bullets=[
        ('صفحهٔ جدید «اعتبارسنجی» (validation.html): پنج لایهٔ اعتبارسنجی قبل از تأیید — فرم ساختارمند، مصاحبهٔ انسانی ۲۰ دقیقه‌ای مبتنی بر GAINS، حضور مهمان در جلسهٔ واقعی فصل، بررسی هیئت مؤسسین با اصل «از هر صنعت یک نفر» و تعهدنامهٔ کتبی', 'New «Validation» page (validation.html): the five pre-approval layers — structured application, 20-minute GAINS-based human interview, guest visit to a real chapter, founding-board review with the one-seat-per-industry rule, and written commitments'),
        ('بخش «اعتبارسنجی رسمی» با صداقت کامل: تطابق پروانهٔ کسب، هویت صاحبان و سابقهٔ فعالیت از ماه ششم نقشهٔ راه — امروز انسانی، فردا رسمی', 'A «Formal validation» section with full honesty: business-license match, owners\' identity and activity history from month six of the roadmap — human today, formal tomorrow'),
        ('سه مکانیزم مستمر پس از عضویت مستند شد: چراغ فعالیت هفتگی، تمدید سالانه به‌عنوان داوری دوم (هدف بالای ۸۵٪) و قواعد دندان‌دار با حذف اعضای غیرفعال و متخلف', 'The three post-joining mechanisms documented: weekly activity lights, annual renewal as the second verdict (target above 85%) and rules with teeth — inactive members are removed'),
        ('منوی «اعتبارسنجی» به دراپ‌داون سازمان اضافه شد (بعد از «صفر تا صد») + لینک در فوتر و در کارت «روال بررسی» صفحهٔ عضویت؛ FAQPage JSON-LD و ورود به sitemap و llms.txt', '«Validation» added to the Organization dropdown (after Zero to Hundred) + links in the footer and the join page\'s review card; FAQPage JSON-LD, sitemap and llms.txt entries'),
      ]),
 dict(y='1405', date_fa='۵ دی ۱۴۰۵', date_en='Dec 26, 2026', tag='brand',
      title_fa='نسخهٔ ۲٫۱۷ — هویت جدید، تجربهٔ دوزبانهٔ بی‌نقص و هفت راهنمای اختصاصی',
      title_en='v2.17 — New identity, flawless bilingual UX, seven dedicated guides',
      sum_fa='بزرگ‌ترین به‌روزرسانی هویتی هم‌افزا: لوگوی جدید در کل سایت، رفع ریشه‌ای toggle زبان، هفت صفحهٔ اختصاصی گام‌های ساخت فصل و بازطراحی کامل دو صفحهٔ کلیدی.',
      sum_en='HamAfza\'s biggest identity update: the new logo site-wide, a root-cause fix of the language toggle, seven dedicated chapter-build guides and a full redesign of two key pages.',
      bullets=[
        ('لوگوی جدید هم‌افزا (زنجیر سرمه‌ای و طلایی) در هدر، فوتر، فاوآیکن، og-image و کیت رسانه‌ای — با واریانت سفید برای دارک‌مود', 'New HamAfza mark (navy & gold link) across header, footer, favicons, og-image and the media kit — with a white variant for dark mode'),
        ('رفع ریشه‌ای باگ toggle زبان: تداخل نام دو تابع در app.js باعث می‌شد کلیک زبان، فیلتر پایگاه دانش را اجرا کند و فقط یک مقاله بماند — حالا هر دو زبان کامل کار می‌کنند', 'Root-cause fix of the language-toggle bug: two same-named functions in app.js made the language click run the knowledge-base filter instead — both languages now work fully'),
        ('صفحهٔ «صفر تا صد»: کادرهای آماری اصلاح شد + هر ۷ گام ساخت فصل صفحهٔ اختصاصی جامع گرفت (چک‌لیست، اشتباه‌های رایج، سنجه‌ها، FAQ، تصویر)', 'Zero-to-hundred: stat boxes fixed + each of the 7 build steps got a dedicated comprehensive page (checklist, mistakes, metrics, FAQ, image)'),
        ('بازطراحی حرفه‌ای «دربارهٔ ما» و «رشد منطقه‌ای» + hreflang سه‌گانه، HowTo JSON-LD و llms.txt به‌روز', 'Professional redesign of About and Regional Growth + tri-hreflang, HowTo JSON-LD and refreshed llms.txt'),
      ]),
 dict(y='1405', date_fa='۳ دی ۱۴۰۵', date_en='Dec 24, 2026', tag='content',
      title_fa='تقویم انتشار پایگاه دانش: شنبه، دوشنبه و چهارشنبه — ساعت ۸ صبح',
      title_en='Knowledge-base calendar: Saturday, Monday & Wednesday — 08:00',
      sum_fa='ریتم انتشار مقالات تثبیت شد و ۵ مقالهٔ آینده با تاریخ دقیق تقویم شدند؛ ارزش طول عمر مشتری (CLV) به‌عنوان مقالهٔ شنبه منتشر شد.',
      sum_en='The publishing rhythm is locked in and the next five articles are scheduled with exact dates; Customer Lifetime Value shipped as the Saturday piece.',
      bullets=[
        ('کادنس رسمی: هر شنبه، دوشنبه و چهارشنبه ساعت ۰۸:۰۰ — یک مقالهٔ جامع، کامل و مرتبط با هم‌افزا', 'Official cadence: every Saturday, Monday and Wednesday at 08:00 — one in-depth, complete, HamAfza-relevant article'),
        ('انتشار کاملاً خودکار: ژنراتور هر روز بررسی می‌کند چه مقاله‌ای «سررسیده» است و CI آن را منتشر می‌کند', 'Publishing is fully automated: the generator checks daily which article is due and CI ships it'),
        ('مقالهٔ CLV + امتیازدهی ستاره‌ای و باکس خلاصهٔ مدیریتی در همهٔ مقاله‌ها', 'The CLV article + star rating and a TL;DR box across every article'),
      ]),
 dict(y='1405', date_fa='۲۹ آذر ۱۴۰۵', date_en='Dec 20, 2026', tag='content',
      title_fa='صفحهٔ «صفر تا صد» — نقشهٔ گرافیکی راه‌اندازی فصل',
      title_en='Zero to Hundred page — the visual chapter-launch map',
      sum_fa='کل مسیر ساخت یک فصل ارجاع به یک صفحهٔ تعاملی بنچمارک‌شده روی BNI تبدیل شد: از هستهٔ اولیه تا چراغ فعالیت، ابزار به ابزار.',
      sum_en='The full chapter-build path became one interactive page benchmarked on BNI: from core group to traffic lights, tool by tool.',
      bullets=[
        ('۷ گام با شماره، توضیح فارسی، الگوی جهانی BNI و لینک مستقیم به ابزار مرتبط در سایت', '7 numbered steps with Persian explanation, the global BNI benchmark and direct links to each tool on the site'),
        ('FAQ دوزبانه + نقشهٔ راه پایلوت ۹۰ روزه + CTA درخواست عضویت', 'Bilingual FAQ + the 90-day pilot roadmap + the membership CTA'),
      ]),
 dict(y='1405', date_fa='۲۱ آذر ۱۴۰۵', date_en='Dec 12, 2026', tag='content',
      title_fa='راه‌اندازی پایگاه دانش هم‌افزا',
      title_en='HamAfza Knowledge Base launched',
      sum_fa='اولین مقالهٔ جامع دوزبانه منتشر شد؛ پایگاه دانش رسماً شروع به کار کرد — قلب محتوایی هم‌افزا.',
      sum_en='The first in-depth bilingual article went live; the knowledge base officially started — HamAfza\'s content heart.',
      bullets=[
        ('مقالات کامل با خلاصهٔ مدیریتی، بخش‌بندی، نقل‌قول، سنجه‌ها و منابع — دوزبانه و با تاریخ شمسی/میلادی', 'Full articles with TL;DR, sections, quotes, metrics and sources — bilingual with Jalali/Gregorian dates'),
        ('امتیازدهی ۵ ستاره، جست‌وجوی مقالات و فیلتر موضوعی (#اقتصاد ارجاع، #اعتماد و…)', '5-star rating, article search and topic filters (#referral-economics, #trust, …)'),
        ('بک‌لینک داخلی بین مقالات و ابزارها + RSS و llms-full برای موتورهای پاسخ', 'Internal linking between articles and tools + RSS and llms-full for answer engines'),
      ]),
 dict(y='1405', date_fa='۱۵ آذر ۱۴۰۵', date_en='Dec 6, 2026', tag='platform',
      title_fa='سایت کاملاً دوزبانه شد — toggle فارسی/انگلیسی',
      title_en='The site became fully bilingual — FA/EN toggle',
      sum_fa='همهٔ صفحات و مقالات نسخهٔ انگلیسی کامل گرفتند؛ انتخاب زبان در مرورگر ذخیره می‌شود و اعداد خودکار بین فارسی و لاتین تبدیل می‌شوند.',
      sum_en='Every page and article received a complete English edition; the choice persists in the browser and digits auto-convert between Persian and Latin.',
      bullets=[
        ('تقابل زبانی روی همهٔ متن‌ها (data-en) + جهت صفحهٔ RTL/LTR خودکار', 'Language pairing on every text (data-en) + automatic RTL/LTR page direction'),
        ('اعداد فارسی ↔ لاتین بدون شکستن کد و رویدادها (v2.9.3)', 'Persian ↔ Latin digits without breaking code or listeners (v2.9.3)'),
        ('ترجمهٔ کامل بخش‌های عربی و ترکی در رشد منطقه‌ای حفظ شد', 'The Arabic and Turkish sections of Regional Growth were preserved'),
      ]),
 dict(y='1405', date_fa='۱۲ آبان ۱۴۰۵', date_en='Nov 3, 2026', tag='growth',
      title_fa='برنامهٔ رشد منطقه‌ای — درِ شرکای National Director باز شد',
      title_en='Regional Growth program — the National Director door opens',
      sum_fa='مدل انحصار سرزمینی به سبک فرانچایزگرِد با دو زبان عربی و ترکی منتشر شد؛ اولین بازارهای هدف: ترکیه، امارات، عراق و عمان.',
      sum_en='The franchise-grade territorial exclusivity model shipped in Arabic and Turkish; first target markets: Türkiye, UAE, Iraq and Oman.',
      bullets=[
        ('تعریف دقیق بستهٔ National Director: انحصار کشور، پلتفرم کامل، آموزش، پلی‌بوک', 'The National Director package defined: country exclusivity, full platform, training, playbook'),
        ('قرارداد یک‌صفحه‌ای + مسیر ۴ گامی از تماس تا لانچ', 'A one-page agreement + a 4-step path from first call to launch'),
      ]),
 dict(y='1405', date_fa='۲۰ مهر ۱۴۰۵', date_en='Oct 12, 2026', tag='brand',
      title_fa='رسانه و خبر + کیت رسانه‌ای',
      title_en='Media & Press + media kit',
      sum_fa='صفحهٔ رسانه برای خبرنگاران و همکاران رسانه‌ای ساخته شد؛ لوگو، پروفایل سازمانی و آمارها به‌صورت دانلودی منتشر شدند.',
      sum_en='A press page was built for journalists and media partners; logo, org profile and stats became downloadable.',
      bullets=[
        ('کیت رسانه‌ای با دانلود مستقیم لوگو (رنگی/سفید) و بیانیهٔ معرفی', 'Media kit with direct logo downloads (color/white) and a boilerplate'),
        ('آرشیو خبر و اطلاعیه‌های رسمی سازمان', 'News archive and official organizational announcements'),
      ]),
 dict(y='1405', date_fa='۲۸ شهریور ۱۴۰۵', date_en='Sep 19, 2026', tag='platform',
      title_fa='دایرکتوری اعضا + «فصل خود را پیدا کنید»',
      title_en='Member directory + “Find your chapter”',
      sum_fa='عموم می‌توانند اعضای اعتبارسنجی‌شده را به تفکیک صنعت و شهر ببینند و نزدیک‌ترین فصل را پیدا کنند — بدون انتشار هیچ اطلاعات تماسی.',
      sum_en='The public can browse verified members by industry and city and find the nearest chapter — with zero contact details exposed.',
      bullets=[
        ('پروفایل عمومی فقط با نام، صنعت و شهر — تلفن هرگز منتشر نمی‌شود', 'Public profile shows name, industry and city only — phone numbers are never published'),
        ('جست‌وجوی جغرافیایی فصل‌ها + صفحهٔ درخواست بازدید به‌عنوان مهمان', 'Geographic chapter search + a guest-visit request page'),
      ]),
 dict(y='1405', date_fa='۱۶ مرداد ۱۴۰۵', date_en='Aug 7, 2026', tag='platform',
      title_fa='هم‌افزا PWA شد — نصب روی گوشی و یادآور جلسه',
      title_en='HamAfza became a PWA — installable, with meeting reminders',
      sum_fa='سایت به اپلیکیشن تحت وب تبدیل شد: نصب روی صفحهٔ اصلی گوشی، حالت آفلاین و نوتیفیکیشن روز جلسه.',
      sum_en='The site became a web app: installable on the phone home screen, offline mode and a meeting-day notification.',
      bullets=[
        ('Service Worker با کش هوشمند و صفحهٔ آفلاین', 'Service worker with smart caching and an offline page'),
        ('دکمهٔ «نصب اپ» در فوتر + یادآور «جلسهٔ فصل امروز» برای اعضا', 'An “install app” button in the footer + a “chapter meeting today” reminder for members'),
      ]),
 dict(y='1405', date_fa='۱۰ تیر ۱۴۰۵', date_en='Jul 1, 2026', tag='growth',
      title_fa='فروشگاه برندینگ + برنامهٔ پارتنر',
      title_en='Brand store + partner program',
      sum_fa='برند هم‌افزا قابل‌خرید شد و مسیر همکاری برای آژانس‌ها و مشاوران تعریف شد.',
      sum_en='The HamAfza brand became merchandisable and a partnership path for agencies and consultants was defined.',
      bullets=[
        ('اقلام برندینگ فصل: کارت عضویت، تابلوی صندلی‌ها، ست ارائهٔ ۶۰ ثانیه‌ای', 'Chapter branding items: membership cards, the seat board, the 60-second pitch kit'),
        ('سطوح پارتنر: ارجاع‌دهنده، مجری رویداد، مشاور راه‌اندازی فصل', 'Partner tiers: referrer, event host, chapter-launch consultant'),
      ]),
 dict(y='1405', date_fa='۸ خرداد ۱۴۰۵', date_en='May 29, 2026', tag='chapter',
      title_fa='تقویم رویدادها و جلسات فصل‌ها',
      title_en='Events calendar for chapter meetings',
      sum_fa='صفحهٔ رویدادها با تقویم جلسات هفتگی، رویدادهای ویژه و ثبت‌نام مهمان راه‌اندازی شد.',
      sum_en='The events page launched with weekly meeting calendars, special events and guest registration.',
      bullets=[
        ('Event JSON-LD برای هر جلسه — نمایش در گوگل و دستیارها', 'Event JSON-LD per meeting — surfaced in Google and assistants'),
        ('ثبت‌نام مهمان در ۳۰ ثانیه + یادآوری خودکار', '30-second guest registration + automatic reminders'),
      ]),
 dict(y='1405', date_fa='۱۸ اردیبهشت ۱۴۰۵', date_en='May 8, 2026', tag='chapter',
      title_fa='داشبورد رئیس فصل — چراغ فعالیت و تراز ارجاع',
      title_en='Chapter president dashboard — traffic lights & referral balance',
      sum_fa='رئیس فصل حالا همه‌چیز را در یک نگاه می‌بیند: رنگ هر عضو، تراز ارجاع، حضور و TYFCB ماهانه.',
      sum_en='Presidents now see everything at a glance: each member\'s color, the referral balance, attendance and monthly TYFCB.',
      bullets=[
        ('چراغ سبز/زرد/قرمز محاسبه‌شده از دادهٔ واقعی پورتال — بدون سلیقه', 'Green/yellow/red computed from real portal data — no opinions'),
        ('گزارش ماهانهٔ فصل قابل ذخیره به PDF برای جلسهٔ علنی', 'Monthly chapter report saveable as PDF for the public meeting'),
      ]),
 dict(y='1405', date_fa='۲۵ فروردین ۱۴۰۵', date_en='Apr 14, 2026', tag='chapter',
      title_fa='CRM فصل برای تیم راهبری',
      title_en='Chapter CRM for the leadership team',
      sum_fa='بخش مدیریت فصل راه‌اندازی شد: مدیریت اعضا، صندلی‌ها، مصاحبه‌ها و پیگیری درخواست‌های عضویت.',
      sum_en='The chapter-ops section launched: member and seat management, interviews and application follow-up.',
      bullets=[
        ('خط لولهٔ عضویت: درخواست ← مصاحبه ← استعلام ← تأیید ← اعلام', 'The membership pipeline: application → interview → referee check → approval → announcement'),
        ('مدیریت لیست انتظار صنایع پرتعارض', 'Waitlist management for contested industries'),
      ]),
]

RELEASES += [
 dict(y='1404', date_fa='۲۰ اسفند ۱۴۰۴', date_en='Mar 11, 2026', tag='chapter',
      title_fa='شروع پایلوت: فصل بنیان‌گذار قزوین',
      title_en='Pilot starts: the founding chapter of Qazvin',
      sum_fa='جلسهٔ اول با ۲۵ بنیان‌گذار و ۲۵ صندلی پرشده از ۳۰ صنعت برگزار شد؛ مدل از تئوری به عمل رفت.',
      sum_en='The first meeting ran with 25 founders and 25 filled seats across 30 industries; the model moved from theory to practice.',
      bullets=[
        ('اولین جلسهٔ هفتگی با دستور جلسهٔ استاندارد جهانی و زمان‌سنج نمایشی', 'The first weekly meeting with the global standard agenda and a visible timer'),
        ('هدف پایلوت ۹۰ روزه: ۳۰ ارجاع ثبت‌شده و اولین قراردادهای ارجاعی', 'The 90-day pilot bar: 30 logged referrals and the first referred contracts'),
      ]),
 dict(y='1404', date_fa='۱۰ بهمن ۱۴۰۴', date_en='Jan 30, 2026', tag='platform',
      title_fa='راهنمای شبکه‌سازی + بوم مدل کسب‌وکار آنلاین',
      title_en='Networking guide + online Business Model Canvas',
      sum_fa='دو ابزار آموزشی رایگان اضافه شد: راهنمای گام‌به‌گام شبکه‌سازی B2B و بوم مدل کسب‌وکار قابل پرکردن در مرورگر.',
      sum_en='Two free learning tools: a step-by-step B2B networking guide and a fill-in-your-browser Business Model Canvas.',
      bullets=[
        ('راهنمای ۱۲ فصلی: از اولین رویداد تا تبدیل آشنا به مشتری', 'A 12-chapter guide: from the first event to turning an acquaintance into a customer'),
        ('بوم تعاملی با ذخیرهٔ محلی و نسخهٔ چاپی', 'An interactive canvas with local save and a print version'),
      ]),
 dict(y='1404', date_fa='۱۲ دی ۱۴۰۴', date_en='Jan 2, 2026', tag='brand',
      title_fa='انتشار عمومی بیزینس پلن و مارکتینگ پلن هم‌افزا',
      title_en='HamAfza business & marketing plans published openly',
      sum_fa='هر دو سند مدیریتی به‌صورت عمومی و دانلودی منتشر شدند — شفافیت کامل از روز اول.',
      sum_en='Both management documents were published openly and downloadably — full transparency from day one.',
      bullets=[
        ('بیزینس پلن: مدل درآمدی، سطوح عضویت، نقشهٔ ۱۲ شهر و سنجه‌های پایلوت', 'Business plan: revenue model, membership tiers, the 12-city map and pilot metrics'),
        ('مارکتینگ پلن: قیف جذب بنیان‌گذار، محتوای پایگاه دانش و برنامهٔ رویدادها', 'Marketing plan: the founder-acquisition funnel, knowledge-base content and the events program'),
      ]),
 dict(y='1404', date_fa='۸ آذر ۱۴۰۴', date_en='Nov 29, 2025', tag='chapter',
      title_fa='آکادمی هم‌افزا — مسیر چهار سطحی و MSP',
      title_en='HamAfza Academy — the four-level path and MSP',
      sum_fa='سیستم آموزشی راه افتاد: از مهمان تا اتصال‌گر ارشد؛ دورهٔ موفقیت عضو پیش‌شرط ارائهٔ شاخص شد.',
      sum_en='The training system went live: guest to senior connector; the Member Success Program became the featured-slot prerequisite.',
      bullets=[
        ('چهار سطح: مهمان، عضو، اتصال‌گر، اتصال‌گر ارشد — با آزمون هر سطح', 'Four levels: guest, member, connector, senior connector — with a test per level'),
        ('MSP دو نشستی + مسیر هفت‌گام عضو جدید ردیابی‌شده در پورتال', 'Two-session MSP + the tracked seven-step new-member path in the portal'),
      ]),
 dict(y='1404', date_fa='۱۰ آبان ۱۴۰۴', date_en='Nov 1, 2025', tag='chapter',
      title_fa='قیف عضویت و صندلی انحصاری صنعت',
      title_en='The membership funnel and exclusive industry seats',
      sum_fa='مکانیزم ورود پنج‌مرحله‌ای نهایی شد: هیچ‌کس بدون مصاحبهٔ اعتبارسنجی ۲۰ دقیقه‌ای و استعلام دو معرف وارد نمی‌شود.',
      sum_en='The five-stage entry mechanism was finalized: nobody enters without the 20-minute validation interview and two referee checks.',
      bullets=[
        ('پروتکل مصاحبهٔ مکتوب با پنج پرسش ظرفیت ارجاع', 'A written interview protocol with five referral-capacity questions'),
        ('قفل صندلی: از هر صنعت فقط یک عضو در هر فصل — لیست انتظار بقیه را تصمیم می‌گیرد', 'Seat locking: one member per industry per chapter — waitlists decide the rest'),
      ]),
 dict(y='1404', date_fa='۱۵ مهر ۱۴۰۴', date_en='Oct 7, 2025', tag='platform',
      title_fa='چراغ فعالیت و قانون یک (Power of One)',
      title_en='Traffic lights and the Power of One',
      sum_fa='معیار رفتاری اعضا تعریف و در پورتال پیاده شد: یک ارجاع، یک تک‌به‌تک در هفته؛ یک بازدیدکننده در ماه.',
      sum_en='The behavioral bar was defined and shipped into the portal: one referral and one 1-2-1 weekly; one visitor monthly.',
      bullets=[
        ('سه رنگ از داده، نه از روابط — بی‌طرفی سیستم از همین روز اصل شد', 'Three colors from data, not relationships — system neutrality became a principle this day'),
        ('جلسهٔ کمیتهٔ عضویت برای قرمزها، گفت‌وگوی پشتیبان برای زردها', 'A membership-committee meeting for reds, a supportive talk for yellows'),
      ]),
 dict(y='1404', date_fa='۶ شهریور ۱۴۰۴', date_en='Aug 28, 2025', tag='platform',
      title_fa='سیستم تک‌به‌تک GAINS و چهار کاربرگ استاندارد',
      title_en='The GAINS 1-2-1 system and four standard worksheets',
      sum_fa='موتور کیفیت ارجاع ساخته شد: قالب ۲۰-۲۰-۲۰ و کاربرگ‌های بیو، GAINS، حلقهٔ تماس و ده مشتری برتر.',
      sum_en='The referral-quality engine was built: the 20-20-20 format and the bio, GAINS, contact-sphere and top-ten-customer worksheets.',
      bullets=[
        ('قاعدهٔ «تک‌به‌تک فقط با صنعت مکمل» — ساعتِ هم‌صنعت ممنوع', 'The “1-2-1s only with complementary industries” rule — same-industry hours banned'),
        ('خروجی اجباری هر تک‌به‌تک: دو معرفی مشخص با تاریخ', 'Every 1-2-1\'s mandatory output: two specific introductions with dates'),
      ]),
 dict(y='1404', date_fa='۱۲ مرداد ۱۴۰۴', date_en='Aug 3, 2025', tag='platform',
      title_fa='پروفایل GAINS در پورتال + تطبیق انسانی صنایع مکمل',
      title_en='GAINS profiles in the portal + human matching of complementary industries',
      sum_fa='پروفایل پنج‌لایهٔ اعضا (اهداف، دستاوردها، علایق، شبکه‌ها، مهارت‌ها) ورودی سیستم تطبیق شد.',
      sum_en='The five-layer member profile (goals, accomplishments, interests, networks, skills) became the matching engine\'s input.',
      bullets=[
        ('پیشنهاد خودکار جفت‌های مکمل برای تک‌به‌تک هفتگی', 'Automatic suggestions of complementary pairs for the weekly 1-2-1'),
        ('پروفایل بدون شماره تلفن — حریم خصوصی طراحی‌محور', 'Profiles without phone numbers — privacy by design'),
      ]),
 dict(y='1404', date_fa='۸ تیر ۱۴۰۴', date_en='Jun 29, 2025', tag='platform',
      title_fa='موتور ارجاع کامل شد: ردیابی چهار وضعیتی و TYFCB',
      title_en='The referral engine completed: 4-state tracking and TYFCB',
      sum_fa='فرم ارجاع واجد شرایط ۳۰ ثانیه‌ای + ردیابی ثبت→تماس→جلسه→قرارداد + ثبت ارزش مالی قراردادها به تراز معرف.',
      sum_en='The 30-second qualified referral form + logged→called→met→contracted tracking + deal value credited to the referrer\'s balance.',
      bullets=[
        ('TYFCB: تشکر مالی‌شدهٔ علنی — سوخت چرخهٔ ارجاع', 'TYFCB: the public, financially acknowledged thank-you — the referral cycle\'s fuel'),
        ('تراز ارجاع فصل: عدالتِ بده-بگرفتن اعتماد مرئی شد', 'The chapter referral balance: fairness of trust give-and-get made visible'),
      ]),
 dict(y='1404', date_fa='۵ خرداد ۱۴۰۴', date_en='May 26, 2025', tag='platform',
      title_fa='نسخهٔ اول پورتال عضو',
      title_en='First version of the member portal',
      sum_fa='پورتال با ورود امن، پروفایل، ثبت حضور و صفحهٔ شخصی هر عضو راه‌اندازی شد — جایگزین کامل گروه‌های چت.',
      sum_en='The portal launched with secure login, profiles, attendance logging and personal pages — a full replacement for chat groups.',
      bullets=[
        ('ثبت حضور هفتگی + سیستم جایگزین غیبت', 'Weekly attendance logging + the absence substitute system'),
        ('صفحهٔ شخصی هر عضو با خدمات کلیدی و «ارجاع ایده‌آل»', 'A personal page per member with key services and the “ideal referral”'),
      ]),
 dict(y='1404', date_fa='۱۴ اردیبهشت ۱۴۰۴', date_en='May 4, 2025', tag='content',
      title_fa='مطالعهٔ پلی‌بوک جهانی و بومی‌سازی برای ایران',
      title_en='Studying the global playbook and localizing it for Iran',
      sum_fa='ساختار جلسه، صندلی‌ها، مصاحبه و پاسخ‌گویی از الگوهای جهانی استخراج و برای فرهنگ و اقتصاد ایرانی بازطراحی شد.',
      sum_en='Meeting structure, seats, interviews and accountability were extracted from global models and redesigned for Iranian culture and economy.',
      bullets=[
        ('دستور جلسهٔ ۶۰ دقیقه‌ای شش‌بخشی با عدالتِ فرصت برای همهٔ اعضا', 'The six-part 60-minute agenda with opportunity fairness for every member'),
        ('حذف کاغذ و هزینهٔ فرانشیز: نسخهٔ نرم‌افزارمحور و متناسب با SMEهای ایرانی', 'Dropping paper and franchise fees: the software-first version sized for Iranian SMEs'),
      ]),
 dict(y='1404', date_fa='۱۲ فروردین ۱۴۰۴', date_en='Apr 1, 2025', tag='brand',
      title_fa='تعریف مأموریت و چشم‌انداز: ۱٬۰۰۰ عضو در ۱۲ شهر',
      title_en='Mission and vision defined: 1,000 members in 12 cities',
      sum_fa='چشم‌انداز سه‌ساله نوشته شد و اصولی که هرگز نمی‌شکنند مکتوب شد: یک صندلی، رضایت قبل از دیده‌شدن، انتشار اعداد، اول بده.',
      sum_en='The three-year vision was written and the unbendable principles documented: one seat, consent before exposure, publish the numbers, give first.',
      bullets=[
        ('قاعدهٔ بنیادین: رقابت بیرون اتاق، همکاری داخل اتاق', 'The founding rule: competition outside the room, cooperation inside it'),
        ('معیار موفقیت پایلوت و تعهد «۹۰ روز یا بازنگری مدل»', 'The pilot success bar and the “90 days or revise the model” commitment'),
      ]),
 dict(y='1404', date_fa='۵ فروردین ۱۴۰۴', date_en='Mar 25, 2025', tag='brand',
      title_fa='تولد ایدهٔ هم‌افزا — قاعدهٔ «از هر صنعت، یک نفر»',
      title_en='The HamAfza idea is born — the “one person per industry” rule',
      sum_fa='نقطهٔ صفر: چرا ارجاع در گروه‌های تلگرامی می‌میرد؟ چون رقابت درون‌گروهی اعتماد را می‌خورد. پاسخ: صندلی انحصاری صنعت.',
      sum_en='Ground zero: why do referrals die in Telegram groups? Because internal rivalry eats trust. The answer: the exclusive industry seat.',
      bullets=[
        ('تشخیص هسته: بهترین معاملات B2B از مسیر معرفی می‌گذرند، نه تبلیغ', 'The core insight: the best B2B deals pass through introductions, not ads'),
        ('تصمیم ساخت «سازمان» نه «گروه»: فصل، جلسه، ابزار و پاسخ‌گویی', 'The decision to build an “organization”, not a “group”: chapters, meetings, tools, accountability'),
      ]),
]

TAG_META = {
 'platform': ('پلتفرم', 'Platform'), 'content': ('محتوا', 'Content'),
 'chapter': ('فصل و آموزش', 'Chapter & training'), 'brand': ('برند و سازمان', 'Brand & org'),
 'growth': ('رشد و همکاری', 'Growth & partnership'),
}

TAG_COLOR = {'platform': '#4FA8F8', 'content': '#85ced1', 'chapter': '#2DD4A8', 'brand': '#E5626E', 'growth': '#F6B352'}


def updates_body():
    css = """<style>
.upd-tl{position:relative;margin-top:34px}
.upd-tl:before{content:"";position:absolute;inset-inline-start:11px;top:0;bottom:0;width:2px;background:var(--line)}
.upd-year{position:relative;font-size:1.35rem;font-weight:900;color:var(--accText);padding:26px 0 10px 0;direction:rtl;text-align:start}
.upd-year:first-child{padding-top:6px}
.upd-e{position:relative;padding:0 0 26px 0;padding-inline-start:44px;direction:rtl;text-align:start}
.upd-dot{position:absolute;inset-inline-start:5px;top:10px;width:14px;height:14px;border-radius:50%;box-shadow:0 0 0 5px rgba(133,206,209,.10)}
.upd-card{background:var(--surface);border:1px solid var(--line);border-radius:16px;padding:18px 20px;transition:.2s}
.upd-card:hover{transform:translateY(-2px);border-color:rgba(133,206,209,.4)}
.upd-meta{display:flex;gap:10px;align-items:center;flex-wrap:wrap;margin-bottom:8px}
.upd-date{font-weight:900;color:var(--accText);font-size:.92rem}
.upd-tag{border-radius:999px;padding:4px 12px;font-size:.72rem;font-weight:800}
.upd-card h3{font-size:1.08rem;margin:0 0 6px 0;line-height:1.8}
.upd-card p{color:var(--muted);font-size:.92rem;line-height:2;margin:0 0 10px 0}
.upd-bl{list-style:none;padding:0;margin:0}
.upd-bl li{position:relative;padding:0 0 7px 0;padding-inline-start:20px;color:var(--muted);font-size:.88rem;line-height:1.95}
.upd-bl li:before{content:"";position:absolute;inset-inline-start:2px;top:11px;width:7px;height:7px;border-radius:2px;background:var(--accText);opacity:.65}
@media(max-width:640px){.upd-e{padding-inline-start:30px}.upd-dot{inset-inline-start:3px}}
</style>
"""
    rows = []
    seen_year = set()
    for r in RELEASES:
        tag_fa, tag_en = TAG_META[r['tag']]
        col = TAG_COLOR[r['tag']]
        year_head = ''
        if r['y'] not in seen_year:
            seen_year.add(r['y'])
            y_en = '2026–2027' if r['y'] == '1405' else '2025–2026'
            year_head = (f'<div class="upd-year reveal" data-en-html="Year {r["y"]} <span style=\'opacity:.6\'>{y_en}</span>">'
                         f'سال {r["y"]}</div>')
        bl = ''.join(f'<li><span data-en="{x[1]}">{x[0]}</span></li>' for x in r['bullets'])
        rows.append(f'''{year_head}
<article class="upd-e reveal">
<div class="upd-dot" style="background:{col}"></div>
<div class="upd-card">
<div class="upd-meta"><span class="upd-date">{r['date_fa']}</span><span class="upd-tag" style="background:{col}1f;color:{col}" data-en="{tag_en}">{tag_fa}</span></div>
<h3 data-en="{r['title_en']}">{r['title_fa']}</h3>
<p data-en="{r['sum_en']}">{r['sum_fa']}</p>
<ul class="upd-bl">{bl}</ul>
</div>
</article>''')
    return css + f'''
<header class="page-head"><div class="container">
<span class="kicker reveal" data-en="RELEASE NOTES">به‌روزرسانی‌ها</span>
<h1 class="reveal" data-en-html="Every step, <span class='grad-txt'>dated and documented</span>">همهٔ قدم‌ها، <span class="grad-txt">با تاریخ و سند</span></h1>
<p class="hero-sub reveal" data-en="The complete release history of HamAfza — from the birth of the idea on Farvardin 5, 1404, to today: every feature, every page, every change to the platform, the chapters and the knowledge base. Newest first.">تاریخچهٔ کامل نسخه‌های هم‌افزا — از تولد ایده در ۵ فروردین ۱۴۰۴ تا امروز: هر قابلیت، هر صفحه و هر تغییر در پلتفرم، فصل‌ها و پایگاه دانش. جدیدترین‌ها اول.</p>
<div class="meta reveal" style="margin-top:14px"><span class="art-chip art-chip-soft" data-en="🕐 Last update: 8 Dey 1405">🕐 آخرین به‌روزرسانی: ۸ دی ۱۴۰۵</span>
<span class="art-chip art-chip-soft" data-en="{len(RELEASES)} documented updates">{len(RELEASES)} به‌روزرسانی ثبت‌شده</span></div>
</div></header>

<section><div class="container" style="max-width:900px">
<div class="upd-tl">{''.join(rows)}</div>
</div></section>

<section class="alt"><div class="container center">
<div class="cta-box reveal">
<h2 class="sec-title" data-en-html="What's <span class='grad-txt'>next</span>?">بعدش <span class="grad-txt">چه</span>؟</h2>
<p style="color:var(--muted);max-width:620px;margin:10px auto 0" data-en="The next articles of the knowledge base are already on the calendar (Sat/Mon/Wed 08:00), and the 12-city roadmap keeps moving. Follow this page — every change lands here, dated.">مقاله‌های بعدی پایگاه دانش تقویم‌شده‌اند (شنبه/دوشنبه/چهارشنبه ساعت ۸ صبح) و نقشهٔ راه ۱۲ شهر ادامه دارد. این صفحه را دنبال کنید — هر تغییر، با تاریخ، همین‌جا ثبت می‌شود.</p>
<div style="display:flex;gap:12px;justify-content:center;flex-wrap:wrap;margin-top:18px">
<a class="btn btn-primary" href="knowledge.html" data-en="Browse the knowledge base">پایگاه دانش ←</a>
<a class="btn btn-ghost" href="zero-to-hundred.html" data-en="The zero-to-hundred map">نقشهٔ صفر تا صد ←</a>
</div>
</div>
</div></section>'''


UPDATES_JSONLD = '''<script type="application/ld+json">
{"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[
{"@type":"ListItem","position":1,"name":"هم‌افزا","item":"https://businesslink.ir/"},
{"@type":"ListItem","position":2,"name":"به‌روزرسانی","item":"https://businesslink.ir/updates.html"}]}
</script>'''
