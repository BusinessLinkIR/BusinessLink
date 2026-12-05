#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Pages part 3: business.html (investor pitch) + marketing.html."""
import math
from site_lib import SITE

BRAND = '#85ced1'

# ---------- use-of-funds donut (computed) ----------
SEGMENTS = [('محصول و فناوری', 'Product & Technology', 40, BRAND), ('مارکتینگ و رشد', 'Marketing & Growth', 35, '#4FA8F8'),
            ('تیم و عملیات', 'Team & Operations', 15, '#8B7CF8'), ('حقوقی و ذخیره', 'Legal & Reserve', 10, '#F6B352')]
def donut_svg(title_fa, title_en, r=54, sw=26):
    C = 2 * math.pi * r
    acc = 0; segs = []; legend = []
    for name, en, pct, col in SEGMENTS:
        dash = C * pct / 100
        segs.append(f'<circle r="{r}" cx="80" cy="80" fill="none" stroke="{col}" stroke-width="{sw}"'
                    f' stroke-dasharray="{dash:.1f} {C - dash:.1f}" stroke-dashoffset="{-acc:.1f}"'
                    f' transform="rotate(-90 80 80)"/>')
        acc += dash
    for name, en, pct, col in SEGMENTS:
        legend.append(f'<div style="display:flex;align-items:center;gap:8px;font-size:.85rem;color:var(--muted)">'
                      f'<span style="width:12px;height:12px;border-radius:4px;background:{col};display:inline-block"></span>'
                      f'<span data-en="{en} — {pct}%">{name} — {pct}٪</span></div>')
    return (f'<div style="display:flex;gap:26px;align-items:center;justify-content:center;flex-wrap:wrap;margin-top:10px">'
            f'<svg width="160" height="160" viewBox="0 0 160 160">{"".join(segs)}'
            f'<text x="80" y="76" text-anchor="middle" fill="var(--txt)" font-size="15" font-weight="800">۱۰۰٪</text>'
            f'<text x="80" y="96" text-anchor="middle" fill="var(--muted)" font-size="10" data-en="{title_en}">{title_fa}</text></svg>'
            f'<div style="display:grid;gap:8px">{"".join(legend)}</div></div>')

FIN_ROWS = [
    ('سال اول', '۱٬۰۰۰ عضو · ۱۲ شهر', '۴۰ عضو اشتراکی × ۷ ماه', '۱۲ قرارداد موفقیت‌محور', '۲٫۷ میلیارد تومان'),
    ('سال دوم', '۳٬۰۰۰ عضو · ۲۰ شهر', '۶۰۰ اشتراک فعال', '۵۰ قرارداد + ۶ سازمانی', '۶۱٫۴ میلیارد تومان'),
    ('سال سوم', '۶٬۰۰۰ عضو · ۳۰ شهر', '۱٬۵۰۰ اشتراک فعال', '۱۲۰ قرارداد + ۱۵ سازمانی', '۱۵۳٫۳ میلیارد تومان'),
]

FIN_EN = {
 'سال اول':'Year 1','سال دوم':'Year 2','سال سوم':'Year 3',
 '۱٬۰۰۰ عضو · ۱۲ شهر':'1,000 members · 12 cities','۳٬۰۰۰ عضو · ۲۰ شهر':'3,000 members · 20 cities','۶٬۰۰۰ عضو · ۳۰ شهر':'6,000 members · 30 cities',
 '۴۰ عضو اشتراکی × ۷ ماه':'40 shared members × 7 months','۶۰۰ اشتراک فعال':'600 active subscriptions','۱٬۵۰۰ اشتراک فعال':'1,500 active subscriptions',
 '۱۲ قرارداد موفقیت‌محور':'12 outcome-based contracts','۵۰ قرارداد + ۶ سازمانی':'50 contracts + 6 corporate','۱۲۰ قرارداد + ۱۵ سازمانی':'120 contracts + 15 corporate',
 '۲٫۷ میلیارد تومان':'2.7B toman','۶۱٫۴ میلیارد تومان':'61.4B toman','۱۵۳٫۳ میلیارد تومان':'153.3B toman',
}
FIN_HTML = ''.join(
    f'<tr><td><b data-en="{FIN_EN[r[0]]}">{r[0]}</b></td>'
    f'<td data-en="{FIN_EN[r[1]]}">{r[1]}</td>'
    f'<td data-en="{FIN_EN[r[2]]}">{r[2]}</td>'
    f'<td data-en="{FIN_EN[r[3]]}">{r[3]}</td>'
    f'<td class="yes" style="color:var(--accText)" data-en="{FIN_EN[r[4]]}">{r[4]}</td></tr>'
    for r in FIN_ROWS)

