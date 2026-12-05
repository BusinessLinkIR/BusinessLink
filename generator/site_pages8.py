#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v2.9 — بوم مدل کسب‌وکار هم‌افزا: بازسازی کامل طبق قالب کلاسیک Alexander Osterwalder
(Strategyzer BMC) — شبکهٔ ۹ بلوکی، نوار سرصفحهٔ متادیتا، سؤال‌های راهنمای هر بلوک، آیکون مونوکروم."""

def _svg(path_d, extra=''):
    return f'<svg viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{extra}{path_d}</svg>'

IC = {
    'kp':  _svg('<path d="M10 13a5 5 0 0 0 7.5.5l3-3a5 5 0 0 0-7-7l-1.7 1.7"/><path d="M14 11a5 5 0 0 0-7.5-.5l-3 3a5 5 0 0 0 7 7l1.7-1.7"/>'),          # link
    'ka':  _svg('<rect x="3" y="3" width="18" height="18" rx="4"/><path d="M8 12.5l3 3 5.5-6"/>'),                                                        # checkbox
    'kr':  _svg('<path d="M4 20V10l8-6 8 6v10"/><path d="M4 20h16"/><path d="M10 20v-6h4v6"/>'),                                                          # resources/building
    'vp':  _svg('<rect x="3" y="8" width="18" height="4" rx="1"/><path d="M5 12v9h14v-9"/><path d="M12 8v13"/><path d="M12 8c-2.5 0-4-1.2-4-3 0-1.4 1-2 2-2 1.7 0 2 2.2 2 5zm0 0c2.5 0 4-1.2 4-3 0-1.4-1-2-2-2-1.7 0-2 2.2-2 5z"/>'),  # gift
    'cr':  _svg('<path d="M12 21C7 16.6 3 13.3 3 9.3 3 6.4 5.2 4.5 7.7 4.5c1.7 0 3.3.9 4.3 2.3 1-1.4 2.6-2.3 4.3-2.3 2.5 0 4.7 1.9 4.7 4.8 0 4-4 7.3-9 11.7z"/>'),  # heart
    'ch':  _svg('<path d="M1 8h13v10H1z"/><path d="M14 11h5l3 3v4h-8"/><circle cx="6" cy="20" r="2"/><circle cx="17" cy="20" r="2"/>'),                  # truck
    'cs':  _svg('<circle cx="8.5" cy="8" r="3"/><circle cx="15.5" cy="8" r="3"/><path d="M3 20c0-3 2.5-5 5.5-5s5.5 2 5.5 5"/><path d="M14.5 15.2c3.5.2 6.5 1.9 6.5 4.8"/>'),  # people
    'cost':_svg('<path d="M20.6 13.4 13.4 20.6a2 2 0 0 1-2.8 0L3 13V3h10l7.6 7.6a2 2 0 0 1 0 2.8z"/><circle cx="7.5" cy="7.5" r="1.6"/>'),               # tag
    'rev': _svg('<path d="M12 3v2"/><path d="M8 5h8l2 5.5c0 1.6-1.6 2.5-3 2.5s-3-.9-3-2.5"/><path d="M13 13h-2"/>'),                                      # money bag (simplified)
    'rev2':_svg('<path d="M9 5h6l3 6c0 2-2 3-3.5 3S11 13 11 11z" transform="translate(-1 1)"/><path d="M6 21h12"/><path d="M9 21c0-4 1.5-6 3-8 1.5 2 3 4 3 8"/>'),  # money bag full
}

def _blk(cls, num, icon, fa_t, en_t, q_fa, q_en, items):
    lis = ''.join(f'<li data-en="{ie}">{i}</li>' for i, ie in items)
    return f'''<div class="bmc-b {cls} reveal">
<div class="bmc-top"><span class="bmc-ic">{icon}</span><b data-en="{en_t}">{fa_t}</b><span class="bmc-n">{num}</span></div>
<p class="bmc-q" data-en="{q_en}">{q_fa}</p>
<ul>{lis}</ul>
</div>'''

CANVAS_BODY = f'''
<header class="page-head hero-full" style="background-image:url('/assets/img/hero-canvas.jpg')"><div class="container">
<span class="kicker reveal" data-en="BUSINESS MODEL CANVAS">بوم مدل کسب‌وکار</span>
<h1 class="reveal" data-en-html="HamAfza Business Model <span class='grad-txt'>on one page</span>">بوم مدل کسب‌وکار هم‌افزا در <span class="grad-txt">یک نگاه</span></h1>
<p class="hero-sub reveal" data-en="The classic Osterwalder canvas, filled with the HamAfza model: nine blocks, one page — the blueprint behind Iran's largest verified B2B network.">قالب کلاسیک الکساندر اوستروالدِر، پرشده با مدل هم‌افزا: نه بلوک، یک صفحه — نقشهٔ راه بومی که پشت بزرگ‌ترین شبکهٔ اعتبارسنجی‌شدهٔ B2B ایران ساخته می‌شود.</p>
</div></header>

<section><div class="container" style="max-width:1240px">

<div class="bmc-poster reveal">
<div class="bmc-band">
<h2 data-en="The Business Model Canvas">بوم مدل کسب‌وکار</h2>
<div class="bmc-meta">
<div><span data-en="Designed for">طراحی‌شده برای</span><b data-en="HamAfza (BusinessLink.ir)">هم‌افزا (BusinessLink.ir)</b></div>
<div><span data-en="Designed by">طراح</span><b data-en="Amir Motefaker">امیر متفکر</b></div>
<div><span data-en="Date">تاریخ</span><b data-en="Azar 1405">آذر ۱۴۰۵</b></div>
<div><span data-en="Version">نسخه</span><b>۲٫۹</b></div>
</div>
</div>

<div class="bmc-canvas">
{_blk('bmc-kp', '۵', IC['kp'], 'شرکای کلیدی', 'Key Partners', 'چه کسانی شرکای کلیدی ما هستند؟ از آن‌ها چه منابع و فعالیت‌هایی به دست می‌آوریم؟', 'Who are our key partners? Which key resources do we acquire from them?', [
    ('فضاهای کار اشتراکی برای برگزاری جلسات فصل‌ها', 'Coworking spaces for chapter meetings'),
    ('مشاوران و منتورهای تخصصی B2B', 'B2B consultants and mentors'),
    ('اتاق‌های بازرگانی و انجمن‌های صنعتی', 'Chambers of commerce and industry associations'),
    ('توسعه‌دهندگان نرم‌افزار برای پلتفرم تطبیق', 'Software developers for the matching platform'),
    ('تولیدکنندگان محتوای B2B (شرکای تبلیغاتی)', 'B2B content producers (advertising partners)'),
])}
{_blk('bmc-ka', '۶', IC['ka'], 'فعالیت‌های کلیدی', 'Key Activities', 'چه فعالیت‌هایی ارزش پیشنهادی ما را می‌سازند؟', 'Which key activities do our value propositions require?', [
    ('اعتبارسنجی و پذیرش اعضا', 'Member vetting and admission'),
    ('برگزاری جلسات هفتگی ارجاع ساختاریافته', 'Running structured weekly referral meetings'),
    ('تطبیق هوشمند: الگوریتم به‌همراه تیم همیار', 'Smart matching: algorithm plus the Hamivar team'),
    ('پیگیری فرصت‌ها تا رسیدن به قرارداد (چرخهٔ ۴ تماسه)', 'Following opportunities until a deal (the 4-touch cycle)'),
    ('سنجش مداوم شاخص‌های تناسب محصول و بازار', 'Continuous product-market fit tracking'),
])}
{_blk('bmc-kr', '۷', IC['kr'], 'منابع کلیدی', 'Key Resources', 'چه منابعی ارزش پیشنهادی را ممکن می‌کنند؟', 'Which key resources do our value propositions require?', [
    ('شبکهٔ انسانی: ۱۰۰ عضو مؤسس', 'Human network: 100 founding members'),
    ('سیستم تطبیق: الگوریتم به‌همراه تیم انسانی', 'Matching system: algorithm plus human team'),
    ('تیم اجرایی: راهبر و همیاران', 'Execution team: lead and Hamivar assistants'),
    ('اعتبار و اعتماد برند', 'Brand equity and trust'),
    ('پلتفرم وب بیزینس‌لینک', 'The BusinessLink web platform'),
])}
{_blk('bmc-vp', '۱', IC['vp'], 'ارزش پیشنهادی', 'Value Propositions', 'چه ارزشی به مشتری می‌دهیم؟ کدام مسئلهٔ مشتری را حل می‌کنیم؟ چرا ما؟', 'What value do we deliver? Which customer problems are we solving? Why us?', [
    ('انحصار صنعتی: بدون رقیب مستقیم در شبکه', 'Industry exclusivity: no direct competitor in your network'),
    ('نتیجه‌محوری: از ارتباط تا قرارداد، نه فقط گفتگو', 'Outcome-driven: from contact to contract, not just chat'),
    ('صرفه‌جویی در زمان: تطبیق هوشمند به‌جای جستجوی کورکورانه', 'Time saved: smart matching instead of blind searching'),
    ('اعتمادپذیری: همهٔ اعضا احراز هویت و اعتبارسنجی‌شده‌اند', 'Trustworthiness: every member is verified and vetted'),
    ('بومی‌سازی کامل: سازگار با فرهنگ تجارت B2B ایران', 'Fully localized: built for Iranian B2B culture'),
])}
{_blk('bmc-cr', '۴', IC['cr'], 'روابط با مشتری', 'Customer Relationships', 'هر بخش مشتری چه نوع رابطه‌ای از ما انتظار دارد؟', 'What type of relationship does each customer segment expect?', [
    ('مدیر حساب اختصاصی برای اعضای ویژه', 'Dedicated account manager for VIP members'),
    ('گروه تلگرامی تاپیک‌بندی‌شده و بدون اسپم', 'Topic-structured, spam-free Telegram group'),
    ('گزارش‌های دوره‌ای از میزان پیشرفت فرصت‌ها', 'Periodic reports on opportunity progress'),
    ('وبینارها و رویدادهای حضوری دوره‌ای', 'Recurring webinars and in-person events'),
])}
{_blk('bmc-ch', '۳', IC['ch'], 'کانال‌ها', 'Channels', 'از طریق کدام کانال‌ها به بخش‌های مشتری می‌رسیم؟', 'Through which channels do our customer segments want to be reached?', [
    ('کانال‌ها و گروه‌های تخصصی تلگرام', 'Telegram channels and groups'),
    ('وب‌سایت رسمی و لندینگ‌پیج‌های کمپین', 'Official website and campaign landing pages'),
    ('معرفی توسط اعضا (تبلیغ دهان‌به‌دهان)', 'Member referrals (word of mouth)'),
    ('رویدادهای حضوری و لینکدین', 'In-person events and LinkedIn'),
])}
{_blk('bmc-cs', '۲', IC['cs'], 'بخش‌های مشتری', 'Customer Segments', 'برای چه کسانی ارزش می‌سازیم؟ مهم‌ترین مشتریان ما چه کسانی‌اند؟', 'For whom are we creating value? Who are our most important customers?', [
    ('صاحبان کسب‌وکارهای کوچک و متوسط و شرکت‌های B2B', 'SME owners and B2B businesses'),
    ('مدیران ارشد سازمان‌ها', 'Senior executives (C-Level)'),
    ('مدیران فروش و توسعه بازار', 'Sales and business development managers'),
    ('استارتاپ‌های B2B در مرحلهٔ رشد', 'Growth-stage B2B startups'),
    ('تأمین‌کنندگان و پیمانکاران صنعتی', 'Suppliers and industrial contractors'),
])}
{_blk('bmc-cost', '۸', IC['cost'], 'ساختار هزینه‌ها', 'Cost Structure', 'مهم‌ترین هزینه‌های ذاتی مدل کدام‌اند؟', 'What are the most important costs inherent in our business model?', [
    ('بازاریابی و جذب عضو (هزینهٔ جذب هر مشتری)', 'Marketing and member acquisition (CAC)'),
    ('برگزاری رویدادها و اجارهٔ فضا', 'Events and venue costs'),
    ('حقوق و دستمزد تیم تطبیق و پیگیری (همیاران)', 'Salaries of the matching and follow-up team (the Hamivars)'),
    ('توسعه و نگهداری وب‌سایت و ابزارها', 'Website, tools and platform maintenance'),
])}
{_blk('bmc-rev', '۹', IC['rev2'], 'جریان‌های درآمدی', 'Revenue Streams', 'مشتریان واقعاً برای چه حاضرند بپردازند؟', 'For what value are our customers really willing to pay?', [
    ('اشتراک عضویت در سه سطح: شروع، رشد و پیشرو', 'Membership subscription in three tiers: Start, Grow, Lead'),
    ('کارمزد موفقیت: درصدی از قراردادهای نهایی‌شده', 'Success fee: a percentage of closed deals'),
    ('اسپانسری رویدادها: فروش جایگاه به برندها', 'Event sponsorship: paid placements for brands'),
    ('خدمات مشاورهٔ اختصاصی B2B', 'Dedicated B2B consulting services'),
])}
</div>
</div>

<div class="bmc-legend reveal">
<span><i class="lg lg-l"></i><span data-en="Right side — the execution machine (partners, activities, resources)">سمت راست بوم: ماشین اجرا (شرکا، فعالیت‌ها، منابع)</span></span>
<span><i class="lg lg-c"></i><span data-en="Heart of the canvas — the value proposition">قلب بوم: ارزش پیشنهادی</span></span>
<span><i class="lg lg-r"></i><span data-en="Left side — the customer (segments, channels, relations)">سمت چپ بوم: مشتری (بخش‌ها، کانال‌ها، روابط)</span></span>
<span><i class="lg lg-b"></i><span data-en="Bottom — the financial balance (cost &amp; revenue)">پایین بوم: تراز مالی (هزینه و درآمد)</span></span>
</div>

<p class="hero-sub reveal" style="max-width:840px" data-en="The numbers in each block suggest the order to fill the canvas in: start with the value proposition, reach the customer, then the execution machine and finally the financial balance. The detail of each block, with numbers and a timeline, is on the business-plan page.">شماره‌های هر بلوک، ترتیب پیشنهادی پر کردن بوم است: از ارزش پیشنهادی شروع کنید، به مشتری برسید، بعد ماشین اجرا و در پایان تراز مالی. تفصیل هر بلوک، با اعداد و برنامهٔ زمانی، در صفحهٔ بیزینس پلن آمده است.</p>
<div class="hero-cta reveal" style="margin-top:10px">
<a class="btn btn-primary" href="business.html" data-en="Read the full business plan →">مشاهدهٔ بیزینس پلن کامل ←</a>
<a class="btn btn-ghost" href="join.html" data-en="Membership tiers">سطوح عضویت</a>
</div>
</div></section>
'''
