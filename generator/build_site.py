#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Assemble the full multi-page HamAfza/BusinessLink site into download/."""
import os, sys, json, re, shutil
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
D = os.environ.get('SITE_OUT', '/home/z/my-project/download')
from site_lib import CSS, JS, ORG_JSONLD, page, SITE
from fa_text import fa_sanitize, latin_audit
import site_pages as P1
import site_pages2 as P2
import site_pages3 as P3
import site_pages4 as P4
import site_pages5 as P5
import site_pages6 as P6
import site_pages8 as P8
import site_pages9 as P9
import site_pages10 as P10
import site_pages11 as P11
import site_pages12 as P12
import site_pages13 as P13
import site_pages14 as P14
import site_pages15 as P15
import site_pages18 as P18
import site_pages19 as P19
import site_pages20 as P20
import site_pages21 as P21
from datetime import datetime, timedelta
import articles_reg as R
import article_lib as AL
from article_lib import TEHRAN as _TZ

NOW = datetime.now(_TZ)

# ---------- assets ----------
os.makedirs(f'{D}/assets', exist_ok=True)
open(f'{D}/assets/style.css', 'w').write(CSS)
open(f'{D}/assets/app.js', 'w').write(JS)

# docs (marketing plan downloads) — ASCII filenames for the site
os.makedirs(f'{D}/docs', exist_ok=True)
import shutil
for src, dst in [('/home/z/my-project/download/مارکتینگ پلن هم‌افزا.docx', f'{D}/docs/hamafza-marketing-plan.docx'),
                 ('/home/z/my-project/download/مارکتینگ پلن هم‌افزا.pdf', f'{D}/docs/hamafza-marketing-plan.pdf')]:
    if os.path.exists(src): shutil.copy(src, dst)

# manifest: brand color + BL icon
manifest = {
    "name": "هم‌افزا | HamAfza — BusinessLink.ir",
    "short_name": "هم‌افزا",
    "start_url": "/", "display": "standalone",
    "background_color": "#070B14", "theme_color": "#85ced1",
    "icons": [
        {"src": "/favicon-192.png", "sizes": "192x192", "type": "image/png"},
        {"src": "/apple-touch-icon.png", "sizes": "180x180", "type": "image/png"}
    ]
}
open(f'{D}/manifest.json', 'w', encoding='utf-8').write(json.dumps(manifest, ensure_ascii=False, indent=2))

def breadcrumb(path, name_fa, name_en):
    return f'''<script type="application/ld+json">
{{"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[
{{"@type":"ListItem","position":1,"name":"هم‌افزا","item":"{SITE}/"}},
{{"@type":"ListItem","position":2,"name":"{name_fa}","item":"{SITE}/{path}"}}]}}
</script>'''

def faq_jsonld():
    import site_pages as P
    qs = []
    for q, a, en_a in P.INDEX_FAQ:
        qs.append(json.dumps({'@type': 'Question', 'name': q,
                              'acceptedAnswer': {'@type': 'Answer', 'text': a}}, ensure_ascii=False))
    return '<script type="application/ld+json">\n{"@context":"https://schema.org","@type":"FAQPage","mainEntity":[' + ','.join(qs) + ']}\n</script>'

WEBSITE_JSONLD = ("""<script type="application/ld+json">
{"@context":"https://schema.org","@type":"WebSite","name":"هم‌افزا | HamAfza","alternateName":["BusinessLink","هم‌افزا"],"url":"%s/","inLanguage":["fa","en"],
"potentialAction":{"@type":"SearchAction","target":{"@type":"EntryPoint","urlTemplate":"%s/knowledge.html?q={search_term_string}"},"query-input":"required name=search_term_string"}}
</script>""" % (SITE, SITE))


def events_jsonld():
    """GEO: Event schema for the next chapter sessions — refreshed on every build (auto-publish keeps it fresh)."""
    import json as _json
    def next_sat(after):
        d = after + timedelta(days=((5 - after.weekday() + 7) % 7 or 7))
        return d
    evs = []
    d = next_sat(NOW)
    for i in range(2):
        evs.append(_json.dumps({'@type': 'Event', 'name': 'جلسهٔ هفتگی فصل قزوین هم‌افزا',
            'startDate': d.strftime('%Y-%m-%dT10:00:00+03:30'), 'endDate': d.strftime('%Y-%m-%dT11:00:00+03:30'),
            'eventAttendanceMode': 'https://schema.org/OfflineEventAttendanceMode',
            'eventStatus': 'https://schema.org/EventScheduled',
            'location': {'@type': 'Place', 'name': 'فصل بنیان‌گذار قزوین', 'address': {'@type': 'PostalAddress', 'addressLocality': 'قزوین', 'addressCountry': 'IR'}},
            'organizer': {'@id': 'https://businesslink.ir/#org'},
            'description': 'جلسهٔ ۶۰ دقیقه‌ای ارجاع با دستور جلسهٔ ساختارمند — از هر صنعت یک نفر، دو جلسهٔ مهمان رایگان.'}, ensure_ascii=False))
        d += timedelta(days=7)
    # first Saturday of the month after NOW
    nxt = (NOW.replace(day=28) + timedelta(days=6)).replace(day=1)
    d2 = next_sat(nxt)
    evs.append(_json.dumps({'@type': 'Event', 'name': 'نشست ماهانهٔ شبکه‌سازی هم‌افزا',
        'startDate': d2.strftime('%Y-%m-%dT17:00:00+03:30'), 'endDate': d2.strftime('%Y-%m-%dT19:00:00+03:30'),
        'eventAttendanceMode': 'https://schema.org/OfflineEventAttendanceMode',
        'eventStatus': 'https://schema.org/EventScheduled',
        'location': {'@type': 'Place', 'name': 'قزوین', 'address': {'@type': 'PostalAddress', 'addressLocality': 'قزوین', 'addressCountry': 'IR'}},
        'organizer': {'@id': 'https://businesslink.ir/#org'},
        'description': 'ایونت ماهانهٔ شبکه‌سازی ساختارمند با ثبت‌نام واقعی و ظرفیت محدود.'}, ensure_ascii=False))
    return ('<script type="application/ld+json">\n{"@context":"https://schema.org","@type":"ItemList",'
            '"itemListElement":[' + ','.join(evs) + ']}\n</script>')


