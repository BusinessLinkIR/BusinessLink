#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Pages part 3: business.html (investor pitch) + marketing.html."""
import math
from site_lib import SITE

BRAND = '#85ced1'

# ---------- use-of-funds donut (computed) ----------
SEGMENTS = [('محصول و فناوری', 40, BRAND), ('مارکتینگ و رشد', 35, '#4FA8F8'),
            ('تیم و عملیات', 15, '#8B7CF8'), ('حقوقی و ذخیره', 10, '#F6B352')]
def donut_svg(title_fa, title_en, r=54, sw=26):
    C = 2 * math.pi * r
    acc = 0; segs = []; legend = []
    for name, pct, col in SEGMENTS:
        dash = C * pct / 100
        segs.append(f'<circle r="{r}" cx="80" cy="80" fill="none" stroke="{col}" stroke-width="{sw}"'
                    f' stroke-dasharray="{dash:.1f} {C - dash:.1f}" stroke-dashoffset="{-acc:.1f}"'
                    f' transform="rotate(-90 80 80)"/>')
        acc += dash
    for name, pct, col in SEGMENTS:
        legend.append(f'<div style="display:flex;align-items:center;gap:8px;font-size:.85rem;color:var(--muted)">'
                      f'<span style="width:12px;height:12px;border-radius:4px;background:{col};display:inline-block"></span>'
                      f'<span data-en="{name}">{name} — {pct}٪</span></div>')
    return (f'<div style="display:flex;gap:26px;align-items:center;justify-content:center;flex-wrap:wrap;margin-top:10px">'
            f'<svg width="160" height="160" viewBox="0 0 160 160">{"".join(segs)}'
            f'<text x="80" y="76" text-anchor="middle" fill="var(--txt)" font-size="15" font-weight="800">۱۰۰٪</text>'
            f'<text x="80" y="96" text-anchor="middle" fill="var(--muted)" font-size="10">{title_fa}</text></svg>'
            f'<div style="display:grid;gap:8px">{"".join(legend)}</div></div>')

FIN_ROWS = [
    ('سال اول', '۱٬۰۰۰ عضو · ۱۲ شهر', '۴۰ عضو اشتراکی × ۷ ماه', '۱۲ قرارداد موفقیت‌محور', '۲٫۷ میلیارد تومان'),
    ('سال دوم', '۳٬۰۰۰ عضو · ۲۰ شهر', '۶۰۰ اشتراک فعال', '۵۰ قرارداد + ۶ سازمانی', '۶۱٫۴ میلیارد تومان'),
    ('سال سوم', '۶٬۰۰۰ عضو · ۳۰ شهر', '۱٬۵۰۰ اشتراک فعال', '۱۲۰ قرارداد + ۱۵ سازمانی', '۱۵۳٫۳ میلیارد تومان'),
]

