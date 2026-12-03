#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Pages part 2: knowledge, article-1, join, about, contact, 404."""
from site_lib import SITE

ARTICLE_FA = [
    ('h2', '۱) هزینهٔ پنهان «جست‌وجوی فرصت»', '1) The hidden cost of "opportunity hunting"'),
    ('p', 'اگر صاحب یک کسب‌وکار B2B در ایران باشید — چه یک آژانس دیجیتال ۱۵ نفره، چه یک واحد تولیدی صنعتی — احتمالاً این صحنه برایتان آشناست: بهترین مشتریان شما تا امروز از جایی آمده‌اند که «یک آشنا، یک آشنا را معرفی کرد». مشکل اینجاست که این معرفی‌ها شانسی، بی‌برنامه و غیرقابل‌تکرار هستند. در این مقاله، اولین نوشته از سری مقالات هفتگی پایگاه دانش هم‌افزا، بررسی می‌کنیم که چرا یافتن مشتری در بازار B2B ایران این‌قدر پرهزینه است و چگونه می‌توان آن را از یک اتفاق، به یک فرایند تبدیل کرد.',
     'If you run a B2B business in Iran — a 15-person digital agency or an industrial manufacturer — this will sound familiar: your best customers always came from a friend introducing a friend. The problem: those introductions are random, unplanned and unrepeatable. This first article of the HamAfza weekly knowledge series shows why finding B2B customers in Iran is so expensive — and how to turn it from an accident into a process.'),
    ('h2', '۲) چرا ابزارهای فعلی به تنهایی جواب نمی‌دهند؟', '2) Why today\'s tools don\'t work on their own'),
    ('p', 'سه ابزار اصلی در دسترس کسب‌وکارهای ایرانی است و هرکدام یک حلقه از زنجیره را کم دارد:', 'Iranian businesses have three main tools today, and each one is missing a link of the chain:'),
    ('li', '<b>گروه‌های تلگرامی:</b> دسترسی وسیع دارند اما بدون ساختارند؛ پر از نویز تبلیغاتی، بدون اعتبارسنجی هویت و بدون هیچ مکانیزم پیگیری.',
     '<b>Telegram groups:</b> wide reach, zero structure — full of ad noise, no identity verification, no follow-up mechanism.'),
    ('li', '<b>لینکدین:</b> اعتبار حرفه‌ای می‌سازد اما چرخهٔ معرفی و پیگیری «ایرانی» ندارد؛ پیام سرد معمولاً به جایی نمی‌رسد.',
     '<b>LinkedIn:</b> builds professional credibility but has no Iranian introduction-and-follow-up loop; cold messages rarely land.'),
    ('li', '<b>رویدادهای حضوری:</b> ارتباط واقعی می‌سازند اما یک‌باره‌اند؛ پس از پایان رویداد، هیچ فرایندی ادامه پیدا نمی‌کند.',
     '<b>In-person events:</b> real connections, but one-off — no process continues after the event ends.'),
    ('p', 'نتیجه: مدیر فروش شما ساعت‌ها وقت صرف می‌کند و در پایان هفته، هیچ عدد قابل گزارشی ندارد.',
     'The result: your sales manager burns hours and ends the week with no reportable number.'),
    ('h2', '۳) آناتومی یک معرفی خوب', '3) The anatomy of a good introduction'),
    ('p', 'یک معرفی خوب چهار ویژگی دارد که در هیچ ابزار فعلی هم‌زمان وجود ندارد:', 'A good introduction has four properties that no current tool offers at the same time:'),
    ('li', '<b>نیاز عددی و مشخص:</b> «دنبال توزیع‌کننده در فارس با انبار ۵۰۰ متر و تیم فروش ۵ نفره» — نه «مشتری می‌خوام».',
     '<b>A numeric, specific need:</b> "looking for a distributor in Fars with a 500m² warehouse and a 5-person sales team" — not "need customers".'),
    ('li', '<b>پروفایل اعتبارسنجی‌شده:</b> هر دو طرف بدانند با چه کسی طرف‌اند — هویت واقعی، سابقهٔ واقعی.',
     '<b>Verified profiles:</b> both sides know exactly who they are dealing with — real identity, real track record.'),
    ('li', '<b>تطبیق هدفمند:</b> معرفی بر اساس داده انجام شود، نه بر اساس برخورد تصادفی در یک گروه.',
     '<b>Targeted matching:</b> introductions made on data, not on a random encounter in a group.'),
    ('li', '<b>پیگیری متعلق به سازمان:</b> بعد از معرفی، یک چرخهٔ پیگیری ۴ تماس اجرا شود تا نتیجهٔ واقعی — قرارداد، شراکت یا «نه» شفاف — ثبت شود.',
     '<b>Organization-owned follow-up:</b> after the introduction, a 4-touch cycle runs until a real outcome — contract, partnership or a clear no.'),
    ('h2', '۴) پروفایلی که تطبیق‌پذیر است', '4) A profile built for matching'),
    ('p', 'در هم‌افزا از روش پروفایل GAINS استفاده می‌کنیم (اهداف، دستاوردها، علایق، شبکه، مهارت‌ها). عضوی که GAINS خودش را کامل کرده، به دیگران این امکان را می‌دهد که «جای او» فروش کنند. این تفاوت اصلی بین یک کارت ویزیت و یک موتور ارجاع است.',
     'HamAfza uses the GAINS profile method (Goals, Accomplishments, Interests, Network, Skills). A member with a complete GAINS lets others sell on their behalf — the difference between a business card and a referral engine.'),
    ('h2', '۵) چرخهٔ پیگیری چهار تماس', '5) The 4-touch follow-up cycle'),
    ('p', 'فرمولی که در هم‌افزا به هر معرفی تخصیص می‌یابد:', 'The formula HamAfza assigns to every introduction:'),
    ('li', '<b>تماس ۱ (روز ۱):</b> معرفی متقابل با رضایت هر دو طرف و هدف مشخص جلسه.',
     '<b>Touch 1 (day 1):</b> mutual introduction with both sides\' consent and a clear meeting goal.'),
    ('li', '<b>تماس ۲ (روز ۷):</b> جلسهٔ اول و ثبت نیازهای واقعی طرف مقابل.',
     '<b>Touch 2 (day 7):</b> first meeting and recording the other side\'s real needs.'),
    ('li', '<b>تماس ۳ (روز ۱۴):</b> پیشنهاد مشخص یا ارجاع به طرف سوم مناسب.',
     '<b>Touch 3 (day 14):</b> a concrete proposal or referral to the right third party.'),
    ('li', '<b>تماس ۴ (روز ۳۰):</b> بستن حلقه: قرارداد، شراکت، یا ثبت یادگیری برای بهبود تطبیق بعدی.',
     '<b>Touch 4 (day 30):</b> closing the loop: contract, partnership, or a recorded lesson for better matching next time.'),
    ('blockquote', 'سیستم، جایگزین شانس می‌شود؛ «نه» شفاف هم یک نتیجه است — چون به شما زمان برمی‌گرداند.',
     'The system replaces luck; a clear "no" is also an outcome — it gives you your time back.'),
    ('h2', '۶) چک‌لیست این هفته', '6) This week\'s checklist'),
    ('li', 'نیاز کسب‌وکار خود را در قالب عدد بنویسید (بازه، ظرفیت، مهلت).',
     'Write your business need as a number (range, capacity, deadline).'),
    ('li', 'پروفایل GAINS خود را در یک صفحه خلاصه کنید.',
     'Summarize your GAINS profile on one page.'),
    ('li', 'سه نفر از شبکهٔ فعلی‌تان را که «جای شما» می‌توانند فروش کنند، شناسایی کنید.',
     'Identify three people in your current network who could sell on your behalf.'),
    ('li', 'برای هر معرفیِ در پیش‌رو، چهار تماس را از همین امروز در تقویم بگذارید.',
     'Put the four touches of every upcoming introduction in your calendar, starting today.'),
    ('h2', '۷) کلام آخر', '7) The bottom line'),
    ('p', 'هم‌افزا ساخته شده تا همان کاری را برای بازار B2B ایران بکند که BNI چهل سال است در جهان می‌کند: تبدیل معرفیِ شانسی به یک سازمانِ ساختارمند با اعضای اعتبارسنجی‌شده، جلسات هفتگی و پیگیریِ مالکیت‌دار. اگر این مقاله برایتان مفید بود، آن را برای یک همکار بفرستید — و برای عضویت در نسل اول از صفحهٔ عضویت اقدام کنید.',
     'HamAfza exists to do for Iran\'s B2B market what BNI has done worldwide for 40 years: turn random introductions into a structured organization with verified members, weekly meetings and owned follow-up. If this article helped, send it to a colleague — and apply for the first cohort on the membership page.'),
]

