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
    ('p', 'هم‌افزا ساخته شده تا کاری را برای بازار B2B ایران بکند که شبکه‌های ارجاع جهانی چهل سال است در جهان می‌کنند: تبدیل معرفیِ شانسی به یک سازمانِ ساختارمند با اعضای اعتبارسنجی‌شده، جلسات هفتگی و پیگیریِ مالکیت‌دار. اگر این مقاله برایتان مفید بود، آن را برای یک همکار بفرستید — و برای عضویت در نسل اول از صفحهٔ عضویت اقدام کنید.',
     'HamAfza exists to do for Iran\'s B2B market what global referral networks have done worldwide for 40 years: turn random introductions into a structured organization with verified members, weekly meetings and owned follow-up. If this article helped, send it to a colleague — and apply for the first cohort on the membership page.'),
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
    <p data-en-html="Founder of HamAfza — weekly knowledge author. Contact: <a class='author-link' href='https://amirmotefaker.ir' target='_blank' rel='noopener'>amirmotefaker.ir</a>">بنیان‌گذار هم‌افزا و شبکهٔ BusinessLink.ir؛ فعال حوزهٔ توسعهٔ کسب‌وکار B2B و شبکه‌سازی ساختارمند. این نوشته بخشی از سری هفتگی پایگاه دانش هم‌افزاست. ارتباط مستقیم: <a class="author-link" href="https://amirmotefaker.ir" target="_blank" rel="noopener">amirmotefaker.ir</a></p>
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

