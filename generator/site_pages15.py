#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""صفحهٔ «صفر تا صد هم‌افزا» — نقشهٔ گرافیکی تعاملی پیاده‌سازی مدل BNI روی هم‌افزا.
متصل به: why.html (تیزر)، join.html، referral.html، member.html، president.html، academy.html، events.html."""

ZERO_STEPS = [
    dict(n='۰۱', en='Core Group & Chapter Birth', fa='هستهٔ اولیه و تولد فصل',
         title='از یک گروه بنیان‌گذار تا فصل رسمی',
         icon='M12 3a9 9 0 1 0 9 9',  # placeholder path, replaced by svg below
         desc='هر فصل با ۱۵ تا ۲۰ بنیان‌گذار هم‌نظر شکل می‌گیرد، نه با تبلیغ عمومی. در جلسات تأسیس، صندلی‌های صنعت و «حلقه‌های تماس مکمل» از روز اول طراحی می‌شوند — املاک کنار خدمات ساختمان، بیمه کنار مشاور مالی — چون طبیعی‌ترین ارجاع‌دهندهٔ همدیگرند. مربی راه‌انداز، تیم را با ریتم جلسه و قواعد ارجاع آشنا می‌کند تا لانچ رسمی با همان استاندارد جهانی شروع شود.',
         tools=[('chapters.html', 'نقشهٔ فصل‌ها'), ('start-a-chapter.html', 'تأسیس فصل')],
         bni='الگوی BNI: Core Group + Launch Director — طراحی صندلی‌ها پیش از لانچ'),
    dict(n='۰۲', en='Membership Funnel & Exclusive Seats', fa='قیف عضویت و صندلی انحصاری',
         title='بازدیدکننده ← درخواست ← مصاحبه ← عضو',
         desc='ورود یک قیف پنج‌مرحله‌ای است: بازدیدکننده، درخواست، مصاحبهٔ اعتبارسنجی ۲۰ دقیقه‌ای، تأیید و اعلام در جلسه. هر صندلی شغلی در هر فصل فقط یک عضو دارد؛ انحصاری که رقابت درون‌گروهی را صفر و انگیزهٔ معرفی را خالص نگه می‌دارد. تمدید سالانه هم داوری دوم کیفیت شبکه است.',
         tools=[('join.html', 'درخواست عضویت'), ('member.html', 'وضعیت عضویت در پورتال')],
         bni='الگوی BNI: مصاحبهٔ کمیتهٔ عضویت + استعلام معرف‌ها + تمدید سالانه'),
    dict(n='۰۳', en='Member Success Program (MSP)', fa='آموزش ورود اجباری',
         title='مسیر هفت‌گام عضو جدید و دورهٔ موفقیت عضو',
         desc='تأیید عضویت شروعِ آموزش است: دورهٔ موفقیت عضو (MSP) قواعد ارجاع، ساختار جلسه و فن ارائهٔ هفتگی را می‌آموزد و پیش‌شرط فعال‌شدن نوبت ارائهٔ شاخص فصل است. مسیر هفت‌گام عضو جدید — از تکمیل پروفایل تا آوردن اولین بازدیدکننده — در پورتال گام‌به‌گام ردیابی می‌شود.',
         tools=[('academy.html', 'آکادمی هم‌افزا'), ('member.html', 'مسیر ۷ گام در پورتال')],
         bni='الگوی BNI: Member Success Program + جایزهٔ ۶۰ روز اول'),
    dict(n='۰۴', en='Structured Weekly Meeting', fa='جلسهٔ هفتگی ۶۰ دقیقه‌ای',
         title='دستور جلسهٔ ثابت؛ موتور اعتمادسازی',
         desc='شبکه‌سازی آزاد، لحظهٔ آموزشی، گزارش تیم راهبری، ارائهٔ ۶۰ ثانیه‌ای همهٔ اعضا، ارائهٔ شاخص ۱۰ دقیقه‌ای و بخش ثبت ارجاع با «واقعیت‌سنجی» علنی — جلسه دقیقاً سر وقت تمام می‌شود و عدالتِ فرصت، هفته‌به‌هفته تکرار می‌شود. حضور، هزینهٔ عضویت در این مدل است.',
         tools=[('events.html', 'دستور جلسهٔ ۶ بخشی'), ('president.html', 'اجراکنندهٔ جلسه')],
         bni='الگوی BNI: دستور جلسهٔ استاندارد جهانی + قانون حضور با جایگزین'),
    dict(n='۰۵', en='Referral Machine (Slips + TYFCB)', fa='ماشین ثبت و ردیابی ارجاع',
         title='فرم ۳۰ ثانیه‌ای؛ از ثبت تا قرارداد',
         desc='هر ارجاع با فرم ارجاع واجد شرایط ثبت می‌شود و در چهار وضعیت ردیابی می‌شود: ثبت، تماس، جلسه، قرارداد. قراردادهای بسته‌شده با «ممنون از کسب‌وکار» (TYFCB) با ارزش مالی ثبت و به تراز ارجاع فصل می‌روند؛ پیگیری ارجاع‌های هفتهٔ گذشته همان‌جا در جمع اعلام می‌شود.',
         tools=[('referral.html', 'موتور ارجاع + TYFCB'), ('president.html', 'تراز ارجاع فصل')],
         bni='الگوی BNI: Referral Slip + Thank You For Closed Business'),
    dict(n='۰۶', en='GAINS 1-2-1 System', fa='تک‌به‌تک GAINS و کاربرگ‌ها',
         title='جلسهٔ راهبردی ارجاع، هر هفته',
         desc='موتور کیفیت ارجاع، تک‌به‌تک هفتگی است: تبادل GAINS (اهداف، دستاوردها، علایق، شبکه‌ها، مهارت‌ها) با چهار کاربرگ آماده — بیو، تبادل GAINS، حلقهٔ تماس و ده مشتری برتر. دو عضوی که همدیگر را مستند بشناسند، دقیقاً می‌دانند چه فردی را برای هم معرفی کنند.',
         tools=[('member.html', 'پروفایل GAINS + کاربرگ‌ها'), ('guide.html', 'روش تک‌به‌تک')],
         bni='الگوی BNI: GAINS Exchange + Dance Card worksheets'),
    dict(n='۰۷', en='Accountability: Traffic Lights & Power of One', fa='پاسخ‌گویی: چراغ فعالیت و قانون یک',
         title='سبز، زرد، قرمز؛ رفتارِ اندازه‌گیری‌شده',
         desc='داشبورد فصل، فعالیت هر عضو را به سه رنگ ترجمه می‌کند: سبز یعنی «قانون یک» رعایت شده است — یک ارجاع در هفته، یک تک‌به‌تک در هفته، یک بازدیدکننده در ماه. زرد یعنی افت؛ قرمز یعنی گفت‌وگوی کمیتهٔ عضویت. معیار، رفتار است نه نتیجه؛ چون رفتار در اختیار خود عضو است.',
         tools=[('president.html', 'چراغ فعالیت اعضا'), ('admin.html', 'CRM فصل')],
         bni='الگوی BNI: Member Traffic Lights + PALMS Report'),
]

ZTH_FAQ = [
    ('صفر تا صد هم‌افزا دقیقاً چیست؟',
     'نقشهٔ کامل راه‌اندازی یک فصل ارجاع هم‌افزا از صفر است: از جلسات هستهٔ اولیه و طراحی صندلی‌ها، تا قیف عضویت و اعتبارسنجی، آموزش ورود، جلسهٔ هفتگی ساختارمند، ماشین ثبت و ردیابی ارجاع، تک‌به‌تک GAINS و در نهایت سامانهٔ چراغ فعالیت و پاسخ‌گویی. الگو از ۴۰ سال تجربهٔ جهانی BNI گرفته شده و با پلتفرم هم‌افزا نرم‌افزارمحور اجرا می‌شود.'),
    ('چرا پایهٔ الگو BNI است؟',
     'BNI بزرگ‌ترین سازمان شبکه‌سازی ارجاع‌محور جهان است: بیش از ۳۵۵ هزار عضو، ۱۱٬۸۰۰ فصل هفتگی در ۷۸ کشور و بیش از ۲۶٫۴ میلیارد دلار گردش کسب‌وکار سالانهٔ اعضا از مسیر ۱۷٫۴ میلیون ارجاع ثبت‌شده. این چرخه در ۴۰ سال در فرهنگ‌های گوناگون آزموده شده و مطالعهٔ ۲۰۲۳ نشان داده ارجاع‌های آن در ۵۵٪ موارد به درآمد تبدیل می‌شوند.'),
    ('تفاوت هم‌افزا با BNI چیست؟',
     'هم‌افزا کپی BNI نیست؛ نسخهٔ نرم‌افزارمحور آن برای بازار ایران است: همهٔ فرم‌ها و گزارش‌ها در پورتال و اپ اجرا می‌شوند (نه روی کاغذ)، مدل هزینه متناسب با SMEهای ایرانی است و فصل‌ها زیر چتر انجمن کارآفرینی و اتاق بازرگانی قزوین معنا پیدا می‌کنند — بدون هزینهٔ فرانشیز برند خارجی.'),
    ('چقدر طول می‌کشد تا ارجاع واقعی برسد؟',
     'نقشهٔ پایلوت ۹۰ روزه است: ماه اول فاز صفر (۱۵ تا ۲۰ بنیان‌گذار و طراحی صندلی‌ها)، ماه دوم جلسات آزمایشی و آموزش ورود، ماه سوم لانچ رسمی با ۲۵ عضو و شروع ثبت ارجاع واقعی. سنجهٔ پایان دوره: حداقل ۳۰ ارجاع ثبت‌شده در پورتال و نخستین قراردادهای بسته‌شده از مسیر ارجاع.'),
]


def zero_body():
    from site_pages18 import Z2H_STEP_EN, STEPS as STEP_SLUGS
    step_link = {sd['slug'].replace('step-', ''): (f"{sd['slug']}.html", f"Full guide of step {sd['n_en']}") for sd in STEP_SLUGS}
    steps_html = []
    for i, s in enumerate(ZERO_STEPS):
        tools = ''.join(f'<a class="zth-tool" href="{h}" data-en="{t}">{t} ←</a>' for h, t in s['tools'])
        _en = Z2H_STEP_EN[s['n'].replace('۰', '').zfill(2) if False else ''] if False else None
        slug_map = ['step-1-core-group','step-2-membership-funnel','step-3-member-success-program','step-4-weekly-meeting','step-5-referral-machine','step-6-gains-one-to-one','step-7-traffic-lights-power-of-one']
        sl = slug_map[i]; en_pair = Z2H_STEP_EN[sl]
        href = f'{sl}.html'
        steps_html.append(f'''<article class="zth-stage reveal" id="step-{i+1}">
<div class="zth-num" data-en="{i+1:02d}">{s['n']}</div>
<div class="zth-main">
<div class="zth-head">
<h3 data-en="{s['en']}">{s['fa']}</h3>
<span class="zth-chip" data-en="Step {i+1} of 7">گام {i+1} از ۷</span>
</div>
<p data-en="{en_pair['desc']}">{s['desc']}</p>
<div class="zth-foot">{tools}<a class="zth-tool zth-guide" href="{href}" data-en="Open the full step guide →">راهنمای کامل این گام →</a></div>
<div class="zth-bni" data-en="{en_pair['bni']}">{s['bni']}</div>
</div>
</article>''')
    from site_pages18 import Z2H_FAQ_EN
    faq_html = ''.join(f'''<div class="zth-faq reveal">
<h3 data-en="{qe}">{q}</h3>
<p data-en="{ae}">{a}</p>
</div>''' for (q, a), (qe, ae) in zip(ZTH_FAQ, Z2H_FAQ_EN))
    return f'''
<header class="page-head"><div class="container">
<span class="kicker reveal" data-en="ZERO TO HUNDRED">از صفر تا صد</span>
<h1 class="reveal" data-en-html="Zero to hundred <span class='grad-txt'>HamAfza</span> — the BNI-grade playbook">صفر تا صد <span class="grad-txt">هم‌افزا</span>؛ نسخهٔ ایرانی الگوی BNI</h1>
<p class="hero-sub reveal" data-en="The complete step-by-step map of building a referral chapter — from a founding core group to traffic-light accountability — benchmarked on BNI, the world's largest referral organization, and implemented software-first on the HamAfza platform.">نقشهٔ گام‌به‌گام راه‌اندازی یک فصل ارجاع: از هستهٔ اولیه تا چراغ فعالیت و پاسخ‌گویی — benchmark شده روی BNI، بزرگ‌ترین سازمان شبکه‌سازی ارجاع‌محور جهان، و پیاده‌سازی نرم‌افزارمحور روی پلتفرم هم‌افزا. هر گام، ابزار خودش را در سایت دارد.</p>
<div class="hero-cta reveal">
<a class="btn btn-primary" href="join.html" data-en="Start: Membership Request">شروع کنید: درخواست عضویت</a>
<a class="btn btn-ghost" href="#steps" data-en="See the 7 steps">دیدن ۷ گام ↓</a>
</div>
<div class="kpi-row reveal">
<div class="card kpi"><span class="ic">🗺️</span><span class="kpi-n" data-en="7 steps">۷ گام</span><span data-en="end-to-end chapter build">ساخت کامل فصل</span></div>
<div class="card kpi"><span class="ic">🌍</span><span class="kpi-n" data-en="78 countries">۷۸ کشور</span><span data-en="where the model is proven">جایی که الگو ثابت شده</span></div>
<div class="card kpi"><span class="ic">📆</span><span class="kpi-n" data-en="90 days">۹۰ روز</span><span data-en="from core group to launch">از هسته تا لانچ</span></div>
<div class="card kpi"><span class="ic">🔁</span><span class="kpi-n" data-en="1 referral / week">۱ ارجاع/هفته</span><span data-en="the Power of One bar">معیار «قانون یک»</span></div>
</div>
</div></header>

<section id="steps"><div class="container">
<div class="sec-title reveal" data-en="The 7-step chapter build, tool by tool">۷ گام ساخت فصل، ابزار به ابزار</div>
<p class="sec-sub reveal" data-en="Each step shows the BNI benchmark and the HamAfza tool that runs it — click a step to open it.">هر گام، الگوی جهانی BNI و ابزار هم‌افزایی که همان را اجرا می‌کند نشان می‌دهد — روی هر گام بزنید تا باز شود.</p>
<div class="zth-path">{"".join(steps_html)}</div>
</div></section>

<section class="alt"><div class="container">
<div class="sec-title reveal" data-en="The 90-day pilot roadmap">نقشهٔ راه ۹۰ روزهٔ پایلوت</div>
<div class="grid g3">
<div class="card reveal"><span class="ic">🧱</span><h3 data-en="Phase 0 — Weeks 1–2">فاز صفر — هفتهٔ ۱ و ۲</h3><p data-en="Close the founding 15–20, define industry seats and contact spheres in the portal, finalize the referral form templates.">بستن ۱۵ تا ۲۰ بنیان‌گذار، تعریف صندلی‌ها و حلقه‌های تماس در پورتال، نهایی‌کردن قالب فرم ارجاع.</p></div>
<div class="card reveal"><span class="ic">🔬</span><h3 data-en="Phase 1 — Weeks 3–6">جلسات آزمایشی — هفتهٔ ۳ تا ۶</h3><p data-en="Three rehearsal weekly meetings with the full 6-part agenda, onboarding course for founders, forms fixed by real feedback.">سه جلسهٔ هفتگی آزمایشی با دستور جلسهٔ کامل، دورهٔ ورود برای بنیان‌گذاران، اصلاح فرم‌ها بر پایهٔ بازخورد واقعی.</p></div>
<div class="card reveal"><span class="ic">🚀</span><h3 data-en="Phase 2 — Weeks 7–12">لانچ رسمی — هفتهٔ ۷ تا ۱۲</h3><p data-en="Public launch with 25 members, first real referrals in the engine, first monthly report with traffic lights and the first closed-business (TYFCB) entries.">لانچ عمومی با ۲۵ عضو، اولین ارجاع‌های واقعی در موتور، نخستین گزارش ماهانه با چراغ فعالیت و نخستین ثبت‌های «قرارداد بسته‌شده».</p></div>
</div>
</div></section>

<section><div class="container">
<div class="sec-title reveal" data-en="Why this works — the global numbers">چرا این الگو کار می‌کند — اعداد جهانی</div>
<div class="kpi-row reveal">
<div class="card kpi"><span class="ic">👥</span><span class="kpi-n">۳۵۵هزار+</span><span data-en="BNI members worldwide">عضو BNI در جهان</span></div>
<div class="card kpi"><span class="ic">🤝</span><span class="kpi-n">۱۱٬۸۰۰+</span><span data-en="weekly chapters">فصل هفتگی</span></div>
<div class="card kpi"><span class="ic">💵</span><span class="kpi-n">۲۶٫۴B$</span><span data-en="member business in 12 months">گردش کسب‌وکار اعضا در ۱۲ ماه</span></div>
<div class="card kpi"><span class="ic">📈</span><span class="kpi-n">۵۵٪</span><span data-en="of referrals convert to revenue (2023 study)">نرخ تبدیل ارجاع به درآمد</span></div>
</div>
<p class="zth-src reveal" data-en="Sources: BNI (bni.com), BNI Mid-Year Report 2025, BNI conversion study 2023.">منابع: BNI (bni.com)، گزارش میانی ۲۰۲۵ و مطالعهٔ تبدیل ۲۰۲۳ — تحلیل کامل در <a href="why.html" data-en="Why HamAfza">چرا هم‌افزا</a>.</p>
</div></section>

<section class="alt"><div class="container">
<div class="sec-title reveal" data-en="FAQ">پرسش‌های پرتکرار</div>
{faq_html}
</div></section>

<section><div class="container"><div class="cta-box reveal">
<h3 data-en="Ready to take a seat?">صندلی‌تان آماده است؟</h3>
<p data-en="Qazvin pilot: one exclusive seat per industry, human validation, weekly referral meetings — the full zero-to-hundred system already running in the portal.">پایلوت قزوین: از هر صنعت فقط یک صندلی، اعتبارسنجی انسانی، جلسهٔ هفتگی ارجاع — کل سیستم صفر تا صد، همین حالا در پورتال اجرا می‌شود.</p>
<a class="btn btn-primary" href="join.html" data-en="Request membership">درخواست عضویت</a>
</div></div></section>

<script>
/* v2.16 — zero-to-hundred: accordion stepper */
(function(){{
  document.querySelectorAll('.zth-stage .zth-head h3, .zth-stage .zth-head').forEach(function(h){{
    h.style.cursor = 'pointer';
    h.addEventListener('click', function(){{ h.closest('.zth-stage').classList.toggle('open'); }});
  }});
  var f = document.querySelector('.zth-stage');
  if (f) f.classList.add('open');
}})();
</script>'''


def zero_jsonld():
    import json as _json
    steps = []
    for i, s in enumerate(ZERO_STEPS):
        steps.append(_json.dumps({'@type': 'HowToStep', 'position': i + 1,
                                  'name': f"{s['n']} — {s['fa']}",
                                  'text': s['desc'][:400]}, ensure_ascii=False))
    how = ('<script type="application/ld+json">\n{"@context":"https://schema.org","@type":"HowTo",'
           '"name":"صفر تا صد هم‌افزا؛ پیاده‌سازی گام‌به‌گام مدل BNI روی پلتفرم هم‌افزا",'
           '"description":"نقشهٔ ۷ گامی راه‌اندازی فصل ارجاع: هستهٔ اولیه، قیف عضویت، آموزش ورود، جلسهٔ هفتگی، ماشین ارجاع، تک‌به‌تک GAINS و چراغ فعالیت.",'
           '"totalTime":"P90D","inLanguage":"fa","step":[' + ','.join(steps) + ']}\n</script>')
    qs = []
    for q, a in ZTH_FAQ:
        qs.append(_json.dumps({'@type': 'Question', 'name': q,
                               'acceptedAnswer': {'@type': 'Answer', 'text': a}}, ensure_ascii=False))
    faq = ('<script type="application/ld+json">\n{"@context":"https://schema.org","@type":"FAQPage",'
           '"inLanguage":"fa","mainEntity":[' + ','.join(qs) + ']}\n</script>')
    return how + '\n' + faq