def article_body():
    html = []
    for item in ARTICLE_FA:
        kind, txt = item[0], item[1]
        en = item[2] if len(item) > 2 else None
        if kind == 'h2':
            html.append(f'<h2>{txt}</h2>' if not en else f'<h2 data-en="{en}">{txt}</h2>')
        elif kind == 'li':
            html.append(f'<li>{txt}</li>' if not en else f'<li data-en="{en}">{txt}</li>')
        elif kind == 'blockquote':
            html.append(f'<blockquote>{txt}</blockquote>' if not en else f'<blockquote data-en="{en}">{txt}</blockquote>')
        else:
            html.append(f'<p>{txt}</p>' if not en else f'<p data-en="{en}">{txt}</p>')
    # wrap consecutive li's
    out = []; in_ul = False
    for h in html:
        if h.startswith('<li>') and not in_ul:
            out.append('<ul>'); in_ul = True; out.append(h)
        elif h.startswith('<li>') and in_ul:
            out.append(h)
        elif in_ul:
            out.append('</ul>'); in_ul = False; out.append(h)
        else:
            out.append(h)
    if in_ul: out.append('</ul>')
    return ''.join(out)

ARTICLE_JSONLD = '''<script type="application/ld+json">
{"@context":"https://schema.org","@type":"Article","@id":"https://businesslink.ir/article-1.html#article",
"headline":"چرا در بازار B2B ایران مشتری خوب پیدا نمی‌شود؟ راهنمای عملی شبکه‌سازی ساختارمند برای SMEها",
"description":"تحلیل هزینهٔ پنهان جست‌وجوی فرصت در بازار B2B ایران و راهنمای عملی تبدیل معرفی‌های شانسی به یک فرایند ساختارمند.",
"image":"https://businesslink.ir/og-image.png","inLanguage":"fa-IR","datePublished":"2026-11-22","dateModified":"2026-12-02",
"author":{"@id":"https://amirmotefaker.ir/#person"},"publisher":{"@id":"https://businesslink.ir/#org"},
"isPartOf":{"@id":"https://businesslink.ir/#website"},"mainEntityOfPage":"https://businesslink.ir/article-1.html"}
</script>'''