JOIN_BODY = '''
<style>
/* ---- v2.9 membership: pricing + wizard ---- */
.tier-note{display:flex;gap:10px;align-items:flex-start;background:var(--surface);border:1px solid var(--line);border-inline-start:4px solid #43D9A3;border-radius:14px;padding:14px 18px;margin:18px 0 6px;font-size:.88rem;color:var(--muted);line-height:1.9}
.tier-note b{color:var(--txt)}
.pfee{display:flex;gap:12px;align-items:center;background:linear-gradient(120deg,color-mix(in srgb,#43D9A3 12%,var(--surface)),var(--surface));border:1px solid color-mix(in srgb,#43D9A3 45%,var(--line));border-radius:16px;padding:16px 20px;margin-top:22px;flex-wrap:wrap}
.pfee .ic{font-size:1.6rem}
.pfee b{font-size:.95rem}
.pfee p{margin:4px 0 0;font-size:.85rem;color:var(--muted);line-height:1.8;flex:1;min-width:240px}
.cmp{width:100%;border-collapse:collapse;margin-top:26px;font-size:.87rem}
.cmp th,.cmp td{border:1px solid var(--line);padding:10px 12px;text-align:center;line-height:1.7}
.cmp th{background:var(--surface2);font-weight:800}
.cmp td:first-child{text-align:start;font-weight:700}
.cmp .yes{color:#43D9A3;font-weight:900}
.cmp .no{color:var(--muted);opacity:.6}
.cmp-wrap{overflow-x:auto}
/* wizard */
.wiz{max-width:760px;margin:34px auto 0;background:var(--surface);border:1px solid var(--line);border-radius:22px;padding:clamp(18px,3vw,34px);position:relative;overflow:hidden}
.wiz::before{content:"";position:absolute;inset:0 0 auto 0;height:4px;background:linear-gradient(90deg,#2DD4A8,#4FA8F8,#8B7CF8)}
.wiz-head{text-align:center;margin-bottom:8px}
.wiz-head h3{font-size:1.25rem;font-weight:900}
.wiz-head p{color:var(--muted);font-size:.88rem;margin-top:6px}
.wiz-track{display:flex;align-items:center;justify-content:space-between;margin:22px 0 6px}
.wiz-tstep{display:flex;flex-direction:column;align-items:center;gap:7px;flex:1;position:relative}
.wiz-tstep:not(:last-child)::after{content:"";position:absolute;inset-inline-start:calc(50% + 26px);top:20px;height:3px;width:calc(100% - 52px);background:var(--line);border-radius:2px;transition:.4s}
.wiz-tstep.done:not(:last-child)::after{background:#2DD4A8}
.wiz-dot{width:40px;height:40px;border-radius:50%;display:flex;align-items:center;justify-content:center;font-size:1.05rem;background:var(--surface2);border:2px solid var(--line);transition:.3s;z-index:1}
.wiz-tstep.on .wiz-dot{border-color:#2DD4A8;background:color-mix(in srgb,#2DD4A8 18%,var(--surface2));transform:scale(1.12);box-shadow:0 0 0 5px color-mix(in srgb,#2DD4A8 12%,transparent)}
.wiz-tstep.done .wiz-dot{border-color:#2DD4A8;background:color-mix(in srgb,#2DD4A8 30%,var(--surface2))}
.wiz-tstep span{font-size:.72rem;font-weight:700;color:var(--muted)}
.wiz-tstep.on span{color:var(--txt)}
.wiz-fill{height:4px;border-radius:2px;background:linear-gradient(90deg,#2DD4A8,#4FA8F8);width:0;transition:.5s cubic-bezier(.2,.7,.3,1);margin-top:6px}
.wiz-pane{display:none;animation:wfade .35s ease}
.wiz-pane.on{display:block}
@keyframes wfade{from{opacity:0;transform:translateY(10px)}to{opacity:1;transform:none}}
.wiz-pane h4{font-size:1.02rem;font-weight:800;margin:16px 0 4px}
.wiz-grid{display:grid;grid-template-columns:1fr 1fr;gap:12px}
@media(max-width:560px){.wiz-grid{grid-template-columns:1fr}}
.wiz-grid label{font-size:.8rem;font-weight:700;color:var(--muted);display:block;margin:0 0 6px}
.wiz-grid input,.wiz-grid select,.wiz-grid textarea{width:100%;background:var(--surface2);border:1.5px solid var(--line);border-radius:12px;padding:12px 14px;color:var(--txt);font-family:inherit;font-size:.9rem;transition:border-color .2s}
.wiz-grid input:focus,.wiz-grid select:focus,.wiz-grid textarea:focus{outline:none;border-color:#2DD4A8}
.wiz-grid textarea{min-height:84px;resize:vertical}
.wiz-grid .full{grid-column:1/-1}
.chip-row{display:flex;gap:8px;flex-wrap:wrap}
.chip-btn{background:var(--surface2);border:1.5px solid var(--line);border-radius:999px;padding:8px 15px;font-size:.83rem;font-weight:700;cursor:pointer;color:var(--muted);transition:.2s;font-family:inherit}
.chip-btn.on{border-color:#2DD4A8;background:color-mix(in srgb,#2DD4A8 16%,var(--surface2));color:var(--txt)}
.tier-pick{display:grid;grid-template-columns:1fr 1fr;gap:10px}
@media(max-width:560px){.tier-pick{grid-template-columns:1fr}}
.tier-opt{position:relative;border:1.6px solid var(--line);border-radius:14px;padding:13px 15px;cursor:pointer;transition:.2s;background:var(--surface2)}
.tier-opt:hover{border-color:#85ced1}
.tier-opt.on{border-color:#2DD4A8;background:color-mix(in srgb,#2DD4A8 10%,var(--surface2))}
.tier-opt b{font-size:.9rem;display:block}
.tier-opt span{font-size:.75rem;color:var(--muted)}
.tier-opt input{position:absolute;opacity:0;pointer-events:none}
.wiz-ok{display:flex;gap:9px;align-items:flex-start;font-size:.8rem;color:var(--muted);line-height:1.8;margin-top:14px;cursor:pointer}
.wiz-ok input{accent-color:#2DD4A8;width:17px;height:17px;margin-top:3px;flex:none}
.wiz-summary{background:var(--surface2);border:1px dashed var(--line);border-radius:12px;padding:13px 16px;font-size:.82rem;line-height:2;color:var(--muted);margin-top:14px;white-space:pre-wrap}
.wiz-nav{display:flex;gap:10px;justify-content:space-between;margin-top:24px}
.wiz-err{color:#E5626E;font-size:.82rem;margin-top:10px;display:none}
.wiz-done{text-align:center;padding:30px 10px;display:none}
.wiz-done .big{font-size:2.6rem}
.wiz-done h4{font-size:1.15rem;font-weight:900;margin:10px 0 6px}
.wiz-done p{color:var(--muted);font-size:.9rem;line-height:2}
/* ---- v2.17 special offer: free months for long-term membership ---- */
.offer-box{margin-top:30px;border:1.6px solid color-mix(in srgb,#43D9A3 40%,var(--line));border-radius:20px;padding:clamp(18px,3vw,30px);background:linear-gradient(135deg,color-mix(in srgb,#43D9A3 8%,var(--surface)),color-mix(in srgb,#4FA8F8 6%,var(--surface)));position:relative;overflow:hidden}
.offer-box::before{content:"";position:absolute;inset:0 0 auto 0;height:4px;background:linear-gradient(90deg,#2DD4A8,#4FA8F8,#8B7CF8)}
.offer-badge{display:inline-block;background:#2DD4A8;color:#06281f;font-weight:900;font-size:.78rem;border-radius:999px;padding:6px 16px;letter-spacing:.3px}
.offer-box h3{font-size:1.2rem;font-weight:900;margin:12px 0 6px}
.offer-box .osub{color:var(--muted);font-size:.88rem;line-height:1.9;margin:0 0 4px}
.offer-grid{display:grid;grid-template-columns:1fr 1fr;gap:14px;margin-top:16px}
@media(max-width:560px){.offer-grid{grid-template-columns:1fr}}
.offer-card{position:relative;background:var(--surface);border:1.4px solid var(--line);border-radius:16px;padding:18px 20px;text-align:center}
.offer-card.hot{border-color:#2DD4A8;box-shadow:0 0 0 4px color-mix(in srgb,#2DD4A8 10%,transparent)}
.offer-tag{position:absolute;top:12px;inset-inline-end:12px;background:linear-gradient(90deg,#8B7CF8,#4FA8F8);color:#fff;font-size:.7rem;font-weight:800;border-radius:999px;padding:4px 12px}
.off-ic{font-size:1.8rem}
.offer-card b{display:block;font-size:.92rem;margin-top:6px;color:var(--muted);font-weight:700}
.off-big{font-size:1.9rem;font-weight:900;margin:8px 0;color:var(--txt)}
.off-big small{font-size:.95rem;font-weight:800;color:#2DD4A8}
.offer-card p{font-size:.82rem;color:var(--muted);line-height:1.9;margin:0}
.offer-fine{font-size:.74rem;color:var(--muted);opacity:.85;line-height:1.9;margin:16px 0 0;text-align:start}
</style>

<header class="page-head"><div class="container">
<span class="kicker reveal" data-en="MEMBERSHIP">عضویت</span>
<h1 class="reveal" data-en-html="Choose your <span class='grad-txt'>seat</span>">صندلی خود را <span class="grad-txt">انتخاب کنید</span></h1>
<p class="hero-sub reveal" data-en="Transparent pricing from the business plan: three subscription tiers plus a success fee — you pay the real money when deals actually close. First cohort capped at 100 founding members.">قیمت‌گذاری شفاف از دل بیزینس پلن: سه سطح اشتراک + کارمزد موفقیت — پول اصلی را وقتی می‌دهید که معامله واقعاً بسته شود. ظرفیت نسل اول، ۱۰۰ عضو مؤسس است.</p>
</div></header>

<section><div class="container">
<div class="grid g4">
  <div class="price featured reveal">
    <div class="pbadge" data-en="MOST POPULAR — LIMITED">محبوب‌ترین — ظرفیت محدود</div>
    <h3 data-en="Founding Member">عضو مؤسس</h3>
    <div class="amount" data-en="Free in pilot">رایگان در پایلوت</div>
    <div class="per" data-en="First 100 · invite only">۱۰۰ عضو اول · فقط با دعوت</div>
    <ul>
      <li data-en="Free matchmaking &amp; targeted introductions during pilot">تطبیق و معرفی هدفمند رایگان در پایلوت</li>
      <li data-en="Industry-exclusive seat in your city chapter">صندلی انحصاری صنعت در فصل شهر شما</li>
      <li data-en="Weekly chapter meetings + all events free">جلسات هفتگی + همهٔ رویدادها رایگان</li>
      <li data-en="Direct role in shaping culture &amp; standards">نقش مستقیم در شکل‌گیری فرهنگ و استانداردها</li>
      <li data-en="Founding-member badge, forever">نشانِ عضو مؤسس، برای همیشه</li>
      <li data-en="Full access to the HamAfza Academy">دسترسی کامل به آکادمی هم‌افزا</li>
      <li data-en="Priority seat selection for your industry">اولویت در انتخاب صندلی صنعت</li>
      <li data-en="Invitation to the founders&#39; private session">دعوت به نشست خصوصی بنیان‌گذارها</li>
    </ul>
    <a class="btn btn-primary" style="width:100%;justify-content:center" href="#wiz" data-en="Apply for the founding seat →">درخواست صندلی مؤسس ←</a>
  </div>
  <div class="price reveal">
    <h3 data-en="Start">شروع</h3>
    <div class="amount">۴<small data-en="M toman / month"> میلیون تومان / ماه</small></div>
    <div class="per" data-en="Enter the weekly ritual">ورود به آیین هفتگی</div>
    <ul>
      <li data-en="Seat in your city chapter">صندلی در فصل شهر شما</li>
      <li data-en="Weekly referral meetings">جلسات هفتگی ارجاع</li>
      <li data-en="Verified profile in the member directory">پروفایل اعتبارسنجی‌شده در دایرکتوری</li>
      <li data-en="Members-only Telegram group">گروه تلگرامی اختصاصی اعضا</li>
      <li data-en="All monthly events">همهٔ رویدادهای ماهانه</li>
      <li data-en="Weekly opportunity lights">چراغ‌های فرصت هفتگی</li>
      <li data-en="Community Q&amp;A access">شرکت در پرسش‌وپاسخ جامعه</li>
      <li data-en="Onboarding session to get started fast">جلسهٔ آنبوردینگ برای شروع سریع</li>
      <li data-en="🎁 Special offer: 1 year = 1 free month · 3 years = 6 free">🎁 آفر ویژه: سالانه ۱ ماه رایگان · سه‌ساله ۶ ماه</li>
    </ul>
    <a class="btn btn-ghost" style="width:100%;justify-content:center" href="#wiz" data-en="Apply →">ثبت درخواست ←</a>
  </div>
  <div class="price featured reveal">
    <div class="pbadge" data-en="RECOMMENDED">پیشنهاد ما</div>
    <h3 data-en="Grow">رشد</h3>
    <div class="amount">۸<small data-en="M toman / month"> میلیون تومان / ماه</small></div>
    <div class="per" data-en="The full matching engine">موتور کامل تطبیق</div>
    <ul>
      <li data-en="Everything in Start">همهٔ امکانات شروع</li>
      <li data-en="Smart matching by algorithm + Hamivar team">تطبیق هوشمند: الگوریتم + تیم همیار</li>
      <li data-en="One structured 1-2-1 per month, matched for you">یک گفتگوی تک‌به‌تک ساختارمند در ماه</li>
      <li data-en="Quarterly opportunity-progress reports">گزارش دوره‌ای پیشرفت فرصت‌ها</li>
      <li data-en="Academy access for 2 people">دسترسی آکادمی برای ۲ نفر</li>
      <li data-en="Weekly opportunity lights + archive">چراغ‌های فرصت هفتگی + آرشیو</li>
      <li data-en="Direct introductions to key members">معرفی مستقیم به اعضای کلیدی</li>
      <li data-en="Top ranking in directory search">رتبهٔ برتر در جست‌وجوی دایرکتوری</li>
      <li data-en="🎁 Special offer: 1 year = 1 free month · 3 years = 6 free">🎁 آفر ویژه: سالانه ۱ ماه رایگان · سه‌ساله ۶ ماه</li>
    </ul>
    <a class="btn btn-primary" style="width:100%;justify-content:center" href="#wiz" data-en="Apply →">ثبت درخواست ←</a>
  </div>
  <div class="price reveal">
    <h3 data-en="Lead">پیشرو</h3>
    <div class="amount">۱۲<small data-en="M toman / month"> میلیون تومان / ماه</small></div>
    <div class="per" data-en="Maximum visibility">بیشترین دیده‌شدن</div>
    <ul>
      <li data-en="Everything in Grow">همهٔ امکانات رشد</li>
      <li data-en="Priority in the matching queue">اولویت در صف تطبیق</li>
      <li data-en="Dedicated account manager">مدیر حساب اختصاصی</li>
      <li data-en="Featured profile + event speaking slot">پروفایل ویژه + جایگاه ارائه در رویداد</li>
      <li data-en="Private industry sessions">نشست‌های خصوصی صنایع</li>
      <li data-en="Quarterly targeted introduction campaign">کمپین معرفی هدفمند فصلی</li>
      <li data-en="Your industry&#39;s competitive report">گزارش رقابتی صنعت شما</li>
      <li data-en="Academy access for 5 people">دسترسی آکادمی برای ۵ نفر</li>
      <li data-en="🎁 Special offer: 1 year = 1 free month · 3 years = 6 free">🎁 آفر ویژه: سالانه ۱ ماه رایگان · سه‌ساله ۶ ماه</li>
    </ul>
    <a class="btn btn-ghost" style="width:100%;justify-content:center" href="#wiz" data-en="Apply →">ثبت درخواست ←</a>
  </div>
</div>

<div class="offer-box reveal" id="special-offer">
<span class="offer-badge" data-en="SPECIAL OFFER">آفر ویژه</span>
<h3 data-en="Commit longer, get months free — on us">تعهد بلندمدت، ماه‌های رایگانِ هدیه</h3>
<p class="osub" data-en="The longer your membership term, the bigger our gift — free months apply automatically when you pay upfront.">هرچه تعهد عضویت‌ات طولانی‌تر باشد، هدیهٔ ما بزرگ‌تر است — با پرداخت یک‌جا، ماه‌های رایگان به‌صورت خودکار اعمال می‌شود.</p>
<div class="offer-grid">
<div class="offer-card reveal">
<div class="off-ic">🎁</div>
<b data-en="1-year membership">عضویت یک‌ساله</b>
<div class="off-big">۱ <small data-en="month free">ماه رایگان</small></div>
<p data-en="Pay for 12 months, stay 13 — a full month on us (worth 4 to 12M toman depending on your tier).">۱۲ ماه پرداخت می‌کنی، ۱۳ ماه عضو می‌مانی — یک ماه کامل مهمان ما (معادل ۴ تا ۱۲ میلیون تومان بسته به سطح).</p>
</div>
<div class="offer-card hot reveal">
<span class="offer-tag" data-en="BEST VALUE">بهترین ارزش</span>
<div class="off-ic">🚀</div>
<b data-en="3-year membership">عضویت سه‌ساله</b>
<div class="off-big">۶ <small data-en="months free">ماه رایگان</small></div>
<p data-en="Pay for 36 months, stay 42 — six full months free (worth up to 72M toman on the Lead tier).">۳۶ ماه پرداخت می‌کنی، ۴۲ ماه عضو می‌مانی — شش ماه کامل رایگان (در سطح پیشرو، معادل ۷۲ میلیون تومان).</p>
</div>
</div>
<p class="offer-fine" data-en="* The offer applies to all three subscription tiers when paid in one payment, stacks on top of founding-member pilot terms, and cannot be combined with other gifts.">* آفر برای هر سه سطح اشتراک و در پرداخت یک‌جا اعمال می‌شود؛ روی شرایط ویژهٔ پایلوتِ اعضای مؤسس سوار است و با سایر هدایا قابل تجمیع نیست.</p>
</div>

<div class="pfee reveal">
<div class="ic">🤝</div>
<div style="flex:1;min-width:260px">
<b data-en="Success fee — the fair part of the model">کارمزد موفقیت — بخش عادلانهٔ مدل</b>
<p data-en="1% to 3% of each deal closed through HamAfza — no deal, no fee.">در کنار اشتراک، ۱ تا ۳ درصد از هر قراردادی که از مسیر هم‌افزا بسته شود (بسته به سطح حمایت در تطبیق) — منطبق با مدل مالی بیزینس پلن (سناریو: حدود ۴۰ میلیون تومان کارمزد برای هر قرارداد). معامله نشد، کارمزدی هم نیست.</p>
</div>
</div>

<div class="tier-note reveal">
<div>💡</div>
<p data-en-html="<b>The numbers are the business-plan scenario:</b> the three tiers are designed to cover fixed costs; the final amount of each tier is set after the validation interview, in proportion to your business capacity. For companies and holdings, a <a class='author-link' href='contact.html'>corporate seat</a> (~300M toman/year, scenario) is also available."><b>اعداد، سناریوی بیزینس پلن هستند:</b> حق عضویت سه سطح برای پوشش هزینه‌های ثابت طراحی شده و مبلغ نهایی هر سطح پس از مصاحبهٔ اعتبارسنجی و متناسب با ظرفیت کسب‌وکار شما قطعی می‌شود. برای شرکت‌ها و هلدینگ‌ها، <a class="author-link" href="contact.html">صندلی سازمانی</a> (~۳۰۰ میلیون تومان در سال، سناریو) هم موجود است.</p>
</div>

<div class="cmp-wrap reveal" style="margin-top:10px">
<table class="cmp">
<thead><tr><th data-en="Feature">امکانات</th><th data-en="Founding">مؤسس</th><th data-en="Start">شروع</th><th data-en="Grow">رشد</th><th data-en="Lead">پیشرو</th></tr></thead>
<tbody>
<tr><td data-en="Industry-exclusive seat">صندلی انحصاری صنعت</td><td class="yes">✔</td><td class="yes">✔</td><td class="yes">✔</td><td class="yes">✔</td></tr>
<tr><td data-en="Weekly referral meetings">جلسات هفتگی ارجاع</td><td class="yes">✔</td><td class="yes">✔</td><td class="yes">✔</td><td class="yes">✔</td></tr>
<tr><td data-en="Verified member profile">پروفایل اعتبارسنجی‌شده</td><td class="yes">✔</td><td class="yes">✔</td><td class="yes">✔</td><td class="yes">✔</td></tr>
<tr><td data-en="Smart matching (algorithm + Hamivar)">تطبیق هوشمند (الگوریتم + همیار)</td><td class="yes">✔</td><td class="no">✗</td><td class="yes">✔</td><td class="yes">✔</td></tr>
<tr><td data-en="Monthly matched 1-2-1">تک‌به‌تک ماهانهٔ تطبیق‌شده</td><td class="no">✗</td><td class="no">✗</td><td class="yes">✔</td><td class="yes">✔</td></tr>
<tr><td data-en="Opportunity-progress reports">گزارش پیشرفت فرصت‌ها</td><td class="no">✗</td><td class="no">✗</td><td class="yes">✔</td><td class="yes">✔</td></tr>
<tr><td data-en="Dedicated account manager">مدیر حساب اختصاصی</td><td class="no">✗</td><td class="no">✗</td><td class="no">✗</td><td class="yes">✔</td></tr>
<tr><td data-en="Featured profile &amp; speaking slot">پروفایل ویژه + ارائه در رویداد</td><td class="no">✗</td><td class="no">✗</td><td class="no">✗</td><td class="yes">✔</td></tr>
</tbody>
</table>
</div>
</div></section>

<section class="alt" id="wiz-sec"><div class="container">
<span class="eyebrow reveal" data-en="MEMBERSHIP APPLICATION — 4 STEPS">درخواست عضویت — ۴ گام</span>
<h2 class="sec-title reveal" data-en-html="A form that <span class='grad-txt'>actually knows you</span>">فرمی که واقعاً <span class="grad-txt">شما را می‌شناسد</span></h2>
<p class="sec-sub reveal" data-en="Four short steps, about three minutes. Your answers go straight into your GAINS profile — so the first matched introduction is already waiting when you are approved.">چهار گام کوتاه، حدود سه دقیقه. پاسخ‌های شما مستقیم وارد پروفایل GAINS تان می‌شود — تا وقتی تأیید شدید، اولین معرفیِ تطبیق‌شده همین‌طور منتظرتان باشد.

<div class="wiz reveal" id="wiz">
<div class="wiz-head">
<h3 data-en="🚀 Membership application">🚀 فرم درخواست عضویت</h3>
<p data-en="Draft is saved automatically on this device.">پیش‌نویس شما به‌صورت خودکار روی همین دستگاه ذخیره می‌شود.</p>
</div>
<div class="wiz-track" id="wizTrack">
<div class="wiz-tstep on"><div class="wiz-dot">👤</div><span data-en="You">شما</span></div>
<div class="wiz-tstep"><div class="wiz-dot">🏢</div><span data-en="Business">کسب‌وکار</span></div>
<div class="wiz-tstep"><div class="wiz-dot">🎯</div><span data-en="Goal">هدف</span></div>
<div class="wiz-tstep"><div class="wiz-dot">⭐</div><span data-en="Tier">سطح عضویت</span></div>
</div>
<div class="wiz-fill" id="wizFill"></div>

<form id="wizForm" autocomplete="on">
<div class="wiz-pane on" data-s="1">
<h4 data-en="Step 1 — Who are you?">گام ۱ — شما چه کسی هستید؟</h4>
<div class="wiz-grid">
<div><label data-en="Full name *">نام و نام خانوادگی *</label><input id="wName" type="text" placeholder="مثلاً: رضا محمدی" data-en-ph="e.g. Reza Mohammadi"></div>
<div><label data-en="Your role *">نقش شما *</label><select id="wRole"><option value="" data-en="Select…">انتخاب کنید</option><option data-en="Business owner">صاحب کسب‌وکار</option><option data-en="Sales & BD manager">مدیر فروش و توسعهٔ بازار</option><option data-en="Senior executive">مدیر ارشد سازمان</option><option data-en="Senior specialist">کارشناس ارشد</option><option data-en="Other">سایر</option></select></div>
<div><label data-en="City *">شهر *</label><input id="wCity" type="text" placeholder="مثلاً: تهران" data-en-ph="e.g. Tehran"></div>
<div><label data-en="Mobile number *">شمارهٔ موبایل *</label><input id="wPhone" type="tel" inputmode="tel" placeholder="۰۹۱۲ ۳۴۵ ۶۷۸۹" data-en-ph="0912 345 6789" dir="ltr" style="text-align:end"></div>
<div class="full"><label data-en="Best time to call">بهترین زمان برای تماس</label><select id="wCallTime"><option value="" data-en="No preference">فرقی نمی‌کند</option><option data-en="Morning (9–12)">صبح (۹ تا ۱۲)</option><option data-en="Noon (12–15)">ظهر (۱۲ تا ۱۵)</option><option data-en="Evening (15–19)">عصر (۱۵ تا ۱۹)</option></select></div>
</div>
</div>

<div class="wiz-pane" data-s="2">
<h4 data-en="Step 2 — Your business">گام ۲ — کسب‌وکار شما</h4>
<div class="wiz-grid">
<div><label data-en="Company name *">نام شرکت / کسب‌وکار *</label><input id="wBiz" type="text" placeholder="مثلاً: فولاد گستر پارس" data-en-ph="e.g. Foolad Gostar Pars"></div>
<div><label data-en="Industry *">صنعت *</label><select id="wInd"><option value="" data-en="Select…">انتخاب کنید</option><option data-en="Manufacturing & industry">تولید و صنعت</option><option data-en="Contracting & construction">پیمانکاری و ساختمان</option><option data-en="Steel & metals">فولاد و فلزات</option><option data-en="Plastics & packaging">پلاستیک و بسته‌بندی</option><option data-en="Chemicals & paving">شیمیایی و روسازی</option><option data-en="Food & agriculture">غذایی و کشاورزی</option><option data-en="Apparel & textiles">پوشاک و نساجی</option><option data-en="IT & software">فناوری اطلاعات و نرم‌افزار</option><option data-en="Advertising & branding">تبلیغات و برندینگ</option><option data-en="Logistics & transport">لجستیک و حمل‌ونقل</option><option data-en="Import & export">واردات و صادرات</option><option data-en="Medical equipment">تجهیزات پزشکی</option><option data-en="Finance & investment">مالی و سرمایه‌گذاری</option><option data-en="Engineering services">خدمات مهندسی</option><option data-en="Energy & power">انرژی و برق</option><option data-en="Education">آموزش</option><option data-en="Other">سایر</option></select></div>
<div><label data-en="Years active">سال شروع فعالیت</label><input id="wYears" type="text" inputmode="numeric" placeholder="مثلاً: ۱۳۹۷" data-en-ph="e.g. 1397"></div>
<div><label data-en="Team size">اندازهٔ تیم</label><select id="wTeam"><option value="" data-en="Select…">انتخاب کنید</option><option data-en="1–5 people">۱ تا ۵ نفر</option><option data-en="6–20 people">۶ تا ۲۰ نفر</option><option data-en="21–50 people">۲۱ تا ۵۰ نفر</option><option data-en="50+ people">بیش از ۵۰ نفر</option></select></div>
<div class="full"><label data-en="Website / Instagram (optional)">وب‌سایت یا اینستاگرام (اختیاری)</label><input id="wWeb" type="text" placeholder="مثلاً: company.ir" data-en-ph="e.g. company.ir" dir="ltr" style="text-align:end"></div>
</div>
</div>

<div class="wiz-pane" data-s="3">
<h4 data-en="Step 3 — Your goal and your give-get map">گام ۳ — هدف شما و نقشهٔ بده‌بگیر</h4>
<div class="wiz-grid">
<div class="full"><label data-en="Your 90-day business goal *">هدف ۹۰ روزهٔ کسب‌وکار شما *</label><textarea id="wGoal" placeholder="مثلاً: یافتن ۲ توزیع‌کنندهٔ فعال در بازار اصفهان برای محصول جدید" data-en-ph="e.g. Finding 2 active distributors in Isfahan for our new product"></textarea></div>
<div class="full"><label data-en="Which introductions move this goal forward? *">چه معرفی‌هایی این هدف را جلو می‌برند؟ *</label>
<div class="chip-row" id="wNeeds">
<button type="button" class="chip-btn" data-v="مشتری / خریدار جدید" data-en="New customer / buyer">مشتری / خریدار جدید</button>
<button type="button" class="chip-btn" data-v="توزیع‌کننده یا نمایندگی" data-en="Distributor / agency">توزیع‌کننده یا نمایندگی</button>
<button type="button" class="chip-btn" data-v="تأمین‌کننده" data-en="Supplier">تأمین‌کننده</button>
<button type="button" class="chip-btn" data-v="شریک فنی" data-en="Technical partner">شریک فنی</button>
<button type="button" class="chip-btn" data-v="سرمایه‌گذار" data-en="Investor">سرمایه‌گذار</button>
<button type="button" class="chip-btn" data-v="منتور / مشاور" data-en="Mentor / advisor">منتور / مشاور</button>
</div></div>
<div class="full"><label data-en="What can you give to the network? (optional)">چه چیزی می‌توانید به شبکه بدهید؟ (اختیاری)</label><textarea id="wGive" placeholder="مثلاً: دسترسی به زنجیرهٔ تأمین فولاد، مشاورهٔ صادرات، سالن برگزاری رویداد…" data-en-ph="e.g. Access to a steel supply chain, export advice, an event venue…"></textarea></div>
</div>
</div>

<div class="wiz-pane" data-s="4">
<h4 data-en="Step 4 — Your tier and weekly seat">گام ۴ — سطح عضویت و صندلی هفتگی</h4>
<div class="tier-pick" id="wTier">
<label class="tier-opt"><input type="radio" name="tier" value="عضو مؤسس (پایلوت)" checked><b data-en="Founding — free in pilot">مؤسس — رایگان در پایلوت</b><span data-en="If your industry seat is free — review required">اگر صندلی صنعت شما آزاد باشد — نیازمند بررسی</span></label>
<label class="tier-opt"><input type="radio" name="tier" value="شروع (۴ میلیون تومان/ماه)"><b data-en="Start — 4M toman/month">شروع — ۴ میلیون تومان/ماه</b><span data-en="The weekly ritual + verified profile">آیین هفتگی + پروفایل اعتبارسنجی‌شده</span></label>
<label class="tier-opt"><input type="radio" name="tier" value="رشد (۸ میلیون تومان/ماه)"><b data-en="Grow — 8M toman/month">رشد — ۸ میلیون تومان/ماه</b><span data-en="Full matching engine — recommended">موتور کامل تطبیق — پیشنهاد ما</span></label>
<label class="tier-opt"><input type="radio" name="tier" value="پیشرو (۱۲ میلیون تومان/ماه)"><b data-en="Lead — 12M toman/month">پیشرو — ۱۲ میلیون تومان/ماه</b><span data-en="Maximum visibility and support">بیشترین دیده‌شدن و پشتیبانی</span></label>
</div>
<div class="wiz-grid" style="margin-top:12px">
<div><label data-en="Preferred weekly meeting day">روز ترجیحی جلسهٔ هفتگی</label><select id="wDay"><option value="" data-en="Select…">انتخاب کنید</option><option data-en="Saturday">شنبه</option><option data-en="Monday">دوشنبه</option><option data-en="Tuesday">سه‌شنبه</option><option data-en="Wednesday">چهارشنبه</option></select></div>
<div><label data-en="Preferred meeting time">ساعت ترجیحی جلسه</label><select id="wTime"><option value="" data-en="Select…">انتخاب کنید</option><option data-en="8:00–9:30 AM">۸:۰۰ تا ۹:۳۰ صبح</option><option data-en="Evening (per chapter schedule)">عصر (طبق اعلام فصل)</option></select></div>
</div>
<label class="wiz-ok"><input type="checkbox" id="wAgree"><span data-en="I agree to identity verification, one guest visit before approval and the confidentiality rules — and I understand the success fee applies to deals closed through HamAfza.">با اعتبارسنجی هویت، حضور مهمان در یک جلسه قبل از تأیید و قواعد رازداری موافقم؛ و می‌دانم کارمزد موفقیت فقط به قراردادهایی تعلق می‌گیرد که از مسیر هم‌افزا بسته شوند.</span></label>
<div class="wiz-summary" id="wSummary" style="display:none"></div>
</div>

<div class="wiz-err" id="wErr"></div>
<div class="wiz-nav">
<button type="button" class="btn btn-ghost" id="wPrev" style="visibility:hidden" data-en="← Back">گام قبلی ←</button>
<button type="button" class="btn btn-primary" id="wNext" data-en="Next step →">گام بعدی →</button>
</div>
<div class="wiz-done" id="wDone">
<div class="big">🎉</div>
<h4 data-en="Your application is ready!">درخواست شما آماده است!</h4>
<p data-en="Your answers are packaged below — send them via WhatsApp or Telegram and we will call you within two business days.">پاسخ‌های شما بسته‌بندی شده است — با واتساپ یا تلگرام بفرستید؛ حداکثر تا دو روز کاری با شما تماس می‌گیریم.</p>
<div style="display:flex;gap:10px;justify-content:center;flex-wrap:wrap;margin-top:14px">
<button type="button" class="btn btn-primary" onclick="wizSend('wa')" data-en="Send via WhatsApp">ارسال با واتساپ</button>
<button type="button" class="btn btn-ghost" onclick="wizSend('tg')" data-en="Send via Telegram">ارسال با تلگرام</button>
</div>
</div>
</form>
</div>

<div class="card reveal" style="margin-top:26px">
  <h3 data-en="How membership review works">روال بررسی درخواست عضویت</h3>
  <p style="color:var(--muted);font-size:.93rem" data-en="Form → 20-minute call → guest visit → board review → onboarding. About one week, end to end.">۱) ارسال فرم ← ۲) تماس ۲۰ دقیقه‌ای با تیم ← ۳) حضور مهمان در یک جلسهٔ فصل ← ۴) بررسی توسط هیئت مؤسسین (هویت، سابقه، ظرفیت صندلی صنعت) ← ۵) راه‌اندازی + کارگاه GAINS. کل فرایند حدود یک هفته طول می‌کشد.</p>
  <p style="margin-top:10px"><a class="author-link" href="validation.html" data-en="Full detail: how HamAfza validation works →">جزئیات کامل: اعتبارسنجی در هم‌افزا چگونه کار می‌کند →</a></p>
</div>
</div></section>

<script>
(function(){
  var S=4, cur=1, F=document.getElementById('wizForm');
  var panes=F.querySelectorAll('.wiz-pane'), steps=document.querySelectorAll('#wizTrack .wiz-tstep');
  var fill=document.getElementById('wizFill'), prev=document.getElementById('wPrev'),
      next=document.getElementById('wNext'), err=document.getElementById('wErr'), done=document.getElementById('wDone');
  var FIELDS=['wName','wRole','wCity','wPhone','wBiz','wInd','wYears','wTeam','wWeb','wGoal','wGive','wDay','wTime'];
  function save(){ var d={}; FIELDS.forEach(function(id){d[id]=document.getElementById(id).value});
    d.needs=[].map.call(document.querySelectorAll('#wNeeds .chip-btn.on'),function(b){return b.dataset.v});
    d.tier=(document.querySelector('#wTier input:checked')||{}).value||''; d.agree=document.getElementById('wAgree').checked;
    try{localStorage.setItem('blWiz',JSON.stringify(d))}catch(e){} }
  function load(){ try{ var d=JSON.parse(localStorage.getItem('blWiz')||'0'); if(!d)return;
    FIELDS.forEach(function(id){ if(d[id])document.getElementById(id).value=d[id] });
    (d.needs||[]).forEach(function(v){ document.querySelector('#wNeeds [data-v="'+v+'"]')?.classList.add('on') });
    if(d.tier){ var r=document.querySelector('#wTier input[value="'+d.tier+'"]'); if(r)r.checked=true }
    if(d.agree)document.getElementById('wAgree').checked=true;
  }catch(e){} }
  document.querySelectorAll('#wNeeds .chip-btn').forEach(function(b){ b.addEventListener('click',function(){ b.classList.toggle('on'); save() }) });
  document.querySelectorAll('#wTier input').forEach(function(r){ r.addEventListener('change',function(){
    document.querySelectorAll('#wTier .tier-opt').forEach(function(o){o.classList.toggle('on',o.querySelector('input').checked)}); save() }) });
  FIELDS.forEach(function(id){ document.getElementById(id).addEventListener('change',save) });
  document.getElementById('wAgree').addEventListener('change',save);
  function show(n){ cur=n;
    panes.forEach(function(p){p.classList.toggle('on',+p.dataset.s===n)});
    steps.forEach(function(st,i){ st.classList.toggle('on',i===n-1); st.classList.toggle('done',i<n-1) });
    fill.style.width=(n/S*100)+'%';
    prev.style.visibility=n===1?'hidden':'visible';
    next.style.display=n===S?'none':'inline-flex';
    if(n===S){ buildSummary(); document.getElementById('wSummary').style.display='block' }
    err.style.display='none';
    var t=document.getElementById('wiz'); if(n>1&&t.getBoundingClientRect().top<0) t.scrollIntoView({behavior:'smooth',block:'start'});
  }
  function val(id){ return document.getElementById(id).value.trim() }
  function need(msg){ err.textContent=msg; err.style.display='block'; return false }
  function validate(n){
    if(n===1){ if(!val('wName'))return need('لطفاً نام و نام خانوادگی را بنویسید.');
      if(!val('wRole'))return need('نقش شما در کسب‌وکار را انتخاب کنید.');
      if(!val('wCity'))return need('شهر خود را بنویسید.');
  if(!(function(){var ph=val('wPhone').replace(/[^0-9]/g,'');return (ph.length===11&&ph[0]==='0'&&ph[1]==='9')||(ph.length===10&&ph[0]==='9')})())return need('شمارهٔ موبایل معتبر نیست (مثلاً 09123456789).'); }
    if(n===2){ if(!val('wBiz'))return need('نام کسب‌وکار را بنویسید.');
      if(!val('wInd'))return need('صنعت کسب‌وکار را انتخاب کنید.'); }
    if(n===3){ if(!val('wGoal'))return need('هدف ۹۰ روزهٔ خود را بنویسید — حتی یک جمله کافی است.');
      if(!document.querySelector('#wNeeds .chip-btn.on'))return need('حداقل یک نوع معرفی موردنیاز را انتخاب کنید.'); }
    if(n===4){ if(!document.getElementById('wAgree').checked)return need('برای ثبت درخواست، تایید قوانین لازم است.'); }
    return true;
  }
  function buildSummary(){
    var needs=[].map.call(document.querySelectorAll('#wNeeds .chip-btn.on'),function(b){return b.dataset.v}).join('، ');
    var s='👤 '+val('wName')+' — '+val('wRole')+'\n📍 '+val('wCity')+' · '+val('wPhone')+(val('wCallTime')?' · تماس: '+val('wCallTime'):'')+
      '\n🏢 '+val('wBiz')+' · '+val('wInd')+(val('wYears')?' · از سال '+val('wYears'):'')+(val('wTeam')?' · '+val('wTeam'):'')+(val('wWeb')?' · '+val('wWeb'):'')+
      '\n🎯 هدف ۹۰ روزه: '+val('wGoal')+'\n🤝 نیاز: '+(needs||'—')+(val('wGive')?'\n🎁 بدهی به شبکه: '+val('wGive'):'')+
      '\n⭐ سطح: '+(document.querySelector('#wTier input:checked')||{}).value+(val('wDay')?' · '+val('wDay')+(val('wTime')?' '+val('wTime'):''):'');
    document.getElementById('wSummary').textContent=s;
  }
  window.wizSend=function(ch){
    var msg='درخواست عضویت هم‌افزا\n\n'+document.getElementById('wSummary').textContent;
    var url=ch==='wa'?('https://wa.me/989127893644?text='+encodeURIComponent(msg)):('https://t.me/AmirMotefaker');
    window.open(url,'_blank','noopener');
    done.style.display='none';
  };
  prev.addEventListener('click',function(){ if(cur>1)show(cur-1) });
  next.addEventListener('click',function(){ if(!validate(cur))return; save(); if(cur<S)show(cur+1); else{ done.style.display='block'; err.style.display='none'; document.querySelector('#wiz-nav') } });
  document.getElementById('wizForm').addEventListener('submit',function(e){e.preventDefault()});
  load(); show(1);
})();
</script>


'''