BUSINESS_BODY = f'''
<header class="page-head"><div class="container">
<span class="kicker reveal" data-en="INVESTOR PITCH — SEED">پیچ دک آنلاین — فرصت سرمایه‌گذاری اولیه</span>
<h1 class="reveal" data-en-html="HamAfza — investing in <span class='grad-txt'>Iran's largest networking organization</span>">هم‌افزا — سرمایه‌گذاری در <span class="grad-txt">بزرگ‌ترین سازمان شبکه‌سازی ایران</span></h1>
<p class="hero-sub reveal" data-en="A complete online pitch deck: the problem, the product, the market, the revenue model, the numbers and the ask — everything an early-stage investor needs, in ten sections.">یک پیچ دک آنلاین کامل: مسئله، محصول، بازار، مدل درآمدی، اعداد و درخواست سرمایه — همهٔ آنچه یک سرمایه‌گذار مراحل اولیه لازم دارد، در ۱۰ بخش.</p>
<div class="hero-cta reveal">
<a class="btn btn-primary" href="contact.html" data-en="Book an investor call →">رزرو جلسهٔ سرمایه‌گذاری ←</a>
<a class="btn btn-ghost" href="marketing.html" data-en="Marketing Plan">مارکتینگ پلن</a>
<button class="btn btn-ghost" onclick="window.print()" data-en="🖨 Save as PDF">🖨 ذخیره PDF</button>
</div>
</div></header>

<section id="b-problem">
<div class="container">
<div class="grid g2" style="align-items:center">
<div>
<span class="eyebrow reveal" data-en="01 — THE PROBLEM">۰۱ — مسئله</span>
<h2 class="sec-title reveal" data-en="B2B sales in Iran runs on <span class='grad-txt'>luck</span>">فروش B2B در ایران روی <span class="grad-txt">شانس</span> می‌چرخد</h2>
<p class="reveal" style="color:var(--muted);text-align:justify" data-en="Best B2B deals in Iran come from personal introductions — but the process is unstructured, untrackable and unrepeatable. Sales teams burn hours in noisy Telegram groups and dead-end events with no measurable pipeline. No Iranian platform owns the follow-up loop that turns an introduction into a signed contract.">بهترین معاملات B2B ایران از مسیر معرفی شخصی اتفاق می‌افتند — اما این مسیر ساختارمند نیست، قابل‌ردیابی نیست و قابل‌تکرار نیست. تیم‌های فروش ساعت‌ها در گروه‌های پرنویز تلگرامی و رویدادهای بی‌نتیجه وقت می‌سوزند و پایپ‌لاین قابل‌اندازه‌گیری ندارند. هیچ پلتفرم ایرانی صاحبِ حلقهٔ پیگیری‌ای نیست که یک معرفی را به قرارداد امضاشده تبدیل کند.</p>
</div>
<div class="stats reveal">
<div class="stat"><b>۹۰٪+</b><span data-en="Of promising introductions die without follow-up (industry observation)">از معرفی‌های امیدبخش بدون پیگیری می‌میرند (مشاهدهٔ صنعت)</span></div>
<div class="stat"><b>۰</b><span data-en="Iranian platforms with an owned 4-touch follow-up process">پلتفرم ایرانی با فرایند پیگیری ۴ تماس مالکیت‌دار</span></div>
<div class="stat"><b>۷۸</b><span data-en="Countries where BNI proves the referral model works — none in Iran">کشوری که BNI مدل ارجاع را در آن‌ها اثبات کرده — و ایران بین‌شان نیست</span></div>
</div>
</div>
</div>
</section>

<section class="alt" id="b-solution">
<div class="container center">
<span class="eyebrow reveal" data-en="02 — THE SOLUTION">۰۲ — راه‌حل</span>
<h2 class="sec-title reveal" data-en="An organization, not another <span class='grad-txt'>group chat</span>">یک سازمان — نه یک <span class="grad-txt">گروه چت دیگر</span></h2>
<div class="grid g3" style="text-align:start;margin-top:36px">
<div class="card reveal"><div class="ic">🪑</div><h3 data-en="Weekly referral chapters">فصل‌های هفتگی ارجاع</h3><p data-en="BNI-proven weekly meetings with industry-exclusive seats: one member per industry, so referrals actually flow.">جلسات هفتگی اثبات‌شده با صندلی انحصاری صنعت: از هر صنعت فقط یک عضو — تا ارجاع واقعاً جریان پیدا کند.</p></div>
<div class="card reveal"><div class="ic">🎯</div><h3 data-en="Structured opportunity hub + human matchmaking">مرکز فرصت ساختارمند + تطبیق انسانی</h3><p data-en="Numeric needs, verified members, a specialist matchmaking team — and Smart Connect between meetings.">نیازهای عددی، اعضای اعتبارسنجی‌شده، تیم تطبیق متخصص — و Smart Connect بین جلسات.</p></div>
<div class="card reveal"><div class="ic">🔁</div><h3 data-en="The 4-touch follow-up engine">موتور پیگیری ۴ تماس</h3><p data-en="Every introduction runs day-1 / day-7 / day-14 / day-30 touchpoints until a contract, partnership or a clear no. This is our moat.">هر معرفی، نقاط تماس روز ۱ / ۷ / ۱۴ / ۳۰ را طی می‌کند تا قرارداد، شراکت یا «نه» شفاف. این خندق رقابتی ماست.</p></div>
</div>
</div>
</section>

<section id="b-market">
<div class="container center">
<span class="eyebrow reveal" data-en="03 — THE MARKET">۰۳ — بازار</span>
<h2 class="sec-title reveal" data-en="A <span class='grad-txt'>structural gap</span> in a large B2B market">شکاف ساختاری در بازار بزرگ B2B</h2>
<p class="sec-sub reveal" data-en="Estimates below are internal, based on public SME statistics and our service positioning — labeled transparently, like every other number we publish.">برآوردهای زیر داخلی است و بر پایهٔ آمار عمومی SMEها و جایگاه خدمات ما — شفاف برچسب‌خورده، مثل همهٔ اعداد دیگری که منتشر می‌کنیم.</p>
<div class="stats">
<div class="stat reveal"><b data-en="~3.2M">~۳٫۲M</b><span data-en="SMEs in Iran (public statistics, approx.)">SME در ایران (آمار عمومی، تقریبی)</span></div>
<div class="stat reveal"><b data-en="~256K">~۲۵۶K</b><span data-en="Estimated B2B service businesses — our target segment (internal estimate)">کسب‌وکار خدماتی B2B — بخش هدف ما (برآورد داخلی)</span></div>
<div class="stat reveal"><b data-en="~8K">~۸K</b><span data-en="Realistically reachable members (3% of target, year-1..3 funnel)">عضو قابل‌دسترسی واقع‌بینانه (۳٪ بخش هدف، قیف سال ۱–۳)</span></div>
<div class="stat reveal"><b data-en="~0.7T">~۰٫۷T</b><span data-en="Toman/year subscription TAM at ~96M ARPU (internal estimate)">تومان/سال TAM اشتراک با ARPU حدود ۹۶ میلیون (برآورد داخلی)</span></div>
</div>
</div>
</section>

<section class="alt" id="b-model">
<div class="container center">
<span class="eyebrow reveal" data-en="04 — REVENUE MODEL">۰۴ — مدل درآمدی</span>
<h2 class="sec-title reveal" data-en="Three revenue streams, <span class='grad-txt'>in the right order</span>">سه جریان درآمد، <span class="grad-txt">در ترتیب درست</span></h2>
<div class="tbl-wrap reveal" style="text-align:start;margin-top:34px">
<table>
<tr><th data-en="Stream">جریان</th><th data-en="When">از کی</th><th data-en="How">چگونه</th><th data-en="Why this order">چرا این ترتیب</th></tr>
<tr><td data-en="Matchmaking (project &amp; success-fee)">تطبیق (پروژه‌ای و موفقیت‌محور)</td><td data-en="Month 1 — pilot">ماه ۱ — پایلوت</td><td data-en="Fee per closed deal (~40M toman per contract, scenario)">کارمزد به‌ازای قرارداد بسته‌شده (سناریو: ~۴۰ میلیون تومان)</td><td data-en="Fastest value to prove — revenue before subscriptions">سریع‌ترین ارزش قابل اثبات — درآمد قبل از اشتراک</td></tr>
<tr><td data-en="Professional subscriptions">اشتراک حرفه‌ای</td><td data-en="Month 6">ماه ۶</td><td data-en="~8M toman/month per member (scenario)">حدود ۸ میلیون تومان/ماه برای هر عضو (سناریو)</td><td data-en="Activates after trust is earned, not before">بعد از ساخته‌شدن اعتماد فعال می‌شود، نه قبلش</td></tr>
<tr><td data-en="Corporate plans &amp; sponsorships">پلن سازمانی و حامی‌گری</td><td data-en="Month 9">ماه ۹</td><td data-en="Annual corporate seats + event sponsorships">صندلی سالانهٔ سازمانی + حامی‌گری رویدادها</td><td data-en="Larger contracts need a proven track record">قراردادهای بزرگ به سابقهٔ اثبات‌شده نیاز دارند</td></tr>
</table>
</div>
</div>
</section>

<section id="b-traction">
<div class="container center">
<span class="eyebrow reveal" data-en="05 — TRACTION &amp; TARGETS">۰۵ — تراکشن و اهداف</span>
<h2 class="sec-title reveal" data-en="We publish deadlines <span class='grad-txt'>and answer for them</span>">مهلت‌ها را منتشر می‌کنیم و <span class="grad-txt">پاسخگو هستیم</span></h2>
<div class="stats">
<div class="stat reveal"><b data-en="100">۱۰۰</b><span data-en="Founding members — capped first cohort, invitation-only">عضو مؤسس — نسل اول محدود و دعوتی</span></div>
<div class="stat reveal"><b data-en="60">۶۰</b><span data-en="Days — deadline for the first real contract (MVP goal)">روز — مهلت اولین قرارداد واقعی (هدف MVP)</span></div>
<div class="stat reveal"><b data-en="90">۹۰</b><span data-en="Day pilot with a public accountability report">روز پایلوت با گزارش عمومی پاسخگویی</span></div>
<div class="stat reveal"><b data-en="1,000">۱٬۰۰۰</b><span data-en="Verified members across 12 cities — year 1 target">عضو اعتبارسنجی‌شده در ۱۲ شهر — هدف سال اول</span></div>
</div>
<p class="reveal" style="color:var(--muted);font-size:.9rem;margin-top:22px" data-en="Product, bilingual site, SEO/GEO infrastructure, CRM and event formats are already built and live.">محصول، سایت دوزبانه، زیرساخت SEO/GEO، CRM و قالب‌های رویداد همین حالا ساخته شده و زنده است.</p>
</div>
</section>

<section class="alt" id="b-competition">
<div class="container center">
<span class="eyebrow reveal" data-en="06 — COMPETITION">۰۶ — رقابت</span>
<h2 class="sec-title reveal" data-en="The only player with <span class='grad-txt'>the full loop</span>">تنها بازیگری با <span class="grad-txt">حلقهٔ کامل</span></h2>
<div class="tbl-wrap reveal" style="text-align:start;margin-top:34px">
<table>
<tr><th data-en="Player">بازیگر</th><th data-en="Weekly meetings + exclusive seats">جلسهٔ هفتگی + صندلی انحصاری</th><th data-en="Owned follow-up">پیگیری مالکیت‌دار</th><th data-en="Bilingual">دوزبانه</th></tr>
<tr><td>هم‌افزا</td><td class="yes">✓</td><td class="yes">✓</td><td class="yes">✓</td></tr>
<tr><td data-en="Telegram groups">گروه‌های تلگرامی</td><td class="no">✗</td><td class="no">✗</td><td class="yes">✓</td></tr>
<tr><td data-en="Cafe Etebar / Deal-type matchers">تطبیق‌گرهای ایرانی (مانند کافه ارتباط)</td><td class="no">✗</td><td class="no">✗</td><td class="no">✗</td></tr>
<tr><td>BNI</td><td class="yes">✓</td><td class="yes">✓</td><td class="no">✗</td></tr>
</table>
</div>
<p class="reveal" style="color:var(--dim);font-size:.8rem;margin-top:10px" data-en="Based on publicly available information, December 2026.">بر اساس اطلاعات عمومی، دسامبر ۲۰۲۶.</p>
</div>
</section>

<section id="b-financials">
<div class="container center">
<span class="eyebrow reveal" data-en="07 — FINANCIAL PROJECTION">۰۷ — پیش‌بینی مالی</span>
<h2 class="sec-title reveal" data-en="Base scenario, <span class='grad-txt'>computed — not dreamed</span>">سناریوی پایه، <span class="grad-txt">محاسبه‌شده — نه رویایی</span></h2>
<p class="sec-sub reveal" data-en="Assumptions: ~40M toman success-fee per closed deal, ~8M toman/month subscriptions, ~300M toman/year corporate seats. All figures are scenario estimates, reviewed monthly against real KPIs.">فرض‌ها: کارمزد موفقیت ~۴۰ میلیون تومان برای هر قرارداد، اشتراک ~۸ میلیون تومان/ماه، صندلی سازمانی ~۳۰۰ میلیون تومان/سال. همهٔ اعداد برآورد سناریو هستند و هر ماه با KPI واقعی بازبینی می‌شوند.</p>
<div class="tbl-wrap reveal">
<table>
<tr><th data-en="Year">سال</th><th data-en="Members">اعضا</th><th data-en="Subscriptions">اشتراک‌ها</th><th data-en="Deals &amp; corporate">قراردادها و سازمانی</th><th data-en="Revenue (toman)">درآمد (تومان)</th></tr>
{''.join('<tr><td><b>%s</b></td><td>%s</td><td>%s</td><td>%s</td><td class="yes" style="color:var(--accText)">%s</td></tr>' % r for r in FIN_ROWS)}
</table>
</div>
</div>
</section>

<section class="alt" id="b-team">
<div class="container">
<div class="grid g2" style="align-items:center">
<div>
<span class="eyebrow reveal" data-en="08 — TEAM">۰۸ — تیم</span>
<h2 class="sec-title reveal" data-en="A founder who <span class='grad-txt'>ships in public</span>">بنیان‌گذاری که <span class="grad-txt">عمومی می‌سازد</span></h2>
<p class="reveal" style="color:var(--muted);text-align:justify" data-en="Amir Motefaker — founder of HamAfza and BusinessLink.ir — has already built and launched the full product: bilingual site, knowledge base, CRM, event formats and the complete SEO/GEO layer, all live at businesslink.ir. Weekly articles and expert fireside chats build the founder's public brand as the face of structured networking in Iran. Key hires after funding: community manager (chapter operations) and a B2B sales lead.">امیر متفکر — بنیان‌گذار هم‌افزا و BusinessLink.ir — همین حالا محصول کامل را ساخته و منتشر کرده است: سایت دوزبانه، پایگاه دانش، CRM، قالب‌های رویداد و لایهٔ کامل SEO/GEO، همهٔ زنده در businesslink.ir. مقالات هفتگی و گفتگوهای تخصصی، برند عمومی بنیان‌گذار را به‌عنوان چهرهٔ شبکه‌سازی ساختارمند ایران می‌سازد. استخدام‌های کلیدی پس از سرمایه: مدیر جامعه (عملیات فصل‌ها) و سرپرست فروش B2B.</p>
</div>
<div class="card reveal" style="text-align:center">
<div class="ab-avatar" style="width:74px;height:74px;font-size:1.7rem;border-radius:18px;margin:0 auto 14px">ام</div>
<h3><a class="author-link" href="https://amirmotefaker.ir" target="_blank" rel="noopener" data-en="Amir Motefaker">امیر متفکر</a></h3>
<p style="color:var(--muted);font-size:.9rem" data-en="Founder &amp; CEO — Business development practitioner, builder of structured B2B networks">بنیان‌گذار و مدیرعامل — فعال توسعهٔ کسب‌وکار، سازندهٔ شبکه‌های ساختارمند B2B</p>
</div>
</div>
</div>
</section>

<section id="b-ask">
<div class="container center">
<span class="eyebrow reveal" data-en="09 — THE ASK">۰۹ — درخواست سرمایه</span>
<h2 class="sec-title reveal" data-en="Raising seed to fund <span class='grad-txt'>18 months of runway</span>">جذب سرمایهٔ اولیه برای <span class="grad-txt">۱۸ ماه دوام</span></h2>
<p class="sec-sub reveal" data-en="Target: a seed round sized with the investor to cover 18 months of product, marketing and a 3-person core team — final amount and terms to be agreed in the investor call. The allocation below is our proposed default.">هدف: یک دور سرمایهٔ اولیه با هم‌اندازه‌سازی سرمایه‌گذار برای پوشش ۱۸ ماهِ محصول، مارکتینگ و تیم هستهٔ ۳ نفره — مبلغ نهایی و شرایط در جلسهٔ سرمایه‌گذاری توافق می‌شود. تخصیص پیشنهادی زیر پیش‌فرض ماست.</p>
<div class="card reveal" style="max-width:640px;margin:0 auto">
{donut_svg('تفکیک مصرف', 'use of funds')}
</div>
</div>
</section>

<section class="alt">
<div class="container">
<div class="cta-box reveal">
<h2 class="sec-title" data-en="Let's build Iran's networking infrastructure — <span class='grad-txt'>together</span>">زیرساخت شبکه‌سازی ایران را <span class="grad-txt">با هم</span> بسازیم</h2>
<p class="sec-sub" style="margin-bottom:24px" data-en="Every number on this page is published, dated and reviewable. Book the investor call and challenge us on any figure.">هر عدد این صفحه منتشرشده، تاریخ‌دار و قابل بازبینی است. جلسه را رزرو کنید و هر رقمی را به چالش بکشید.</p>
<div style="display:flex;gap:12px;justify-content:center;flex-wrap:wrap">
<a class="btn btn-primary" href="contact.html" data-en="Book an investor call →">رزرو جلسهٔ سرمایه‌گذاری ←</a>
<a class="btn btn-ghost" href="https://wa.me/989127893644" target="_blank" rel="noopener">WhatsApp: 0912 789 3644</a>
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
<a class="btn btn-primary" href="/docs/hamafza-marketing-plan.docx" download data-en="⬇ Download Word (docx)">⬇ دانلود Word (docx)</a>
<a class="btn btn-ghost" href="/docs/hamafza-marketing-plan.pdf" download data-en="⬇ Download PDF">⬇ دانلود PDF</a>
</div>
</div></header>

<section><div class="container center">
<span class="eyebrow reveal" data-en="POSITIONING">جایگاه‌سازی</span>
<h2 class="sec-title reveal" data-en="One sentence, everywhere, <span class='grad-txt'>without exception</span>">یک جمله، همه‌جا، <span class="grad-txt">بدون استثنا</span></h2>
<p class="sec-sub reveal" data-en="«HamAfza is what BNI is for the world — for Iran: digital, bilingual, and follow-up until the real outcome.» Repeated identically across the site, founder profiles, articles, events and every chat with a prospect — until the brand owns that sentence in the market's mind.">«هم‌افزا همان چیزی است که BNI برای جهان است، برای ایران: دیجیتال، دوزبانه، با پیگیری تا نتیجهٔ واقعی.» تکرار یکسان در سایت، پروفایل بنیان‌گذار، مقالات، رویدادها و هر گفتگو با یک سرنخ — تا برند در ذهن بازار صاحبِ این جمله شود.</p>
<div class="tbl-wrap reveal" style="text-align:start;margin-top:30px">
<table>
<tr><th data-en="Competitor study takeaway">نکتهٔ کلیدی از تحلیل رقبا</th><th data-en="Our counter-move">حرکت متقابل ما</th></tr>
<tr><td data-en="Deal (Cafe Ertebat) targets big brands, «luxury» positioning, opaque pricing">دیلِ کافه ارتباط برندهای بزرگ را هدف می‌گیرد، جایگاه «لوکس»، قیمت‌گذاری نامشخص</td><td data-en="HamAfza targets SMEs and founders with transparent prices on the site and a capped founding cohort">هم‌افزا SMEها و بنیان‌گذاران را با قیمت شفاف روی سایت و نسل مؤسس محدود هدف می‌گیرد</td></tr>
<tr><td data-en="Matchmakers have no weekly ritual and no owned follow-up loop">تطبیق‌گرها آیین هفتگی و حلقهٔ پیگیری مالکیت‌دار ندارند</td><td data-en="Weekly chapters + need lights + 1-2-1s + the 4-touch cycle are our moat">فصل‌های هفتگی + نور نیاز + گفتگوهای ۱-۲-۱ + چرخهٔ ۴ تماس، خندق ما هستند</td></tr>
<tr><td data-en="No global-model credibility story, single-language">روایت اعتبار از مدل جهانی ندارند، تک‌زبانه‌اند</td><td data-en="We benchmark publicly against BNI (78 countries, $26.7B) and ship bilingual-first content">عمومی در برابر BNI بنچمارک می‌کنیم (۷۸ کشور، ۲۶٫۷ میلیارد دلار) و محتوا را اول دوزبانه می‌سازیم</td></tr>
<tr><td data-en="Counters and legal pages empty on the competitor site">شمارنده‌ها و صفحات حقوقی سایت رقیب خالی است</td><td data-en="We publish dated, reviewable numbers and real legal pages — trust as a feature">اعداد تاریخ‌دار و قابل بازبینی و صفحات حقوقی واقعی منتشر می‌کنیم — اعتماد به‌عنوان فیچر</td></tr>
</table>
</div>
</div></section>

<section class="alt"><div class="container center">
<span class="eyebrow reveal" data-en="WHO WE TALK TO">به چه کسانی صحبت می‌کنیم</span>
<h2 class="sec-title reveal" data-en="Four ICP personas — <span class='grad-txt'>one message</span>">چهار پرسونای ICP — <span class="grad-txt">یک پیام</span></h2>
<div class="grid g4" style="text-align:start;margin-top:30px">
<div class="card reveal"><div class="ic">🏭</div><h3 data-en="B2B manufacturer / brand owner">تولیدی B2B / صاحب برند</h3><p data-en="Wants agents and distribution across cities. Hook: «your network is your sales force».">دنبال نمایندگی و توزیع در شهرها. قلاب: «شبکهٔ شما، نیروی فروش شماست».</p></div>
<div class="card reveal"><div class="ic">💼</div><h3 data-en="Sales / BD manager">مدیر فروش و توسعهٔ کسب‌وکار</h3><p data-en="Carries a numeric target with no reliable pipeline. Hook: «stop starting every month at zero».">هدف عددی دارد ولی پایپ‌لاین مطمئن ندارد. قلاب: «هر ماه از صفر شروع نکن».</p></div>
<div class="card reveal"><div class="ic">🏢</div><h3 data-en="Agency / consultancy founder">بنیان‌گذار آژانس / مشاوره</h3><p data-en="Wants project clients, not gigs. Hook: «referrals close, ads negotiate».">مشتری پروژه‌محور می‌خواهد نه کار یک‌باره. قلاب: «ارجاع می‌بندد، تبلیغ چانه می‌زند».</p></div>
<div class="card reveal"><div class="ic">🚀</div><h3 data-en="B2B startup founder">بنیان‌گذار استارتاپ B2B</h3><p data-en="Needs first contracts, partners and channels. Hook: «distribution before product polish».">اولین قرارداد، شریک و کانال لازم دارد. قلاب: «اول توزیع، بعد صیقل محصول».</p></div>
</div>
</div></section>

<section><div class="container center">
<span class="eyebrow reveal" data-en="THE 5-PHASE PLAN">پلن ۵ فاز</span>
<h2 class="sec-title reveal" data-en="Six months, <span class='grad-txt'>phase by phase</span>">شش ماه، <span class="grad-txt">فاز به فاز</span></h2>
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
<h2 class="sec-title reveal" data-en="Four pillars, <span class='grad-txt'>one weekly rhythm that never breaks</span>">چهار ستون، <span class="grad-txt">یک ریتم هفتگی که هرگز نمی‌شکند</span></h2>
<div class="grid g4" style="text-align:start;margin-top:30px">
<div class="card reveal"><div class="ic">🎯</div><h3 data-en="Content + SEO/GEO">محتوا + SEO/GEO</h3><p data-en="One bilingual article weekly, the full networking guide as the SEO pillar, schema everywhere, AI-crawler-friendly llms.txt — the moat no Iranian competitor runs.">یک مقالهٔ دوزبانهٔ هفتگی، راهنمای کامل شبکه‌سازی به‌عنوان ستون SEO، schema همه‌جا، llms.txt برای ربات‌های AI — خندقی که هیچ رقیب ایرانی ندارد.</p></div>
<div class="card reveal"><div class="ic">🎪</div><h3 data-en="Events as the engine">رویدادها به‌عنوان موتور</h3><p data-en="Monthly event, industry session, fireside chat — each event must convert 20%+ of guests into membership applications.">ایونت ماهانه، نشست صنایع، گفتگوی تخصصی — هر رویداد باید ۲۰٪+ مهمان‌ها را به درخواست عضویت برساند.</p></div>
<div class="card reveal"><div class="ic">🤝</div><h3 data-en="Member referral loop">حلقهٔ رفرال اعضا</h3><p data-en="Ambassadors, member offers and public referral stats — target: 30%+ of new members arrive via referral.">سفیرها، پیشنهادهای اعضا و آمار عمومی ارجاع — هدف: ۳۰٪+ عضوهای جدید از مسیر رفرال.</p></div>
<div class="card reveal"><div class="ic">📢</div><h3 data-en="PR &amp; partnerships">PR و همکاری‌ها</h3><p data-en="Chambers of commerce, innovation parks, accelerators, ecosystem podcasts and the monthly bilingual newsletter — borrowed credibility, fast.">اتاق بازرگانی، پارک‌های فناوری، شتاب‌دهنده‌ها، پادکست‌های اکوسیستم و خبرنامهٔ دوزبانهٔ ماهانه — اعتبار قرضی، سریع.</p></div>
</div>
<p class="reveal" style="color:var(--muted);font-size:.92rem;margin-top:22px" data-en="Weekly rhythm: article (Wed) · bilingual LinkedIn post (Sat) · Telegram event update (Sun) · numbers review in the chapter (Tue).">ریتم هفتگی: مقاله (چهارشنبه) · پست لینکدین دوزبانه (شنبه) · خبر رویداد در تلگرام (یکشنبه) · بازبینی اعداد در فصل (سه‌شنبه).</p>
</div></section>

<section><div class="container center">
<span class="eyebrow reveal" data-en="BUDGET">تخصیص بودجه</span>
<h2 class="sec-title reveal" data-en="Fixed allocation, <span class='grad-txt'>reviewed quarterly by ROI</span>">تخصیص ثابت، <span class="grad-txt">بازبینی فصلی بر اساس ROI</span></h2>
<div class="card reveal" style="max-width:640px;margin:28px auto 0">
{donut_svg('بودجهٔ مارکتینگ', 'marketing budget')}
</div>
</div></section>

<section class="alt"><div class="container center">
<span class="eyebrow reveal" data-en="KPI DASHBOARD">داشبورد KPI</span>
<h2 class="sec-title reveal" data-en="Numbers we commit to — <span class='grad-txt'>weekly and public</span>">اعدادی که متعهد می‌شویم — <span class="grad-txt">هفتگی و عمومی</span></h2>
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
<h2 class="sec-title" data-en="Marketing is a system, <span class='grad-txt'>not a mood</span>">مارکتینگ یک <span class="grad-txt">سیستم</span> است، نه یک حال‌وهوا</h2>
<div style="display:flex;gap:12px;justify-content:center;flex-wrap:wrap">
<a class="btn btn-primary" href="join.html" data-en="Join the first cohort →">به نسل اول بپیوندید ←</a>
<a class="btn btn-ghost" href="business.html" data-en="See the business plan">بیزینس پلن</a>
</div>
</div>
</div>
</section>
'''