ARTICLE_BODY = f'''
<header class="page-head"><div class="container">
<span class="kicker reveal" data-en="KNOWLEDGE BASE — WEEKLY ARTICLE #1">پایگاه دانش — مقالهٔ هفتگی ۱</span>
<h1 class="reveal" style="font-size:clamp(1.4rem,3.8vw,2.2rem)" data-en-html="Why finding good B2B customers in Iran is hard — <span class='grad-txt'>a practical guide to structured networking</span> for SMEs">چرا در بازار B2B ایران مشتری خوب پیدا نمی‌شود؟<br>راهنمای عملی <span class="grad-txt">شبکه‌سازی ساختارمند</span> برای SMEها</h1>
<div class="meta">
<span>📅 <b data-en="Saturday, Azar 1, 1405">شنبه، ۱ آذر ۱۴۰۵</b></span>
<span>⏱ <b data-en="≈ 9 min read">زمان مطالعه: حدود ۹ دقیقه</b></span>
<span>✍️ <b><a class="author-link" href="https://amirmotefaker.ir" target="_blank" rel="noopener">امیر متفکر</a></b></span>
</div>
</div></header>

<section><div class="container" style="max-width:860px">
<article class="article reveal on">
{article_body()}
<div class="author-box">
  <div class="ab-avatar">ام</div>
  <div>
    <div class="ab-name" data-en-html="Written by <a class='author-link' href='https://amirmotefaker.ir' target='_blank' rel='noopener'>Amir Motefaker</a>">نوشته از <a class="author-link" href="https://amirmotefaker.ir" target="_blank" rel="noopener">امیر متفکر</a></div>
    <p data-en-html="Founder of HamAfza and the BusinessLink.ir network; active in B2B business development and structured networking. This article is part of the HamAfza weekly knowledge series. Direct contact: <a class='author-link' href='https://amirmotefaker.ir' target='_blank' rel='noopener'>amirmotefaker.ir</a>">بنیان‌گذار هم‌افزا و شبکهٔ BusinessLink.ir؛ فعال حوزهٔ توسعهٔ کسب‌وکار B2B و شبکه‌سازی ساختارمند. این نوشته بخشی از سری هفتگی پایگاه دانش هم‌افزاست. ارتباط مستقیم: <a class="author-link" href="https://amirmotefaker.ir" target="_blank" rel="noopener">amirmotefaker.ir</a></p>
  </div>
</div>
</article>
<div class="cta-box reveal" style="margin-top:30px">
  <h2 class="sec-title" style="font-size:1.3rem" data-en="Want the next article + event invites?">مقالهٔ بعدی + دعوت به رویدادها را می‌خواهید؟</h2>
  <a class="btn btn-primary" href="join.html" style="margin-top:14px" data-en="Join HamAfza">عضویت در هم‌افزا</a>
</div>
</div></section>
'''