def academy_jsonld():
    return ('<script type="application/ld+json">\n{"@context":"https://schema.org","@type":"Course",'
            '"name":"آکادمی هم‌افزا — مسیر ۴ سطحی شبکه‌سازی ارجاع‌محور",'
            '"description":"دورهٔ آموزشی چهار سطحی: شروع، ارجاع‌دهنده، رئیس فصل و مربی؛ هر سطح با آزمون و نشان — نسخهٔ ایرانی برنامهٔ موفقیت عضو (MSP) با الهام از استاندارد جهانی BNI.",'
            '"provider":{"@id":"https://businesslink.ir/#org"},"inLanguage":"fa",'
            '"hasCourseInstance":{"@type":"CourseInstance","courseMode":"online",'
            '"courseWorkload":"PT4H"}}\n</script>')


PAGES = [
    # (file, title_fa, desc_fa, body, ogtype, extra_jsonld)
    ('index.html',
     'هم‌افزا | بزرگ‌ترین سازمان شبکه‌سازی ایران — BusinessLink.ir',
     'هم‌افزا — سازمان شبکه‌سازی حرفه‌ای ایران: جامعهٔ B2B اعتبارسنجی‌شده، تطبیق هدفمند و جلسات هفتگی ارجاع، دوزبانه.',
     P1.INDEX_BODY, 'website', ORG_JSONLD + '\n' + faq_jsonld() + '\n' + WEBSITE_JSONLD),
    ('why.html',
     'چرا هم‌افزا؟ مقایسهٔ شفاف با گروه‌های تلگرامی و لینکدین — BusinessLink.ir',
     'چرا هم‌افزا از گروه‌های تلگرامی، لینکدین و رویدادهای حضوری مؤثرتر است؟ مقایسهٔ فیچر به فیچر + موتور هم‌افزایی ۱+۱>۲ و سیستم پیگیری ۴ تماس.',
     P1.WHY_BODY, 'website', ORG_JSONLD + '\n' + breadcrumb('why.html', 'چرا هم‌افزا', 'Why HamAfza')),
    ('zero-to-hundred.html',
     'صفر تا صد هم‌افزا؛ نقشهٔ پیاده‌سازی مدل BNI روی پلتفرم — BusinessLink.ir',
     'نقشهٔ گرافیکی ۷ گامی راه‌اندازی فصل ارجاع: هستهٔ اولیه، قیف عضویت و صندلی انحصاری، آموزش ورود، جلسهٔ هفتگی، ماشین ارجاع و TYFCB، تک‌به‌تک GAINS و چراغ فعالیت — benchmark روی BNI جهانی، اجرای نرم‌افزارمحور روی هم‌افزا.',
     P15.zero_body(), 'article', ORG_JSONLD + '\n' + P15.zero_jsonld() + '\n' + breadcrumb('zero-to-hundred.html', 'صفر تا صد هم‌افزا', 'Zero to Hundred')),
    ('validation.html',
     'اعتبارسنجی در هم‌افزا؛ پنج لایهٔ اعتماد پیش و پس از عضویت — BusinessLink.ir',
     'هم‌افزا برای اعتبارسنجی درست و دقیق چه کارهایی انجام می‌دهد؟ پنج لایه قبل از تأیید: فرم ساختارمند، مصاحبهٔ انسانی ۲۰ دقیقه‌ای مبتنی بر GAINS، جلسهٔ مهمانی، بررسی هیئت مؤسسین با اصل «از هر صنعت یک نفر» و تعهدنامهٔ کتبی؛ به‌همراه اعتبارسنجی رسمی (پروانه، هویت، سابقه) از ماه ششم و مکانیزم‌های مستمر پس از عضویت: چراغ فعالیت هفتگی، تمدید سالانه به‌عنوان داوری دوم و حذف اعضای غیرفعال.',
     P21.VALID_BODY, 'website', ORG_JSONLD + '\n' + P21.valid_jsonld() + '\n' + breadcrumb('validation.html', 'اعتبارسنجی', 'Validation')),
    ('features.html',
     'امکانات هم‌افزا — مرکز فرصت، تطبیق انسانی، جلسات ارجاع و آکادمی — BusinessLink.ir',
     'ده امکان کاربردی هم‌افزا: مرکز فرصت B2B ساختارمند، دایرکتوری اعتبارسنجی‌شده، تطبیق انسانی، جلسات هفتگی ارجاع، صندلی انحصاری صنعت، پروفایل GAINS، پرسش‌وپاسخ، Smart Connect، رویدادها و آکادمی.',
     P1.FEATURES_BODY, 'website', ORG_JSONLD + '\n' + breadcrumb('features.html', 'امکانات', 'Features')),
    ('events.html',
     'رویدادها، نشست‌های تخصصی و گفتگوهای تخصصی هم‌افزا — BusinessLink.ir',
     'ایونت شبکه‌سازی ماهانه، نشست تخصصی صنایع، گفتگوی تخصصی با متخصصان و جلسات هفتگی فصل‌ها — تقویم پایلوت ۹۰ روزه و دستور جلسهٔ ۶۰ دقیقه‌ای.',
     P1.EVENTS_BODY + P12.EVENTS_CAL, 'website', ORG_JSONLD + '\n' + events_jsonld() + '\n' + breadcrumb('events.html', 'رویدادها', 'Events')),
    ('knowledge.html',
     'پایگاه دانش هم‌افزا — هر شنبه، دوشنبه و چهارشنبه یک مقالهٔ جامع شبکه‌سازی B2B — BusinessLink.ir',
     'هر شنبه، دوشنبه و چهارشنبه ساعت ۸ صبح یک مقالهٔ جامع دربارهٔ توسعهٔ کسب‌وکار B2B، شبکه‌سازی ساختارمند و رشد فروش در بازار ایران؛ نوشتهٔ امیر متفکر، بنیان‌گذار هم‌افزا.',
     R.knowledge_body(NOW), 'website', ORG_JSONLD + '\n' + breadcrumb('knowledge.html', 'پایگاه دانش', 'Knowledge')),
    ('join.html',
     'عضویت در هم‌افزا — ۱۰۰ صندلی مؤسس — BusinessLink.ir',
     'سطوح عضویت هم‌افزا: عضو مؤسس (رایگان در پایلوت، فقط ۱۰۰ نفر)، حرفه‌ای و سازمانی — روال بررسی ۵ مرحله‌ای در حدود یک هفته.',
     P2.JOIN_BODY, 'website', ORG_JSONLD + '\n' + breadcrumb('join.html', 'عضویت', 'Membership')),
    ('about.html',
     'دربارهٔ هم‌افزا — چشم‌انداز بزرگ‌ترین سازمان شبکه‌سازی ایران — BusinessLink.ir',
     'داستان، چشم‌انداز و مأموریت هم‌افزا: ساختن بزرگ‌ترین سازمان شبکه‌سازی ایران با ۱٬۰۰۰ عضو در ۱۲ شهر — و چهار قاعدهٔ بنیادین. بنیان‌گذار: امیر متفکر.',
     P19.ABOUT_BODY_V2, 'website', ORG_JSONLD + '\n' + breadcrumb('about.html', 'دربارهٔ ما', 'About')),
    ('chapters.html',
     'فصل‌های هم‌افزا — صندلی انحصاری صنعت و جلسات هفتگی ارجاع — BusinessLink.ir',
     'فصل‌های هفتگی هم‌افزا با ساختار جهانی برای ایران: صندلی انحصاری هر صنعت، نور نیاز هفتگی، گفتگوهای ۱-۲-۱، نقشهٔ ۸ فصل پایلوت در ۷ شهر (قزوین — شهر بنیان‌گذار، تهران ×۲، اصفهان، شیراز، مشهد، تبریز، البرز) و راه‌اندازی فصل در شهر شما.',
     P4.CHAPTERS_BODY, 'website', ORG_JSONLD + '\n' + breadcrumb('chapters.html', 'فصل‌ها', 'Chapters')),
    ('find-a-chapter.html',
     'فصل خود را پیدا کنید — یابندهٔ تعاملی فصل‌های هم‌افزا — BusinessLink.ir',
     'فیلتر فصل‌های هم‌افزا بر اساس شهر، صنعت، روز و نوع جلسه؛ نقشهٔ پایلوت ایران و فرم مهمانی رایگان دو جلسه.',
     P9.FIND_BODY, 'website', ORG_JSONLD + '\n' + breadcrumb('find-a-chapter.html', 'فصل خود را پیدا کنید', 'Find a Chapter')),
    ('experience.html',
     'تجربهٔ هم‌افزا — سه راه تجربه قبل از عضویت — BusinessLink.ir',
     'سه راه تجربهٔ هم‌افزا قبل از عضویت: مهمانی دو جلسهٔ رایگان، مصاحبهٔ اعتبارسنجی ۲۰ دقیقه‌ای و شبیه‌سازی نور نیاز — دستور جلسهٔ ۶۰ دقیقه‌ای فصل.',
     P9.EXPERIENCE_BODY, 'website', ORG_JSONLD + '\n' + breadcrumb('experience.html', 'تجربهٔ هم‌افزا', 'Experience')),
    ('start-a-chapter.html',
     'تأسیس فصل هم‌افزا در شهر شما — BusinessLink.ir',
     'چهار گام تأسیس فصل هم‌افزا: گفت‌وگو با تیم بنیان‌گذار، جلسهٔ علاقه‌مندان، هستهٔ راه‌اندازی ۶ هفته‌ای و لانچ رسمی — درخواست راهبری شهر.',
     P9.START_BODY, 'website', ORG_JSONLD + '\n' + breadcrumb('start-a-chapter.html', 'تأسیس فصل', 'Start a Chapter')),
    ('member.html',
     'پورتال عضو هم‌افزا — ورود با موبایل و پروفایل GAINS — BusinessLink.ir',
     'پورتال عضو پایلوت هم‌افزا: ورود با شمارهٔ موبایل و کد تأیید، پروفایل GAINS قابل ویرایش (اهداف، دستاوردها، علایق، شبکه‌ها، مهارت‌ها) و خروجی JSON برای مصاحبهٔ اعتبارسنجی.',
     P10.MEMBER_BODY, 'website', ORG_JSONLD + '\n' + breadcrumb('member.html', 'پورتال عضو', 'Member Portal')),
    ('members.html',
     'دایرکتوری اعضای تأییدشدهٔ هم‌افزا — از هر صنعت یک نفر — BusinessLink.ir',
     'دایرکتوری اعضای تأییدشدهٔ هم‌افزا با جست‌وجو: نام کوچک، صنعت و فصل — شروع با فصل بنیان‌گذار قزوین. شمارهٔ تماس هرگز منتشر نمی‌شود.',
     P10.DIRECTORY_BODY, 'website', ORG_JSONLD + '\n' + breadcrumb('members.html', 'دایرکتوری اعضا', 'Member Directory')),
    ('referral.html',
     'موتور ارجاع هم‌افزا — ارجاع ۳۰ ثانیه‌ای، ردیابی تا قرارداد — BusinessLink.ir',
     'موتور ارجاع «هم‌افزا لایت»: فرم ثبت ارجاع ۳۰ ثانیه‌ای (چه کسی، چه نیاز، چه فوریت) و مسیر پیگیری ۴ مرحله‌ای با مالک مشخص: تماس ← جلسه ← پیش‌فاکتور ← قرارداد. بدون کاغذ و بدون تلگرام.',
     P11.REFERRAL_BODY, 'website', ORG_JSONLD + '\n' + breadcrumb('referral.html', 'موتور ارجاع', 'Referral Engine')),
    ('president.html',
     'داشبورد رئیس فصل هم‌افزا — حضور، تراز ارجاع، گزارش ماهانه — BusinessLink.ir',
     'داشبورد رئیس فصل هم‌افزا برای فصل بنیان‌گذار قزوین: حضور هفتگی، ارجاع‌های داده/گرفته، چراغ‌های فرصت و گزارش ماهانهٔ قابل ذخیره به PDF.',
     P11.PRESIDENT_BODY, 'website', ORG_JSONLD + '\n' + breadcrumb('president.html', 'داشبورد رئیس فصل', 'President Dashboard')),
    ('regional.html',
     'رشد منطقه‌ای هم‌افزا — مدل National Director برای شرق‌میانه و ترکیه — BusinessLink.ir',
     'هم‌افزا در دو زبان عربی و ترکی: مدل فرنشایز National Director — حق انحصار تأسیس و بهره‌برداری از شبکه در هر کشور، با آموزش کامل، پورتال عضو، موتور ارجاع و داشبورد رئیس فصل.',
     P19.REGIONAL_BODY_V2, 'website', ORG_JSONLD + '\n' + breadcrumb('regional.html', 'رشد منطقه‌ای', 'Regional Growth')),
    ('partner.html',
     'برنامهٔ پارتنر هم‌افزا — ارجاع در مقیاس برای برندها — BusinessLink.ir',
     'برندها برای دسترسی به جریان ارجاع از پیش تأییدشدهٔ شبکهٔ هم‌افزا پول می‌دهند: ۴ گام عضویت پارتنر، پکیج‌های اسپانسری برنزی/نقره‌ای/طلایی و گزارش ماهانهٔ تراز ارجاع.',
     P13.PARTNER_BODY, 'website', ORG_JSONLD + '\n' + breadcrumb('partner.html', 'برنامهٔ پارتنر', 'Partner Program')),
    ('store.html',
     'فروشگاه برندینگ هم‌افزا — پوشاک، استند فصل، هدایای ارجاع — BusinessLink.ir',
     'کاتالوگ برندینگ فصل‌های پایلوت هم‌افزا: ت‌شرت و پولوشرت، استند پارچه‌ای فصل، نشان صندلی صنعت و هدایای ارجاع — سفارش آنلاین، پرداخت و تحویل حضوری.',
     P13.STORE_BODY, 'website', ORG_JSONLD + '\n' + breadcrumb('store.html', 'فروشگاه برندینگ', 'Brand Store')),
    ('media.html',
     'رسانه و خبر هم‌افزا — سرگذشت پروژه، پادکست، کیت رسانه‌ای — BusinessLink.ir',
     'اتاق خبر هم‌افزا: نقاط عطف واقعی پروژه، برنامهٔ پادکست ده‌اپیزودی و کیت رسانه‌ای با لوگوهای رسمی.',
     P13.MEDIA_BODY, 'website', ORG_JSONLD + '\n' + breadcrumb('media.html', 'رسانه و خبر', 'Media & Press')),
    ('academy.html',
     'آکادمی هم‌افزا — آموزش شبکه‌سازی ساختارمند و مسیر اتصال‌گر ارشد — BusinessLink.ir',
     'آکادمی هم‌افزا: مسیر یادگیری ۴ سطحی از مهمان تا اتصال‌گر ارشد، کارگاه GAINS، مقالات هفتگی، گفتگوهای تخصصی و نشست‌های صنایع — آموزش جزء عضویت است.',
     P4.ACADEMY_BODY + P12.ACADEMY_PATH, 'website', ORG_JSONLD + '\n' + academy_jsonld() + '\n' + breadcrumb('academy.html', 'آکادمی', 'Academy')),
    ('guide.html',
     'شبکه‌سازی B2B در ایران — راهنمای کامل و عملی ۱۴۰۵ — BusinessLink.ir',
     'راهنمای کامل شبکه‌سازی B2B ایران: چرا ارجاع از سرد تماس قوی‌تر است، مقایسهٔ تلگرام/لینکدین/رویداد، روش پروفایل GAINS، چرخهٔ پیگیری ۴ تماس و چک‌لیست عملی همین هفته.',
     P4.GUIDE_BODY, 'article', breadcrumb('guide.html', 'راهنمای شبکه‌سازی', 'Guide') + '\n' + ORG_JSONLD),
    ('canvas.html',
     'بوم مدل کسب‌وکار هم‌افزا — نُه بلوک در یک نگاه — BusinessLink.ir',
     'بوم مدل کسب‌وکار گرافیکی هم‌افزا: شرکای کلیدی، فعالیت‌ها، ارزش پیشنهادی، مشتریان، کانال‌ها، منابع، هزینه‌ها و جریان‌های درآمدی — در یک صفحهٔ تصویری.',
     P8.CANVAS_BODY, 'website', ORG_JSONLD + '\n' + breadcrumb('canvas.html', 'بوم مدل کسب‌وکار', 'Business Model Canvas')),
    ('business.html',
     'بیزینس پلن هم‌افزا — فرصت سرمایه‌گذاری اولیه — BusinessLink.ir',
     'پیچ دک آنلاین هم‌افزا برای سرمایه‌گذاران: مسئله، راه‌حل، بازار، مدل درآمدی، اهداف، رقابت، پیش‌بینی مالی سه‌ساله، تیم و درخواست سرمایه — با اعداد شفاف.',
     P3.BUSINESS_BODY, 'website', ORG_JSONLD + '\n' + breadcrumb('business.html', 'بیزینس پلن', 'Business Plan')),
    ('marketing.html',
     'مارکتینگ پلن هم‌افزا — استراتژی رشد و کانال‌ها — BusinessLink.ir',
     'مارکتینگ پلن کامل هم‌افزا در یک صفحه: جایگاه‌سازی، مخاطب هدف، چهار ستون کانال، تخصیص بودجه، تقویم ۹۰ روزه و داشبورد KPI — به‌همراه دانلود سند Word و PDF.',
     P3.MARKETING_BODY, 'website', ORG_JSONLD + '\n' + breadcrumb('marketing.html', 'مارکتینگ پلن', 'Marketing Plan')),
    ('privacy.html',
     'سیاست حفظ حریم خصوصی هم‌افزا — دادهٔ شما، کنترل شما — BusinessLink.ir',
     'سیاست حریم خصوصی هم‌افزا به زبان ساده: چه داده‌هایی جمع می‌کنیم، چرا، رضایت در معرفی‌ها، بدون کوکی ردیابی، حقوق کاربران و پاسخ در ۷۲ ساعت.',
     P5.PRIVACY_BODY, 'website', ORG_JSONLD),
    ('updates.html',
     'به‌روزرسانی‌های هم‌افزا — تاریخچهٔ کامل نسخه‌ها از تولد ایده تا امروز — BusinessLink.ir',
     'تاریخچهٔ کامل به‌روزرسانی‌های هم‌افزا با تاریخ: از تولد ایده در ۵ فروردین ۱۴۰۴ تا امروز — هر قابلیت، هر صفحه و هر تغییر در پلتفرم، فصل‌ها و پایگاه دانش.',
     P20.updates_body(), 'website', ORG_JSONLD + '\n' + P20.UPDATES_JSONLD),
    ('terms.html',
     'قوانین و شرایط استفاده از هم‌افزا — BusinessLink.ir',
     'قوانین عضویت و استفاده از هم‌افزا: صندلی انحصاری صنعت، ممنوعیت اسپم، محرمانگی، هویت واقعی، بدون تضمین نتیجه، مالکیت فکری و زبان مرجع.',
     P5.TERMS_BODY, 'website', ORG_JSONLD),
    ('contact.html',
     'تماس با هم‌افزا — عضویت، رویدادها و همکاری — BusinessLink.ir',
     'تلفن، واتساپ، تلگرام و فرم درخواست عضویت هم‌افزا — پاسخ شخصی و سریع.',
     P2.CONTACT_BODY, 'website', ORG_JSONLD + '\n' + breadcrumb('contact.html', 'تماس', 'Contact')),
]

