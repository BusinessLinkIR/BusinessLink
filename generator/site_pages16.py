#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Articles 08–11: knowledge-base batch 1 (every-2-days calendar, Dec 19 → Dec 25 2026).
Each: TL;DR, 5 sections, SVG infographic, quote, internal backlinks to earlier articles,
external source links (BNI, Nielsen, Wharton, Gallup), FAQ + Article/FAQPage/Breadcrumb JSON-LD."""
from datetime import datetime
from article_lib import TEHRAN, TAG_TAX, meta_chips, art_hero, quote, info_grid

SRC = dict(
    bni="<a class='author-link' href='https://www.bni.com' rel='noopener' target='_blank'>BNI.com</a>",
    bni_pr="<a class='author-link' href='https://www.prnewswire.com/news-releases/bni-mid-year-report-global-network-surges-as-businesses-prioritize-quality-referrals-302527299.html' rel='noopener' target='_blank'>BNI Mid-Year Report 2025 (PRNewswire)</a>",
    nielsen="<a class='author-link' href='https://www.nielsen.com/insights/2012/consumer-trust-in-online-social-and-mobile-advertising-grows' rel='noopener' target='_blank'>Nielsen Trust in Advertising</a>",
    wharton="<a class='author-link' href='https://journals.sagepub.com/doi/abs/10.1509/jm.75.1.46' rel='noopener' target='_blank'>Referral Programs and Customer Value (Journal of Marketing)</a>",
    gallup="<a class='author-link' href='https://www.gallup.com/workplace/266258/engagement-competitive-edge.aspx' rel='noopener' target='_blank'>Make Customer Engagement Your Competitive Edge (Gallup)</a>",
    gallup_lone="<a class='author-link' href='https://www.gallup.com/workplace/397135/advancing-research-on-workplace-loneliness.aspx' rel='noopener' target='_blank'>Gallup — Advancing Research on Workplace Loneliness</a>",
    bl_b2b="<a class='author-link' href='b2b-networking.html' rel='noopener'>شبکه‌سازی B2B</a>",
    bl_struct="<a class='author-link' href='structured-networking.html' rel='noopener'>شبکه‌سازی ساختارمند</a>",
    bl_gains="<a class='author-link' href='gains-profiling.html' rel='noopener'>پروفایل GAINS</a>",
    bl_econ="<a class='author-link' href='referral-economics.html' rel='noopener'>اقتصاد ارجاع</a>",
    bl_gsc="<a class='author-link' href='gallup-social-capital.html' rel='noopener'>سرمایهٔ اجتماعی</a>",
    bl_pb="<a class='author-link' href='personal-branding.html' rel='noopener'>برند شخصی</a>",
    bl_1o1="<a class='author-link' href='one-to-one-meeting.html' rel='noopener'>گفتگوی تک‌به‌تک</a>",
    bl_fu="<a class='author-link' href='professional-followup.html' rel='noopener'>پیگیری حرفه‌ای</a>",
    bl_rm="<a class='author-link' href='referral-marketing.html' rel='noopener'>بازاریابی ارجاعی</a>",
    bl_clv="<a class='author-link' href='customer-lifetime-value.html' rel='noopener'>ارزش طول عمر مشتری</a>",
    bl_sc="<a class='author-link' href='social-capital-trust.html' rel='noopener'>سرمایهٔ اجتماعی و اعتماد</a>",
    bl_th="<a class='author-link' href='thought-leadership-b2b.html' rel='noopener'>مرجعیت صنعتی</a>",
    bl_lead="<a class='author-link' href='chapter-president.html' rel='noopener'>رئیس فصل</a>",
    bl_bni="<a class='author-link' href='bni-model-iran.html' rel='noopener'>مدل BNI در ایران</a>",
)

# expose the link shortcuts as module globals so f-strings can resolve them
globals().update(SRC)

def _src(ext, internal):
    return ('<p class="reveal" style="margin-top:18px;font-size:.85rem;color:var(--muted);line-height:2">'
            f'منابع و مطالعهٔ بیشتر — {ext} · مطالعات مرتبط در پایگاه دانش هم‌افزا: {internal}</p>')

def _svg_bar(title, rows, foot1, foot2):
    """rows: list of (label, pct, color) — one SVG bar chart, GEO-friendly text.
    v2.21.0: value numbers sit INSIDE their bars (centered, dark ink on the colored
    bar — readable in both dark and light themes), theme-adaptive text colors via
    CSS (.art-chart text:not([fill])), and the watermark is rendered once by the
    .fig-wm CSS overlay (no in-SVG watermark => no clipped «Bu» artifact)."""
    maxp = max(p for _, p, _ in rows)
    bars = ''
    y = 46
    for label, pct, color in rows:
        w = max(90, round(pct / maxp * 470))
        bars += (f'<text x="320" y="{y+11}" font-size="13.5" text-anchor="middle" opacity=".85"'
                 f' direction="rtl">{label}</text>\n'
                 f'<rect x="40" y="{y+18}" width="{w}" height="26" rx="7" fill="{color}" opacity=".9"/>\n'
                 f'<text x="{40 + w // 2}" y="{y+37}" font-size="15" font-weight="800" fill="#0A1628"'
                 f' text-anchor="middle" direction="rtl">{pct}٪</text>\n')
        y += 74
    h = y + 96
    return f'''<figure class="art-fig reveal fig-wm">
<svg class="art-chart" viewBox="0 0 640 {h}" role="img" aria-label="{title}">
<text x="320" y="26" font-size="15" font-weight="800" text-anchor="middle" opacity=".9">{title}</text>
<g transform="translate(0,4)" font-size="13.5" opacity=".95">
{bars}</g>
<text x="320" y="{h-56}" font-size="12.5" text-anchor="middle" opacity=".72">{foot1}</text>
<text x="320" y="{h-32}" font-size="12.5" text-anchor="middle" opacity=".72">{foot2}</text>
</svg></figure>'''


def body_08():
    """گفتگوی تک‌به‌تک GAINS — شنبه ۲۸ آذر / Saturday Dec 19 2026"""
    dt = datetime(2026, 12, 19, 8, 0, tzinfo=TEHRAN)
    chips = meta_chips(dt, 11, ('مقالهٔ ۰۸', 'Article 08'))
    head = art_hero('/assets/img/hero-one2one.jpg',
        'گفتگوی تک‌به‌تک (۱-۲-۱): آیین ۶۰ دقیقه‌ای که شبکه را به قرارداد تبدیل می‌کند',
        'The 1-2-1 meeting: the 60-minute ritual that turns a network into contracts',
        'قالب ۲۰-۲۰-۲۰، پروفایل GAINS، نقشهٔ بده-بگیر و چرخهٔ پیگیری ۱-۷-۱۴-۳۰ — چگونه گفتگوی تک‌به‌تک ساختارمند، اعتماد را سریع‌تر از هر ابزار دیگری می‌سازد.',
        'The 20-20-20 format, the GAINS profile, the give-get map and the follow-up cycle — how a structured 1-2-1 builds trust faster than any tool.',
        chips, 'گفتگوی تک‌به‌تک دو عضو در کافه')
    body = f'''
{head}
<section id="art-body"><div class="container art-wrap">
<div class="art-tldr reveal">
<h3 data-en="⚡ TL;DR — for entrepreneurs and managers">⚡ خلاصهٔ مقاله برای کارآفرینان و مدیران</h3>
<ul>
<li data-en="A 1-2-1 is not a sales pitch: it is a 60-minute trust-manufacturing ritual — 20 minutes their GAINS, 20 yours, 20 for the give-get map.">تک‌به‌تک، جلسهٔ فروش نیست؛ آیین ۶۰ دقیقه‌ایِ ساخت اعتماد است: ۲۰ دقیقه GAINS طرف مقابل، ۲۰ دقیقه GAINS شما، ۲۰ دقیقه نقشهٔ بده-بگیر.</li>
<li data-en="Gallup: 1 in 5 employees feels lonely daily and global engagement sits at 20% — structured 1-2-1s manufacture exactly the touchpoints modern work removed.">گالوپ: ۱ از هر ۵ کارمند روزانه احساس تنهایی می‌کند و درگیری جهانی در ۲۰٪ است — تک‌به‌تک ساختارمند، همان نقاط تماس حذف‌شده را بازمی‌سازد.</li>
<li data-en="The same-day written summary is the difference between a pleasant chat and a documented market: undocumented networks do not refer.">خلاصهٔ مکتوبِ همان روز، تفاوت «گفتگوی خوشایند» و «بازار مستند» است؛ شبکهٔ مستندنشده معرفی نمی‌کند.</li>
</ul>
</div>

<h2 class="art-h2" data-en="1 · What a 1-2-1 is — and what it is not">۱ · تک‌به‌تک چیست و چه چیزی نیست</h2>
<p data-en="The 1-2-1 is the smallest unit of structured networking and the place where a chapter turns into revenue. Yet most SME owners do it wrong twice: they treat it as a chat with no agenda, or as a disguised sales pitch — and both destroy the asset. In the {bl_struct} model the 1-2-1 is a scheduled 45–60 minute meeting between two members, outside the weekly chapter meeting, with one goal: to become each other's documented market.">تک‌به‌تک کوچک‌ترین واحد {bl_struct} و جایی است که فصل به درآمد تبدیل می‌شود. اما بیشتر مدیران دو اشتباه می‌کنند: یا آن را گفتگوی بی‌دستور جلسه می‌گیرند یا فروشِ نقاب‌دار — و هر دو دارایی را نابود می‌کند. در مدل هم‌افزا، تک‌به‌تک قرار برنامه‌ریزی‌شدهٔ ۴۵ تا ۶۰ دقیقه‌ای دو عضو، بیرون از جلسهٔ فصل، با یک هدف است: تبدیل شدن به «بازار مستند» یکدیگر.</p>

{quote('در جلسهٔ فصل، همدیگر را می‌بینیم؛ در تک‌به‌تک، همدیگر را می‌فهمیم. ارجاع از فهم می‌آید، نه از دیدن.',
'In the chapter meeting we see each other; in the 1-2-1 we understand each other. Referrals come from understanding, not from seeing.',
'— اصل اول گفتگوی تک‌به‌تک','— the first principle of the 1-2-1')}

<h2 class="art-h2" data-en="2 · The 20-20-20 format">۲ · قالب ۲۰-۲۰-۲۰</h2>
<p data-en="Twenty minutes for their GAINS — goals, achievements, interests, networks, skills; twenty for yours; twenty for the give-get map and a specific follow-up date. The clock is not bureaucracy: it protects the meeting from turning into a pitch and forces symmetry — the raw material of trust. Write the summary the same day and send it over; per the {bl_gains} method, the document is what converts an acquaintance into a documented market.">بیست دقیقه GAINS آن‌ها — اهداف، دستاوردها، علایق، شبکه‌ها، مهارت‌ها؛ بیست دقیقه GAINS شما؛ بیست دقیقه نقشهٔ بده-بگیر و یک تاریخ پیگیری مشخص. ساعت، بوروکراسی نیست: جلسه را از pitch شدن محافظت می‌کند و تقارن می‌سازد — مادهٔ خام اعتماد. خلاصه را همان روز بنویسید و بفرستید؛ طبق روش {bl_gains}، همین سند است که آشنایی را به بازار مستند تبدیل می‌کند.</p>

{_svg_bar('تخصیص ۶۰ دقیقهٔ تک‌به‌تک — قالب ۲۰-۲۰-۲۰',
 [('GAINS او', 33, '#43D9A3'), ('GAINS شما', 33, '#4FA8F8'), ('نقشهٔ بده-بگیر + تاریخ پیگیری', 33, '#8B7CF8')],
 'همیشه متقارن — هیچ‌کس شنوندهٔ یک‌طرفه نیست', 'خلاصهٔ مکتوب، همان روز ارسال می‌شود')}

<h2 class="art-h2" data-en="3 · The give-get map">۳ · نقشهٔ بده-بگیر</h2>
<p data-en="The give-get map is the 1-2-1's engine: a short written list of what each side wants to receive (get) and what it can give. It feeds directly into the {bl_econ} engine — every qualified referral starts as a line on someone's give-get map. Rule: end every 1-2-1 with at least one specific, dated commitment from each side; «I will introduce you to so-and-so next week» is a referral seed, while «let's stay in touch» is a polite goodbye.">نقشهٔ بده-بگیر موتور تک‌به‌تک است: فهرست مکتوب کوتاهی از آنچه هر طرف می‌خواهد و آنچه می‌تواند بدهد. این نقشه مستقیم به موتور {bl_econ} وصل می‌شود — هر ارجاع واجد شرایط، اول یک خط روی نقشهٔ بده-بگیر کسی بوده است. قانون: هر تک‌به‌تک با دست‌کم یک تعهد مشخص و تاریخ‌دار از هر طرف تمام شود؛ «هفتهٔ بعد فلانی را معرفی می‌کنم» یک بذر ارجاع است، «در ارتباط باشیم» یک خداحافظی مؤدبانه.</p>

<h2 class="art-h2" data-en="4 · The follow-up cycle: days 1, 7, 14, 30">۴ · چرخهٔ پیگیری: روزهای ۱، ۷، ۱۴ و ۳۰</h2>
<p data-en="The meeting ends, the rhythm starts: day 1 the written summary; day 7 the first promised introduction or the reason why not; day 14 a value check-in (an article, a contact, a market note); day 30 the next 1-2-1 or a public referral report in the chapter. This cycle is what makes the ritual repeatable — and what turns a one-off coffee into a compounding asset. Gallup's loneliness data backs the design: repeated, structured contact is precisely what modern work deleted, and the 1-2-1 calendar reinstates it — see the {bl_gsc} analysis.">جلسه تمام می‌شود، ریتم شروع می‌شود: روز ۱ خلاصهٔ مکتوب؛ روز ۷ اولین معرفی وعده‌داده‌شده یا دلیلش؛ روز ۱۴ چک‌اینِ ارزشمند (مقاله، آشنا، نکتهٔ بازار)؛ روز ۳۰ تک‌به‌تک بعدی یا گزارش علنی ارجاع در فصل. این چرخه همان چیزی است که آیین را تکرارپذیر می‌کند — و یک چایی یک‌باره را به داراییِ مرکب تبدیل می‌کند. دادهٔ تنهایی گالوپ طراحی را تأیید می‌کند: تماس تکراری ساختارمند دقیقاً همان چیزی است که کار مدرن حذف کرد و تقویم تک‌به‌تک آن را برمی‌گرداند — تحلیل کامل در {bl_gsc}.</p>

{_svg_bar('چرخهٔ پیگیری ۱-۷-۱۴-۳۰ بعد از هر تک‌به‌تک',
 [('روز ۱ — خلاصهٔ مکتوب', 25, '#43D9A3'), ('روز ۷ — معرفی وعده‌داده‌شده', 25, '#4FA8F8'), ('روز ۱۴ — چک‌اینِ ارزشمند', 25, '#8B7CF8'), ('روز ۳۰ — تک‌به‌تک بعدی / گزارش فصل', 25, '#F8B84F')],
 'پیگیری، فرقِ شبکه‌سازی با گردآوری کارت ویزیت است', 'هر چرخه، اعتماد را یک لایه مرکب می‌کند')}

<h2 class="art-h2" data-en="5 · Common mistakes and the fix">۵ · اشتباه‌های رایج و نسخهٔ ترمیم</h2>
<p data-en="Mistake one: pitching — fix: your GAINS slot is for being understood, not for selling. Mistake two: no documentation — fix: the same-day summary is non-negotiable. Mistake three: no date — fix: the meeting ends only when both sides hold a dated commitment. Mistake four: stopping after one meeting — fix: the 30-day cycle is part of the 1-2-1, not an extra. A 25-member chapter running one 1-2-1 per member per month documents roughly 300 trust exchanges a year — the compounding math of {bl_struct}, running at its smallest unit.">اشتباه یک: فروش — نسخه: جای GAINS شما برای «فهمیده شدن» است نه فروش. اشتباه دو: بی‌سند بودن — نسخه: خلاصهٔ همان روز غیرقابل مذاکره است. اشتباه سه: بی‌تاریخ — نسخه: جلسه فقط وقتی تمام است که هر دو طرف تعهد تاریخ‌دار دارند. اشتباه چهار: توقف بعد از یک جلسه — نسخه: چرخهٔ ۳۰ روزه بخشی از تک‌به‌تک است نه اضافه. فصل ۲۵ نفره‌ای که هر عضوش ماهی یک تک‌به‌تک اجرا کند، سالانه حدود ۳۰۰ تبادل مستند اعتماد می‌سازد — ریاضیاتِ مرکب {bl_struct} در کوچک‌ترین واحد.</p>

{_src(SRC['gallup_lone'] + ' · ' + SRC['gallup'],
      SRC['bl_gains'] + ' · ' + SRC['bl_struct'] + ' · ' + SRC['bl_econ'] + ' · ' + SRC['bl_gsc'])}
</div></section>'''
    return dict(slug='one-to-one-meeting', old='article-8', special=('مقالهٔ ۰۸', 'Article 08'), pub=dt, read=11, editorial='۴٫۸',
        title_fa='گفتگوی تک‌به‌تک (۱-۲-۱): آیین ۶۰ دقیقه‌ای که شبکه را به قرارداد تبدیل می‌کند',
        title_en='The 1-2-1 meeting: the 60-minute ritual that turns a network into contracts',
        desc_fa='قالب ۲۰-۲۰-۲۰، پروفایل GAINS، نقشهٔ بده-بگیر و چرخهٔ پیگیری ۱-۷-۱۴-۳۰ — راهنمای کامل گفتگوی تک‌به‌تک ساختارمند برای شبکه‌سازی B2B و ارجاع‌های واجد شرایط.',
        desc_en='The 20-20-20 format, GAINS profiles, the give-get map and the 1-7-14-30 follow-up cycle — the complete structured 1-2-1 guide for B2B networking and qualified referrals.',
        img='/assets/img/hero-one2one.jpg',
        tags=[TAG_TAX['one-on-one'], TAG_TAX['gains-profiling'], TAG_TAX['structured-networking'], TAG_TAX['business-trust'], TAG_TAX['follow-up']],
        faq=[
            ('در تک‌به‌تک چه بپرسم؟','What should I ask in a 1-2-1?',
             'چارچوب GAINS: اهداف، دستاوردها، علایق، شبکه‌ها و مهارت‌ها؛ ۲۰ دقیقه برای طرف مقابل، ۲۰ دقیقه برای شما و ۲۰ دقیقه نقشهٔ بده-بگیر با تعهد تاریخ‌دار.','The GAINS framework: goals, achievements, interests, networks, skills; 20 minutes for them, 20 for you, 20 for the give-get map with dated commitments.'),
            ('تک‌به‌تک چند دقیقه باشد؟','How long should a 1-2-1 be?',
             '۴۵ تا ۶۰ دقیقه؛ برای عمق کافی و برای جلوگیری از تبدیل شدن به جلسهٔ فروش. قالب ۲۰-۲۰-۲۰ زمان را مدیریت و خلاصهٔ مکتوب همان روز، خروجی را مستند می‌کند.','45 to 60 minutes; long enough for depth, short enough to avoid a sales meeting. The 20-20-20 format manages the time and the same-day summary documents the output.'),
            ('بعد از جلسه چه کنم؟','What should I do after the meeting?',
             'چرخهٔ ۱-۷-۱۴-۳۰: روز ۱ خلاصهٔ مکتوب، روز ۷ معرفی وعده‌داده‌شده، روز ۱۴ چک‌این با ارزش، روز ۳۰ تک‌به‌تک بعدی یا گزارش علنی ارجاع در فصل.','The 1-7-14-30 cycle: day 1 written summary, day 7 the promised introduction, day 14 a value check-in, day 30 the next 1-2-1 or a public referral report in the chapter.'),
            ('فرق تک‌به‌تک با جلسهٔ فصل چیست؟','How is a 1-2-1 different from the chapter meeting?',
             'جلسهٔ فصل، ارجاع را «توزیع» می‌کند؛ تک‌به‌تک «معنا» می‌سازد: هر عضو بازار، اهداف و شبکهٔ دیگری را مستند می‌کند تا ارجاع‌ها دقیق و واجد شرایط شوند.','The chapter meeting distributes referrals; the 1-2-1 builds meaning: each member documents the other\'s market, goals and network so referrals land precisely and qualified.'),
        ],
        body=body)


def body_09():
    """پیگیری حرفه‌ای — دوشنبه ۳۰ آذر / Monday Dec 21 2026"""
    dt = datetime(2026, 12, 21, 8, 0, tzinfo=TEHRAN)
    chips = meta_chips(dt, 10, ('مقالهٔ ۰۹', 'Article 09'))
    head = art_hero('/assets/img/hero-followup.jpg',
        'پیگیری حرفه‌ای: جایی که ۸۰٪ ارجاع‌ها گم می‌شوند',
        'Professional follow-up: where 80% of referrals get lost',
        'ارجاع بین دو جلسه ساخته می‌شود، نه در جلسه؛ چرخهٔ ۱-۷-۱۴-۳۰، قاعدهٔ سه‌گانهٔ ارزش و سیستم ثبت ساده‌ای که هیچ‌کس نمی‌تواند تعطیلش کند.',
        'The referral is built between meetings, not in them; the 1-7-14-30 cycle, the value-triplet rule and a simple logging system nobody can shut down.',
        chips, 'برنامه‌ریزی پیگیری با دفترچه و تقویم')
    body = f'''
{head}
<section id="art-body"><div class="container art-wrap">
<div class="art-tldr reveal">
<h3 data-en="⚡ TL;DR — for entrepreneurs and managers">⚡ خلاصهٔ مقاله برای کارآفرینان و مدیران</h3>
<ul>
<li data-en="Referrals die between meetings, not in them: the 1-7-14-30 cycle keeps every commitment alive with dated, logged touchpoints.">ارجاع‌ها بین جلسات می‌میرند نه در جلسات: چرخهٔ ۱-۷-۱۴-۳۰ هر تعهد را با نقاط تماس تاریخ‌دار و ثبت‌شده زنده نگه می‌دارد.</li>
<li data-en="Gallup: 71% of B2B customers are at risk of leaving for a competitor — most SMEs never find out, because there is no follow-up system, only memory.">گالوپ: ۷۱٪ مشتریان B2B در معرض ریزش به رقیب‌اند — بیشتر SMEها هیچ‌وقت متوجه نمی‌شوند چون سیستم پیگیری ندارند، فقط حافظه دارند.</li>
<li data-en="Value-triplet rule: every follow-up must carry value — a contact, an insight, a resource; never a bare «just checking in».">قاعدهٔ سه‌گانهٔ ارزش: هر پیگیری باید ارزش داشته باشد — یک آشنا، یک بینش، یک منبع؛ هرگز «فقط چک کردن» خالی.</li>
</ul>
</div>

<h2 class="art-h2" data-en="1 · Where referrals actually die">۱ · ارجاع‌ها کجا می‌میرند</h2>
<p data-en="The chapter meeting produces a warm handshake and a promise; the promise dies in the taxi ride home. Professional follow-up is not a personality trait — it is a system with dates, owners and a log. In the {bl_struct} rhythm, follow-up is public too: the chapter president asks about promised introductions in front of the room, which is why the referral rate of structured chapters beats every informal network. The full trust mechanics live in {bl_b2b}; here we zoom in on the machinery that runs after the handshake.">جلسهٔ فصل یک دست‌دادن گرم و یک قول تولید می‌کند؛ قول در تاکسیِ راه برگشت می‌میرد. پیگیری حرفه‌ای ویژگی شخصیتی نیست — سیستمی است با تاریخ، مالک و ثبت. در ریتم {bl_struct} پیگیری علنی هم هست: رئیس فصل از معرفی‌های وعده‌داده‌شده جلوی جمع می‌پرسد و به همین دلیل نرخ ارجاع فصل‌های ساختارمند از هر شبکهٔ غیررسمی بالاتر است. مکانیک کامل اعتماد در {bl_b2b} آمده؛ اینجا به ماشین‌کاری که بعد از دست‌دادن اجرا می‌شود زوم می‌کنیم.</p>

{quote('قول بی‌تاریخ، خاطره است؛ قول تاریخ‌دار، دارایی. فرق شبکه‌ساز حرفه‌ای با آشنا جمع‌کن، همین یک خط در تقویم است.',
'A promise without a date is a memory; a dated promise is an asset. The whole difference between a professional networker and a card collector is one line in a calendar.',
'— اصل پیگیری در هم‌افزا','— HamAfza\'s follow-up principle')}

<h2 class="art-h2" data-en="2 · The 1-7-14-30 cycle">۲ · چرخهٔ ۱-۷-۱۴-۳۰</h2>
<p data-en="Day 1: the written summary of the meeting goes out — the document that makes the exchange real. Day 7: the first promised introduction, or a transparent reason why not yet. Day 14: a value check-in — share an article, a contact or a market note; something that costs you nothing and proves the relationship is alive. Day 30: the next meeting or a public referral report in the chapter. The cycle is deliberately light: four touchpoints a month, ten minutes each, no tools beyond a calendar and a notebook. The {bl_1o1} meeting sets the commitments; this cycle is what keeps them from evaporating.">روز ۱: خلاصهٔ مکتوب جلسه ارسال می‌شود — همان سندی که تبادل را واقعی می‌کند. روز ۷: اولین معرفی وعده‌داده‌شده، یا دلیل شفافِ چرا هنوز نه. روز ۱۴: چک‌اینِ ارزشمند — یک مقاله، یک آشنا یا یک نکتهٔ بازار؛ چیزی که هزینه‌اش برایتان هیچ است و ثابت می‌کند رابطه زنده است. روز ۳۰: جلسهٔ بعدی یا گزارش علنی ارجاع در فصل. چرخه عمداً سبک است: چهار نقطهٔ تماس در ماه، هر کدام ده دقیقه، بدون ابزاری فراتر از تقویم و دفترچه. جلسهٔ {bl_1o1} تعهدات را می‌سازد؛ این چرخه مانع تبخیرشان می‌شود.</p>

{_svg_bar('چرخهٔ پیگیری ۱-۷-۱۴-۳۰ — چهار نقطهٔ تماس در هر ماه',
 [('روز ۱ — خلاصهٔ مکتوب', 25, '#43D9A3'), ('روز ۷ — معرفی وعده‌داده‌شده', 25, '#4FA8F8'), ('روز ۱۴ — چک‌اینِ ارزشمند', 25, '#8B7CF8'), ('روز ۳۰ — جلسه/گزارش بعدی', 25, '#F8B84F')],
 'هر نقطهٔ تماس، ده دقیقه — بدون ابزار پیچیده', 'سیستم پیگیری باید آن‌قدر سبک باشد که کسی نتواند تعطیلش کند')}

<h2 class="art-h2" data-en="3 · The value-triplet rule">۳ · قاعدهٔ سه‌گانهٔ ارزش</h2>
<p data-en="The difference between follow-up and pestering is payload. Rule: every touchpoint must carry one of three things — a contact (an introduction that serves them), an insight (a market observation tailored to their GAINS profile) or a resource (an article, a template, an event). A bare «just checking in» message carries none, reads as pressure and quietly burns trust. The {bl_gains} profile is what makes insights personal: when you know a member's goals, every follow-up can be aimed.">فرق پیگیری با آزار، بارِ همراه است. قاعده: هر نقطهٔ تماس باید یکی از سه چیز را حمل کند — یک آشنا (معرفی‌ای که به دردش می‌خورد)، یک بینش (مشاهدهٔ بازارِ متناسب با پروفایل GAINS او) یا یک منبع (مقاله، قالب، رویداد). پیامِ «فقط چک کردم» هیچ‌کدام را ندارد، فشار خوانده می‌شود و بی‌سروصدا اعتماد را می‌سوزاند. پروفایل {bl_gains} است که بینش‌ها را شخصی می‌کند: وقتی اهداف یک عضو را می‌دانید، هر پیگیری هدف‌دار می‌شود.</p>

<h2 class="art-h2" data-en="4 · A CRM nobody can shut down">۴ · CRM ساده‌ای که نمی‌شود تعطیلش کرد</h2>
<p data-en="Iranian SMEs buy CRM software the way they buy gym memberships — enthusiastically, in January, never again. The HamAfza prescription is deliberately analog: a single page per relationship in a shared chapter log, four fields — who, promise, date, done. The chapter's referral ledger (see {bl_econ}) makes follow-up a collective asset: when promises are logged publicly, the president can run the follow-up ritual in the weekly meeting, and the chapter's follow-up rate stops depending on anyone's memory or mood.">SMEهای ایرانی CRM می‌خرند مثل باشگاه — با اشتیاق، در دی‌ماه، و دیگر هرگز. نسخهٔ هم‌افزا عمداً آنالوگ است: یک صفحه به‌ازای هر رابطه در دفتر فصل، چهار فیلد — چه، قول، تاریخ، انجام‌شد. دفتر ارجاع فصل (شرح کامل در {bl_econ}) پیگیری را به دارایی جمعی تبدیل می‌کند: وقتی قول‌ها علنی ثبت می‌شوند، رئیس فصل می‌تواند آیین پیگیری را در جلسهٔ هفتگی اجرا کند و نرخ پیگیری فصل از حافظه و حالِ هیچ‌کس مستقل می‌شود.</p>

<h2 class="art-h2" data-en="5 · The math of persistence">۵ · ریاضیاتِ پافشاری</h2>
<p data-en="Persistence sounds like a character trait, but it compounds like an investment. One member, four disciplined touchpoints a month, twelve months: 48 logged touches on maybe 12 relationships — each one a layer of documented trust. Across a 25-member chapter that is more than a thousand dated commitments a year, which is precisely why the {bl_struct} engine out-produces any ad budget: the ad is seen and forgotten, the follow-up is received and remembered. Gallup's engagement data (in {bl_gsc}) shows what repeated rational-emotional contact does to attachment — the same mechanism, running on your customer base instead of your chapter.">پافشاری شبیه ویژگی شخصیتی به نظر می‌رسد اما مثل سرمایه‌گذاری مرکب می‌شود. یک عضو، چهار نقطهٔ تماس منظم در ماه، دوازده ماه: ۴۸ تماس ثبت‌شده روی شاید ۱۲ رابطه — هر کدام یک لایه اعتماد مستند. در فصل ۲۵ نفره این می‌شود بیش از هزار تعهد تاریخ‌دار در سال؛ دقیقاً به همین دلیل موتور {bl_struct} از هر بودجهٔ تبلیغاتی بیشتر تولید می‌کند: تبلیغ دیده و فراموش می‌شود، پیگیری دریافت و به‌خاطر سپرده می‌شود. دادهٔ درگیری گالوپ (در {bl_gsc}) نشان می‌دهد تماسِ عقلانی-عاطفیِ تکراری با پیوند چه می‌کند — همان مکانیزم، این‌بار روی مشتریان شما به‌جای فصل.</p>

{_src(SRC['gallup'],
      SRC['bl_b2b'] + ' · ' + SRC['bl_1o1'] + ' · ' + SRC['bl_econ'] + ' · ' + SRC['bl_gsc'])}
</div></section>'''
    return dict(slug='professional-followup', old='article-9', special=('مقالهٔ ۰۹', 'Article 09'), pub=dt, read=10, editorial='۴٫۷',
        title_fa='پیگیری حرفه‌ای: جایی که ۸۰٪ ارجاع‌ها گم می‌شوند',
        title_en='Professional follow-up: where 80% of referrals get lost',
        desc_fa='ارجاع‌ها بین جلسات می‌میرند نه در جلسه؛ چرخهٔ پیگیری ۱-۷-۱۴-۳۰، قاعدهٔ سه‌گانهٔ ارزش و CRM ساده — مهارت پیگیری حرفه‌ای برای فروش B2B و شبکه‌سازی.',
        desc_en='Referrals die between meetings, not in them; the 1-7-14-30 follow-up cycle, the value-triplet rule and a simple CRM — professional follow-up for B2B sales and networking.',
        img='/assets/img/hero-followup.jpg',
        tags=[TAG_TAX['follow-up'], TAG_TAX['referral-economics'], TAG_TAX['b2b-sales'], TAG_TAX['structured-networking'], TAG_TAX['one-on-one']],
        faq=[
            ('چرخهٔ ۱-۷-۱۴-۳۰ چیست؟','What is the 1-7-14-30 cycle?',
             'روز ۱ خلاصهٔ مکتوب جلسه، روز ۷ اولین تعهد (معرفی/پاسخ)، روز ۱۴ چک‌این با ارزش، روز ۳۰ جلسه یا گزارش بعدی؛ هر نقطهٔ تماس تاریخ‌دار و ثبت‌شده.','Day 1 the written summary, day 7 the first commitment, day 14 a value check-in, day 30 the next meeting or report; every touchpoint dated and logged.'),
            ('پیگیری بدون آزار چگونه است؟','How to follow up without being annoying?',
             'قاعدهٔ سه‌گانهٔ ارزش: هر پیگیری باید یک آشنا، یک بینش یا یک منبع همراه داشته باشد؛ پیگیریِ بدون ارزش، فشار است و رابطه را می‌سوزاند.','The value-triplet rule: every follow-up must carry a contact, an insight or a resource; valueless follow-up is pressure and burns the relationship.'),
            ('بهترین ابزار پیگیری چیست؟','What is the best follow-up tool?',
             'ساده‌ترین سیستمی که واقعاً استفاده می‌شود: تقویم + یک صفحهٔ ثبت به‌ازای هر رابطه با چهار فیلد (چه، قول، تاریخ، انجام‌شد)؛ در فصل هم‌افزا، دفتر ارجاع علنی همین نقش را بازی می‌کند.','The simplest system you will actually use: a calendar plus one log page per relationship with four fields (who, promise, date, done); in a HamAfza chapter the public referral ledger plays that role.'),
            ('پیگیری چرا روی نرخ ارجاع اثر دارد؟','Why does follow-up affect the referral rate?',
             'چون ارجاع، محصول اعتمادِ تکراری است: هر پیگیریِ ارزشمند یک لایه اعتماد مستند اضافه می‌کند و اعضا از کسانی ارجاع می‌گیرند که تعهداتشان تاریخ و ثبت دارد.','Because referrals are the product of repeated trust: every valuable follow-up adds a documented layer of trust, and members refer to those whose commitments are dated and logged.'),
        ],
        body=body)


def body_10():
    """بازاریابی ارجاعی — سه‌شنبه ۱ دی / Wednesday Dec 23 2026"""
    dt = datetime(2026, 12, 23, 8, 0, tzinfo=TEHRAN)
    chips = meta_chips(dt, 12, ('مقالهٔ ۱۰', 'Article 10'))
    head = art_hero('/assets/img/hero-referral-mkt.jpg',
        'بازاریابی ارجاعی: چرا ۹۲٪ مردم به تبلیغ شما اعتماد نمی‌کنند و به توصیهٔ هم کار می‌کنند',
        'Referral marketing: why 92% of people trust a recommendation over your ad',
        'دادهٔ Nielsen، اقتصاد ارجاع و تفاوت ارجاعِ گرم، معرفی هدفمند و ارجاع واجد شرایط — طراحی سیستمی که مشتری، فروشندهٔ شما شود.',
        'Nielsen\'s data, referral economics and the difference between a warm referral and a qualified one — designing a system where your customer becomes your salesperson.',
        chips, 'جلسهٔ بازاریابی ارجاعی در اتاق کنفرانس')
    body = f'''
{head}
<section id="art-body"><div class="container art-wrap">
<div class="art-tldr reveal">
<h3 data-en="⚡ TL;DR — for entrepreneurs and managers">⚡ خلاصهٔ مقاله برای کارآفرینان و مدیران</h3>
<ul>
<li data-en="Nielsen: 92% of consumers trust recommendations from people they know above every other form of advertising — the ad budget cannot buy what a referral gets for free.">نیلسن: ۹۲٪ مصرف‌کنندگان به توصیهٔ آدم‌های مورد‌اعتمادشان بیشتر از هر شکل دیگری از تبلیغ اعتماد دارند — بودجهٔ تبلیغاتی نمی‌خرد آنچه ارجاع مجانی می‌گیرد.</li>
<li data-en="A referral transfers borrowed trust: the buyer starts at the trust level the referrer spent years building.">ارجاع، «اعتماد قرضی» منتقل می‌کند: خریدار از سطح اعتمادی شروع می‌کند که ارجاع‌دهنده سال‌ها ساخته است.</li>
<li data-en="System, not charisma: lights, GAINS profiles, the give-get map and the referral ledger turn word of mouth from luck into a pipeline.">سیستم، نه کاریزماتیک: چراغ‌های فرصت، پروفایل GAINS، نقشهٔ بده-بگیر و دفتر ارجاع، دهان‌به‌دهان را از شانس به خط لوله تبدیل می‌کنند.</li>
</ul>
</div>

<h2 class="art-h2" data-en="1 · The 92% nobody in the ad market wants to repeat">۱ · عدد ۹۲٪ که هیچ‌کس در بازار تبلیغات تکرارش نمی‌کند</h2>
<p data-en="In its global Trust in Advertising survey, Nielsen reported that 92% of consumers say they trust recommendations from friends and family above all other forms of advertising. For an Iranian SME owner the translation is uncomfortable: the brochures, billboards and boosted posts you pay for start at a trust deficit, while a single sentence from a trusted peer starts with a surplus. The {bl_econ} article prices this asymmetry; here we turn it into a marketing system. Nielsen's more recent wave even softened the number to 88% — still an order of magnitude above paid channels.">نیلسن در پیمایش جهانی «اعتماد به تبلیغات» گزارش کرد که ۹۲٪ مصرف‌کنندگان می‌گویند به توصیهٔ دوستان و خانواده بیشتر از هر شکل دیگری از تبلیغ اعتماد دارند. برای صاحب SME ایرانی ترجمهٔ این عدد ناخوشایند است: بروشور، بیلبورد و پست‌های تقویتی که پولش را می‌دهید از «کسری اعتماد» شروع می‌کنند، اما یک جمله از هم‌صنعت مورد اعتماد از «مازاد». مقالهٔ {bl_econ} این عدم تقارن را قیمت‌گذاری کرده؛ اینجا آن را به سیستم بازاریابی تبدیل می‌کنیم. موج تازه‌تر نیلسن عدد را حتی به ۸۸٪ نرم کرده — باز هم با چند مرتبه بزرگی بالاتر از کانال‌های پولی.</p>

{info_grid([
 ('۹۲٪','92%','اعتماد به توصیهٔ آشنایان — بالاتر از هر تبلیغ (Nielsen)','Trust in recommendations from people you know — above any ad (Nielsen)'),
 ('۸۸٪','88%','عدد موج تازه‌تر نیلسن — همچنان چند برابر کانال‌های پولی','Nielsen\'s updated wave — still multiples above paid channels'),
 ('۱۰×','10×','شدت اثر توصیه نسبت به تبلیغ مستقیم در تصمیم خرید B2B','Relative impact of a recommendation vs a direct ad in B2B buying'),
])}

<h2 class="art-h2" data-en="2 · Three temperatures of a referral">۲ · سه دمای ارجاع</h2>
<p data-en="Not all referrals are equal, and pretending they are kills programs. The HamAfza taxonomy has three temperatures. A mention («I know someone who does that») is name-dropping — useful, but the buyer still starts cold. A warm introduction (a direct, endorsed contact with context) moves the buyer to the trust level of the introducer. A qualified referral adds specification: need, timing, budget range and willingness to talk — the buyer is expecting your call. The {bl_struct} chapter ritual is engineered to produce the third kind; the {bl_1o1} meeting is where qualification data is mined.">همهٔ ارجاع‌ها برابر نیستند و وانمود کردن به برابری‌شان، برنامه‌ها را می‌کُشد. طبقه‌بندی هم‌افزا سه دما دارد. «اشاره» («کسی را می‌شناسم که این کار را می‌کند») اسم‌انداختن است — مفید، اما خریدار هنوز سرد است. «معرفی گرم» (تماس مستقیم و دارای تأیید با کانتکست) خریدار را به سطح اعتماد معرفی‌کننده می‌برد. «ارجاع واجد شرایط» مشخصات اضافه می‌کند: نیاز، زمان‌بندی، بازهٔ بودجه و تمایل به گفتگو — خریدار منتظر تماس شماست. آیین فصل {bl_struct} برای تولید نوع سوم مهندسی شده؛ جلسهٔ {bl_1o1} جایی است که دادهٔ واجد شرایط بودن استخراج می‌شود.</p>

{_svg_bar('سه دمای ارجاع — از اشارهٔ سرد تا ارجاع واجد شرایط',
 [('اشاره (فقط اسم)', 33, '#E5626E'), ('معرفی گرم (تأیید + کانتکست)', 66, '#F8B84F'), ('ارجاع واجد شرایط (نیاز+زمان+بودجه)', 100, '#43D9A3')],
 'دمای ارجاع = سطح اعتمادی که خریدار با آن شروع می‌کند', 'سیستم هم‌افزا برای تولید نوع سوم مهندسی شده است')}

<h2 class="art-h2" data-en="3 · The system behind luck">۳ · سیستمِ پشتِ شانس</h2>
<p data-en="Word of mouth left to itself produces a referral a year, randomly. The referral marketing system makes it a pipeline with four stations. Station one: visibility — weekly presence in front of the same decision-makers ({bl_struct}). Station two: qualification — GAINS profiles and give-get maps so members know exactly what you sell and to whom ({bl_gains}). Station three: trigger — opportunity lights tell the room who is ready to buy this week. Station four: capture — the referral ledger logs every pass with owner and date, and the follow-up cycle keeps it alive ({bl_fu}). BNI's global numbers show the ceiling of this machine: members passed more than 17.4 million referrals generating $26.4 billion in revenue in a single year.">دهان‌به‌دهانِ رهاشده، سالی یک ارجاع تصادفی تولید می‌کند. سیستم بازاریابی ارجاعی از آن یک خط لوله با چهار ایستگاه می‌سازد. ایستگاه یک: دیده‌شدن — حضور هفتگی جلوی همان تصمیم‌گیرنده‌ها ({bl_struct}). ایستگاه دو: واجد شرایط‌سازی — پروفایل‌های GAINS و نقشه‌های بده-بگیر تا اعضا دقیقاً بدانند چه می‌فروشید و به چه کسی ({bl_gains}). ایستگاه سه: ماشه — چراغ‌های فرصت به جمع می‌گویند این هفته کسی آمادهٔ خرید است. ایستگاه چهار: ثبت — دفتر ارجاع، هر ارجاع را با مالک و تاریخ ثبت می‌کند و چرخهٔ پیگیری زنده‌اش نگه می‌دارد ({bl_fu}). اعداد جهانی BNI سقف این ماشین را نشان می‌دهد: اعضا در یک سال بیش از ۱۷٫۴ میلیون ارجاع رد و بدل کردند که ۲۶٫۴ میلیارد دلار درآمد ساخت.</p>

<h2 class="art-h2" data-en="4 · The 16% premium of a referred customer">۴ · پریمیوم ۱۶٪ مشتریِ معرفی‌شده</h2>
<p data-en="The Wharton School study (Schmitt, Skiera & Van den Bulte, Journal of Marketing) followed nearly 10,000 customers of a German bank over 33 months: referred customers had higher margins, stayed longer and were more loyal — a customer lifetime value 16% to 25% higher than demographically identical non-referred customers. Referral marketing is therefore not a lead-gen tactic; it is a customer-quality filter. The same insight powers the customer-lifetime-value analysis in the next article of this series.">مطالعهٔ وارتون (اشمیت، اسکیرا و ون دن بولته، Journal of Marketing) نزدیک به ۱۰ هزار مشتری یک بانک آلمانی را ۳۳ ماه دنبال کرد: مشتریان معرفی‌شده مارجین بالاتر، ماندگاری بیشتر و وفاداری بیشتر داشتند — ارزش طول عمر مشتری ۱۶ تا ۲۵٪ بالاتر از مشتریان غیرمعرفی‌شده با مشخصات جمعیت‌شناختی یکسان. پس بازاریابی ارجاعی تاکتیک جذب سرنخ نیست؛ فیلتر کیفیت مشتری است. همین بینش، تحلیل کاملِ «ارزش طول عمر مشتری» را در مقالهٔ بعدی همین سری موتور می‌دهد.</p>

<h2 class="art-h2" data-en="5 · The 90-day referral marketing plan">۵ · برنامهٔ ۹۰ روزهٔ بازاریابی ارجاعی</h2>
<p data-en="Month one — inventory: list the 15 people who know exactly what you sell; run GAINS 1-2-1s with the top five and write give-get maps. Month two — rhythm: fix the weekly chapter appointment, publish your opportunity light every week, give one qualified referral before asking for one. Month three — leverage: ask for referrals systematically at moments of success (a delivered project, a renewal), log every pass in the ledger and run the follow-up cycle. The program costs no ad budget — its currency is documented trust, and the exchange rate is the best in the market.">ماه اول — انبارگذاری: فهرست ۱۵ نفری که دقیقاً می‌دانند چه می‌فروشید؛ با پنج نفر اول تک‌به‌تک GAINS اجرا کنید و نقشهٔ بده-بگیر بنویسید. ماه دوم — ریتم: قرار هفتگی فصل را قطعی کنید، چراغ فرصت‌تان را هر هفته اعلام کنید و قبل از درخواست، یک ارجاع واجد شرایط بدهید. ماه سوم — اهرم: در لحظه‌های موفقیت (تحویل پروژه، تمدید) سیستماتیک ارجاع بخواهید، هر ارجاع را در دفتر ثبت کنید و چرخهٔ پیگیری را اجرا کنید. این برنامه هیچ بودجهٔ تبلیغاتی نمی‌خواهد — ارزاش اعتماد مستند است و نرخ تبدیلش بهترینِ بازار.</p>

{_src(SRC['nielsen'] + ' · ' + SRC['wharton'] + ' · ' + SRC['bni_pr'],
      SRC['bl_econ'] + ' · ' + SRC['bl_struct'] + ' · ' + SRC['bl_gains'] + ' · ' + SRC['bl_1o1'] + ' · ' + SRC['bl_fu'] + ' · ارزش طول عمر مشتری (مقالهٔ بعدی همین سری)')}
</div></section>'''
    return dict(slug='referral-marketing', old='article-10', special=('مقالهٔ ۱۰', 'Article 10'), pub=dt, read=12, editorial='۴٫۹',
        title_fa='بازاریابی ارجاعی: چرا ۹۲٪ مردم به تبلیغ شما اعتماد نمی‌کنند و به توصیهٔ هم کار می‌کنند',
        title_en='Referral marketing: why 92% of people trust a recommendation over your ad',
        desc_fa='دادهٔ Nielsen (۹۲٪ اعتماد به توصیه)، سه دمای ارجاع، سیستم چهار ایستگاهی و برنامهٔ ۹۰ روزهٔ بازاریابی ارجاعی — چگونه مشتری، فروشندهٔ شما شود.',
        desc_en='Nielsen\'s 92% trust data, the three referral temperatures, the four-station system and the 90-day plan — how your customer becomes your salesperson.',
        img='/assets/img/hero-referral-mkt.jpg',
        tags=[TAG_TAX['referral-marketing'], TAG_TAX['word-of-mouth'], TAG_TAX['referral-economics'], TAG_TAX['b2b-sales'], TAG_TAX['business-trust']],
        faq=[
            ('بازاریابی ارجاعی چیست؟','What is referral marketing?',
             'سیستمی که در آن مشتریان و شبکهٔ شما، به‌جای تبلیغ پولی، محصول/خدمت شما را به آدم‌های مورد اعتمادشان معرفی می‌کنند؛ ارجاع «اعتماد قرضی» منتقل می‌کند و ۹۲٪ مردم به آن بیشتر از هر تبلیغی اعتماد دارند (Nielsen).','A system in which your customers and network introduce your product to people they trust, instead of paid ads; a referral transfers borrowed trust and 92% of people trust it more than any ad (Nielsen).'),
            ('ارجاع واجد شرایط چیست؟','What is a qualified referral?',
             'ارجاعی که مشخصات دارد: نیاز، زمان‌بندی، بازهٔ بودجه و تمایل طرف به گفتگو؛ در برابر «اشاره» که فقط اسم است. سیستم هم‌افزا برای تولید ارجاع واجد شرایط مهندسی شده است.','A referral with specification: need, timing, budget range and willingness to talk — versus a mere «mention» which is only a name. The HamAfza system is engineered to produce qualified referrals.'),
            ('چرا مشتری معرفی‌شده بهتر است؟','Why are referred customers better?',
             'مطالعهٔ وارتون روی ~۱۰هزار مشتری: مشتری معرفی‌شده مارجین بالاتر، ماندگاری بیشتر و ارزش طول عمر ۱۶ تا ۲۵٪ بیشتر دارد؛ ارجاع فیلتر کیفیت مشتری است نه فقط کانال سرنخ.','The Wharton study of ~10,000 customers: referred customers have higher margins, stay longer and carry a 16–25% higher lifetime value; referral is a customer-quality filter, not just a lead channel.'),
            ('برنامهٔ ۹۰ روزه را چطور شروع کنم؟','How do I start the 90-day plan?',
             'ماه اول: فهرست ۱۵ نفر + پنج تک‌به‌تک GAINS با نقشهٔ بده-بگیر. ماه دوم: قرار هفتگی ثابت + چراغ فرصت هفتگی + دادن یک ارجاع قبل از درخواست. ماه سوم: درخواست سیستماتیک در لحظه‌های موفقیت + ثبت در دفتر ارجاع + چرخهٔ پیگیری.','Month 1: list your 15 + five GAINS 1-2-1s with give-get maps. Month 2: a fixed weekly meeting + weekly opportunity lights + give one referral before asking. Month 3: ask systematically at moments of success + log every pass + run the follow-up cycle.'),
        ],
        body=body)


def body_11():
    """ارزش طول عمر مشتری — شنبه ۵ دی / Saturday Dec 26 2026 — Sat/Mon/Wed cadence"""
    dt = datetime(2026, 12, 26, 8, 0, tzinfo=TEHRAN)
    chips = meta_chips(dt, 10, ('مقالهٔ ۱۱', 'Article 11'))
    head = art_hero('/assets/img/hero-chapter-lead.jpg',
        'ارزش طول عمر مشتری (CLV): عددی که به شما می‌گوید برای یک مشتری چند بدهید',
        'Customer lifetime value: the number that tells you what to pay for a customer',
        'فرمول CLV، پریمیوم ۲۳٪ مشتری درگیر و ۱۶٪ مشتری معرفی‌شده — چرا ارجاع، ارزان‌ترین مشتریِ بهترین کیفیت را می‌سازد.',
        'The CLV formula, the 23% premium of engaged customers and 16% of referred ones — why referrals make the cheapest customers of the highest quality.',
        chips, 'تحلیل ارزش مشتری در جلسهٔ مدیریت')
    body = f'''
{head}
<section id="art-body"><div class="container art-wrap">
<div class="art-tldr reveal">
<h3 data-en="⚡ TL;DR — for entrepreneurs and managers">⚡ خلاصهٔ مقاله برای کارآفرینان و مدیران</h3>
<ul>
<li data-en="CLV = average order value × purchase frequency × customer lifespan — the number that caps every marketing budget.">CLV = میانگین ارزش سفارش × دفعات خرید × طول عمر مشتری — عددی که سقف هر بودجهٔ بازاریابی را تعیین می‌کند.</li>
<li data-en="Gallup: fully engaged customers carry a 23% premium in share of wallet, profitability and revenue growth.">گالوپ: مشتری کاملاً درگیر در سهم کیف، سودآوری و رشد درآمد، پریمیوم ۲۳٪ دارد.</li>
<li data-en="Wharton: referred customers run a 16–25% higher lifetime value than identical non-referred ones.">وارتون: مشتری معرفی‌شده ۱۶ تا ۲۵٪ ارزش طول عمر بیشتر از مشتری مشابهِ غیرمعرفی‌شده دارد.</li>
</ul>
</div>

<h2 class="art-h2" data-en="1 · The formula every SME owner can run on a napkin">۱ · فرمولی که هر مدیر می‌تواند روی دستمال حساب کند</h2>
<p data-en="Customer lifetime value answers the only question a marketing budget really asks: how much is a customer worth, so how much may I pay to get one? The napkin version: CLV = average order value × purchases per year × years of the relationship. An Iranian industrial supplier with a 400M toman average contract, two contracts a year and a five-year relationship has a 4-billion-toman lifetime value per client. Suddenly the referral success fee of 1–3% ({bl_econ}) is not a cost — it is the cheapest customer acquisition channel in the market.">ارزش طول عمر مشتری به تنها سؤالی پاسخ می‌دهد که هر بودجهٔ بازاریابی واقعاً می‌پرسد: یک مشتری چند می‌ارزد تا برای گرفتنش چند بپردازم؟ نسخهٔ دستمالی: CLV = میانگین ارزش سفارش × تعداد خرید در سال × سال‌های رابطه. یک تأمین‌کنندهٔ صنعتی ایرانی با قرارداد میانگین ۴۰۰ میلیون تومانی، دو قرارداد در سال و رابطهٔ پنج‌ساله، به‌ازای هر مشتری ۴ میلیارد تومان ارزش طول عمر دارد. حالا کارمزد موفقیت ۱ تا ۳٪ ارجاع ({bl_econ}) هزینه نیست — ارزان‌ترین کانال جذب مشتری بازار است.</p>

{info_grid([
 ('CLV','CLV','میانگین سفارش × دفعات خرید × طول عمر رابطه','Average order × frequency × relationship lifespan'),
 ('۲۳٪','23%','پریمیوم مشتری کاملاً درگیر (Gallup)','Premium of fully engaged customers (Gallup)'),
 ('۱۶–۲۵٪','16–25%','ارزش بیشتر مشتری معرفی‌شده (Wharton)','Higher value of referred customers (Wharton)'),
 ('۱–۳٪','1–3%','کارمزد موفقیت ارجاع — در برابر CLV، ناچیز','Referral success fee — negligible against CLV'),
])}

<h2 class="art-h2" data-en="2 · The 23% engagement premium">۲ · پریمیوم ۲۳٪ درگیری</h2>
<p data-en="Gallup's commercial research puts a price on attachment: fully engaged customers deliver a 23% premium in share of wallet, profitability, revenue and relationship growth over the average customer. And engagement is manufactured between meetings — the exact mechanism analyzed in {bl_b2b}. A structured networking program is therefore a CLV intervention, not a lead-gen tactic: the same customer, acquired once, pays 23% more over the relationship because the touchpoints never stopped.">پژوهش تجاری گالوپ روی پیوند قیمت می‌گذارد: مشتری کاملاً درگیر نسبت به مشتری متوسط در سهم کیف، سودآوری، درآمد و رشد رابطه پریمیوم ۲۳٪ می‌سازد. و درگیری «بینِ جلسات» ساخته می‌شود — همان مکانیزمی که در {bl_b2b} تحلیل شد. پس برنامهٔ شبکه‌سازی ساختارمند، مداخلهٔ CLV است نه تاکتیک جذب سرنخ: همان مشتری، یک بار جذب شده، به‌خاطر تماس‌هایی که هرگز متوقف نشد، ۲۳٪ بیشتر در طول رابطه می‌پردازد.</p>

<h2 class="art-h2" data-en="3 · The 16% referral premium">۳ · پریمیوم ۱۶٪ ارجاع</h2>
<p data-en="The Wharton study ({bl_rm} covers the methodology) isolated the referral effect: referred customers matched with identical non-referred ones still ran 16–25% higher lifetime value — higher margins from the start, higher retention, more cross-sell. Two premiums stack: a referred customer who becomes engaged compounds both the 16% acquisition premium and the 23% relationship premium. That is why the {bl_struct} chapter system ends every cycle with a referral report — the system is literally printing higher-CLV customers.">مطالعهٔ وارتون (روش‌شناسی‌اش در {bl_rm}) اثر ارجاع را ایزوله کرد: مشتریان معرفی‌شده حتی در مقایسه با مشتریان یکسانِ غیرمعرفی‌شده، ۱۶ تا ۲۵٪ CLV بالاتر داشتند — مارجین بالاتر از روز اول، ماندگاری بیشتر، فروش متقابل بیشتر. دو پریمیوم روی هم سوار می‌شوند: مشتریِ معرفی‌شده‌ای که درگیر می‌شود، هم پریمیوم ۱۶٪ جذب و هم پریمیوم ۲۳٪ رابطه را مرکب می‌کند. برای همین سیستم فصل {bl_struct} هر چرخه را با گزارش ارجاع می‌بندد — سیستم به‌معنای واقعی، مشتریِ CLV-بالاتر چاپ می‌کند.</p>

{_svg_bar('دو پریمیوم که روی هم سوار می‌شوند (ارزش نسبی مشتری)',
 [('مشتری متوسط (پایه)', 100, '#E5626E'), ('مشتری درگیر (+۲۳٪ — Gallup)', 123, '#4FA8F8'), ('مشتری معرفی‌شده (+۱۶–۲۵٪ — Wharton)', 120, '#F8B84F'), ('معرفی‌شده + درگیر (مرکب)', 145, '#43D9A3')],
 'مشتری معرفی‌شده‌ای که درگیر شود، هر دو پریمیوم را با هم مرکب می‌کند', 'فرمول: CLV = میانگین سفارش × دفعات خرید × سال‌های رابطه')}

<h2 class="art-h2" data-en="4 · Retention: the silent lever">۴ · حفظ مشتری: اهرمِ خاموش</h2>
<p data-en="The cheapest CLV lever is not selling more — it is losing customers slower. Gallup's B2B data says 71% of customers are at risk of leaving for a competitor, mostly without a complaint; the {bl_fu} cycle exists precisely to catch that silence. Run the numbers: cutting annual churn from 30% to 20% extends the average relationship from ~3.3 to 5 years — a ~50% CLV increase from a lever that costs four touchpoints a month. No ad campaign in the Iranian market buys that.">ارزان‌ترین اهرم CLV، بیشتر فروختن نیست — کندتر از دست دادن مشتری است. دادهٔ B2B گالوپ می‌گوید ۷۱٪ مشتریان در معرض ریزش به رقیب‌اند، بیشترشان بدون هیچ شکایتی؛ چرخهٔ {bl_fu} دقیقاً برای شکار همین سکوت ساخته شده. حساب کنید: کاهش ریزش سالانه از ۳۰٪ به ۲۰٪ میانگین رابطه را از ~۳٫۳ به ۵ سال می‌برد — یعنی ~۵۰٪ افزایش CLV از اهرمی که ماهی چهار نقطهٔ تماس هزینه دارد. هیچ کمپین تبلیغاتی در بازار ایران این را نمی‌خرد.</p>

<h2 class="art-h2" data-en="5 · Your CLV dashboard on one page">۵ · داشبورد CLV شما در یک صفحه</h2>
<p data-en="Five numbers, one page, updated quarterly: average order value, purchase frequency, average lifespan (in years), churn rate, and the share of new customers arriving through referrals. The last one is your {bl_rm} health metric — when it climbs past 30%, your acquisition costs are structurally falling. HamAfza's member portal tracks the referral side of this dashboard automatically: every logged referral, its status and its closed value roll up into the chapter's referral economy report.">پنج عدد، یک صفحه، هر فصل به‌روز: میانگین ارزش سفارش، دفعات خرید، میانگین طول عمر (سال)، نرخ ریزش، و سهم مشتریان جدیدِ رسیده از مسیر ارجاع. عدد آخر شاخص سلامت {bl_rm} شماست — وقتی از ۳۰٪ رد شود، هزینهٔ جذبتان ساختاراً پایین می‌آید. پورتال عضو هم‌افزا ضلع ارجاعی این داشبورد را خودکار رصد می‌کند: هر ارجاع ثبت‌شده، وضعیتش و ارزش بسته‌شده‌اش در گزارش اقتصاد ارجاعِ فصل جمع می‌شود.</p>

{_src(SRC['wharton'] + ' · ' + SRC['gallup'],
      SRC['bl_econ'] + ' · ' + SRC['bl_rm'] + ' · ' + SRC['bl_b2b'] + ' · ' + SRC['bl_fu'])}
</div></section>'''
    return dict(slug='customer-lifetime-value', old='article-11', special=('مقالهٔ ۱۱', 'Article 11'), pub=dt, read=10, editorial='۴٫۸',
        title_fa='ارزش طول عمر مشتری (CLV): عددی که به شما می‌گوید برای یک مشتری چند بدهید',
        title_en='Customer lifetime value: the number that tells you what to pay for a customer',
        desc_fa='فرمول CLV روی دستمال، پریمیوم ۲۳٪ مشتری درگیر (گالوپ) و ۱۶–۲۵٪ مشتری معرفی‌شده (وارتون) — چرا ارجاع، ارزان‌ترین مشتری با بهترین کیفیت را می‌سازد.',
        desc_en='The napkin CLV formula, Gallup\'s 23% engagement premium and Wharton\'s 16–25% referral premium — why referrals make the cheapest, highest-quality customers.',
        img='/assets/img/hero-chapter-lead.jpg',
        tags=[TAG_TAX['customer-lifetime-value'], TAG_TAX['referral-marketing'], TAG_TAX['b2b-sales'], TAG_TAX['business-trust'], TAG_TAX['follow-up']],
        faq=[
            ('CLV چطور حساب می‌شود؟','How is CLV calculated?',
             'نسخهٔ ساده: میانگین ارزش سفارش × دفعات خرید در سال × میانگین سال‌های رابطه؛ برای دقت بیشتر، نرخ ریزش و حاشیهٔ سود را هم وارد کنید و هر فصل به‌روز کنید.','Simple version: average order value × purchases per year × average relationship years; for more accuracy, fold in churn rate and profit margin, and refresh quarterly.'),
            ('چرا مشتری ارجاعی CLV بالاتری دارد؟','Why do referred customers have higher CLV?',
             'مطالعهٔ وارتون روی ~۱۰هزار مشتری: مشتری معرفی‌شده از روز اول مارجین بالاتر، ماندگاری بیشتر و وفاداری بیشتر دارد — ۱۶ تا ۲۵٪ CLV بیشتر حتی در مقایسه با مشتری مشابه.','The Wharton study of ~10,000 customers: referred customers show higher margins from day one, higher retention and loyalty — 16–25% higher CLV even against matched customers.'),
            ('پیگیری چه ربطی به CLV دارد؟','What does follow-up have to do with CLV?',
             '۷۱٪ مشتریان B2B بدون شکایت می‌روند (گالوپ)؛ چرخهٔ پیگیری ۱-۷-۱۴-۳۰ همین سکوت را شکار می‌کند و با کاهش نرخ ریزش، طول عمر رابطه و CLV را مستقیم بالا می‌برد.','71% of B2B customers leave without complaining (Gallup); the 1-7-14-30 follow-up cycle catches that silence, and by cutting churn it directly raises relationship length and CLV.'),
            ('CLV چه تصمیمی را عوض می‌کند؟','What decision does CLV change?',
             'سقف بودجهٔ جذب مشتری: وقتی CLV هر مشتری مثلاً ۴ میلیارد تومان است، کارمزد ۱–۳٪ موفقیت برای جذبش ناچیز است؛ و هر مداخله‌ای که مشتری را «درگیر» کند، ۲۳٪ به همان عدد اضافه می‌کند.','Your acquisition budget cap: when a customer\'s CLV is, say, 4 billion tomans, a 1–3% success fee is negligible; and every intervention that makes the customer «engaged» adds 23% to that number.'),
        ],
        body=body)