KNOWLEDGE_BODY = f'''
<header class="page-head"><div class="container">
<span class="kicker reveal" data-en="KNOWLEDGE BASE">پایگاه دانش</span>
<h1 class="reveal" data-en-html="Practical articles for <span class='grad-txt'>entrepreneurs</span> and managers">مقالات کاربردی برای <span class="grad-txt">کارآفرینان</span> و مدیران کسب‌وکار</h1>
<p class="hero-sub reveal" data-en="Every article comes with a manager's summary, charts and infographics — written by Amir Motefaker, founder of HamAfza. Bilingual site: Persian text is authoritative.">هر مقاله با خلاصهٔ مدیریتی، نمودار و اینفوگرافی همراه است — به قلم امیر متفکر، بنیان‌گذار هم‌افزا. متن فارسی ملاک است.</p>
</div></header>

<section><div class="container" style="max-width:980px">
<a class="kb-feat reveal" href="buffett.html" style="display:block">
<img src="/assets/img/buffett-hero.jpg" alt="وارن بافیت" loading="lazy" style="width:100%;height:100%;object-fit:cover">
<div class="kb-feat-in">
<div style="display:flex;gap:8px;flex-wrap:wrap;margin-bottom:12px"><span class="art-chip" data-en="Special · December 2026">ویژهٔ دسامبر ۲۰۲۶</span><span class="art-chip art-chip-soft" data-en="📖 12 min">📖 ۱۲ دقیقه</span></div>
<h3 style="font-size:1.35rem;margin-bottom:10px" data-en="Warren Buffett (1930–2026): the man who proved trust compounds better than capital">وارن بافیت (۱۹۳۰–۲۰۲۶): مردی که ثابت کرد اعتماد از سرمایه هم سود مرکب می‌خورد</h3>
<p style="color:var(--muted);font-size:.93rem" data-en="The full story of the Oracle of Omaha — with the return chart, the $1,000 growth table, six infographics and seven practical lessons for Iranian entrepreneurs.">روایت کامل اوراکل اوماها — با نمودار بازده، جدول رشد ۱۰۰۰ دلار، شش اینفوگرافی و هفت درس عملی برای کارآفرینان ایرانی.</p>
<span class="kb-more" data-en="Read the special article →">خواندن مقالهٔ ویژه ←</span>
</div>
</a>

<a class="card reveal" href="article-1.html" style="display:block;text-align:start;margin-top:22px">
<div style="display:flex;gap:8px;flex-wrap:wrap;margin-bottom:12px"><span class="tag" data-en="Article 01">مقالهٔ ۰۱</span><span class="tag" data-en="B2B networking">شبکه‌سازی B2B</span><span class="tag" data-en="≈10 min read">≈۱۰ دقیقه</span></div>
<h3 style="font-size:1.25rem;margin-bottom:10px" data-en="Why structured networking beats working alone">چرا شبکه‌سازی ساختارمند از تنها کار کردن قوی‌تر است</h3>
<p style="color:var(--muted);font-size:.93rem" data-en="Borrowed trust, the GAINS machine, referral lights and the compounding effect — updated with charts and a manager's TL;DR.">اعتمادِ قرضی، ماشین GAINS، چراغ‌های فرصت و اثر مرکب — به‌روزرسانی‌شده با نمودار و خلاصهٔ مدیریتی.</p>
<div class="meta" style="justify-content:flex-start;margin-top:14px">
<span data-en="📅 Updated: Azar 1, 1405">📅 به‌روزرسانی: ۱ آذر ۱۴۰۵</span><span>✍️ <b><a class="author-link" href="https://amirmotefaker.ir" target="_blank" rel="noopener">امیر متفکر</a></b></span><span style="color:var(--accText);font-weight:800" data-en="Read →">خواندن ←</span>
</div>
</a>

<div class="card reveal" style="margin-top:20px;border-style:dashed;text-align:center;color:var(--dim)">
<p data-en="⏳ One professional article every week — with charts, infographics and a bilingual summary. Subscribe via Telegram to get notified.">⏳ هر هفته یک مقالهٔ حرفه‌ای — همراه با نمودار، اینفوگرافی و خلاصهٔ دوزبانه. برای خبر شدن، در تلگرام همراه شوید.</p>
</div>
</div></section>
<style>
.kb-feat{{position:relative;border-radius:20px;overflow:hidden;border:1px solid var(--line);min-height:340px;display:flex;align-items:flex-end;background:#0A1622}}
.kb-feat img{{position:absolute;top:0;right:0;bottom:0;left:0;width:100%;height:100%;object-fit:cover;transition:.6s}}
.kb-feat:hover img{{transform:scale(1.04)}}
.kb-feat-in{{position:relative;z-index:2;width:100%;padding:26px 28px;background:linear-gradient(to top,rgba(4,10,18,.96) 10%,rgba(4,10,18,.75) 60%,transparent)}}
.kb-more{{color:var(--accText);font-weight:800;font-size:.9rem;display:inline-block;margin-top:12px}}
</style>
'''