PAGES += P18.step_pages()

print('=== building pages ===')
for fn, t, d, body, og, jl in PAGES:
    html = fa_sanitize(page(t, d, fn, body, og, jl))
    open(os.path.join(D, fn), 'w', encoding='utf-8').write(html)
    print(f'  {fn}: {len(html)//1024} KB')

# ---------- knowledge base articles (auto-published, Sat/Mon/Wed 08:00 Tehran) ----------
published = sorted([a for a in R.ARTICLES if a['pub'] <= NOW], key=lambda x: x['pub'])
print(f'=== articles: {len(published)} published / {len(R.ARTICLES)} total (now: {NOW.isoformat()}) ===')
ART_FILES = []
for a in R.ARTICLES:
    if a['pub'] > NOW:
        print(f'  scheduled: {a["slug"]} -> {a["pub"].isoformat()} (not built yet)')
        continue
    hero, body, toc = R.process_article(a, published)
    full = hero + body
    t = a['title_fa'] + ' — پایگاه دانش هم‌افزا | BusinessLink.ir'
    jl = R.article_jsonld(a) + '\n' + R.breadcrumb_jsonld(a) + '\n' + R.faq_jsonld(a) + '\n' + ORG_JSONLD
    html = page(t, a['desc_fa'], a['slug'] + '.html', full, 'article', jl)
    tag_meta = '\n'.join(
        f'<meta property="article:tag" content="{en}">\n<meta property="article:tag" content="{fa}">'
        for fa, en, _ in a['tags'])
    html = html.replace('property="og:type" content="article">',
        ('property="og:type" content="article">\n<meta property="article:published_time" content="{}">\n'
         '<meta property="article:modified_time" content="{}">\n<meta property="article:author" content="https://amirmotefaker.ir">\n'
         '<meta property="article:section" content="شبکه‌سازی و توسعهٔ B2B">\n{tag_meta}'
         ).format(a['pub'].isoformat(), a['pub'].isoformat(), tag_meta=tag_meta))
    html = fa_sanitize(html)
    open(os.path.join(D, a['slug'] + '.html'), 'w', encoding='utf-8').write(html)
    ART_FILES.append(a['slug'] + '.html')
    print(f'  {a["slug"]}.html: {len(html)//1024} KB · TOC {len(toc)} sections')