BUSINESS_BODY = f'''
<header class="page-head"><div class="container">
<span class="kicker reveal" data-en="INVESTOR PITCH — SEED">پیچ دک آنلاین — فرصت سرمایه‌گذاری اولیه</span>
<h1 class="reveal" data-en-html="HamAfza — investing in <span class='grad-txt'>Iran's largest networking organization</span>">هم‌افزا — سرمایه‌گذاری در <span class="grad-txt">بزرگ‌ترین سازمان شبکه‌سازی ایران</span></h1>
<p class="hero-sub reveal" data-en="A complete online pitch deck in 8 steps: executive summary, problem-solution fit, market and competitors, PMF, go-to-market, operations, financial model and risk management — everything an early-stage investor needs.">یک پیچ دک آنلاین کامل در ۸ گام: خلاصهٔ اجرایی، تناسب مسئله و راه‌حل، بازار و رقبا، تناسب محصول و بازار، استراتژی ورود، برنامهٔ عملیاتی، مدل مالی و مدیریت ریسک — همهٔ آنچه یک سرمایه‌گذار مراحل اولیه لازم دارد.</p>
<div class="hero-cta reveal">
<a class="btn btn-primary" href="contact.html" data-en="Book an investor call →">رزرو جلسهٔ سرمایه‌گذاری ←</a>
<a class="btn btn-ghost" href="canvas.html" data-en="📐 Business Model Canvas">📐 بوم مدل کسب‌وکار</a>
<button class="btn btn-ghost" onclick="window.print()" data-en="🖨 Save as PDF">🖨 ذخیره PDF</button>
</div>
</div></header>

<section id="b-summary">
<div class="container center">
<span class="eyebrow reveal" data-en="STEP 1 — EXECUTIVE SUMMARY">گام ۱ — خلاصهٔ اجرایی</span>
<h2 class="sec-title reveal" data-en-html="A <span class='grad-txt'>matching and follow-up engine</span>, not another event">هم‌افزا یک <span class="grad-txt">موتور تطبیق و پیگیری</span> است، نه یک رویداد دیگر</h2>
<p class="sec-sub reveal" style="max-width:900px;margin:18px auto 0" data-en="HamAfza turns connections into opportunities, and opportunities into contracts — until Iran's largest verified B2B network.">هم‌افزا ارتباط را به فرصت، و فرصت را با پیگیری مستمر به قرارداد تبدیل می‌کند — تا بزرگ‌ترین شبکهٔ اعتبارسنجی‌شدهٔ B2B ایران.</p>
<div class="stats" style="margin-top:30px">
<div class="stat reveal"><b data-en="1 seat / industry">۱ صندلی / صنعت</b><span data-en="Industry exclusivity — no direct competitor at the table">انحصار صنعتی، بدون رقیب مستقیم سر میز</span></div>
<div class="stat reveal"><b data-en="4 touches">چرخهٔ ۴ تماس</b><span data-en="Every introduction is followed up until a real outcome">هر معرفی تا نتیجهٔ واقعی پیگیری می‌شود</span></div>
<div class="stat reveal"><b data-en="Algorithm + human">الگوریتم + انسانی</b><span data-en="The Hamivar team matches needs twice a week">تیم همیار هفته‌ای دو بار نیازها را تطبیق می‌دهد</span></div>
</div>
</div>
</section>

<section id="b-problem">
<div class="container">
<div class="grid g2" style="align-items:center">
<div>
<span class="eyebrow reveal" data-en="STEP 2 — PROBLEM-SOLUTION FIT">گام ۲ — تناسب مسئله و راه‌حل</span>
<h2 class="sec-title reveal" data-en-html="B2B sales in Iran runs on <span class='grad-txt'>luck</span>">فروش B2B در ایران روی <span class="grad-txt">شانس</span> می‌چرخد</h2>
<p class="reveal" style="color:var(--muted);text-align:justify" data-en="Iran's best B2B deals start as introductions — but nobody owns the follow-up loop that turns them into signed contracts.">بهترین معاملات B2B ایران با «معرفی» شروع می‌شوند — اما هیچ‌کس مالک حلقهٔ پیگیریِ رسیدن به قرارداد نیست.</p>
</div>
<div class="stats reveal">
<div class="stat"><b>۹۰٪+</b><span data-en="Of promising introductions die without follow-up (industry observation)">از معرفی‌های امیدبخش بدون پیگیری می‌میرند (مشاهدهٔ صنعت)</span></div>
<div class="stat"><b>۰</b><span data-en="Iranian platforms with an owned 4-touch follow-up process">پلتفرم ایرانی با فرایند پیگیری ۴ تماس مالکیت‌دار</span></div>
<div class="stat"><b>۷۸</b><span data-en="Countries where the referral chapter model is proven — none in Iran">کشوری که مدل فصل ارجاع در آن‌ها اثبات شده — و ایران بین‌شان نیست</span></div>
</div>
</div>
</div>
</section>

<section class="alt" id="b-solution">
<div class="container center">
<span class="eyebrow reveal" data-en="THE SOLUTION">راه‌حل هم‌افزا</span>
<h2 class="sec-title reveal" data-en-html="An organization, not another <span class='grad-txt'>group chat</span>">یک سازمان — نه یک <span class="grad-txt">گروه چت دیگر</span></h2>
<div class="grid g3" style="text-align:start;margin-top:36px">
<div class="card reveal"><div class="ic">🪑</div><h3 data-en="Weekly referral chapters">فصل‌های هفتگی ارجاع</h3><p data-en="Proven weekly meetings with industry-exclusive seats: one member per industry, so referrals actually flow.">جلسات هفتگی اثبات‌شده در ۷۸ کشور با صندلی انحصاری صنعت: از هر صنعت فقط یک عضو — تا ارجاع واقعاً جریان پیدا کند.</p></div>
<div class="card reveal"><div class="ic">🎯</div><h3 data-en="Structured opportunity hub + human matchmaking">مرکز فرصت ساختارمند + تطبیق انسانی</h3><p data-en="Numeric needs, verified members, a specialist matchmaking team — and Smart Connect between meetings.">نیازهای عددی، اعضای اعتبارسنجی‌شده، تیم تطبیق متخصص — و Smart Connect بین جلسات.</p></div>
<div class="card reveal"><div class="ic">🔁</div><h3 data-en="The 4-touch follow-up engine">موتور پیگیری ۴ تماس</h3><p data-en="Every introduction runs day-1 / day-7 / day-14 / day-30 touchpoints until a contract, partnership or a clear no. This is our moat.">هر معرفی، نقاط تماس روز ۱ / ۷ / ۱۴ / ۳۰ را طی می‌کند تا قرارداد، شراکت یا «نه» شفاف. این خندق رقابتی ماست.</p></div>
</div>
</div>
</section>

<section id="b-market">
<div class="container center">
<span class="eyebrow reveal" data-en="STEP 3 — MARKET &amp; COMPETITORS">گام ۳ — تحلیل بازار و رقبا</span>
<h2 class="sec-title reveal" data-en-html="A <span class='grad-txt'>structural gap</span> in a large B2B market">شکاف ساختاری در بازار بزرگ B2B</h2>
<p class="sec-sub reveal" data-en="Estimates below are internal, based on public SME statistics and our service positioning — labeled transparently, like every other number we publish.">برآوردهای زیر داخلی است و بر پایهٔ آمار عمومی SMEها و جایگاه خدمات ما — شفاف برچسب‌خورده، مثل همهٔ اعداد دیگری که منتشر می‌کنیم.</p>
<div class="stats">
<div class="stat reveal"><b data-en="~3.2M">حدود ۳٫۲ میلیون</b><span data-en="SMEs in Iran (public statistics, approx.)">SME در ایران (آمار عمومی، تقریبی)</span></div>
<div class="stat reveal"><b data-en="~256K">حدود ۲۵۶ هزار</b><span data-en="Estimated B2B service businesses — our target segment (internal estimate)">کسب‌وکار خدماتی B2B — بخش هدف ما (برآورد داخلی)</span></div>
<div class="stat reveal"><b data-en="~8K">حدود ۸ هزار</b><span data-en="Realistically reachable members (3% of target, year-1..3 funnel)">عضو قابل‌دسترسی واقع‌بینانه (۳٪ بخش هدف، قیف سال ۱–۳)</span></div>
<div class="stat reveal"><b data-en="~0.7T">حدود ۰٫۷ تریلیون</b><span data-en="Toman/year subscription TAM at ~96M ARPU (internal estimate)">تومان/سال TAM اشتراک با ARPU حدود ۹۶ میلیون (برآورد داخلی)</span></div>
</div>
</div>
</section>

<section class="alt" id="b-model">
<div class="container center">
<span class="eyebrow reveal" data-en="STEP 7 — FINANCIAL MODEL">گام ۷ — مدل مالی</span>
<h2 class="sec-title reveal" data-en-html="Four revenue streams, <span class='grad-txt'>with the trust advantage</span>">چهار جریان درآمدی، <span class="grad-txt">با مزیت اعتمادساز</span></h2>
<div class="tbl-wrap reveal" style="text-align:start;margin-top:34px">
<table>
<tr><th data-en="Stream">جریان</th><th data-en="When">از کی</th><th data-en="How">چگونه</th><th data-en="Why this order">چرا این ترتیب</th></tr>
<tr><td data-en="Subscription — three tiers: Start, Grow, Lead">اشتراک عضویت: سه سطح (شروع، رشد، پیشرو)</td><td data-en="Month 1 → month 6">از پایلوت تا ماه ۶</td><td data-en="Fixed monthly/annual fee per tier — covers fixed costs">حق عضویت هر سطح برای پوشش هزینه‌های ثابت</td><td data-en="Predictable base revenue, sized with the investor">درآمد پایهٔ قابل‌پیش‌بینی</td></tr>
<tr><td data-en="Success fee on closed deals">درآمد مبتنی بر موفقیت</td><td data-en="Month 1 — pilot">ماه ۱ — پایلوت</td><td data-en="1% to 3% of the value of deals closed through HamAfza">۱٪ تا ۳٪ از ارزش قراردادهایی که از طریق هم‌افزا شکل می‌گیرد</td><td data-en="The biggest trust-builder for new members — we earn only when members earn">بزرگ‌ترین مزیت اعتمادساز برای اعضای جدید — ما فقط وقتی درآمد داریم که اعضا به نتیجه رسیده باشند</td></tr>
<tr><td data-en="Professional subscriptions">اشتراک حرفه‌ای</td><td data-en="Month 6">ماه ۶</td><td data-en="~8M toman/month per member (scenario)">حدود ۸ میلیون تومان/ماه برای هر عضو (سناریو)</td><td data-en="Activates after trust is earned, not before">بعد از ساخته‌شدن اعتماد فعال می‌شود، نه قبلش</td></tr>
<tr><td data-en="Event sponsorship">اسپانسری رویدادها</td><td data-en="Month 3+">ماه ۳ به بعد</td><td data-en="Selling sponsored placements to large brands at events">فروش جایگاه‌های تبلیغاتی به شرکت‌های بزرگ برای معرفی در رویدادها</td><td data-en="Large brands pay for access to a verified B2B audience">برندها برای دسترسی به مخاطب اعتبارسنجی‌شده پول می‌دهند</td></tr>
<tr><td data-en="Dedicated B2B consulting">خدمات مشاورهٔ اختصاصی B2B</td><td data-en="Month 9">ماه ۹</td><td data-en="Premium consulting packages for members and non-members">بسته‌های مشاورهٔ ویژه برای اعضا و غیراعضا</td><td data-en="Deepens relationships and lifts revenue per customer">تعمیق رابطه و افزایش درآمد هر مشتری</td></tr>
</table>
</div>
<h3 class="reveal" style="margin-top:30px" data-en="Cost structure">ساختار هزینه‌ها</h3>
<p class="sec-sub reveal" data-en="Marketing and member acquisition (CAC), events and venue rent, salaries of the matching and follow-up team (the Hamivars), and website and tool development — detailed in the financial projection below.">هزینه‌های بازاریابی و جذب عضو، برگزاری رویدادها و اجارهٔ فضا، حقوق و دستمزد تیم تطبیق و پیگیری (همیاران) و توسعه و نگهداری وب‌سایت و ابزارها — تفصیل آن در پیش‌بینی مالی پایین صفحه.</p>
</div>
</section>

<section id="b-risk">
<div class="container center">
<span class="eyebrow reveal" data-en="STEP 8 — RISK MANAGEMENT">گام ۸ — مدیریت ریسک</span>
<h2 class="sec-title reveal" data-en-html="Three risks, <span class='grad-txt'>three concrete answers</span>">سه ریسک، <span class="grad-txt">سه پاسخ مشخص</span></h2>
<div class="grid g3" style="text-align:start;margin-top:34px">
<div class="card reveal"><div class="ic">😵</div><h3 data-en="Member disengagement">ریسک بی‌انگیزگی اعضا</h3><p data-en="Answer: the «give first, then receive» culture (Givers Gain) plus active follow-up by the Hamivar team.">راه‌حل: فرهنگ‌سازی «اول بده، بعد بگیر» (Givers Gain) به‌همراه پیگیری فعال تیم همیار.</p></div>
<div class="card reveal"><div class="ic">🚪</div><h3 data-en="Quality drop">ریسک افت کیفیت</h3><p data-en="Answer: a strict vetting process and removal of inactive members (kick-out) — the network's quality is the product.">راه‌حل: فرایند اعتبارسنجی سخت‌گیرانه و حذف اعضای غیرفعال — کیفیت شبکه، خودِ محصول است.</p></div>
<div class="card reveal"><div class="ic">⚔️</div><h3 data-en="Competitor entry">ریسک نفوذ رقبا</h3><p data-en="Answer: outcome focus and lock-in through the matching system (the Hamivar) — switching away means losing the follow-up engine.">راه‌حل: تمرکز بر نتیجه‌محوری و ایجاد وابستگی از طریق سیستم تطبیق (همیار) — خروج یعنی از دست دادن موتور پیگیری.</p></div>
</div>
</div>
</section>

<section id="b-traction">
<div class="container center">
<span class="eyebrow reveal" data-en="STEP 4 — PRODUCT-MARKET FIT">گام ۴ — تناسب محصول و بازار</span>
<h2 class="sec-title reveal" data-en-html="The 90-day pilot that <span class='grad-txt'>proves the market pays</span>">پایلوت ۹۰ روزه‌ای که <span class="grad-txt">پرداختِ بازار را اثبات می‌کند</span></h2>
<p class="sec-sub reveal" data-en="Four measurable criteria decide whether the model has real product-market fit — each one has a target, a deadline and a public report.">چهار معیار قابل‌اندازه‌گیری تصمیم می‌گیرند که آیا مدل واقعاً تناسب محصول و بازار دارد؛ هر معیار، هدف، مهلت و گزارش عمومی دارد.</p>
<div class="grid g4" style="text-align:start;margin-top:30px">
<div class="card reveal"><div class="ic">📊</div><h3 data-en="Sean Ellis test ≥ 40%">آزمون شون الیس ≥ ۴۰٪</h3><p data-en="Member survey: «How would you feel if HamAfza shut down tomorrow?» — target: over 40% answer «very disappointed».">نظرسنجی از اعضا: «اگر هم‌افزا فردا تعطیل شود چقدر ناراحت می‌شوید؟» — هدف: بالای ۴۰٪ پاسخ «بسیار ناراحت».</p></div>
<div class="card reveal"><div class="ic">🔄</div><h3 data-en="Retention ≥ 70%">نرخ نگهداشت ≥ ۷۰٪</h3><p data-en="Renewal of membership by over 70% of the 100 founding members after 90 days.">تمدید عضویت بالای ۷۰٪ از ۱۰۰ عضو مؤسس پس از ۹۰ روز.</p></div>
<div class="card reveal"><div class="ic">📝</div><h3 data-en="≥ 10 documented deals">حداقل ۱۰ قرارداد مستند</h3><p data-en="At least ten documented contracts between members in phase one — proof that we really build deals.">وقوع حداقل ۱۰ قرارداد مستند بین اعضا در فاز اول — اثبات اینکه ما واقعاً قرارداد می‌سازیم.</p></div>
<div class="card reveal"><div class="ic">✅</div><h3 data-en="Success-fee value proof">اثبات ارزش مدل موفقیت‌محور</h3><p data-en="If members close deals through HamAfza, the success fee becomes a proven, sustainable revenue stream.">اگر اعضا از طریق هم‌افزا به قرارداد برسند، مدل دریافت درصدی از قرارداد به‌عنوان درآمد پایدار اثبات می‌شود.</p></div>
</div>
<div class="stats" style="margin-top:30px">
<div class="stat reveal"><b data-en="100">۱۰۰</b><span data-en="Founding members — capped first cohort, invitation-only">عضو مؤسس — نسل اول محدود و دعوتی</span></div>
<div class="stat reveal"><b data-en="60">۶۰</b><span data-en="Days — deadline for the first real contract (MVP goal)">روز — مهلت اولین قرارداد واقعی (هدف MVP)</span></div>
<div class="stat reveal"><b data-en="90">۹۰</b><span data-en="Day pilot with a public accountability report">روز پایلوت با گزارش عمومی پاسخگویی</span></div>
<div class="stat reveal"><b data-en="1,000">۱٬۰۰۰</b><span data-en="Verified members across 12 cities — year 1 target">عضو اعتبارسنجی‌شده در ۱۲ شهر — هدف سال اول</span></div>
</div>
<p class="reveal" style="color:var(--muted);font-size:.9rem;margin-top:22px" data-en="Product, bilingual site, SEO/GEO infrastructure, CRM and event formats are already built and live.">محصول، سایت دوزبانه، زیرساخت SEO/GEO، CRM و قالب‌های رویداد همین حالا ساخته شده و زنده است.</p>
</div>
</section>

<section class="alt" id="b-gtm">
<div class="container center">
<span class="eyebrow reveal" data-en="STEP 5 — GO-TO-MARKET">گام ۵ — استراتژی بازاریابی و فروش</span>
<h2 class="sec-title reveal" data-en-html="A four-stage funnel + a <span class='grad-txt'>referral engine</span>">قیف چهارمرحله‌ای + <span class="grad-txt">موتور ارجاع</span></h2>
<div class="grid g4" style="text-align:start;margin-top:34px">
<div class="card reveal"><div class="ic">📣</div><h3 data-en="1. Awareness">۱. آگاهی</h3><p data-en="Targeted campaigns on LinkedIn and B2B channels — reach the decision-makers, not the crowd.">تبلیغات هدفمند در لینکدین و کانال‌های B2B — رسیدن به تصمیم‌گیرنده‌ها، نه جمعیت.</p></div>
<div class="card reveal"><div class="ic">🎟️</div><h3 data-en="2. Lead generation">۲. جذب</h3><p data-en="Invite prospects to a free guest session — experience the chapter before paying.">دعوت به یک جلسهٔ آزمایشی رایگان (بلیت مهمان) — تجربهٔ فصل قبل از پرداخت.</p></div>
<div class="card reveal"><div class="ic">🔍</div><h3 data-en="3. Vetting">۳. اعتبارسنجی</h3><p data-en="Interview and qualification review — quality gates, not open registration.">مصاحبه و بررسی صلاحیت متقاضی — گیت کیفیت، نه ثبت‌نام باز.</p></div>
<div class="card reveal"><div class="ic">💳</div><h3 data-en="4. Conversion">۴. تبدیل</h3><p data-en="Convert to a paid member — one of the 100 founding seats.">تبدیل به عضو پولی — یکی از ۱۰۰ صندلی مؤسس.</p></div>
</div>
<div class="pitch-quote reveal" style="max-width:900px;margin:34px auto 0;text-align:start" data-en="The referral engine: members who introduce a new business partner get a reward, for example one free month of renewal — growth funded by the members themselves." data-en-html="&quot;At HamAfza we set out to solve a 10-year-old problem of Iran&#39;s B2B market: managers spend hours in Telegram groups, but introductions don&#39;t turn into contracts. We built the missing system.&quot;"><b>موتور ارجاع:</b> به اعضایی که شریک تجاری جدید معرفی می‌کنند، پاداش داده می‌شود (مثلاً یک ماه تمدید رایگان) — رشدی که اعضای خودش تأمینش می‌کنند.</div>
</div>
</section>

<section id="b-ops">
<div class="container center">
<span class="eyebrow reveal" data-en="STEP 6 — OPERATIONAL PLAN">گام ۶ — برنامهٔ عملیاتی</span>
<h2 class="sec-title reveal" data-en-html="The weekly machine: <span class='grad-txt'>90 minutes, structured</span>">ماشین هفتگی: <span class="grad-txt">۹۰ دقیقهٔ ساختارمند</span></h2>
<div class="grid g3" style="text-align:start;margin-top:34px">
<div class="card reveal"><div class="ic">⏱️</div><h3 data-en="Weekly 90-minute chapters">فصل‌های هفتگی ۹۰ دقیقه‌ای</h3><p data-en="In-person or online, with an exact structure: 60-second introductions, presenting specific needs, and assigning referrals.">حضوری یا آنلاین، با ساختار دقیق: ۶۰ ثانیه معرفی، ارائهٔ نیازهای مشخص و تعیین ارجاع‌ها.</p></div>
<div class="card reveal"><div class="ic">🤖</div><h3 data-en="The Hamivar team: 1 algorithm + 1 human">تیم همیار: ۱ الگوریتم + ۱ نیروی انسانی</h3><p data-en="Twice a week, registered needs are reviewed and warm introductions are made — matching is a service, not a feature.">هفته‌ای دو بار نیازهای ثبت‌شده بررسی و «معرفی گرم» انجام می‌شود — تطبیق یک خدمت است، نه یک امکان.</p></div>
<div class="card reveal"><div class="ic">🗂️</div><h3 data-en="Follow-up in the CRM">پیگیری در سی‌آر‌ام</h3><p data-en="The Hamivar team logs and tracks forming contracts in a CRM — nothing dies in a chat scroll.">تیم همیار وضعیت قراردادهای در حال شکل‌گیری را در سی‌آر‌ام ثبت و پیگیری می‌کند — هیچ فرصتی در اسکرول چت نمی‌میرد.</p></div>
</div>
</div>
</section>

<section class="alt" id="b-competition">
<div class="container center">
<span class="eyebrow reveal" data-en="USP — THE ONLY FULL-LOOP PLAYER">مزیت رقابتی هم‌افزا</span>
<h2 class="sec-title reveal" data-en-html="The only player with <span class='grad-txt'>the full loop</span>">تنها بازیگری با <span class="grad-txt">حلقهٔ کامل</span></h2>
<div class="tbl-wrap reveal" style="text-align:start;margin-top:34px">
<table>
<tr><th data-en="Player">بازیگر</th><th data-en="Weekly meetings + exclusive seats">جلسهٔ هفتگی + صندلی انحصاری</th><th data-en="Owned follow-up">پیگیری مالکیت‌دار</th><th data-en="Bilingual">دوزبانه</th></tr>
<tr><td data-en="HamAfza">هم‌افزا</td><td class="yes">✓</td><td class="yes">✓</td><td class="yes">✓</td></tr>
<tr><td data-en="Telegram groups">گروه‌های تلگرامی</td><td class="no">✗</td><td class="no">✗</td><td class="yes">✓</td></tr>
<tr><td data-en="Local media &amp; event organizers">رسانه‌ها و برگزارکنندگان رویداد</td><td class="no">✗</td><td class="no">✗</td><td class="no">✗</td></tr>
<tr><td data-en="Startup event organizers">برگزارکنندگان رویداد استارتاپی</td><td class="no">✗</td><td class="no">✗</td><td class="no">✗</td></tr>
<tr><td data-en="Global referral organizations (expensive, no local team)">سازمان‌های ارجاع جهانی (گران، بدون تیم بومی)</td><td class="yes">✓</td><td class="yes">✓</td><td class="no">✗</td></tr>
</table>
</div>
<p class="reveal" style="color:var(--dim);font-size:.8rem;margin-top:10px" data-en="Based on publicly available information, December 2026.">بر اساس اطلاعات عمومی، دسامبر ۲۰۲۶. رسانه‌ها و برگزارکنندگان رویداد فاقد ساختار ارجاع و پیگیری‌اند؛ رویدادهای استارتاپی تمرکز تیم‌سازی دارند و عمق B2B ندارند؛ سازمان‌های ارجاع جهانی گران، غیربومی و متکی به تلاش فردی‌اند.</p>
<h2 class="sec-title reveal" style="margin-top:34px" data-en-html="Our USP: <span class='grad-txt'>industry exclusivity × outcome-driven follow-up</span>">امتیاز انحصاری ما: <span class="grad-txt">انحصار صنعتی × پیگیری نتیجه‌محور</span></h2>
<p class="sec-sub reveal" data-en="We are the only network that combines industry exclusivity with result-driven follow-up. We are not a club; we are an execution partner for growth.">ما تنها شبکه‌ای هستیم که «انحصار صنعتی» را با «پیگیری نتیجه‌محور» ترکیب کرده‌ایم. ما یک باشگاه نیستیم؛ یک شریک اجرایی برای رشد هستیم.</p>
</div>
</section>

<section id="b-financials">
<div class="container center">
<span class="eyebrow reveal" data-en="APPENDIX — 3-YEAR PROJECTION">پیوست — پیش‌بینی مالی سه‌ساله</span>
<h2 class="sec-title reveal" data-en-html="Base scenario, <span class='grad-txt'>computed — not dreamed</span>">سناریوی پایه، <span class="grad-txt">محاسبه‌شده — نه رویایی</span></h2>
<p class="sec-sub reveal" data-en="Assumptions: ~40M toman success-fee per closed deal, ~8M toman/month subscriptions, ~300M toman/year corporate seats. All figures are scenario estimates, reviewed monthly against real KPIs.">فرض‌ها: کارمزد موفقیت ~۴۰ میلیون تومان برای هر قرارداد، اشتراک ~۸ میلیون تومان/ماه، صندلی سازمانی ~۳۰۰ میلیون تومان/سال. همهٔ اعداد برآورد سناریو هستند و هر ماه با KPI واقعی بازبینی می‌شوند.</p>
<div class="tbl-wrap reveal">
<table>
<tr><th data-en="Year">سال</th><th data-en="Members">اعضا</th><th data-en="Subscriptions">اشتراک‌ها</th><th data-en="Deals &amp; corporate">قراردادها و سازمانی</th><th data-en="Revenue (toman)">درآمد (تومان)</th></tr>
{FIN_HTML}
</table>
</div>
</div>
</section>

<section class="alt" id="b-team">
<div class="container">
<div class="grid g2" style="align-items:center">
<div>
<span class="eyebrow reveal" data-en="THE TEAM">تیم</span>
<h2 class="sec-title reveal" data-en-html="A founder who <span class='grad-txt'>ships in public</span>">بنیان‌گذاری که <span class="grad-txt">عمومی می‌سازد</span></h2>
<p class="reveal" style="color:var(--muted);text-align:justify" data-en="Founder Amir Motefaker has already shipped the full product — bilingual site, knowledge base, CRM and events, live at businesslink.ir.">امیر متفکر — بنیان‌گذار هم‌افزا و BusinessLink.ir — همین حالا محصول کامل را ساخته و منتشر کرده است: سایت دوزبانه، پایگاه دانش، CRM، قالب‌های رویداد و لایهٔ کامل SEO/GEO، همهٔ زنده در businesslink.ir. مقالات هفتگی و گفتگوهای تخصصی، برند عمومی بنیان‌گذار را به‌عنوان چهرهٔ شبکه‌سازی ساختارمند ایران می‌سازد. استخدام‌های کلیدی پس از سرمایه: مدیر جامعه (عملیات فصل‌ها) و سرپرست فروش B2B.</p>
</div>
<div class="card reveal" style="text-align:center">
<div class="ab-avatar" style="width:74px;height:74px;font-size:1.7rem;border-radius:18px;margin:0 auto 14px" data-en="AM">ام</div>
<h3><a class="author-link" href="https://amirmotefaker.ir" target="_blank" rel="noopener" data-en="Amir Motefaker">امیر متفکر</a></h3>
<p style="color:var(--muted);font-size:.9rem" data-en="Founder &amp; CEO — Business development practitioner, builder of structured B2B networks">بنیان‌گذار و مدیرعامل — فعال توسعهٔ کسب‌وکار، سازندهٔ شبکه‌های ساختارمند B2B</p>
</div>
</div>
</div>
</section>

<section id="b-ask">
<div class="container center">
<span class="eyebrow reveal" data-en="THE ASK">درخواست سرمایه</span>
<h2 class="sec-title reveal" data-en-html="Raising seed to fund <span class='grad-txt'>18 months of runway</span>">جذب سرمایهٔ اولیه برای <span class="grad-txt">۱۸ ماه دوام</span></h2>
<p class="sec-sub reveal" data-en="Target: a seed round sized with the investor to cover 18 months of product, marketing and a 3-person core team — final amount and terms to be agreed in the investor call. The allocation below is our proposed default.">هدف: یک دور سرمایهٔ اولیه با هم‌اندازه‌سازی سرمایه‌گذار برای پوشش ۱۸ ماهِ محصول، مارکتینگ و تیم هستهٔ ۳ نفره — مبلغ نهایی و شرایط در جلسهٔ سرمایه‌گذاری توافق می‌شود. تخصیص پیشنهادی زیر پیش‌فرض ماست.</p>
<div class="card reveal" style="max-width:640px;margin:0 auto">
{donut_svg('تفکیک مصرف', 'use of funds')}
</div>
</div>
</section>

<section>
<div class="container center">
<span class="eyebrow reveal" data-en="THE ONE-LINE PITCH">جملهٔ آغازین هر ارائه</span>
<h2 class="sec-title reveal" data-en-html="How we open <span class='grad-txt'>every pitch</span>">همیشه با این جمله <span class="grad-txt">شروع می‌کنیم</span></h2>
<div class="pitch-quote reveal" style="max-width:920px;margin:30px auto;text-align:start" data-en="&quot;At HamAfza we set out to solve a 10-year-old problem of Iran&#39;s B2B market: managers are tired of crowded, pointless Telegram groups. Instead of leaving responsibility to members, we put an execution team (Hamivar) in place that follows every opportunity until it becomes a contract. We are not a club; we are a contract engine.&quot;">«ما در هم‌افزا یک مشکل ۱۰ سالهٔ بازار B2B ایران را حل کرده‌ایم: مدیران از گروه‌های شلوغ و بی‌نتیجه خسته شده‌اند. ما به‌جای واگذاری مسئولیت به اعضا، یک تیم اجرایی (همیار) گذاشته‌ایم که فرصت‌ها را تا رسیدن به قرارداد پیگیری می‌کند. ما یک باشگاه نیستیم؛ ما یک موتور قراردادسازی هستیم.»</div>
</div>
</section>

<section class="alt">
<div class="container">
<div class="cta-box reveal">
<h2 class="sec-title" data-en-html="Let's build Iran's networking infrastructure — <span class='grad-txt'>together</span>">زیرساخت شبکه‌سازی ایران را <span class="grad-txt">با هم</span> بسازیم</h2>
<p class="sec-sub" style="margin-bottom:24px" data-en="Every number on this page is published, dated and reviewable. Book the investor call and challenge us on any figure.">هر عدد این صفحه منتشرشده، تاریخ‌دار و قابل بازبینی است. جلسه را رزرو کنید و هر رقمی را به چالش بکشید.</p>
<div style="display:flex;gap:12px;justify-content:center;flex-wrap:wrap">
<a class="btn btn-primary" href="contact.html" data-en="Book an investor call →">رزرو جلسهٔ سرمایه‌گذاری ←</a>
<a class="btn btn-ghost" href="https://wa.me/989127893644" target="_blank" rel="noopener" data-en="WhatsApp: 0912 789 3644">واتساپ: 0912 789 3644</a>
</div>
</div>
</div>
</section>
'''