# =============== JOIN ===============
JOIN_BODY = f'''
<header class="page-head"><div class="container">
<span class="kicker reveal" data-en="MEMBERSHIP">عضویت</span>
<h1 class="reveal" data-en-html="Choose your <span class='grad-txt'>seat</span>">صندلی خود را <span class="grad-txt">انتخاب کنید</span></h1>
<p class="hero-sub reveal" data-en="The first cohort is capped at 100 founding members. During the pilot, matchmaking is free for founders — after that, professional subscriptions activate.">ظرفیت نسل اول ۱۰۰ عضو مؤسس است. در دورهٔ پایلوت، تطبیق برای مؤسس‌ها رایگان است — بعد از آن، اشتراک حرفه‌ای فعال می‌شود.</p>
</div></header>

<section><div class="container">
<div class="grid g3">
  <div class="price featured reveal">
    <div class="pbadge" data-en="MOST POPULAR — LIMITED">محبوب‌ترین — ظرفیت محدود</div>
    <h3 data-en="Founding Member">عضو مؤسس</h3>
    <div class="amount" data-en="Free in pilot">رایگان در پایلوت</div>
    <div class="per" data-en="First 100 members · invitation &amp; review only">۱۰۰ عضو اول · فقط دعوت و بررسی</div>
    <ul>
      <li data-en="Free matchmaking &amp; targeted introductions during pilot">تطبیق و معرفی هدفمند رایگان در پایلوت</li>
      <li data-en="Industry-exclusive seat in your city chapter">صندلی انحصاری صنعت در فصل شهر شما</li>
      <li data-en="Weekly chapter meetings + all events free">جلسات هفتگی + همهٔ رویدادها رایگان</li>
      <li data-en="Direct role in shaping culture &amp; standards">نقش مستقیم در شکل‌گیری فرهنگ و استانداردها</li>
      <li data-en="Founding-member badge, forever">نشانِ عضو مؤسس، برای همیشه</li>
    </ul>
    <a class="btn btn-primary" style="width:100%;justify-content:center" href="contact.html" data-en="Request founding seat →">درخواست صندلی مؤسس ←</a>
  </div>
  <div class="price reveal">
    <h3 data-en="Professional">حرفه‌ای</h3>
    <div class="amount" data-en="From month 6 — announced later">از ماه ششم — بعداً اعلام می‌شود</div>
    <div class="per" data-en="For established B2B businesses">برای کسب‌وکارهای جاافتادهٔ B2B</div>
    <ul>
      <li data-en="Everything in Founding">همهٔ امکانات مؤسس</li>
      <li data-en="Priority matchmaking queue">اولویت در صف تطبیق</li>
      <li data-en="Official verification badge">نشان اعتبارسنجی رسمی</li>
      <li data-en="Guest seats at events for your team">صندلی مهمان رویدادها برای تیم شما</li>
      <li data-en="Academy access for 2 people">دسترسی آکادمی برای ۲ نفر</li>
    </ul>
    <a class="btn btn-ghost" style="width:100%;justify-content:center" href="contact.html" data-en="Join the waitlist →">عضویت در لیست انتظار ←</a>
  </div>
  <div class="price reveal">
    <h3 data-en="Corporate">سازمانی</h3>
    <div class="amount" data-en="Custom">سفارشی</div>
    <div class="per" data-en="For brands, holdigs &amp; distributors">برای برندها، هلدینگ‌ها و توزیع‌کنندگان</div>
    <ul>
      <li data-en="Multiple seats across industries">چند صندلی در صنایع مختلف</li>
      <li data-en="Private industry sessions">نشست‌های خصوصی صنایع</li>
      <li data-en="Dedicated matchmaking manager">مدیر تطبیق اختصاصی</li>
      <li data-en="Sponsorship of fireside chats">حامیِ گفتگوهای تخصصی</li>
      <li data-en="Custom analytics on your network">تحلیل اختصاصی شبکهٔ شما</li>
    </ul>
    <a class="btn btn-ghost" style="width:100%;justify-content:center" href="contact.html" data-en="Talk to us →">صحبت با ما ←</a>
  </div>
</div>
<div class="card reveal" style="margin-top:26px">
  <h3 data-en="How membership review works">روال بررسی درخواست عضویت</h3>
  <p style="color:var(--muted);font-size:.93rem" data-en="1) Submit the form → 2) A 20-minute call with our team → 3) Visit one chapter meeting as a guest → 4) Review by the founding board (identity, track record, industry seat availability) → 5) Onboarding + GAINS workshop. The whole process takes about a week.">۱) ارسال فرم ← ۲) تماس ۲۰ دقیقه‌ای با تیم ← ۳) حضور مهمان در یک جلسهٔ فصل ← ۴) بررسی توسط هیئت مؤسسین (هویت، سابقه، ظرفیت صندلی صنعت) ← ۵) راه‌اندازی + کارگاه GAINS. کل فرایند حدود یک هفته طول می‌کشد.</p>
</div>
</div></section>
'''