# ---------- 301 redirects: old slugs → SEO slugs (CF Pages _redirects + fallback stubs) ----------
oldmap = {a['old']: a['slug'] for a in R.ARTICLES if a.get('old') and a['pub'] <= NOW}
red_lines = []
for old, new in oldmap.items():
    red_lines.append(f'/{old}\t/{new}.html\t301')
    red_lines.append(f'/{old}.html\t/{new}.html\t301')
    stub = ('<!doctype html>\n<html lang="fa" dir="rtl">\n<head>\n<meta charset="utf-8">\n'
            f'<meta http-equiv="refresh" content="0; url=/{new}.html">\n'
            f'<link rel="canonical" href="{SITE}/{new}.html">\n<meta name="robots" content="noindex">\n'
            f'<title>انتقال به {new} | هم‌افزا</title>\n</head>\n<body>\n'
            f'<p style="font-family:sans-serif">این مقاله به آدرس جدید منتقل شده است: <a href="/{new}.html">{new}.html</a></p>\n'
            '<script>location.replace("/' + new + '.html")</script>\n</body>\n</html>')
    open(os.path.join(D, old + '.html'), 'w', encoding='utf-8').write(stub)
open(f'{D}/_redirects', 'w', encoding='utf-8').write('\n'.join(red_lines) + '\n')
print(f'  redirects: {len(oldmap)} old slugs → new (301)')