# =============== ABOUT ===============
ABOUT_BODY = '''
<style>
.founder-card{display:flex;gap:22px;align-items:flex-start;flex-wrap:wrap}
.founder-photo{width:150px;height:150px;border-radius:24px;object-fit:cover;flex:none;box-shadow:0 16px 40px rgba(0,0,0,.35)}
.founder-badges{display:flex;gap:8px;flex-wrap:wrap;margin:10px 0 4px}
.founder-badges span{background:var(--surface2);border:1px solid var(--line);border-radius:999px;padding:5px 13px;font-size:.76rem;font-weight:700;color:var(--muted)}
.founder-links{display:flex;gap:10px;flex-wrap:wrap;margin-top:12px}
.fbtn{display:inline-flex;align-items:center;gap:8px;border-radius:12px;padding:9px 16px;font-size:.85rem;font-weight:800;border:1px solid var(--line2);transition:.2s}
.fbtn:hover{transform:translateY(-2px);border-color:transparent;background:var(--grad);color:#04121C}
.fbtn svg{width:17px;height:17px;fill:currentColor}
</style>

<header class="page-head"><div class="container">
<span class="kicker reveal" data-en="ABOUT US">دربارهٔ ما</span>
<h1 class="reveal" data-en-html="Building Iran's largest <span class='grad-txt'>networking organization</span>">در حال ساختن <span class="grad-txt">بزرگ‌ترین سازمان شبکه‌سازی ایران</span></h1>
<p class="hero-sub reveal" data-en="An organization with city chapters, standards, weekly meetings and owned follow-up — not a group chat.">یک سازمان با فصل‌های شهری، استانداردها، جلسات هفتگی و پیگیری مالکیت‌دار — نه یک گروه چت.</p>
</div></header>

<section><div class="container">
<div class="grid g2">
  <div>
    <span class="eyebrow reveal" data-en="OUR STORY">داستان ما</span>
    <h2 class="sec-title reveal" data-en-html="From a pattern we saw, <span class='grad-txt'>to a system we built</span>">از الگویی که دیدیم، <span class="grad-txt">به سیستمی که ساختیم</span></h2>
    <p class="reveal" style="color:var(--muted)" data-en="Iran's best B2B deals happen through introductions — global referral networks proved it for 40 years; HamAfza builds that engine for Iran.">بهترین معاملات B2B ایران از مسیر «معرفی» می‌گذرد؛ شبکه‌های ارجاع جهانی چهل سال اثباتش کرده‌اند — هم‌افزا همان موتور را برای ایران می‌سازد.</p>
  </div>
  <div>
    <span class="eyebrow reveal" data-en="VISION &amp; MISSION">چشم‌انداز و مأموریت</span>
    <div class="card reveal" style="border-color:rgba(45,212,168,.4)">
      <h3 data-en="🎯 Vision">🎯 چشم‌انداز</h3>
      <p data-en="1,000 verified members in 12 cities — the default place where Iranian B2B deals begin.">۱٬۰۰۰ عضو اعتبارسنجی‌شده در ۱۲ شهر — مکان پیش‌فرضِ شروع معاملات B2B ایران.</p>
      <h3 style="margin-top:16px" data-en="🧭 Mission">🧭 مأموریت</h3>
      <p data-en="Turn chance-based introductions into an engineered, accountable process.">تبدیل معرفی‌های شانسی به فرایندی مهندسی‌شده و پاسخگو.</p>
    </div>
  </div>
</div>

<div class="stats reveal" style="margin-top:40px">
  <div class="stat"><b data-en="100">۱۰۰</b><span data-en="Founding members — first cohort">عضو مؤسس — نسل اول</span></div>
  <div class="stat"><b data-en="60">۶۰</b><span data-en="Days to the first real contract">روز تا اولین قرارداد واقعی</span></div>
  <div class="stat"><b data-en="90">۹۰</b><span data-en="Day pilot — or the model gets revised">روز پایلوت — وگرنه مدل بازنگری می‌شود</span></div>
  <div class="stat"><b data-en="12">۱۲</b><span data-en="Target cities in year one">شهر هدف در سال اول</span></div>
</div>
</div></section>

<section class="alt"><div class="container center">
<span class="eyebrow reveal" data-en="VALUES">ارزش‌ها</span>
<h2 class="sec-title reveal" data-en-html="Four rules that <span class='grad-txt'>never bend</span>">چهار قاعده‌ای که <span class="grad-txt">هرگز نمی‌شکنند</span></h2>
<div class="grid g4" style="margin-top:36px;text-align:start">
  <div class="card reveal"><div class="ic">🪑</div><h3 data-en="One seat per industry">یک صندلی برای هر صنعت</h3><p data-en="Competition stays outside; cooperation lives inside.">رقابت بیرونِ اتاق می‌ماند تا همکاری داخلش نفس بکشد.</p></div>
  <div class="card reveal"><div class="ic">🔒</div><h3 data-en="Consent before exposure">رضایت قبل از دیده‌شدن</h3><p data-en="Nothing is shared without both parties' explicit consent.">هیچ‌چیز بدون رضایت صریح هر دو طرف به اشتراک گذاشته نمی‌شود.</p></div>
  <div class="card reveal"><div class="ic">📊</div><h3 data-en="Publish the numbers">اعداد را منتشر کن</h3><p data-en="MVP in 60 days, pilot in 90 — and we report publicly either way.">MVP در ۶۰ روز، پایلوت در ۹۰ — و نتیجه را رسا گزارش می‌کنیم.</p></div>
  <div class="card reveal"><div class="ic">🤝</div><h3 data-en="Givers gain">دهندگان، برندگان‌اند</h3><p data-en="Standing is earned by referring others first.">اعتبار با «اول ارجاع دادن» ساخته می‌شود.</p></div>
</div>
</div></section>

<section><div class="container center">
<span class="eyebrow reveal" data-en="THE FOUNDER">بنیان‌گذار</span>
<h2 class="sec-title reveal" data-en-html="The person <span class='grad-txt'>behind HamAfza</span>">آدمِ پشتِ <span class="grad-txt">هم‌افزا</span></h2>
<div class="card reveal founder-card" style="text-align:start;margin-top:30px">
  <img class="founder-photo" src="/assets/img/amir.png" alt="امیر متفکر — بنیان‌گذار هم‌افزا" loading="lazy">
  <div style="flex:1;min-width:260px">
    <h3 data-en-html="Amir Motefaker — Founder">امیر متفکر — بنیان‌گذار</h3>
    <p style="color:var(--muted);line-height:2;font-weight:700" data-en="Over 30 years of experience in networking and business development.">بیش از ۳۰ سال تجربهٔ شبکه‌سازی و توسعهٔ کسب‌وکار.</p>
    <div class="founder-links">
      <a class="fbtn" href="https://www.linkedin.com/in/amirmotefaker" target="_blank" rel="noopener" aria-label="LinkedIn"><svg viewBox="0 0 24 24"><path d="M4.98 3.5C4.98 4.88 3.87 6 2.5 6S0 4.88 0 3.5 1.12 1 2.5 1s2.48 1.12 2.48 2.5zM.2 8h4.6v14.8H.2V8zm7.6 0h4.4v2h.1c.6-1.1 2.1-2.3 4.3-2.3 4.6 0 5.4 3 5.4 6.9v8.2h-4.6v-7.3c0-1.7 0-4-2.4-4s-2.8 1.9-2.8 3.9v7.4H7.8V8z"/></svg><span data-en="LinkedIn">لینکدین</span></a>
      <a class="fbtn" href="https://amirmotefaker.ir" target="_blank" rel="noopener" aria-label="Website"><svg viewBox="0 0 24 24"><path d="M12 2a10 10 0 1 0 0 20 10 10 0 0 0 0-20zm7.9 9h-3.1a15.6 15.6 0 0 0-1.2-5.5A8 8 0 0 1 19.9 11zM12 4c.8 1.2 1.9 3.5 2.2 7H9.8C10.1 7.5 11.2 5.2 12 4zM4.1 13h3.1c.2 2.3.7 4.3 1.2 5.5A8 8 0 0 1 4.1 13zm3.1-2H4.1a8 8 0 0 1 4.3-5.5C7.9 6.7 7.4 8.7 7.2 11zm2.6 2h4.2c-.3 3.5-1.4 5.8-2.1 7-.8-1.2-1.9-3.5-2.1-7zm5.9 5.5c.5-1.2 1-3.2 1.2-5.5h3.1a8 8 0 0 1-4.3 5.5z"/></svg><span data-en="Personal website">وب‌سایت شخصی</span></a>
    </div>
  </div>
</div>
</div></section>

<section class="alt"><div class="container center">
  <div class="cta-box reveal">
    <h2 class="sec-title" data-en-html="Want to build <span class='grad-txt'>with us</span>?">می‌خواهید با ما <span class="grad-txt">بسازید</span>؟</h2>
    <div style="display:flex;gap:12px;justify-content:center;flex-wrap:wrap;margin-top:18px">
      <a class="btn btn-primary" href="join.html" data-en="Apply for membership →">درخواست عضویت ←</a>
      <a class="btn btn-ghost" href="contact.html" data-en="Talk to us directly">مستقیم با ما حرف بزنید</a>
    </div>
  </div>
</div></section>
'''