MARKETING_BODY = f'''
<header class="page-head"><div class="container">
<span class="kicker reveal" data-en="MARKETING PLAN v2">مارکتینگ پلن نسخهٔ ۲</span>
<h1 class="reveal" data-en-html="How <span class='grad-txt'>Iran's B2B market</span> learns the name HamAfza">چگونه بازار B2B ایران <span class="grad-txt">نام هم‌افزا</span> را یاد می‌گیرد</h1>
<p class="hero-sub reveal" data-en="A 6-month, 5-phase growth plan built on the 2026 competitor study: what we publish, which channels we run, how the budget is split and which numbers we answer for — every week.">پلن رشد ۶ ماهه و ۵ فاز، ساخته‌شده بر تحلیل رقبا در ۱۴۰۵: چه چیزی منتشر می‌کنیم، کدام کانال‌ها را می‌چرخانیم، بودجه چطور تقسیم می‌شود و در برابر کدام اعداد هر هفته پاسخگو هستیم.</p>
<div class="hero-cta reveal">
<a class="btn btn-primary" href="/docs/hamafza-marketing-plan.docx" download data-en="⬇ Download Word (docx)">⬇ دانلود سند ورد</a>
<a class="btn btn-ghost" href="/docs/hamafza-marketing-plan.pdf" download data-en="⬇ Download PDF">⬇ دانلود PDF</a>
</div>
</div></header>

<section><div class="container center">
<span class="eyebrow reveal" data-en="POSITIONING">جایگاه‌سازی</span>
<h2 class="sec-title reveal" data-en-html="One sentence, everywhere, <span class='grad-txt'>without exception</span>">یک جمله، همه‌جا، <span class="grad-txt">بدون استثنا</span></h2>
<p class="sec-sub reveal" data-en="«HamAfza brings the discipline of global referral networks to Iran: digital, bilingual, follow-up until the real outcome.» One sentence, everywhere.">«هم‌افزا همان انضباط شبکه‌سازی جهانی است، برای ایران: دیجیتال، دوزبانه، با پیگیری تا نتیجهٔ واقعی.» تکرار یکسان در سایت، پروفایل بنیان‌گذار، مقالات، رویدادها و هر گفتگو با یک سرنخ — تا برند در ذهن بازار صاحبِ این جمله شود.</p>
<div class="tbl-wrap reveal" style="text-align:start;margin-top:30px">
<table>
<tr><th data-en="Competitor study takeaway">نکتهٔ کلیدی از تحلیل رقبا</th><th data-en="Our counter-move">حرکت متقابل ما</th></tr>
<tr><td data-en="Existing matching platforms target big brands, «luxury» positioning, opaque pricing">پلتفرم‌های تطبیق فعلی برندهای بزرگ را هدف می‌گیرند، جایگاه «لوکس»، قیمت‌گذاری نامشخص</td><td data-en="HamAfza targets SMEs and founders with transparent prices on the site and a capped founding cohort">هم‌افزا SMEها و بنیان‌گذاران را با قیمت شفاف روی سایت و نسل مؤسس محدود هدف می‌گیرد</td></tr>
<tr><td data-en="Matchmakers have no weekly ritual and no owned follow-up loop">تطبیق‌گرها آیین هفتگی و حلقهٔ پیگیری مالکیت‌دار ندارند</td><td data-en="Weekly chapters + need lights + 1-2-1s + the 4-touch cycle are our moat">فصل‌های هفتگی + نور نیاز + گفتگوهای ۱-۲-۱ + چرخهٔ ۴ تماس، خندق ما هستند</td></tr>
<tr><td data-en="No global-model credibility story, single-language">روایت اعتبار از مدل جهانی ندارند، تک‌زبانه‌اند</td><td data-en="We benchmark publicly against global standards (78 countries, $26.7B) and ship bilingual-first content">عمومی در برابر استانداردهای جهانی بنچمارک می‌کنیم (۷۸ کشور، ۲۶٫۷ میلیارد دلار) و محتوا را اول دوزبانه می‌سازیم</td></tr>
<tr><td data-en="Counters and legal pages empty on the competitor site">شمارنده‌ها و صفحات حقوقی سایت رقیب خالی است</td><td data-en="We publish dated, reviewable numbers and real legal pages — trust as a feature">اعداد تاریخ‌دار و قابل بازبینی و صفحات حقوقی واقعی منتشر می‌کنیم — اعتماد به‌عنوان فیچر</td></tr>
</table>
</div>
</div></section>

<section class="alt"><div class="container center">
<span class="eyebrow reveal" data-en="WHO WE TALK TO">به چه کسانی صحبت می‌کنیم</span>
<h2 class="sec-title reveal" data-en-html="Four ICP personas — <span class='grad-txt'>one message</span>">چهار پرسونای ICP — <span class="grad-txt">یک پیام</span></h2>
<div class="grid g4" style="text-align:start;margin-top:30px">
<div class="card reveal"><div class="ic">🏭</div><h3 data-en="B2B manufacturer / brand owner">تولیدی B2B / صاحب برند</h3><p data-en="Wants agents and distribution across cities. Hook: «your network is your sales force».">دنبال نمایندگی و توزیع در شهرها. قلاب: «شبکهٔ شما، نیروی فروش شماست».</p></div>
<div class="card reveal"><div class="ic">💼</div><h3 data-en="Sales / BD manager">مدیر فروش و توسعهٔ کسب‌وکار</h3><p data-en="Carries a numeric target with no reliable pipeline. Hook: «stop starting every month at zero».">هدف عددی دارد ولی پایپ‌لاین مطمئن ندارد. قلاب: «هر ماه از صفر شروع نکن».</p></div>
<div class="card reveal"><div class="ic">🏢</div><h3 data-en="Agency / consultancy founder">بنیان‌گذار آژانس / مشاوره</h3><p data-en="Wants project clients, not gigs. Hook: «referrals close, ads negotiate».">مشتری پروژه‌محور می‌خواهد نه کار یک‌باره. قلاب: «ارجاع می‌بندد، تبلیغ چانه می‌زند».</p></div>
<div class="card reveal"><div class="ic">🚀</div><h3 data-en="B2B startup founder">بنیان‌گذار استارتاپ B2B</h3><p data-en="Needs first contracts, partners and channels. Hook: «distribution before product polish».">اولین قرارداد، شریک و کانال لازم دارد. قلاب: «اول توزیع، بعد صیقل محصول».</p></div>
</div>
</div></section>

<section><div class="container center">
<span class="eyebrow reveal" data-en="THE 5-PHASE PLAN">پلن ۵ فاز</span>
<h2 class="sec-title reveal" data-en-html="Six months, <span class='grad-txt'>phase by phase</span>">شش ماه، <span class="grad-txt">فاز به فاز</span></h2>
<div class="tbl-wrap reveal" style="text-align:start;margin-top:34px">
<table>
<tr><th data-en="Phase">فاز</th><th data-en="Window">بازه</th><th data-en="Core actions">اقدامات کلیدی</th><th data-en="Success gate">دروازهٔ موفقیت</th></tr>
<tr><td><b data-en="0 · Foundation">۰ · بنیان</b></td><td data-en="Weeks 1–2">هفتهٔ ۱–۲</td><td data-en="New pages live (chapters, academy, guide), Search Console, brand message kit, legal pages">انتشار صفحات جدید (فصل‌ها، آکادمی، راهنما)، سرچ‌کنسول، کیت پیام برند، صفحات حقوقی</td><td data-en="All pages indexed">ایندکس همهٔ صفحات</td></tr>
<tr><td><b data-en="1 · Founding cohort">۱ · جذب نسل مؤسس</b></td><td data-en="Weeks 3–8">هفتهٔ ۳–۸</td><td data-en="«100 founding seats» campaign, founder interviews, GAINS workshop #1, weekly bilingual articles, city-director outreach">کمپین «۱۰۰ صندلی مؤسس»، مصاحبه‌های فردی، کارگاه GAINS اول، مقالهٔ هفتگی دوزبانه، ارسال پیام به راهبران شهری بالقوه</td><td data-en="100 verified founding applications">۱۰۰ درخواست مؤسس تأییدشده</td></tr>
<tr><td><b data-en="2 · Proof">۲ · اثبات</b></td><td data-en="Weeks 9–14">هفتهٔ ۹–۱۴</td><td data-en="First monthly event, first fireside chat, first industry session, pilot-report content series">اولین ایونت ماهانه، اولین گفتگوی تخصصی، اولین نشست صنایع، سری محتوای «گزارش پایلوت»</td><td data-en="First contract via referrals (day-60 goal)">اولین قرارداد از مسیر ارجاع (هدف روز ۶۰)</td></tr>
<tr><td><b data-en="3 · Referral engine">۳ · موتور رفرال</b></td><td data-en="Weeks 15–18">هفتهٔ ۱۵–۱۸</td><td data-en="Ambassador program, member-to-member offers launch, testimonials &amp; member stories, newsletter #1">برنامهٔ سفیرها، راه‌اندازی پیشنهادهای عضو به عضو، تستیمونیال‌ها و داستان اعضا، خبرنامهٔ اول</td><td data-en="30% of new members via referrals">۳۰٪ عضوهای جدید از رفرال</td></tr>
<tr><td><b data-en="4 · Scale &amp; cities">۴ · مقیاس و شهرها</b></td><td data-en="Weeks 19–26">هفتهٔ ۱۹–۲۶</td><td data-en="City #2 chapter launch, SEO pillar content sprint, PR with chambers &amp; accelerators, budget re-allocation by channel ROI">راه‌اندازی فصل شهر دوم، اسپرینت محتوای ستون SEO، PR با اتاق بازرگانی و شتاب‌دهنده‌ها، بازتخصیص بودجه بر اساس ROI کانال</td><td data-en="2 chapters running · 15K monthly visits">۲ فصل فعال · ۱۵ هزار بازدید ماهانه</td></tr>
</table>
</div>
</div></section>

<section class="alt"><div class="container center">
<span class="eyebrow reveal" data-en="CHANNEL MIX">ترکیب کانال‌ها</span>
<h2 class="sec-title reveal" data-en-html="Four pillars, <span class='grad-txt'>one weekly rhythm that never breaks</span>">چهار ستون، <span class="grad-txt">یک ریتم هفتگی که هرگز نمی‌شکند</span></h2>
<div class="grid g4" style="text-align:start;margin-top:30px">
<div class="card reveal"><div class="ic">🎯</div><h3 data-en="Content + SEO/GEO">محتوا + SEO/GEO</h3><p data-en="One bilingual article weekly, the full networking guide as the SEO pillar, schema everywhere, AI-crawler-friendly llms.txt — the moat no Iranian competitor runs.">یک مقالهٔ دوزبانهٔ هفتگی، راهنمای کامل شبکه‌سازی به‌عنوان ستون SEO، اسکیمای ساخت‌یافته همه‌جا و فایل ایندکس هوش مصنوعی — خندقی که هیچ رقیب ایرانی ندارد.</p></div>
<div class="card reveal"><div class="ic">🎪</div><h3 data-en="Events as the engine">رویدادها به‌عنوان موتور</h3><p data-en="Monthly event, industry session, fireside chat — each event must convert 20%+ of guests into membership applications.">ایونت ماهانه، نشست صنایع، گفتگوی تخصصی — هر رویداد باید ۲۰٪+ مهمان‌ها را به درخواست عضویت برساند.</p></div>
<div class="card reveal"><div class="ic">🤝</div><h3 data-en="Member referral loop">حلقهٔ رفرال اعضا</h3><p data-en="Ambassadors, member offers and public referral stats — target: 30%+ of new members arrive via referral.">سفیرها، پیشنهادهای اعضا و آمار عمومی ارجاع — هدف: ۳۰٪+ عضوهای جدید از مسیر رفرال.</p></div>
<div class="card reveal"><div class="ic">📢</div><h3 data-en="PR &amp; partnerships">PR و همکاری‌ها</h3><p data-en="Chambers of commerce, innovation parks, accelerators, ecosystem podcasts and the monthly bilingual newsletter — borrowed credibility, fast.">اتاق بازرگانی، پارک‌های فناوری، شتاب‌دهنده‌ها، پادکست‌های اکوسیستم و خبرنامهٔ دوزبانهٔ ماهانه — اعتبار قرضی، سریع.</p></div>
</div>
<p class="reveal" style="color:var(--muted);font-size:.92rem;margin-top:22px" data-en="Weekly rhythm: article (Wed) · bilingual LinkedIn post (Sat) · Telegram event update (Sun) · numbers review in the chapter (Tue).">ریتم هفتگی: مقاله (چهارشنبه) · پست لینکدین دوزبانه (شنبه) · خبر رویداد در تلگرام (یکشنبه) · بازبینی اعداد در فصل (سه‌شنبه).</p>
</div></section>

<section><div class="container center">
<span class="eyebrow reveal" data-en="BUDGET">تخصیص بودجه</span>
<h2 class="sec-title reveal" data-en-html="Fixed allocation, <span class='grad-txt'>reviewed quarterly by ROI</span>">تخصیص ثابت، <span class="grad-txt">بازبینی فصلی بر اساس ROI</span></h2>
<div class="card reveal" style="max-width:640px;margin:28px auto 0">
{donut_svg('بودجهٔ مارکتینگ', 'marketing budget')}
</div>
</div></section>

<section class="alt"><div class="container center">
<span class="eyebrow reveal" data-en="KPI DASHBOARD">داشبورد KPI</span>
<h2 class="sec-title reveal" data-en-html="Numbers we commit to — <span class='grad-txt'>weekly and public</span>">اعدادی که متعهد می‌شویم — <span class="grad-txt">هفتگی و عمومی</span></h2>
<div class="tbl-wrap reveal" style="text-align:start;margin-top:34px">
<table>
<tr><th data-en="KPI">شاخص</th><th data-en="90-day target">هدف ۹۰ روز</th><th data-en="12-month target">هدف ۱۲ ماه</th></tr>
<tr><td data-en="Verified founding members">عضو مؤسس تأییدشده</td><td>۱۰۰</td><td data-en="1,000 members · 12 cities">۱٬۰۰۰ عضو · ۱۲ شهر</td></tr>
<tr><td data-en="Membership applications">درخواست عضویت</td><td>۳۰۰+</td><td>۳٬۰۰۰+</td></tr>
<tr><td data-en="Introductions leading to contracts">معرفی منجر به قرارداد</td><td data-en="First contract by day 60">اولین قرارداد تا روز ۶۰</td><td data-en="20+ registered contracts">۲۰+ قرارداد ثبت‌شده</td></tr>
<tr><td data-en="Monthly site visits">بازدید ماهانهٔ سایت</td><td>۱٬۵۰۰+</td><td>۱۵٬۰۰۰+</td></tr>
<tr><td data-en="Referral share of new members">سهم رفرال از عضو جدید</td><td>۱۵٪</td><td>۳۰٪+</td></tr>
<tr><td data-en="Published bilingual articles">مقالات دوزبانهٔ منتشرشده</td><td>۱۲+</td><td>۵۰+</td></tr>
<tr><td data-en="Newsletter subscribers">مشترکان خبرنامه</td><td>۵۰۰</td><td>۵٬۰۰۰</td></tr>
</table>
</div>
<p class="reveal" style="color:var(--muted);font-size:.92rem;margin-top:20px" data-en="Any KPI lagging two weeks in a row gets a named owner and a corrective action — and the pilot report is published publicly, win or lose.">هر KPI که دو هفتهٔ پیوسته عقب بماند، مالک مشخص و اقدام اصلاحی می‌گیرد — و گزارش پایلوت، برد یا باخت، عمومی منتشر می‌شود.</p>
</div></section>

<section><div class="container">
<div class="cta-box reveal">
<h2 class="sec-title" data-en-html="Marketing is a system, <span class='grad-txt'>not a mood</span>">مارکتینگ یک <span class="grad-txt">سیستم</span> است، نه یک حال‌وهوا</h2>
<div style="display:flex;gap:12px;justify-content:center;flex-wrap:wrap">
<a class="btn btn-primary" href="join.html" data-en="Join the first cohort →">به نسل اول بپیوندید ←</a>
<a class="btn btn-ghost" href="business.html" data-en="See the business plan">بیزینس پلن</a>
</div>
</div>
</div>
</section>
'''
