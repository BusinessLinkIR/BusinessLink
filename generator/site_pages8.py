#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v2.8 — بوم مدل کسب‌وکار هم‌افزا (Business Model Canvas) — صفحهٔ گرافیکی ۹ بلوکی."""

def _blk(cls, num, icon, fa_t, en_t, fa_s, en_s, items):
    lis = ''.join(f'<li data-en="{ie}">{i}</li>' for i, ie in items)
    return f'''<div class="bmc-blk {cls} reveal">
<span class="bmc-num">{num}</span>
<div class="bmc-h"><i>{icon}</i><div><b data-en="{en_t}">{fa_t}</b><small data-en="{en_s}">{fa_s}</small></div></div>
<ul>{lis}</ul>
</div>'''

CANVAS_BODY = f'''
<header class="page-head hero-full" style="background-image:url('/assets/img/hero-canvas.jpg')"><div class="container">
<span class="kicker reveal" data-en="BUSINESS MODEL CANVAS">بوم مدل کسب‌وکار</span>
<h1 class="reveal" data-en-html="HamAfza Business Model <span class='grad-txt'>on one page</span>">بوم مدل کسب‌وکار هم‌افزا در <span class="grad-txt">یک نگاه</span></h1>
<p class="hero-sub reveal" data-en="Nine building blocks of the HamAfza model: structured networking + smart matching (the Hamivar engine) + follow-up until the deal. The canvas behind Iran's largest verified B2B network.">نُه بلوک سازندهٔ مدل هم‌افزا: شبکه‌سازی ساختاریافته + تطبیق هوشمند (موتور همیار) + پیگیری تا نتیجه. بومی که پشت بزرگ‌ترین شبکهٔ اعتبارسنجی‌شدهٔ بی‌تو‌بی ایران ساخته می‌شود.</p>
</div></header>

<section><div class="container" style="max-width:1180px">
<p class="hero-sub reveal" style="max-width:860px">این بوم، تصویر کامل مدل کسب‌وکار هم‌افزا است: از شرکا و فعالیت‌های کلیدی تا ارزش پیشنهادی، مشتریان و جریان‌های درآمدی. هر بلوک، یک تصمیم استراتژیک نهایی‌شده است و با بیزینس پلن تفصیلی صفحهٔ بعد هم‌راستا است.</p>

<div class="bmc">
{_blk('bmc-kp', '۱', '🤝', 'شرکای کلیدی', 'Key Partners', 'با چه کسانی می‌سازیم', 'Who we build with', [
    ('فضاهای کار اشتراکی برای برگزاری جلسات فصل‌ها', 'Coworking spaces for chapter meetings'),
    ('مشاوران و منتورهای تخصصی بی‌تو‌بی', 'B2B consultants and mentors'),
    ('اتاق‌های بازرگانی و انجمن‌های صنعتی', 'Chambers of commerce and industry associations'),
    ('توسعه‌دهندگان نرم‌افزار برای پلتفرم تطبیق', 'Software developers for the matching platform'),
    ('تولیدکنندگان محتوای بی‌تو‌بی (شرکای تبلیغاتی)', 'B2B content producers (advertising partners)'),
])}
{_blk('bmc-ka', '۲', '⚙️', 'فعالیت‌های کلیدی', 'Key Activities', 'روزانه چه می‌کنیم', 'What we do every day', [
    ('اعتبارسنجی و پذیرش اعضا', 'Member vetting and admission'),
    ('برگزاری جلسات هفتگی ارجاع ساختاریافته', 'Running structured weekly referral meetings'),
    ('تطبیق هوشمند: الگوریتم به‌همراه تیم همیار', 'Smart matching: algorithm plus the Hamivar team'),
    ('پیگیری فرصت‌ها تا رسیدن به قرارداد (چرخهٔ ۴ تماسه)', 'Following opportunities until a deal (the 4-touch cycle)'),
    ('سنجش مداوم شاخص‌های تناسب محصول و بازار', 'Continuous product-market fit tracking'),
])}
{_blk('bmc-vp', '۳', '💎', 'ارزش‌های پیشنهادی', 'Value Propositions', 'برای مدیران و صاحبان کسب‌وکار', 'For managers and business owners', [
    ('انحصار صنعتی: بدون رقیب مستقیم در شبکه', 'Industry exclusivity: no direct competitor in your network'),
    ('نتیجه‌محوری: از ارتباط تا قرارداد، نه فقط گفتگو', 'Outcome-driven: from contact to contract, not just chat'),
    ('صرفه‌جویی در زمان: تطبیق هوشمند به‌جای جستجوی کورکورانه', 'Time saved: smart matching instead of blind searching'),
    ('اعتمادپذیری: همهٔ اعضا احراز هویت و اعتبارسنجی‌شده‌اند', 'Trustworthiness: every member is verified and vetted'),
    ('بومی‌سازی کامل: سازگار با فرهنگ تجارت بی‌تو‌بی ایران', 'Fully localized: built for Iranian B2B culture'),
])}
{_blk('bmc-cr', '۴', '💬', 'روابط با مشتری', 'Customer Relationships', 'چطور کنار اعضا می‌مانیم', 'How we stay close to members', [
    ('مدیر حساب اختصاصی برای اعضای ویژه', 'Dedicated account manager for VIP members'),
    ('گروه تلگرامی تاپیک‌بندی‌شده و بدون اسپم', 'Topic-structured, spam-free Telegram group'),
    ('گزارش‌های دوره‌ای از میزان پیشرفت فرصت‌ها', 'Periodic reports on opportunity progress'),
    ('وبینارها و رویدادهای حضوری دوره‌ای', 'Recurring webinars and in-person events'),
])}
{_blk('bmc-cs', '۵', '🎯', 'بخش‌های مشتری', 'Customer Segments', 'برای چه کسانی هستیم', 'Who we serve', [
    ('صاحبان کسب‌وکارهای کوچک و متوسط و شرکت‌های بی‌تو‌بی', 'SME owners and B2B businesses'),
    ('مدیران ارشد سازمان‌ها', 'Senior executives (C-Level)'),
    ('مدیران فروش و توسعه بازار', 'Sales and business development managers'),
    ('استارتاپ‌های بی‌تو‌بی در مرحلهٔ رشد', 'Growth-stage B2B startups'),
    ('تأمین‌کنندگان و پیمانکاران صنعتی', 'Suppliers and industrial contractors'),
])}
{_blk('bmc-kr', '۶', '🧰', 'منابع کلیدی', 'Key Resources', 'با چه دارایی‌هایی اجرا می‌کنیم', 'The assets we run on', [
    ('شبکهٔ انسانی: ۱۰۰ عضو مؤسس', 'Human network: 100 founding members'),
    ('سیستم تطبیق: الگوریتم به‌همراه تیم انسانی', 'Matching system: algorithm plus human team'),
    ('تیم اجرایی: راهبر و همیاران', 'Execution team: lead and Hamivar assistants'),
    ('اعتبار و اعتماد برند', 'Brand equity and trust'),
    ('پلتفرم وب بیزینس‌لینک', 'The BusinessLink web platform'),
])}
{_blk('bmc-ch', '۷', '📡', 'کانال‌ها', 'Channels', 'از کجا می‌رسیم به مشتری', 'How we reach customers', [
    ('کانال‌ها و گروه‌های تخصصی تلگرام', 'Telegram channels and groups'),
    ('وب‌سایت رسمی و لندینگ‌پیج‌های کمپین', 'Official website and campaign landing pages'),
    ('معرفی توسط اعضا (تبلیغ دهان‌به‌دهان)', 'Member referrals (word of mouth)'),
    ('رویدادهای حضوری و لینکدین', 'In-person events and LinkedIn'),
])}
{_blk('bmc-cost', '۸', '🧾', 'ساختار هزینه‌ها', 'Cost Structure', 'پول کجا می‌رود', 'Where the money goes', [
    ('بازاریابی و جذب عضو (هزینهٔ جذب هر مشتری)', 'Marketing and member acquisition (CAC)'),
    ('برگزاری رویدادها و اجارهٔ فضا', 'Events and venue costs'),
    ('حقوق و دستمزد تیم تطبیق و پیگیری (همیاران)', 'Salaries of the matching and follow-up team (the Hamivars)'),
    ('توسعه و نگهداری وب‌سایت و ابزارها', 'Website, tools and platform maintenance'),
])}
{_blk('bmc-rev', '۹', '💰', 'جریان‌های درآمدی', 'Revenue Streams', 'پول از کجا می‌آید', 'Where the money comes from', [
    ('اشتراک عضویت در سه سطح: شروع، رشد و پیشرو', 'Membership subscription in three tiers: Start, Grow, Lead'),
    ('درآمد مبتنی بر موفقیت: درصدی از قراردادهای نهایی‌شده', 'Success fee: a percentage of closed deals'),
    ('اسپانسری رویدادها: فروش جایگاه به برندها', 'Event sponsorship: paid placements for brands'),
    ('خدمات مشاورهٔ اختصاصی بی‌تو‌بی', 'Dedicated B2B consulting services'),
])}
</div>

<h2 class="sec-title reveal" data-en="How to read this canvas">این بوم را چطور بخوانیم؟</h2>
<p class="hero-sub reveal" style="max-width:820px">قلب بوم، بلوک ۳ است: ارزش پیشنهادی. سمت راست آن مشتری است (چه کسی، از کدام کانال، با چه رابطه‌ای) و سمت چپ، ماشین اجرا (شرکا، فعالیت‌ها، منابع). پایین بوم، تراز مالی است: آنچه هزینه می‌کنیم و آنچه درمی‌آوریم. تفصیل هر بلوک، با اعداد و برنامهٔ زمانی، در صفحهٔ بیزینس پلن آمده است.</p>
<div class="hero-cta reveal" style="margin-top:10px">
<a class="btn btn-primary" href="business.html" data-en="Read the full business plan →">مشاهدهٔ بیزینس پلن کامل ←</a>
<a class="btn btn-ghost" href="marketing.html" data-en="Marketing plan">مارکتینگ پلن</a>
</div>
</div></section>
'''