# =============== ABOUT ===============
ABOUT_BODY = f'''
<header class="page-head"><div class="container">
<span class="kicker reveal" data-en="ABOUT US">دربارهٔ ما</span>
<h1 class="reveal" data-en-html="Building Iran's largest <span class='grad-txt'>networking organization</span>">در حال ساختن <span class="grad-txt">بزرگ‌ترین سازمان شبکه‌سازی ایران</span></h1>
<p class="hero-sub reveal" data-en="HamAfza is not a group chat. It is an organization — with chapters, standards, meetings, events and an owned follow-up process.">هم‌افزا یک گروه چتی نیست. یک سازمان است — با فصل‌های شهری، استانداردها، جلسات، رویدادها و فرایند پیگیری مالکیت‌دار.</p>
</div></header>

<section><div class="container">
<div class="grid g2">
  <div>
    <span class="eyebrow reveal" data-en="OUR STORY">داستان ما</span>
    <h2 class="sec-title reveal" data-en="From a pattern we saw, <span class='grad-txt'>to a system we built</span>">از الگویی که دیدیم، <span class="grad-txt">به سیستمی که ساختیم</span></h2>
    <p class="reveal" style="color:var(--muted);font-size:.97rem;text-align:justify">سال‌ها در بازار ایران یک الگوی تکراری دیدیم: بهترین معاملات B2B از مسیر «معرفیِ آشنا به آشنا» اتفاق می‌افتند، اما هیچ‌کس این مسیر را ساختارمند نکرده است. گروه‌های تلگرامی نویز دارند، رویدادها یک‌باره‌اند و لینکدین پیگیری ایرانی ندارد. در همان حال، BNI در ۷۸ کشور ثابت کرد که یک سیستم ارجاع ساختارمند چه می‌تواند بسازد — فقط با فرهنگ و قیمتِ خودش جایی برای ایران نداشت. هم‌افزا (هم‌افزایی = ۱+۱&gt;۲) پاسخ ما است: همان انضباط جهانی، با اعتبارسنجی ایرانی، قیمت بومی و پلتفرم دوزبانه.</p>
  </div>
  <div>
    <span class="eyebrow reveal" data-en="VISION &amp; MISSION">چشم‌انداز و مأموریت</span>
    <div class="card reveal" style="border-color:rgba(45,212,168,.4)">
      <h3 data-en="🎯 Vision">🎯 چشم‌انداز</h3>
      <p data-en="Iran's largest networking organization: 1,000 verified members across 12 cities, running weekly referral chapters — the default place where Iranian B2B deals begin.">بزرگ‌ترین سازمان شبکه‌سازی ایران: ۱٬۰۰۰ عضو اعتبارسنجی‌شده در ۱۲ شهر با فصل‌های هفتگی ارجاع — مکان پیش‌فرضِ شروع معاملات B2B ایران.</p>
      <h3 style="margin-top:16px" data-en="🧭 Mission">🧭 مأموریت</h3>
      <p data-en="Turn chance-based introductions into an engineered, accountable process — and give Iranian SMEs the referral engine that global businesses have had for 40 years.">تبدیل معرفی‌های شانسی به یک فرایند مهندسی‌شده و پاسخگو — و دادن موتور ارجاعی به SMEهای ایرانی که کسب‌وکارهای جهانی چهل سال است دارند.</p>
    </div>
  </div>
</div>
</div></section>

<section class="alt"><div class="container center">
<span class="eyebrow reveal" data-en="VALUES">ارزش‌ها</span>
<h2 class="sec-title reveal" data-en="Four rules that <span class='grad-txt'>never bend</span>">چهار قاعده‌ای که <span class="grad-txt">هرگز نمی‌شکنند</span></h2>
<div class="grid g4" style="margin-top:36px;text-align:start">
  <div class="card reveal"><div class="ic">🪑</div><h3 data-en="One seat per industry">یک صندلی برای هر صنعت</h3><p data-en="Competition stays outside the room so cooperation can live inside it.">رقابت بیرونِ اتاق می‌ماند تا همکاری داخلش نفس بکشد.</p></div>
  <div class="card reveal"><div class="ic">🔒</div><h3 data-en="Consent before exposure">رضایت قبل از دیده‌شدن</h3><p data-en="No opportunity, profile or introduction is shared without both parties' explicit consent.">هیچ فرصت، پروفایل یا معرفی‌ای بدون رضایت صریح هر دو طرف به اشتراک گذاشته نمی‌شود.</p></div>
  <div class="card reveal"><div class="ic">📊</div><h3 data-en="Publish the numbers">اعداد را منتشر کن</h3><p data-en="MVP in 60 days, pilot in 90 — and if we miss, we say it publicly and revise.">MVP در ۶۰ روز، پایلوت در ۹۰ — اگر برسیم می‌گوییم، اگر نرسیم رسا می‌گوییم و بازنگری می‌کنیم.</p></div>
  <div class="card reveal"><div class="ic">🤝</div><h3 data-en="Givers gain">دهندگان، برندگان‌اند</h3><p data-en="Members earn standing by referring others first — the oldest rule of trust, made systematic.">اعتبار اعضا با «اول ارجاع دادن» ساخته می‌شود — کهن‌ترین قاعدهٔ اعتماد، سیستمی‌شده.</p></div>
</div>
</div></section>

<section><div class="container">
<div class="card reveal" style="display:flex;gap:24px;align-items:center;flex-wrap:wrap">
  <div class="ab-avatar" style="width:84px;height:84px;font-size:1.9rem;border-radius:20px">ام</div>
  <div style="flex:1;min-width:260px">
    <h3 data-en-html="Founder — <a class='author-link' href='https://amirmotefaker.ir' target='_blank' rel='noopener'>Amir Motefaker</a>">بنیان‌گذار — <a class="author-link" href="https://amirmotefaker.ir" target="_blank" rel="noopener">امیر متفکر</a></h3>
    <p style="color:var(--muted);font-size:.93rem" data-en="Business-development practitioner and builder of structured B2B networks. Amir leads HamAfza's first cohort, writes the weekly knowledge-base articles and hosts the expert fireside chats.">فعال حوزهٔ توسعهٔ کسب‌وکار و سازندهٔ شبکه‌های ساختارمند B2B. امیر رهبری نسل اول هم‌افزا، نگارش مقالات هفتگی پایگاه دانش و میزبانی گفتگوهای تخصصی را بر عهده دارد. ارتباط مستقیم: <a class="author-link" href="https://amirmotefaker.ir" target="_blank" rel="noopener">amirmotefaker.ir</a></p>
  </div>
</div>
</div></section>
'''