# =============== CONTACT ===============
CONTACT_BODY = f'''
<style>.contact-page p{{text-align:justify;text-justify:inter-word;line-height:2}}.contact-page .card p{{color:var(--muted);font-size:.92rem}}</style>
<header class="page-head contact-page"><div class="container">
<span class="kicker reveal" data-en="CONTACT">تماس با ما</span>
<h1 class="reveal" data-en-html="Talk to us <span class='grad-txt'>directly</span> — we answer personally">مستقیم <span class="grad-txt">با ما صحبت کنید</span> — شخصاً پاسخ می‌دهیم</h1>
<p class="hero-sub reveal" data-en="Questions about membership, events, partnership or corporate plans? Pick the fastest channel.">سؤالی دربارهٔ عضویت، رویدادها، همکاری یا پلن‌های سازمانی دارید؟ سریع‌ترین کانال را انتخاب کنید.</p>
</div></header>

<section><div class="container">
<div class="grid g2">
  <a class="contact-card reveal" href="tel:+989127893644"><div class="ic">📞</div><div><b data-en="Phone call">تماس تلفنی</b><span>0912 789 3644</span></div></a>
  <a class="contact-card reveal" href="https://wa.me/989127893644" target="_blank" rel="noopener"><div class="ic">💬</div><div><b data-en="WhatsApp">واتساپ</b><span>0912 789 3644</span></div></a>
  <a class="contact-card reveal" href="https://t.me/AmirMotefaker" target="_blank" rel="noopener"><div class="ic">✈️</div><div><b data-en="Telegram">تلگرام</b><span>@AmirMotefaker</span></div></a>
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