# ---------- 404 ----------
err = fa_sanitize(page('۴۰۴ — صفحه یافت نشد | هم‌افزا', 'صفحهٔ موردنظر یافت نشد.', '404.html', P2.ERR404_BODY, 'website', ''))
err = err.replace('name="robots" content="index, follow, max-image-preview:large, max-snippet:-1"',
                  'name="robots" content="noindex"')
open(f'{D}/404.html', 'w', encoding='utf-8').write(err)
print('  404.html built')

# ---------- sitemap ----------
urls = ['index.html', 'why.html', 'zero-to-hundred.html', 'validation.html', 'features.html', 'chapters.html', 'events.html', 'academy.html',
        'knowledge.html', 'guide.html', 'canvas.html', 'business.html', 'marketing.html', 'join.html',
        'step-1-core-group.html', 'step-2-membership-funnel.html', 'step-3-member-success-program.html', 'step-4-weekly-meeting.html', 'step-5-referral-machine.html', 'step-6-gains-one-to-one.html', 'step-7-traffic-lights-power-of-one.html',
        'about.html', 'contact.html', 'privacy.html', 'terms.html', 'updates.html'] + ART_FILES
pri = {'index.html': '1.0', 'why.html': '0.9', 'zero-to-hundred.html': '0.9', 'join.html': '0.9', 'business.html': '0.9', 'marketing.html': '0.8',
       **{f'step-{i}-{s}.html': '0.8' for i, s in [(1,'core-group'),(2,'membership-funnel'),(3,'member-success-program'),(4,'weekly-meeting'),(5,'referral-machine'),(6,'gains-one-to-one'),(7,'traffic-lights-power-of-one')]},
       'chapters.html': '0.9', 'academy.html': '0.8', 'guide.html': '0.9', 'updates.html': '0.8'}