# =============== CONTACT ===============
CONTACT_BODY = f'''
<header class="page-head"><div class="container">
<span class="kicker reveal" data-en="CONTACT">تماس با ما</span>
<h1 class="reveal" data-en="Talk to us <span class='grad-txt'>directly</span> — we answer personally">مستقیم <span class="grad-txt">با ما صحبت کنید</span> — شخصاً پاسخ می‌دهیم</h1>
<p class="hero-sub reveal" data-en="Questions about membership, events, partnership or corporate plans? Pick the fastest channel.">سؤالی دربارهٔ عضویت، رویدادها، همکاری یا پلن‌های سازمانی دارید؟ سریع‌ترین کانال را انتخاب کنید.</p>
</div></header>

<section><div class="container">
<div class="grid g2">
  <a class="contact-card reveal" href="tel:+989127893644"><div class="ic">📞</div><div><b data-en="Phone call">تماس تلفنی</b><span>0912 789 3644</span></div></a>
  <a class="contact-card reveal" href="https://wa.me/989127893644" target="_blank" rel="noopener"><div class="ic">💬</div><div><b>WhatsApp</b><span>0912 789 3644</span></div></a>
  <a class="contact-card reveal" href="https://t.me/AmirMotefaker" target="_blank" rel="noopener"><div class="ic">✈️</div><div><b>Telegram</b><span>@AmirMotefaker</span></div></a>
  <a class="contact-card reveal" href="https://amirmotefaker.ir" target="_blank" rel="noopener"><div class="ic">🌐</div><div><b data-en="Founder's website">سایت بنیان‌گذار</b><span>amirmotefaker.ir</span></div></a>
</div>
<div class="card reveal" style="margin-top:26px">
  <h3 data-en="Membership request form">فرم درخواست عضویت</h3>
  <p style="color:var(--muted);font-size:.9rem;margin-bottom:16px" data-en="Fill this in and continue on WhatsApp or Telegram — your message arrives pre-filled, so we can answer faster.">این فرم را پر کنید و در واتساپ یا تلگرام ادامه دهید — پیام شما آماده ارسال می‌شود تا سریع‌تر پاسخ بدهیم.</p>
  <div style="display:grid;gap:12px;max-width:640px">
    <input id="fName" placeholder="نام و نام خانوادگی *" data-en-ph="Full name *" style="background:var(--surface2);border:1px solid var(--line);border-radius:12px;padding:13px 16px;color:var(--txt);font-family:inherit">
    <input id="fBiz" placeholder="نام کسب‌وکار و صنعت *" data-en-ph="Business name &amp; industry *" style="background:var(--surface2);border:1px solid var(--line);border-radius:12px;padding:13px 16px;color:var(--txt);font-family:inherit">
    <input id="fNeed" placeholder="چه فرصتی دنبالش هستید؟ (مشتری، شریک، توزیع‌کننده…)" data-en-ph="What opportunity are you looking for?" style="background:var(--surface2);border:1px solid var(--line);border-radius:12px;padding:13px 16px;color:var(--txt);font-family:inherit">
    <div style="display:flex;gap:10px;flex-wrap:wrap">
      <button class="btn btn-primary" onclick="blSend('wa')" data-en="Send via WhatsApp">ارسال با واتساپ</button>
      <button class="btn btn-ghost" onclick="blSend('tg')" data-en="Send via Telegram">ارسال با تلگرام</button>
    </div>
    <p id="fErr" style="color:#E5626E;font-size:.85rem;display:none" data-en="Please fill name, business and your target opportunity.">لطفاً نام، کسب‌وکار و فرصت موردنظر را پر کنید.</p>
  </div>
</div>
<script>
function blSend(ch){{
  var n=document.getElementById('fName').value.trim(),b=document.getElementById('fBiz').value.trim(),w=document.getElementById('fNeed').value.trim();
  var e=document.getElementById('fErr');
  if(!n||!b||!w){{e.style.display='block';return}}
  e.style.display='none';
  var t='درخواست عضویت هم‌افزا\\nنام: '+n+'\\nکسب‌وکار: '+b+'\\nفرصت موردنظر: '+w;
  var url=ch==='wa'?('https://wa.me/989127893644?text='+encodeURIComponent(t)):('https://t.me/AmirMotefaker');
  window.open(url,'_blank','noopener');
}}
</script>
</div></section>
'''

# =============== 404 ===============
ERR404_BODY = f'''
<section style="padding:120px 0;text-align:center">
<div class="container">
<h1 style="font-size:clamp(3rem,10vw,5rem)" class="grad-txt">۴۰۴</h1>
<h2 class="sec-title" data-en="This page didn't make a connection">این صفحه ارتباطش برقرار نشد</h2>
<p class="sec-sub" data-en="The link may be broken or the page moved. Head back home — or better, come to a real connection at one of our events.">احتمالاً لینک خراب است یا صفحه جابه‌جا شده. به صفحهٔ اصلی برگردید — یا بهتر، در یکی از رویدادهایمان یک ارتباط واقعی بسازید.</p>
<a class="btn btn-primary" href="index.html" data-en="Back to home">بازگشت به خانه</a>
</div>
</section>
'''