byfile = {a['slug'] + '.html': a for a in R.ARTICLES}
items = []
for u in urls:
    loc = SITE + ('/' if u == 'index.html' else '/' + u)
    lm = byfile[u]['pub'].strftime('%Y-%m-%d') if u in byfile else NOW.strftime('%Y-%m-%d')
    items.append(f'  <url><loc>{loc}</loc><lastmod>{lm}</lastmod><changefreq>weekly</changefreq><priority>{pri.get(u, "0.7")}</priority></url>')
sitemap = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + '\n'.join(items) + '\n</urlset>'
open(f'{D}/sitemap.xml', 'w', encoding='utf-8').write(sitemap)
open(f'{D}/rss.xml', 'w', encoding='utf-8').write(R.rss(NOW))

# dash-free rule also applies to feed text (URLs contain no dashes)
for txt_fn in ('rss.xml',):
    p = os.path.join(D, txt_fn)
    if os.path.exists(p):
        t = open(p, encoding='utf-8').read()
        for a, b in (('۱-۲-۱', 'تک‌به‌تک'), ('1-2-1', 'تک‌به‌تک'), ('۴۰-۲۵-۲۰-۱۵', '۴۰ به ۲۵ به ۲۰ به ۱۵'),
                     ('بده-بگیر', 'بده و بگیر'), ('—', '،'), ('–', '،'), ('--', '،')):
            t = t.replace(a, b)
        open(p, 'w', encoding='utf-8').write(t)
print('  sitemap.xml:', len(urls), 'urls · rss.xml:', len(published), 'items')

# ---------- llms.txt: deterministic generation (header + articles + pages) ----------
# بخش «صفحات» از رجیستری PAGES ساخته می‌شود؛ دیگر به حالت فایل خروجی قبلی وابسته نیست.
art_lines = []
for a in sorted(R.ARTICLES, key=lambda x: x['pub']):
    st = 'منتشرشده' if a['pub'] <= NOW else 'زمان‌بندی‌شده'
    art_lines.append(f"- [/{a['slug']}]({SITE}/{a['slug']}.html): {a['title_fa']} ({st} — {AL.fa_date(a['pub'])})")

page_lines = []
for fn, _t, _d, _body, _og, _jl in PAGES:
    if fn == 'index.html':
        page_lines.append('- [/](https://businesslink.ir/): معرفی سازمان، ICP دقیق (به درد چه کسانی می‌خورد و چه کسانی نمی‌خورد)، اهداف عددی، امکانات، رویدادها، FAQ')
    else:
        slug = fn[:-len('.html')]
        page_lines.append(f"- [/{slug}]({SITE}/{fn}): {_d}")

llm = (
    '# هم‌افزا (HamAfza) — BusinessLink.ir\n\n'
    '> هم‌افزا سازمان شبکه‌سازی B2B ایران به سبک BNI: فصل‌های هفتگی ارجاع با صندلی انحصاری صنعت، '
    'موتور ارجاع با چرخهٔ پیگیری ۴ تماس، تک‌به‌تک GAINS، آکادمی شبکه‌سازی و داشبورد رئیس فصل — '
    'دوزبانه (فارسی/انگلیسی). دامنهٔ رسمی: businesslink.ir — بنیان‌گذار: امیر متفکر.\n\n'
    '## مقالات پایگاه دانش\n' + '\n'.join(art_lines) + '\n\n'
    '## صفحات\n' + '\n'.join(page_lines) + '\n'
)
open(f'{D}/llms.txt', 'w', encoding='utf-8').write(llm)
print('  llms.txt: deterministic build,', len(art_lines), 'articles,', len(page_lines), 'pages')

# ---------- llms-full.txt: full FAQ text of published articles (GEO for LLM answers) ----------
full = ['# هم‌افزا (HamAfza) — BusinessLink.ir · llms-full.txt',
        '',
        '> نسخهٔ کامل پاسخ‌های استاندارد پایگاه دانش. نقل با ذکر منبع businesslink.ir آزاد است.',
        '']
for a in sorted(R.ARTICLES, key=lambda x: x['pub']):
    if a['pub'] > NOW:
        continue
    full.append(f"## {a['title_fa']}")
    full.append(f"URL: {SITE}/{a['slug']}.html")
    full.append(f"خلاصه: {a['desc_fa']}")
    full.append('')
    for q_fa, q_en, a_fa, a_en in a['faq']:
        full.append(f"### {q_fa}")
        full.append(re.sub('<[^>]+>', '', a_fa))
        full.append('')
open(f'{D}/llms-full.txt', 'w', encoding='utf-8').write('\n'.join(full) + '\n')
print(f'  llms-full.txt: {len(full)} lines')

# ---------- robots (keep AI-crawler-friendly version) ----------
open(f'{D}/robots.txt', 'w').write('''# هم‌افزا (HamAfza) — BusinessLink.ir
User-agent: *
Allow: /
Disallow: /admin.html

User-agent: GPTBot
Allow: /
User-agent: OAI-SearchBot
Allow: /
User-agent: ChatGPT-User
Allow: /
User-agent: ClaudeBot
Allow: /
User-agent: Claude-SearchBot
Allow: /
User-agent: Claude-User
Allow: /
User-agent: anthropic-ai
Allow: /
User-agent: PerplexityBot
Allow: /
User-agent: Perplexity-User
Allow: /
User-agent: Google-Extended
Allow: /
User-agent: Applebot-Extended
Allow: /
User-agent: meta-externalagent
Allow: /
User-agent: cohere-ai
Allow: /
User-agent: YouBot
Allow: /

Sitemap: https://businesslink.ir/sitemap.xml
''')
print('  robots.txt OK')

# ---------- patch admin.html: BL mark + favicon ----------
adm_path = f'{D}/admin.html'
if not os.path.exists(adm_path):
    # CI: admin.html is a committed repo file — take it from the generator's parent dir
    _src_adm = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'admin.html')
    if os.path.exists(_src_adm):
        shutil.copy(_src_adm, adm_path)
adm = open(adm_path, encoding='utf-8').read()
# empty-value placeholders in the CRM tables/selects: «—» → Persian words
adm = adm.replace("||'—'", "||'نامشخص'").replace('||"—"', '||"نامشخص"')
adm = adm.replace('<option value="">—</option>', '<option value="">انتخاب کنید</option>')
BL_INLINE = '<svg width="{w}" height="{w}" viewBox="0 0 100 100" aria-hidden="true"><g fill="none" stroke-linecap="round" stroke-linejoin="round" stroke-width="11"><path d="M19 18 V82" stroke="#fff"/><path d="M19 18 H48 A16 16 0 0 1 48 50" stroke="#fff"/><path d="M19 82 H52 A16 16 0 0 0 52 50" stroke="#fff"/><path d="M78 18 V82 H94" stroke="#fff"/><path d="M19 50 H78" stroke="#2DD4A8"/></g></svg>'
pat = re.compile(r'<svg width="(?P<w>\d+)" height="\d+" viewBox="0 0 (?:24|64) 64"[^>]*>.*?</svg>', re.S)
adm, n = pat.subn(lambda m: BL_INLINE.format(w=m.group('w')), adm)
print('  admin.html: replaced', n, 'logo marks with BL')
adm = fa_sanitize(adm)          # visible fa text: Persian digits + no dashes
open(adm_path, 'w', encoding='utf-8').write(adm)

# ---------- PWA files (phase 6) ----------
import shutil
_pwa_src = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'pwa')
if not os.path.isdir(_pwa_src):
    _pwa_src = os.path.dirname(os.path.abspath(__file__))  # fallback: files live in generator/
for f in ['manifest.json', 'sw.js', 'offline.html']:
    shutil.copy(os.path.join(_pwa_src, f), os.path.join(D, f))
print('PWA files copied')

# ---------- sanity checks ----------
print('=== sanity ===')
for fn, *_ in PAGES + [(f,) for f in ART_FILES]:
    s = open(os.path.join(D, fn), encoding='utf-8').read()
    assert s.count('<html') == 1 and '</html>' in s, fn
    assert 'data-en' in s, fn + ' missing data-en'
    assert 'amirmotefaker.ir' in s, fn + ' missing author link'
    # no unescaped broken attrs
    assert 'data-en="Founder — <a' not in s  # broken attr check (contact's plain "Founder's website" is fine)
print('all pages OK: html structure + data-en + author link present')
print('=== latin audit (visible Persian text) ===')
import json as _json
for fn, *_ in PAGES + [(f,) for f in ART_FILES]:
    html = open(os.path.join(D, fn), encoding='utf-8').read()
    la = latin_audit(html)
    if la:
        print(f'  {fn}: ' + _json.dumps({k: v[:80] for k, v in sorted(la.items())[:12]}, ensure_ascii=False))
print('audit done')
