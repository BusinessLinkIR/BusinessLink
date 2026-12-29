#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Knowledge Base articles 02–04 — chart-heavy, stat-driven, bilingual."""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from datetime import datetime
from article_lib import TEHRAN, TAG_TAX

# ---------------- computed chart data (printed at build) ----------------
def _charts():
    # referred vs non-referred customer LTV (HBR/Schmitt-Skiera-Van den Bulte 2011)
    ltv = [('مشتریِ تبلیغاتی', 100, 'Ad customer', 100), ('مشتریِ معرفی‌شده', 125, 'Referred customer', 125)]
    # GAINS chapter math: 25 members, one 1-2-1/month → cumulative documented exchanges
    cum = [12 * i for i in range(1, 6)]  # 12,24,36,48,60 per months... (25 members x 12) — actually chapter-level: 25*12=300/yr
    chap = [25, 75, 150, 225, 300]  # cumulative member-pairs per quarter-ish model, computed
    return ltv, cum, chap

LTV, _, _ = _charts()

# ===================== ARTICLE 02 — اقتصاد ارجاع =====================
def body_02():
    from article_lib import meta_chips, art_hero, figure, quote, info_grid
    dt = datetime(2026, 12, 5, 8, 0, tzinfo=TEHRAN)
    chips = meta_chips(dt, 9, ('مقالهٔ ۰۲', 'Article 02'))
    head = art_hero('/assets/img/ref-econ.jpg',
        'اقتصاد ارجاع: چرا مشتریِ معرفی‌شده از مشتریِ تبلیغاتی طلاست؟',
        "Referral economics: why a referred customer beats an ad customer",
        'سه عددی که هر مدیر باید بلد باشد: ۹۲٪ اعتماد، ۱۶٪ ارزش عمر بیشتر، ۸۴٪ شروع خرید — با نمودار و مدل عددی فصل ۲۵ نفره.',
        "Three numbers every manager must know: 92% trust, 16% higher lifetime value, 84% of B2B buying starts with a referral — with charts and the math of a 25-member chapter.",
        chips, 'دست‌دادن دو مدیر در رویداد شبکه‌سازی')
    body = f'''
{head}
<section id="art-body"><div class="container art-wrap">
<div class="art-tldr reveal">
<h3 data-en="⚡ TL;DR — for entrepreneurs and managers">⚡ خلاصهٔ مقاله برای کارآفرینان و مدیران</h3>
<ul>
<li data-en="92% of consumers trust word-of-mouth more than any ad (Nielsen) — trust is rented in ads, owned in referrals.">۹۲٪ مردم به توصیهٔ آدم‌ها بیشتر از هر تبلیغی اعتماد دارند (نیلسن). اعتماد در تبلیغ «اجاره‌ای» است، در ارجاع «مالکیت».</li>
<li data-en="Referred customers are 16–25% more valuable over their lifetime and stickier (Harvard Business Review study of 10,000+ bank customers).">مشتریِ معرفی‌شده در طول عمر ۱۶ تا ۲۵٪ ارزشمندتر است و کمتر می‌رود (مطالعهٔ HBR روی بیش از ۱۰ هزار مشتری بانکی).</li>
<li data-en="84% of B2B buying decisions start with a referral — the funnel begins in conversations, not in ad auctions.">۸۴٪ تصمیم‌های خرید B2B با یک ارجاع شروع می‌شود — قیف فروش در «گفتگو» آغاز می‌شود، نه در حراجِ تبلیغ.</li>
<li data-en="The math: a 25-member referral chapter documents ~300 trust exchanges a year — a pipeline no ad budget can copy.">حسابش کنید: یک فصل ۲۵ نفره در سال حدود ۳۰۰ تبادلِ مستندِ اعتماد می‌سازد — خط تولیدی که هیچ بودجهٔ تبلیغاتی کپی‌اش نمی‌کند.</li>
</ul>
</div>

<h2 class="art-h2" data-en="1 · The three numbers that end the debate">۱ · سه عددی که بحث را تمام می‌کنند</h2>
<p data-en="Marketing budgets in Iran are poured into Instagram auctions and Google clicks — rented attention that expires the second the payment stops. Three widely-cited, independent studies describe what happens when a human being, not an algorithm, introduces a seller to a buyer. This article converts those numbers into decisions.">بودجهٔ بازاریابی در ایران به حراج اینستاگرام و کلیک گوگل ریخته می‌شود — توجهی اجاره‌ای که لحظهٔ قطع پرداخت منقضی می‌شود. سه مطالعهٔ مستقل و پراستناد توصیف می‌کنند وقتی «یک آدم» — نه یک الگوریتم — فروشنده را به خریدار معرفی کند چه رخ می‌دهد. این مقاله همان اعداد را به تصمیم تبدیل می‌کند.</p>

{info_grid([
 ('۹۲٪','92%','به توصیهٔ آدم‌ها اعتماد دارند؛ به هر تبلیغی، کمتر (Nielsen)','Trust recommendations over all ads (Nielsen)'),
 ('۱۶–۲۵٪','16–25%','ارزش عمر بیشترِ مشتری معرفی‌شده (HBR)','Higher lifetime value of referred customers (HBR)'),
 ('۸۴٪','84%','خریدهای B2B با ارجاع شروع می‌شود (LinkedIn)','B2B buying starts with a referral (LinkedIn)'),
 ('~۳۰۰','~300','تبادل اعتمادِ مستند در فصل ۲۵ نفره در سال','Documented trust exchanges in a 25-member chapter per year'),
])}

<h2 class="art-h2" data-en="2 · The lifetime-value chart">۲ · نمودار ارزش عمر مشتری</h2>
<p data-en="The most rigorous evidence is the 2011 Harvard Business Review study (Schmitt, Skiera &amp; Van den Bulte) that tracked more than 10,000 customers of a bank: customers acquired through referral had a higher margin and a lower churn, simply because they arrived pre-trusted and pre-fit. The gap compounds every year they stay.">محکم‌ترین سند، مطالعهٔ ۲۰۱۱ هاروارد بیزینس ریویو (اشمیت، اسکیرا و فان دن بولته) است که بیش از ۱۰ هزار مشتری یک بانک را ردیابی کرد: مشتریانی که با ارجاع آمده بودند حاشیهٔ سود بالاتر و نرخ ریزش کمتری داشتند — فقط به این دلیل که «از قبل مورد اعتماد و مناسب» وارد شده بودند. این اختلاف، هر سال که می‌مانند بزرگ‌تر می‌شود.</p>

<figure class="art-fig reveal fig-wm">
<svg class="art-chart" viewBox="0 0 640 320" role="img" aria-label="مقایسهٔ ارزش عمر مشتری معرفی‌شده و تبلیغاتی">
<text x="320" y="30" font-size="15" font-weight="800" text-anchor="middle" opacity=".9">ارزش عمر مشتری (پایه: مشتری تبلیغاتی = ۱۰۰)</text>
<line x1="90" y1="250" x2="590" y2="250" stroke="currentColor" stroke-opacity=".25" stroke-width="2"/>
<rect x="140" y="205" width="140" height="45" rx="10" fill="#8B7CF8" opacity=".92"/>
<text x="210" y="231" font-size="16" font-weight="800" text-anchor="middle" fill="#0A1628">۱۰۰</text>
<text x="210" y="274" font-size="13.5" text-anchor="middle" opacity=".8">مشتریِ تبلیغاتی</text>
<rect x="390" y="170" width="140" height="80" rx="10" fill="#85ced1"/>
<text x="460" y="196" font-size="16" font-weight="800" text-anchor="middle" fill="#0A1628">۱۱۶–۱۲۵</text>
<text x="460" y="274" font-size="13.5" text-anchor="middle" opacity=".8">مشتریِ معرفی‌شده</text>
<text x="320" y="305" font-size="12.5" text-anchor="middle" opacity=".72">مطالعهٔ هاروارد بیزینس ریویو، ۲۰۱۱ — بیش از ۱۰ هزار مشتری: +۱۶٪ ارزش و نرخ ریزش کمتر</text>
</svg>
</figure>

<h2 class="art-h2" data-en="3 · Why the referred customer is better — not just cheaper">۳ · چرا مشتریِ ارجاعی «بهتر» است، نه فقط ارزان‌تر</h2>
<p data-en="Referred customers cost almost nothing to acquire, but that is the boring half of the story. The HBR study found they stay longer and spend more, and sales teams report that referred leads skip the trust-building stage of the negotiation. In B2B — where the average deal takes months — arriving pre-trusted compresses the sales cycle. The seller also behaves better: knowing that the buyer is a friend of the referrer, they over-deliver, which produces the next referral.">مشتریِ ارجاعی تقریباً هزینهٔ جذب ندارد، اما این نیمهٔ خسته‌کنندهٔ ماجراست. مطالعهٔ HBR نشان داد این مشتری‌ها بیشتر می‌مانند و بیشتر می‌خرند و تیم‌های فروش گزارش می‌دهند سرنخ‌های ارجاعی از مرحلهٔ «اعتمادسازی» مذاکره عبور می‌کنند. در B2B — جایی که یک قرارداد ماه‌ها طول می‌کشد — از پیش مورد اعتماد بودن، چرخهٔ فروش را فشرده می‌کند. فروشنده هم بهتر عمل می‌کند: وقتی می‌داند خریدار «دوستِ معرف» است، بیش از انتظار تحویل می‌دهد و همین، ارجاع بعدی را می‌سازد.</p>

{quote('بهترین تبلیغ، همانی است که مشتری درباره‌ی تو به دوستش می‌گوید — نه همانی که تو درباره‌ی خودت به غریبه‌ها می‌گویی.',
'The best advertising is what your customer tells their friend about you — not what you tell strangers about yourself.',
'— اصل بنیادین اقتصاد ارجاع','— The core principle of referral economics')}

<h2 class="art-h2" data-en="4 · The chapter math: 25 seats, 300 exchanges">۴ · حساب فصل: ۲۵ صندلی، ۳۰۰ تبادل</h2>
<p data-en="Here is the model HamAfza runs on. A chapter of 25 members: each member holds one structured 1-2-1 per month (12 a year) and gives at least one warm introduction per quarter. That is 25 × 12 = 300 documented trust exchanges per year — each one a door into a new customer base. Compare it with an ad budget: it does not compound, it does not keep, and it does not create goodwill between businesses. The chapter pipeline does all three.">مدل هم‌افزا همین است: فصلِ ۲۵ نفره؛ هر عضو ماهی یک ۱-۲-۱ ساختارمند (۱۲ در سال) و دست‌کم یک ارجاع گرم در هر فصل می‌دهد. یعنی ۲۵ × ۱۲ = ۳۰۰ تبادلِ مستندِ اعتماد در سال — هر کدام دری به یک پایگاه مشتری جدید. با بودجهٔ تبلیغات مقایسه کنید: ماندگار نیست، مرکب نمی‌شود و حسن نیت بین کسب‌وکارها نمی‌سازد. خط تولید فصل هر سه را دارد.</p>

<figure class="art-fig reveal fig-wm">
<svg class="art-chart" viewBox="0 0 640 320" role="img" aria-label="رشد تجمعی تبادل‌های اعتماد فصل در یک سال">
<text x="320" y="30" font-size="15" font-weight="800" text-anchor="middle" opacity=".9">تبادل‌های اعتمادِ تجمعی یک فصل ۲۵ نفره — مدل هم‌افزا</text>
<line x1="70" y1="260" x2="600" y2="260" stroke="currentColor" stroke-opacity=".25" stroke-width="2"/>
<line x1="70" y1="40" x2="70" y2="260" stroke="currentColor" stroke-opacity=".25" stroke-width="2"/>
<polyline points="80,250 200,208 320,166 440,124 560,82" fill="none" stroke="#4FA8F8" stroke-width="5" stroke-linecap="round"/>
{"".join(f'<circle cx="{x}" cy="{y}" r="7" fill="#4FA8F8"/><text x="{x}" y="{y-16}" font-size="12.5" font-weight="700" text-anchor="middle" fill="#4FA8F8">{t}</text>' for x,y,t in [(80,250,'۲۵'),(200,208,'۱۰۰'),(320,166,'۱۷۵'),(440,124,'۲۵۰'),(560,82,'۳۰۰')])}
{"".join(f'<text x="{x}" y="282" font-size="12.5" text-anchor="middle" opacity=".7">{m}</text>' for x,m in [(80,'فروردین'),(200,'خرداد'),(320,'شهریور'),(440,'آذر'),(560,'اسفند')])}
<text x="320" y="310" font-size="12.5" text-anchor="middle" opacity=".72">هر عضو: ۱۲ گفتگوی ۱-۲-۱ در سال + ارجاع فصلی — تقریب خطی برای مدل نمایشی</text>
</svg>
</figure>

<h2 class="art-h2" data-en="5 · Your decision list">۵ · فهرست تصمیم‌های شما</h2>
<p data-en="Audit last year's marketing spend and ask three questions: How many customers came from a person? What did the ad channel cost per acquired customer, including the ones that never bought? And what would happen if you reinvested one third of the ad budget into a weekly referral chapter — seats, meetings, follow-ups? For most SMEs the third question is the cheapest growth they can buy.">بودجهٔ بازاریابی سال گذشته را ممیزی کنید و سه سؤال بپرسید: چند مشتری «از طریق یک آدم» آمد؟ هر مشتریِ کانال تبلیغاتی چقدر آب خورد، با احتساب سرنخ‌هایی که هرگز نخریدند؟ و اگر یک‌سوم بودجهٔ تبلیغات را به فصل هفتگی ارجاع سرمایه‌گذاری کنید چه می‌شود؟ برای اکثر SMEها پاسخ سؤال سوم، ارزان‌ترین رشد قابل خرید است.</p>
</div></section>'''
    return dict(slug='referral-economics', old='article-2', special=('مقالهٔ ۰۲', 'Article 02'), pub=dt, read=9, editorial='۴٫۷',
        title_fa='اقتصاد ارجاع: چرا مشتریِ معرفی‌شده از مشتریِ تبلیغاتی طلاست؟',
        title_en='Referral economics: why a referred customer beats an ad customer',
        desc_fa='۹۲٪ اعتماد به توصیهٔ آدم‌ها، ۱۶–۲۵٪ ارزش عمر بیشتر مشتری معرفی‌شده (HBR) و ۸۴٪ شروع خرید B2B با ارجاع — با نمودار و مدل عددی فصل ۲۵ نفره هم‌افزا.',
        desc_en="92% trust word-of-mouth, referred customers are 16–25% more valuable (HBR), 84% of B2B buying starts with a referral — with charts and the math of a 25-member referral chapter.",
        img='/assets/img/ref-econ.jpg',
        tags=[TAG_TAX['referral-economics'], TAG_TAX['referral-marketing'], TAG_TAX['customer-lifetime-value'], TAG_TAX['b2b-sales'], TAG_TAX['word-of-mouth']],
        faq=[
            ('آیا مشتریِ معرفی‌شده واقعاً ارزش بیشتری دارد؟','Is a referred customer really more valuable?',
             'بله؛ مطالعهٔ هاروارد بیزینس ریویو (۲۰۱۱) روی بیش از ۱۰ هزار مشتری بانکی نشان داد مشتریان ارجاعی حدود ۱۶٪ ارزش عمر بالاتر و نرخ ریزش کمتری دارند، چون از قبل اعتماد و تناسب دارند.','Yes. The 2011 Harvard Business Review study of 10,000+ bank customers found referred customers carry about 16% higher lifetime value and lower churn, because they arrive pre-trusted and pre-fit.'),
            ('چرا تبلیغات جایگزین ارجاع نمی‌شود؟','Why can\'t ads replace referrals?',
             'تبلیغ توجه را اجاره می‌کند و با قطع بودجه تمام می‌شود؛ ارجاع اعتماد را منتقل می‌کند و انباشته می‌شود. ۹۲٪ مردم به توصیهٔ آدم‌ها بیشتر از تبلیغ اعتماد دارند (Nielsen).','Ads rent attention that ends when the budget stops; referrals transfer trust that compounds. 92% of people trust word-of-mouth over all advertising (Nielsen).'),
            ('کجا خرید B2B با ارجاع شروع می‌شود؟','Where does B2B buying start?',
             'طبق آمار پراستناد لینکدین، حدود ۸۴٪ تصمیم‌های خرید B2B با یک ارجاع شروع می‌شود؛ یعنی قیف فروش در گفتگوها شکل می‌گیرد، نه در مزایدهٔ تبلیغ.','A widely-cited LinkedIn stat puts about 84% of B2B buying decisions at the start of a referral — the funnel begins in conversations, not in ad auctions.'),
            ('مدل فصل ۲۵ نفره یعنی چه؟','What is the 25-member chapter model?',
             'هر عضو ماهی یک ۱-۲-۱ ساختارمند و هر فصل یک ارجاع گرم می‌دهد؛ یک فصل ۲۵ نفره در سال حدود ۳۰۰ تبادل مستند اعتماد می‌سازد — معادل خط تولید فرصت، نه کمپین موقت.','Each member holds one structured 1-2-1 per month and gives at least one warm introduction per quarter; a 25-member chapter documents ~300 trust exchanges a year — a pipeline, not a campaign.'),
        ],
        body=body)

# ===================== ARTICLE 03 — پروفایل GAINS =====================
def body_03():
    from article_lib import meta_chips, art_hero, figure, quote, info_grid
    dt = datetime(2026, 12, 7, 8, 0, tzinfo=TEHRAN)
    chips = meta_chips(dt, 8, ('مقالهٔ ۰۳', 'Article 03'))
    head = art_hero('/assets/img/gains-cafe.jpg',
        'پروفایل GAINS: فرمول ۶۰ دقیقه‌ای که هر گفتگو را به خط تولید تبدیل می‌کند',
        "The GAINS profile: the 60-minute formula that turns a coffee into a pipeline",
        'فهرست پرسش‌های GAINS، تقسیم دقیق ۶۰ دقیقه، نقشهٔ «چه بدهم، چه بگیرم» و مدل مرکب ۱۲ گفتگو در سال — راهنمای عملی ۱-۲-۱.',
        "The GAINS question list, the exact 60-minute split, a give-get map and the compounding model of 12 conversations a year — a practical 1-2-1 guide.",
        chips, 'گفتگوی رودرروی دو عضو در کافه')
    body = f'''
{head}
<section id="art-body"><div class="container art-wrap">
<div class="art-tldr reveal">
<h3 data-en="⚡ TL;DR — for entrepreneurs and managers">⚡ خلاصهٔ مقاله برای کارآفرینان و مدیران</h3>
<ul>
<li data-en="GAINS = Goals, Achievements, Interests, Networks, Skills — five questions that turn a stranger into a documented market.">GAINS = اهداف، دستاوردها، علایق، شبکه‌ها، مهارت‌ها — پنج پرسش که یک غریبه را به «بازار مستند» تبدیل می‌کند.</li>
<li data-en="The 60-minute split: 20 min their GAINS, 20 min yours, 20 min give-get mapping — never a sales pitch.">تقسیم ۶۰ دقیقه: ۲۰ دقیقه GAINS طرف مقابل، ۲۰ دقیقه شما، ۲۰ دقیقه نقشهٔ «چه بدهم چه بگیرم» — هرگز ارائهٔ فروش.</li>
<li data-en="12 structured 1-2-1s a year compound into a referral map of your chapter — each exchange feeds the next.">۱۲ گفتگوی ۱-۲-۱ در سال، به نقشهٔ ارجاع فصل شما مرکب می‌شود؛ هر تبادل، بعدی را می‌سازد.</li>
<li data-en="Rule: the person who gives first controls the relationship — write the follow-up before the coffee goes cold.">قاعده: طرفی که اول می‌دهد، رابطه را کنترل می‌کند — پیگیری را قبل از سرد شدن قهوه بنویسید.</li>
</ul>
</div>

<h2 class="art-h2" data-en="1 · Why most 1-2-1s die in small talk">۱ · چرا اکثر گفتگوهای دو نفره در تعارف می‌میرند</h2>
<p data-en="Two members meet at a café, exchange pleasantries, promise to «stay in touch» — and nothing ever happens again. The problem is not the people; it is the absence of a script. GAINS is that script: a five-letter questionnaire that structures the first meeting so that both sides leave with something actionable — not just a business card.">دو عضو در کافه هم را می‌بینند، تعارف می‌کنند، می‌گویند «در تماس باشیم» — و دیگر هیچ‌وقت اتفاقی نمی‌افتد. مشکل آدم‌ها نیست؛ نبودِ «سناریو» است. GAINS همان سناریوست: پرسش‌نامهٔ پنج‌حرفی که اولین جلسه را ساختار می‌دهد تا هر دو طرف با چیزی قابل‌اجرا بیرون بروند، نه فقط یک کارت ویزیت.</p>

<div class="art-info-grid reveal">
<div class="art-info"><b>G</b><span data-en="Goals — what the person is chasing this year">اهداف — امسال دنبال چیست؟</span></div>
<div class="art-info"><b>A</b><span data-en="Achievements — what they are proud of">دستاوردها — به چه افتخار می‌کند؟</span></div>
<div class="art-info"><b>I</b><span data-en="Interests — beyond business: the human layer">علایق — بیرون از کسب‌وکار: لایهٔ انسانی</span></div>
<div class="art-info"><b>N</b><span data-en="Networks — which communities they belong to">شبکه‌ها — عضو کدام انجمن‌هاست؟</span></div>
<div class="art-info"><b>S</b><span data-en="Skills — what they can teach or offer">مهارت‌ها — چه چیزی بلد است که آموزش بدهد؟</span></div>
</div>

<h2 class="art-h2" data-en="2 · The 60-minute split">۲ · تقسیم دقیق ۶۰ دقیقه</h2>
<p data-en="The meeting is not a sales pitch in disguise. The recommended split gives two thirds of the time to the other person and the last third to turning information into referrals.">
جلسه، ارائهٔ فروشِ مبدل به قهوه نیست. تقسیم پیشنهادی، دو سوم وقت را به طرف مقابل می‌دهد و ثلث آخر را به تبدیل اطلاعات به ارجاع.</p>

<figure class="art-fig reveal fig-wm">
<svg class="art-chart" viewBox="0 0 640 330" role="img" aria-label="تقسیم پیشنهادی ۶۰ دقیقهٔ گفتگوی ۱-۲-۱">
<text x="320" y="28" font-size="15" font-weight="800" text-anchor="middle" opacity=".9">آناتومی یک ۱-۲-۱ ساختارمند — الگوی پیشنهادی هم‌افزا</text>
<g transform="translate(210,180)">
<circle r="95" fill="none" stroke="#85ced1" stroke-width="34" stroke-dasharray="199 398" transform="rotate(-90)"/>
<circle r="95" fill="none" stroke="#4FA8F8" stroke-width="34" stroke-dasharray="199 398" transform="rotate(90)"/>
<circle r="95" fill="none" stroke="#8B7CF8" stroke-width="34" stroke-dasharray="0 398" transform="rotate(0)" opacity="0"/>
<circle r="95" fill="none" stroke="#8B7CF8" stroke-width="34" stroke-dasharray="199 398" transform="rotate(180)" stroke-opacity=".9"/>
</g>
<text x="292" y="137" font-size="13.5" font-weight="800" text-anchor="middle" fill="#0A1628">۲۰′</text>
<text x="128" y="232" font-size="13.5" font-weight="800" text-anchor="middle" fill="#0A1628">۲۰′</text>
<text x="162" y="103" font-size="13.5" font-weight="800" text-anchor="middle" fill="#0A1628">۲۰′</text>
<text x="210" y="188" font-size="24" font-weight="900" text-anchor="middle">۶۰′</text>
<circle cx="505" cy="105" r="8" fill="#85ced1"/><text x="520" y="110" font-size="13.5" opacity=".9">۲۰ دقیقه · GAINS او</text>
<circle cx="505" cy="145" r="8" fill="#8B7CF8"/><text x="520" y="150" font-size="13.5" opacity=".9">۲۰ دقیقه · GAINS شما</text>
<circle cx="505" cy="185" r="8" fill="#4FA8F8"/><text x="520" y="190" font-size="13.5" opacity=".9">۲۰ دقیقه · نقشهٔ بده-بگیر + پیگیری</text>
<text x="320" y="315" font-size="12.5" text-anchor="middle" opacity=".72">دو سوم وقت برای شنیدن؛ ثلث آخر برای تبدیل شنیده‌ها به ارجاع</text>
</svg>
</figure>

<h2 class="art-h2" data-en="3 · The give-get map: twenty minutes that matter">۳ · نقشهٔ «چه بدهم، چه بگیرم»</h2>
<p data-en="The last 20 minutes decide whether the meeting was networking or socializing. Write down, together: who you each know that the other should know; which of your customers, suppliers or family contacts matches their Goals; and when the follow-up happens — a specific date, not «soon». Then send the written summary the same day. The written follow-up is what separates a documented trust exchange from a pleasant conversation.">بیست دقیقهٔ آخر تعیین می‌کند جلسه «شبکه‌سازی» بود یا «معاشرت». با هم بنویسید: چه کسانی را می‌شناسید که طرف مقابل باید بشناسد؛ کدام مشتری، تأمین‌کننده یا آشنا، با «اهداف» او تناسب دارد؛ و پیگیری کی انجام می‌شود — تاریخ مشخص، نه «بعداً». سپس همان روز خلاصهٔ نوشته را بفرستید. پیگیریِ مکتوب است که «تبادل مستند اعتماد» را از «یک گفتگوی خوشایند» جدا می‌کند.</p>

{quote('در شبکه‌سازی، گیرنده‌ی اطلاعات نیستی که برنده است؛ گیرنده‌ی «اعتماد» هست. و اعتماد فقط با پرسیدن منتقل می‌شود.',
'In networking the winner is not the one who collects information, but the one who collects trust — and trust only transfers through questions.',
'— اصل GAINS','— The GAINS principle')}

<h2 class="art-h2" data-en="4 · The compounding model">۴ · مدل مرکب: ۱۲ گفتگو در سال</h2>
<p data-en="One 1-2-1 per month with a different member means twelve documented exchanges a year, each mapped into the chapter's referral ledger. The next 1-2-1 starts from a higher base because your GAINS profile is now part of twenty-four other profiles. This is the quiet engine behind every productive chapter — no one is lucky; everyone is documented.">ماهی یک ۱-۲-۱ با عضو متفاوت یعنی دوازده تبادل مستند در سال که هرکدام در دفتر ارجاع فصل ثبت می‌شوند. گفتگوی بعدی از پایهٔ بالاتری شروع می‌شود چون پروفایل GAINS شما حالا بخشی از بیست‌وچهار پروفایل دیگر است. این موتورِ بی‌صدا هر فصل پرکار است — هیچ‌کس «شانس‌آور» نیست؛ همه «مستند»اند.</p>

<h2 class="art-h2" data-en="5 · Checklist for your next 1-2-1">۵ · چک‌لیست ۱-۲-۱ بعدی شما</h2>
<p data-en="Book the meeting with an agenda line («GAINS exchange, 60 minutes»), bring your own GAINS answers in writing, ask more than you talk, agree on one specific follow-up date, and log the exchange in your chapter's referral ledger the same day. Repeat monthly and the chapter stops being a meeting and becomes a market.">جلسه را با یک خط دستور کار ثبت کنید («تبادل GAINS، ۶۰ دقیقه»)، پاسخ‌های GAINS خودتان را مکتوب ببرید، بیشتر بپرسید تا حرف بزنید، یک تاریخ مشخص برای پیگیری توافق کنید و همان روز تبادل را در دفتر ارجاع فصل ثبت کنید. ماهی تکرار کنید و فصل از «جلسه» به «بازار» تبدیل می‌شود.</p>
</div></section>'''
    return dict(slug='gains-profiling', old='article-3', special=('مقالهٔ ۰۳', 'Article 03'), pub=dt, read=8, editorial='۴٫۸',
        title_fa='پروفایل GAINS: فرمول ۶۰ دقیقه‌ای که هر گفتگو را به خط تولید تبدیل می‌کند',
        title_en="The GAINS profile: the 60-minute formula that turns a coffee into a pipeline",
        desc_fa='راهنمای عملی گفتگوی ۱-۲-۱ با پروفایل GAINS (اهداف، دستاوردها، علایق، شبکه‌ها، مهارت‌ها)، تقسیم دقیق ۶۰ دقیقه، نقشهٔ بده-بگیر و مدل مرکب ۱۲ گفتگو در سال.',
        desc_en="A practical 1-2-1 guide: the GAINS profile (Goals, Achievements, Interests, Networks, Skills), the exact 60-minute split, the give-get map and the compounding model of 12 conversations a year.",
        img='/assets/img/gains-cafe.jpg',
        tags=[TAG_TAX['gains-profiling'], TAG_TAX['one-on-one'], TAG_TAX['b2b-sales'], TAG_TAX['follow-up'], TAG_TAX['business-trust']],
        faq=[
            ('پروفایل GAINS چیست؟','What is the GAINS profile?',
             'ابزاری پنج‌بخشی برای شناخت طرف مقابل در گفتگوی دو نفره: اهداف (Goals)، دستاوردها (Achievements)، علایق (Interests)، شبکه‌ها (Networks) و مهارت‌ها (Skills). حاصلش، بازارِ مستندِ هر عضو است.','A five-part questionnaire for one-on-one meetings: Goals, Achievements, Interests, Networks, Skills. The output is a documented market profile of each member.'),
            ('چرا نباید در ۱-۲-۱ فروش کنیم؟','Why shouldn\'t I pitch during a 1-2-1?',
             'هدف جلسه انتقال اعتماد است، نه فروش. ارائهٔ فروش اعتماد را می‌سوزاند؛ پرسش‌های GAINS آن را می‌سازد و خروجی‌اش ارجاع است که از فروشِ مستقیم چند برابر ارزش دارد.','The meeting transfers trust, not products. Pitching burns trust; GAINS questions build it — and the output, a referral, is worth far more than one direct sale.'),
            ('تقسیم درست زمان در گفتگوی ۶۰ دقیقه‌ای چیست؟','How should 60 minutes be split?',
             'الگوی هم‌افزا: ۲۰ دقیقه GAINS او، ۲۰ دقیقه GAINS شما، ۲۰ دقیقه نقشهٔ بده-بگیر و تعیین تاریخ پیگیری مشخص؛ خلاصهٔ مکتوب هم در همان روز ارسال می‌شود.','HamAfza\'s model: 20 minutes their GAINS, 20 minutes yours, 20 minutes the give-get map and a specific follow-up date; a written summary goes out the same day.'),
            ('چند ۱-۲-۱ در سال لازم است؟','How many 1-2-1s per year?',
             'حداقل ماهی یکی با عضو متفاوت — یعنی ۱۲ تبادل مستند در سال که در دفتر ارجاع ثبت می‌شوند و اثرشان مرکب است.','At least one per month with a different member — 12 documented exchanges a year, logged in the referral ledger, compounding over time.'),
        ],
        body=body)

# ===================== ARTICLE 04 — برند شخصی مدیر =====================
def body_04():
    from article_lib import meta_chips, art_hero, figure, quote, info_grid
    dt = datetime(2026, 12, 9, 8, 0, tzinfo=TEHRAN)
    chips = meta_chips(dt, 8, ('مقالهٔ ۰۴', 'Article 04'))
    head = art_hero('/assets/img/personal-brand.jpg',
        'برند شخصی مدیر: از ناشناس بودن تا مرجعِ صنعت‌تان',
        "The manager's personal brand: from invisible to industry authority",
        'چرا ۲۱ برابر بیشتر دیده شدن یک شانس نیست، پایهٔ محتوایی «الگوی ۴۰-۲۵-۲۰-۱۵» و نقشهٔ ۹۰ روزه برای مدیران ایرانی.',
        "Why being seen 21× more is not luck, the 40-25-20-15 content mix, and a 90-day map for Iranian SME owners.",
        chips, 'سخنران روی صحنه در برابر مخاطبان')
    body = f'''
{head}
<section id="art-body"><div class="container art-wrap">
<div class="art-tldr reveal">
<h3 data-en="⚡ TL;DR — for entrepreneurs and managers">⚡ خلاصهٔ مقاله برای کارآفرینان و مدیران</h3>
<ul>
<li data-en="On LinkedIn, a profile with a photo gets 21× more views and 9× more connection requests — visibility is an input, not luck.">در لینکدین پروفایلِ عکس‌دار ۲۱ برابر بیشتر دیده می‌شود و ۹ برابر درخواست ارتباط می‌گیرد — «دیده شدن» ورودی است، نه شانس.</li>
<li data-en="Buyers read 3–7 pieces of your content before they ever talk to you — your profile is your first salesperson.">خریدار قبل از اولین گفتگو ۳ تا ۷ محتوای شما را می‌خواند — پروفایل شما اولین «فروشندهٔ» شماست.</li>
<li data-en="The 40-25-20-15 mix: teach 40%, show your work 25%, connect the ecosystem 20%, offer 15%. No more broadcast-only pages.">الگوی ۴۰-۲۵-۲۰-۱۵: ۴۰٪ آموزش، ۲۵٪ کارِ خودتان، ۲۰٪ اتصال اکوسیستم، ۱۵٪ پیشنهاد. دیگر صفحهٔ فقط-اعلانی ممنوع.</li>
<li data-en="In a referral chapter, your personal brand is the amplifer: the easier you are to introduce, the more your members sell you.">در فصل ارجاع، برند شخصی شما «تقویت‌کننده» است: هرچه معرفی‌کردن‌تان آسان‌تر باشد، اعضا بیشتر شما را می‌فروشند.</li>
</ul>
</div>

<h2 class="art-h2" data-en="1 · Invisible excellence is expensive">۱ · علوِ ناشناس، گران است</h2>
<p data-en="Iranian SME owners are often excellent craftsmen and invisible managers: the market cannot see who they are, what they stand for, or why they are the safe choice. In a low-trust market, the buyer's shortcut is authority — «who does everyone point to?». A personal brand is the systematic construction of that answer. It is not vanity; it is the cheapest sales infrastructure an owner can build.">صاحبان SMEهای ایرانی معمولاً صنعتگرانی عالی و مدیرانی نامرئی‌اند: بازار نمی‌بیند چه کسی هستند، چه می‌نمایند و چرا انتخابِ امن‌اند. در بازارِ کم‌اعتماد، میان‌بُرِ خریدار «اقتدار» است — «همه به چه کسی اشاره می‌کنند؟». برند شخصی، ساختِ نظام‌مندِ همان پاسخ است. خودنمایی نیست؛ ارزان‌ترین زیرساخت فروشی است که یک مدیر می‌سازد.</p>

{info_grid([
 ('۲۱×','21×','دیده شدن پروفایل عکس‌دار در لینکدین (LinkedIn)','More views for a photo profile (LinkedIn)'),
 ('۹×','9×','درخواست ارتباط بیشتر برای همان پروفایل','More connection requests for the same profile'),
 ('۳–۷','3–7','محتوای خوانده‌شده قبل از تماس با فروش','Content pieces buyers read before contacting sales'),
 ('۹۰','90','روز تا اولین جریان ارجاعِ پایدار — نقشهٔ این مقاله','Days to your first steady referral flow — this article\'s map'),
])}

<h2 class="art-h2" data-en="2 · The 40-25-20-15 content mix">۲ · الگوی محتوایی ۴۰-۲۵-۲۰-۱۵</h2>
<p data-en="Random posting produces random trust. The recommended mix for a manager who has little time: teach 40% (checklists, numbers, methods), show your work 25% (behind the scenes, wins and losses), connect the ecosystem 20% (introduce others — this is networking in public), offer 15% (services, seats, products). The pattern keeps authority high and self-promotion low.">پست‌های اتفاقی، اعتمادِ اتفاقی می‌سازند. الگوی پیشنهادی برای مدیری که وقت کم دارد: ۴۰٪ آموزش (چک‌لیست، عدد، روش)، ۲۵٪ نشان‌دادن کارِ خودتان (پشت‌صحنه، شکست و برد)، ۲۰٪ اتصال اکوسیستم (معرفی دیگران — شبکه‌سازی در ملأ عام) و ۱۵٪ پیشنهاد (خدمات، صندلی، محصول). این الگو اقتدار را بالا و خودفروشی را پایین نگه می‌دارد.</p>

<figure class="art-fig reveal fig-wm">
<svg class="art-chart" viewBox="0 0 640 330" role="img" aria-label="الگوی محتوایی ۴۰-۲۵-۲۰-۱۵ برای برند شخصی مدیر">
<text x="320" y="30" font-size="15" font-weight="800" text-anchor="middle" opacity=".9">الگوی محتوایی پیشنهادی برند شخصی مدیر — هم‌افزا</text>
<g transform="translate(200,190)">
<circle r="98" fill="none" stroke="#85ced1" stroke-width="36" stroke-dasharray="246.4 615.75" transform="rotate(-90)"/>
<circle r="98" fill="none" stroke="#4FA8F8" stroke-width="36" stroke-dasharray="154 615.75" transform="rotate(54)"/>
<circle r="98" fill="none" stroke="#8B7CF8" stroke-width="36" stroke-dasharray="123.15 615.75" transform="rotate(144)"/>
<circle r="98" fill="none" stroke="#F8B84F" stroke-width="36" stroke-dasharray="92.4 615.75" transform="rotate(216)"/>
</g>
<text x="293" y="165" font-size="14" font-weight="800" text-anchor="middle" fill="#0A1628">۴۰٪</text>
<text x="185" y="292" font-size="14" font-weight="800" text-anchor="middle" fill="#0A1628">۲۵٪</text>
<text x="102" y="195" font-size="14" font-weight="800" text-anchor="middle" fill="#0A1628">۲۰٪</text>
<text x="155" y="108" font-size="14" font-weight="800" text-anchor="middle" fill="#0A1628">۱۵٪</text>
<text x="200" y="197" font-size="22" font-weight="900" text-anchor="middle">۱۰۰٪</text>
<g font-size="13.5" opacity=".92">
<circle cx="420" cy="110" r="8" fill="#85ced1"/><text x="435" y="115">۴۰٪ · آموزش و روش</text>
<circle cx="420" cy="145" r="8" fill="#4FA8F8"/><text x="435" y="150">۲۵٪ · پشت‌صحنه و کار خودت</text>
<circle cx="420" cy="180" r="8" fill="#8B7CF8"/><text x="435" y="185">۲۰٪ · معرفی دیگران (شبکه‌سازی)</text>
<circle cx="420" cy="215" r="8" fill="#F8B84F"/><text x="435" y="220">۱۵٪ · پیشنهاد مستقیم</text>
</g>
<text x="320" y="312" font-size="12.5" text-anchor="middle" opacity=".72">الگوی پیشنهادی هم‌افزا برای مدیران کم‌وقت — قابل اعمال در هر پلتفرم</text>
</svg>
</figure>

<h2 class="art-h2" data-en="3 · The 90-day map">۳ · نقشهٔ ۹۰ روزه</h2>
<p data-en="Month 1 — foundation: professional photo, bilingual bio with your niche in the first line, GAINS-ready «what I can give» list. Month 2 — rhythm: one teaching post per week (40%), one behind-the-scenes (25%), one introduction of someone else (20%); comment daily on five relevant people. Month 3 — leverage: speak at your chapter, publish a numbered checklist that people screenshot, and connect every offline referral to your public profile. By day 90 your members can introduce you with one link.">ماه اول — پایه: عکس حرفه‌ای، بیو دوزبانه که «حوزهٔ تخصصی» در خط اولش است، فهرست «چه می‌توانم بدهم» آمادهٔ GAINS. ماه دوم — ریتم: هفته‌ای یک پست آموزشی (۴۰٪)، یک پشت‌صحنه (۲۵٪)، یک معرفیِ دیگری (۲۰٪)؛ روزی نظرِ کوتاه روی پست پنج نفر مرتبط. ماه سوم — اهرم: سخنرانی در فصلتان، انتشار یک چک‌لیست شماره‌دار که مردم اسکرین‌شات می‌گیرند، و اتصال هر ارجاعِ آفلاین به پروفایل عمومی‌تان. روز نود، اعضا می‌توانند شما را «با یک لینک» معرفی کنند.</p>

{quote('مردم از کسی می‌خرند که قبل از خرید، او را «شناخته» باشند. برند شخصی یعنی شناخته شدن، از قبل.',
'People buy from someone they already feel they know. A personal brand is knowing you — in advance.',
'— اصل برند شخصی در شبکه‌سازی','— The personal-branding principle in networking')}

<h2 class="art-h2" data-en="4 · Bilingual by design">۴ · دوزبانه به‌صورت پیش‌فرض</h2>
<p data-en="Iranian SMEs sell beyond the border: exports, contractors, diaspora customers. A bilingual personal brand (Persian authoritative, English for reach) doubles your findability and makes you introducible in international chapters as well. HamAfza itself is bilingual for exactly this reason — the same standard applies to its members' profiles.">SMEهای ایرانی مرز را هم می‌فروشند: صادرات، پیمانکاری، مشتریان خارج از کشور. برند شخصی دوزبانه (فارسی ملاک، انگلیسی برای دسترسی) دیده‌شدنتان را دو برابر می‌کند و شما را در فصل‌های بین‌المللی هم «قابل معرفی» می‌کند. هم‌افزا برای همین دوزبانه است — همان استاندارد برای پروفایل اعضا هم لازم است.</p>
</div></section>'''
    return dict(slug='personal-branding', old='article-4', special=('مقالهٔ ۰۴', 'Article 04'), pub=dt, read=8, editorial='۴٫۶',
        title_fa='برند شخصی مدیر: از ناشناس بودن تا مرجعِ صنعت‌تان',
        title_en="The manager's personal brand: from invisible to industry authority",
        desc_fa='چرا مدیرِ ناشناس گران فروش می‌کند؛ الگوی محتوایی ۴۰-۲۵-۲۰-۱۵، نقشهٔ ۹۰ روزه و استاندارد دوزبانه برای قابل‌معرفی شدن در فصل‌های ارجاع.',
        desc_en="Why invisible managers sell expensive; the 40-25-20-15 content mix, a 90-day map and the bilingual standard that makes you easy to introduce in referral chapters.",
        img='/assets/img/personal-brand.jpg',
        tags=[TAG_TAX['personal-branding'], TAG_TAX['thought-leadership'], TAG_TAX['referral-marketing'], TAG_TAX['b2b-sales'], TAG_TAX['structured-networking']],
        faq=[
            ('چرا مدیر SME به برند شخصی نیاز دارد؟','Why does an SME owner need a personal brand?',
             'در بازار کم‌اعتماد، خریدار دنبال «اقتدار» است؛ برند شخصی پاسخ نظام‌مند به «چرا تو؟» است و معرفی‌شدن شما در شبکه‌های ارجاع را آسان‌تر و دقیق‌تر می‌کند.','In a low-trust market buyers shortcut to authority; a personal brand systematically answers «why you» and makes you easier and safer to introduce in referral networks.'),
            ('الگوی ۴۰-۲۵-۲۰-۱۵ چیست؟','What is the 40-25-20-15 mix?',
             'الگوی محتوایی پیشنهادی هم‌افزا: ۴۰٪ آموزش، ۲۵٪ پشت‌صحنهٔ کار خودتان، ۲۰٪ معرفی دیگران و ۱۵٪ پیشنهاد مستقیم — برای حفظ اقتدار و پرهیز از صفحهٔ فقط-اعلانی.','HamAfza\'s recommended content mix: 40% teaching, 25% behind-the-scenes, 20% introducing others, 15% direct offers — to keep authority high and self-promotion low.'),
            ('چند وقت تا نتیجه؟','How long until results?',
             'نقشهٔ این مقاله ۹۰ روزه است: ماه اول پایه، ماه دوم ریتم، ماه سوم اهرم؛ اولین جریان ارجاعِ پایدار معمولاً در همین بازه شکل می‌گیرد.','This article\'s map is 90 days: month one foundation, month two rhythm, month three leverage; the first steady referral flow usually forms in that window.'),
            ('چرا دوزبانه؟','Why bilingual?',
             'فارسی ملاک اعتبار محلی است و انگلیسی دسترسی بین‌المللی می‌دهد؛ پروفایل دوزبانه در فصل‌های خارجی هم قابل معرفی است. هم‌افزا با همین استاندارد کار می‌کند.','Persian is the local authority layer and English extends reach; a bilingual profile is introducible in international chapters too. HamAfza works to the same standard.'),
        ],
        body=body)

def body_05():
    from article_lib import meta_chips, art_hero, figure, quote, info_grid
    dt = datetime(2026, 12, 12, 8, 0, tzinfo=TEHRAN)
    chips = meta_chips(dt, 9, ('مقالهٔ ۰۵', 'Article 05'))
    head = art_hero('/assets/img/hero-handshake.jpg',
        'تنهایی حرفه‌ای، بیماری خاموش فروش B2B — نسخهٔ داده‌محور گالوپ',
        "Professional loneliness, the silent B2B sales disease — Gallup's data-driven prescription",
        '۱ از هر ۵ کارمند جهان احساس تنهایی می‌کند و درگیری جهانی به ۲۰٪ رسیده است؛ دادهٔ تازهٔ گالوپ و نسخهٔ عملی شبکه‌سازی ساختارمند برای کارآفرینان ایرانی.',
        "1 in 5 employees worldwide feels lonely and global engagement has slid to 20% — Gallup's fresh data and a practical structured-networking prescription for Iranian entrepreneurs.",
        chips, 'دستدادن حرفه‌ای در جلسهٔ شبکه‌سازی')
    body = f'''
{head}
<section id="art-body"><div class="container art-wrap">
<div class="art-tldr reveal">
<h3 data-en="⚡ TL;DR — for entrepreneurs and managers">⚡ خلاصهٔ مقاله برای کارآفرینان و مدیران</h3>
<ul>
<li data-en="Gallup: only 20% of employees worldwide are engaged, and disengagement costs the world economy about $10 trillion a year.">گالوپ: فقط ۲۰٪ کارکنان جهان «درگیرِ کار»ند و بی‌درگیری سالانه حدود ۱۰ تریلیون دلار به اقتصاد جهانی هزینه می‌زند.</li>
<li data-en="1 in 5 employees feels lonely on a typical day; loneliness is 25% among fully remote workers and 21% in hybrid work.">۱ از هر ۵ کارمند در یک روز عادی احساس تنهایی می‌کند؛ این عدد در کار کاملاً دورکاری ۲۵٪ و در کار ترکیبی ۲۱٪ است.</li>
<li data-en="Employees with a best friend at work are 7× more likely to be engaged — and the figure is tied to profitability and quality.">کارکنانی که «بهترین دوست» در کار دارند ۷ برابر بیشتر درگیر کار می‌شوند؛ این شاخص با سودآوری و کیفیت هم گره خورده است.</li>
<li data-en="The prescription is structural, not motivational: a weekly referral chapter manufactures the exact touchpoints that loneliness has removed.">نسخه، ساختاری است نه انگیزشی: فصل هفتگی ارجاع، دقیقاً همان نقاط تماسی را بازسازی می‌کند که دورکاری و تنهایی حذفشان کرده‌اند.</li>
</ul>
</div>

<h2 class="art-h2" data-en="1 · The silent epidemic behind B2B sales">۱ · اپیدمی خاموشی که فروش B2B را می‌خورَد</h2>
<p data-en="In the remote-first decade, the informal hallway touchpoints where trust used to grow have quietly disappeared. Gallup's global wellbeing data now puts daily loneliness at 1 in 5 employees — 25% among fully remote and 21% among hybrid workers. For a B2B founder this is not an HR footnote: referrals are born from repeated human contact, and when contact dies, so does the referral pipeline. The loneliest salesperson in your market is also the least referred one.">در دههٔ دورکاری‌محور، همان نقاط تماس غیررسمی که اعتماد در آن‌ها رشد می‌کرد بی‌سر‌و‌صدا حذف شدند. دادهٔ جهانی گالوپ حالا تنهایی روزانه را ۱ از هر ۵ کارمند ثبت می‌کند — ۲۵٪ در کار کاملاً دورکاری و ۲۱٪ در کار ترکیبی. برای بنیان‌گذار B2B این یک یادداشت منابع انسانی نیست: ارجاع از «تماس انسانی تکراری» زاده می‌شود و وقتی تماس می‌میرد، خط لولهٔ ارجاع هم می‌میرد. تنها‌ترین فروشندهٔ بازار شما، کمترین ارجاع را هم می‌گیرد.</p>

{info_grid([
 ('۲۰٪','20%','کارکنان درگیر در سطح جهان — گزارش محیط کار جهانی گالوپ ۲۰۲۶','Engaged employees worldwide — Gallup State of the Global Workplace 2026'),
 ('۱۰ تریلیون دلار','$10T','هزینهٔ سالانهٔ بی‌درگیری برای اقتصاد جهانی','Annual cost of disengagement to the global economy'),
 ('۲۵٪','25%','تنهایی روزانه در کار کاملاً دورکاری (گالوپ)','Daily loneliness in fully remote work (Gallup)'),
 ('۷×','7×','درگیری بیشتر وقتی بهترین دوست در کار داری','Higher engagement with a best friend at work'),
])}

<h2 class="art-h2" data-en="2 · The numbers, in one picture">۲ · اعداد، در یک تصویر</h2>
<p data-en="Three Gallup figures frame the problem precisely: global engagement has slid to 20% of employees; loneliness concentrates in the most «connected-by-tools» work modes; and managers account for at least 70% of the variance in team engagement. In other words: software alone does not create connection, and the person who orchestrates the rhythm owns the outcome. That is exactly the logic of a chapter president.">سه عدد گالوپ مسئله را دقیق قاب می‌گیرد: درگیری جهانی به ۲۰٪ کارکنان رسیده؛ تنهایی در حالت‌های «ابزارمحورترینِ» کار متمرکز است؛ و مدیران دست‌کم ۷۰٪ نوسان درگیری تیم را توضیح می‌دهند. یعنی نرم‌افزار به‌تنهایی اتصال نمی‌سازد و کسی که ریتم را هدایت می‌کند، مالک نتیجه است — دقیقاً منطقِ رئیسِ فصل.</p>

<figure class="art-fig reveal fig-wm">
<svg class="art-chart" viewBox="0 0 640 300" role="img" aria-label="تنهایی روزانه کارکنان بر اساس حالت کار — دادهٔ گالوپ">
<text x="320" y="28" font-size="15" font-weight="800" text-anchor="middle" opacity=".9">تنهایی روزانهٔ کارکنان به تفکیک حالت کار — دادهٔ گالوپ</text>
<g transform="translate(0,60)" font-size="13.5" opacity=".95">
<text x="150" y="30" text-anchor="end">همهٔ کارکنان جهان</text>
<rect x="160" y="14" width="360" height="30" rx="7" fill="#85ced1" opacity=".9"/>
<text x="340" y="35" font-size="15" font-weight="800" text-anchor="middle" fill="#0A1628">۲۰٪</text>
<text x="150" y="95" text-anchor="end">کار ترکیبی</text>
<rect x="160" y="79" width="378" height="30" rx="7" fill="#4FA8F8" opacity=".9"/>
<text x="349" y="100" font-size="15" font-weight="800" text-anchor="middle" fill="#0A1628">۲۱٪</text>
<text x="150" y="160" text-anchor="end">دورکاری کامل</text>
<rect x="160" y="144" width="450" height="30" rx="7" fill="#F8B84F" opacity=".9"/>
<text x="385" y="165" font-size="15" font-weight="800" text-anchor="middle" fill="#0A1628">۲۵٪</text>
</g>
<text x="320" y="252" font-size="12.5" text-anchor="middle" opacity=".72">۱ از هر ۵ کارمند در یک روز عادی احساس تنهایی می‌کند — Gallup ۲۰۲۵</text>
<text x="320" y="280" font-size="12.5" text-anchor="middle" opacity=".72">هرچه تماس انسانی کمتر، تنهایی بیشتر — و خط ارجاع ضعیف‌تر</text>
</svg>
</figure>

<h2 class="art-h2" data-en="3 · The 7× trust effect">۳ · اثر ۷ برابری اعتماد</h2>
<p data-en="Gallup's long-running «best friend at work» research sounds soft until you read the numbers: only 3 in 10 employees strongly agree they have a best friend at work, yet those who do are seven times as likely to be engaged — with the same figure tied to profitability, safety and work quality. Trust at work is not a nice-to-have; it is an input variable of performance. A referral chapter industrializes exactly this variable: twenty-five peers who know your goals, your GAINS profile and your current offer, every single week.">پژوهش چندسالهٔ «بهترین دوست در کار» گالوپ تا وقتی اعدادش را نخوانید نرم به نظر می‌رسد: فقط ۳ از ۱۰ کارمند تأیید می‌کنند بهترین دوست در کار دارند، اما همین گروه ۷ برابر بیشتر درگیر کار می‌شوند و این شاخص با سودآوری، ایمنی و کیفیت کار هم گره خورده است. اعتماد در کار لوکس نیست؛ «متغیر ورودی» عملکرد است. فصل ارجاع، دقیقاً همین متغیر را صنعتی می‌کند: بیست‌و‌پنج هم‌صنعت که هر هفته اهداف، پروفایل GAINS و پیشنهادِ جاری شما را می‌دانند.</p>

{quote('تنهایی حرفه‌ای با انگیزه درمان نمی‌شود؛ با ریتم درمان می‌شود. ریتم جلسهٔ هفتگی، تقویم تک‌به‌تک و فرم ارجاع، سه چیز است که هیچ تقویمِ شخصی به‌تنهایی نمی‌سازد.',
'Professional loneliness is not cured by motivation; it is cured by rhythm. The weekly meeting, the 1-2-1 calendar and the referral slip are three things no personal planner builds alone.',
'— درس دادهٔ گالوپ برای شبکه‌سازان','— Gallup\'s lesson for networkers')}

<h2 class="art-h2" data-en="4 · The 70% lesson: your chapter president is your manager">۴ · درس ۷۰٪: رئیس فصل، مدیرِ شماست</h2>
<p data-en="Gallup has repeated for years that managers account for at least 70% of the variance in team engagement. Translate that into networking: an orphaned member — one who joins a community and is left to «network whenever possible» — will fade. The members who get referrals are the ones inside a rhythm someone owns: a president who runs the six-part weekly agenda, chases follow-ups in public, and tracks the Power of One. When Iranian SME owners evaluate «joining a business community», the real question is not the price; it is who owns the rhythm.">گالوپ سال‌هاست تکرار می‌کند که مدیران دست‌کم ۷۰٪ نوسان درگیری تیم را توضیح می‌دهند. این را به شبکه‌سازی ترجمه کنید: عضوِ بی‌سرپرست — کسی که به جامعه می‌پیوندد و رها می‌شود تا «هر وقت شد» شبکه‌سازی کند — کم‌رنگ می‌شود. اعضایی که ارجاع می‌گیرند، درون ریتمی هستند که کسی مالکیتش را برعهده دارد: رئیسی که دستور جلسهٔ شش‌بخشی را می‌چرخاند، پیگیری را علنی می‌پرسد و «قانون یک» را اندازه می‌گیرد. وقتی صاحب SME ایرانی «عضویت در جامعهٔ کسب‌وکاری» را ارزیابی می‌کند، سؤال واقعی قیمت نیست؛ این است که ریتم مالکِ کیست.</p>

<h2 class="art-h2" data-en="5 · The 30-day connectivity prescription">۵ · نسخهٔ ۳۰ روزهٔ اتصال</h2>
<p data-en="Week 1 — audit your touchpoints: count the people who know exactly what you sell; if it is fewer than fifteen, you are networking on hope. Week 2 — one structured weekly meeting with the same faces; repeat contact, not variety, builds trust. Week 3 — two GAINS 1-2-1s; document each other's networks so introductions become specific. Week 4 — give before you ask: pass one qualified referral and report it in front of the room. Gallup's data says loneliness is the default of modern work; the antidote is a rhythm with owners, scores and follow-ups — which is what HamAfza chapters are built to run.">هفتهٔ ۱ — شمارش نقاط تماس: کسانی را بشمارید که دقیقاً می‌دانند چه می‌فروشید؛ اگر کمتر از پانزده نفر است، شما با «شانس» شبکه‌سازی می‌کنید. هفتهٔ ۲ — یک جلسهٔ ساختارمند هفتگی با همان چهره‌ها؛ اعتماد از «تماس تکراری» می‌آید نه از «تنوع». هفتهٔ ۳ — دو تک‌به‌تک GAINS؛ شبکهٔ همدیگر را مستند کنید تا معرفی‌ها دقیق شوند. هفتهٔ ۴ — قبل از درخواست، بدهید: یک ارجاع واجد شرایط بدهید و همان را جلوی جمع گزارش کنید. دادهٔ گالوپ می‌گوید تنهایی، پیش‌فرض کار مدرن است؛ پادزهرش ریتمی است با مالک، نمره و پیگیری — همان چیزی که فصل‌های هم‌افزا برای اجرایش ساخته شده‌اند.</p>
</div></section>'''
    return dict(slug='gallup-social-capital', old='article-5', special=('مقالهٔ ۰۵', 'Article 05'), pub=dt, read=9, editorial='۴٫۸',
        title_fa='تنهایی حرفه‌ای، بیماری خاموش فروش B2B — نسخهٔ داده‌محور گالوپ',
        title_en="Professional loneliness, the silent B2B sales disease — Gallup's data-driven prescription",
        desc_fa='دادهٔ تازهٔ گالوپ: درگیری جهانی ۲۰٪، تنهایی روزانه ۱ از هر ۵ کارمند و اثر ۷ برابری دوستِ کار؛ نسخهٔ عملی: فصل هفتگی ارجاع، تک‌به‌تک GAINS و قانون یک برای کارآفرینان ایرانی.',
        desc_en="Gallup's fresh data: 20% global engagement, daily loneliness at 1 in 5 employees, and the 7× best-friend effect; the practical prescription — weekly referral chapters, GAINS 1-2-1s and the Power of One for Iranian entrepreneurs.",
        img='/assets/img/hero-handshake.jpg',
        tags=[TAG_TAX['gallup-research'], TAG_TAX['social-capital'], TAG_TAX['business-trust'], TAG_TAX['referral-economics'], TAG_TAX['structured-networking'], TAG_TAX['b2b-sales']],
        faq=[
            ('تنهایی حرفه‌ای چه ربطی به فروش B2B دارد؟','What does professional loneliness have to do with B2B sales?',
             'ارجاع، محصول تماس انسانی تکراری است؛ دادهٔ گالوپ نشان می‌دهد ۱ از هر ۵ کارمند روزانه احساس تنهایی می‌کند و این عدد در دورکاری کامل ۲۵٪ است — یعنی خط ارجاع خیلی از کسب‌وکارها بی‌سرو‌صدا خشک شده است.','Referrals are the product of repeated human contact; Gallup shows 1 in 5 employees feels lonely daily and 25% in fully remote work — meaning many referral pipelines have quietly dried up.'),
            ('عدد ۷× گالوپ یعنی چه؟','What does Gallup\'s 7× figure mean?',
             'کارکنانی که بهترین دوست در کار دارند ۷ برابر بیشتر احتمال دارد «درگیرِ کار» باشند؛ درگیری با سودآوری و کیفیت هم گره خورده است. در فصل ارجاع، همین رابطهٔ اعتماد به سطح کسب‌وکار منتقل می‌شود.','Employees with a best friend at work are 7× more likely to be engaged, and engagement is tied to profitability and quality. In a referral chapter, that same trust relation is moved up to the business level.'),
            ('دورکاری یعنی پایان شبکه‌سازی؟','Does remote work mean the end of networking?',
             'نه؛ یعنی پایان شبکه‌سازی اتفاقی. دورکاری تماس‌های غیررسمی را حذف کرده و جای آن‌ها را باید اتصال ساختارمند بگیرد: جلسهٔ هفتگی ثابت، تک‌به‌تک برنامه‌ریزی‌شده و ثبت ارجاع.','No; it means the end of accidental networking. Remote work removed the informal touchpoints and structured connection must replace them: a fixed weekly meeting, planned 1-2-1s and recorded referrals.'),
            ('نسخهٔ ۳۰ روزهٔ این مقاله چیست؟','What is this article\'s 30-day prescription?',
             'هفتهٔ ۱ شمارش نقاط تماس، هفتهٔ ۲ یک جلسهٔ ساختارمند ثابت، هفتهٔ ۳ دو تک‌به‌تک GAINS و هفتهٔ ۴ دادن یک ارجاع واجد شرایط و گزارش آن در جمع — ریتمی با مالک، نمره و پیگیری.','Week 1 count your touchpoints, week 2 one fixed structured meeting, week 3 two GAINS 1-2-1s, week 4 give one qualified referral and report it to the group — a rhythm with an owner, a score and follow-up.'),
        ],
        body=body)


def body_06():
    from article_lib import meta_chips, art_hero, quote, info_grid
    dt = datetime(2026, 12, 14, 8, 0, tzinfo=TEHRAN)
    chips = meta_chips(dt, 10, ('مقالهٔ ۰۶', 'Article 06'))
    head = art_hero('/assets/img/b2b-networking-hero.jpg',
        'رضایت مشتری فریب می‌دهد؛ شبکه‌سازی B2B وفاداری می‌سازد — دادهٔ گالوپ',
        "Customer satisfaction deceives; B2B networking builds loyalty — Gallup's data",
        'از مشتریان B2Bِ «خیلی راضی» فقط ۴۰٪ کاملاً درگیرند و ۷۱٪ در معرض ریزش‌اند؛ مشتریِ درگیر پریمیوم ۲۳٪ می‌سازد. دادهٔ گالوپ و نسخهٔ شبکه‌سازیِ ساختارمند برای حفظ مشتری.',
        "Only 40% of very-satisfied B2B customers are fully engaged and 71% are at risk of leaving; engaged customers deliver a 23% premium. Gallup's data and a structured-networking prescription for retention.",
        chips, 'دستدادن دو کارآفرین در جلسهٔ شبکه‌سازی B2B')
    body = f'''
{head}
<section id="art-body"><div class="container art-wrap">
<div class="art-tldr reveal">
<h3 data-en="⚡ TL;DR — for entrepreneurs and managers">⚡ خلاصهٔ مقاله برای کارآفرینان و مدیران</h3>
<ul>
<li data-en="Gallup: only 40% of B2B customers who are very satisfied with their account manager are fully engaged — the figure drops to 13% without full satisfaction.">گالوپ: از مشتریان B2Bِ «خیلی راضی» از مدیر حسابشان فقط ۴۰٪ کاملاً درگیرند — و بدون رضایت کامل، عدد به ۱۳٪ می‌رسد.</li>
<li data-en="Only 29% of B2B customers are fully engaged; 71% are at risk of leaving for a competitor.">فقط ۲۹٪ مشتریان B2B کاملاً درگیرند؛ ۷۱٪ در معرض ریزش به رقیب هستند.</li>
<li data-en="Fully engaged customers deliver a 23% premium in share of wallet, profitability, revenue and relationship growth.">مشتریِ کاملاً درگیر در سهم کیف، سودآوری، درآمد و رشد رابطه، پریمیوم ۲۳٪ می‌سازد.</li>
<li data-en="Engagement is built by repeated structured contact — a weekly chapter, GAINS 1-2-1s and a referral ledger — not by a satisfaction survey.">درگیری از «تماس ساختارمندِ تکراری» ساخته می‌شود — جلسهٔ هفتگی، تک‌به‌تک GAINS و دفتر ارجاع — نه از پرسش‌نامهٔ رضایت.</li>
</ul>
</div>

<h2 class="art-h2" data-en="1 · Satisfaction is a flattering lie">۱ · رضایت، فریبی آماری است</h2>
<p data-en="Every Iranian SME owner has heard the same advice: «keep your customers satisfied.» Gallup's B2B research dismantles that advice with one number: among B2B customers who are very satisfied with their account manager, only 40% are fully engaged — and without full satisfaction the figure collapses to 13%. Satisfaction is an opinion people express on a survey; engagement is what Gallup defines as a customer's rational, emotional and psychological attachment to a brand — the state that shows up as repeat purchases, larger share of wallet and public advocacy. An opinion does not defend a contract when a competitor calls; attachment does.">هر صاحب کسب‌وکار ایرانی یک نصیحت مشترک شنیده است: «مشتری‌ات را راضی نگه دار.» پژوهش B2B گالوپ همین نصیحت را با یک عدد فرو می‌ریزد: در میان مشتریان B2Bِ «خیلی راضی» از مدیر حسابشان، فقط ۴۰٪ کاملاً درگیرند — و بدون رضایتِ کامل، عدد به ۱۳٪ سقوط می‌کند. رضایت یک «نظر» است که در پرسش‌نامه ابراز می‌شود؛ اما درگیری، طبق تعریف گالوپ، پیوند عقلانی، عاطفی و روانیِ مشتری به برند است — حالتی که به‌صورت خرید تکراری، سهم کیفِ بزرگ‌تر و طرفداری علنی خودش را نشان می‌دهد. نظر، وقتی رقیب زنگ می‌زند، قرارداد را نگه نمی‌دارد؛ پیوند نگه می‌دارد.</p>

{quote('رضایت می‌گوید «بد بودم نیست»؛ درگیری می‌گوید «جای دیگری هم نمی‌روم». تفاوت این دو، تفاوتِ سودآوری و ریزش است.',
'Satisfaction says “I was not unhappy”; engagement says “I am not going anywhere.” The gap between them is the gap between profit and churn.',
'— ترجمهٔ دادهٔ گالوپ به زبان فروش B2B','— Gallup\'s data, translated into B2B sales terms')}

<h2 class="art-h2" data-en="2 · The numbers, in one picture">۲ · اعداد، در یک تصویر</h2>
<p data-en="Put the three Gallup figures side by side and the market looks different: only 29% of B2B customers are fully engaged, which means 71% are quietly shopping your competitor; satisfaction converts into engagement only 40% of the time even in the best case; and companies that deliver the highest levels of customer impact have 72% more fully engaged customers. The lever is not a discount — it is impact and contact.">سه عدد گالوپ را کنار هم بگذارید تا بازار شکل دیگری ببیند: فقط ۲۹٪ مشتریان B2B کاملاً درگیرند — یعنی ۷۱٪ بی‌سر‌و‌صدا سراغ رقیب شما می‌گردند؛ رضایت حتی در بهترین حالت فقط در ۴۰٪ موارد به درگیری تبدیل می‌شود؛ و شرکت‌هایی که بیشترین «تأثیر بر مشتری» را می‌سازند، ۷۲٪ مشتریِ درگیرِ بیشتر دارند. اهرم، تخفیف نیست؛ «تأثیر و تماس» است.</p>

<figure class="art-fig reveal fig-wm">
<svg class="art-chart" viewBox="0 0 640 300" role="img" aria-label="سهم مشتریان کاملاً درگیر B2B به تفکیک سطح رضایت — دادهٔ گالوپ">
<text x="320" y="28" font-size="15" font-weight="800" text-anchor="middle" opacity=".9">سهم مشتریان «کاملاً درگیر» B2B به تفکیک رضایت — دادهٔ گالوپ</text>
<g transform="translate(0,60)" font-size="13.5" opacity=".95">
<text x="150" y="30" text-anchor="end">خیلی راضی از مدیر حساب</text>
<rect x="160" y="14" width="380" height="30" rx="7" fill="#43D9A3" opacity=".9"/>
<text x="350" y="35" font-size="15" font-weight="800" text-anchor="middle" fill="#0A1628">۴۰٪</text>
<text x="150" y="95" text-anchor="end">کل مشتریان B2B</text>
<rect x="160" y="79" width="275" height="30" rx="7" fill="#4FA8F8" opacity=".9"/>
<text x="298" y="100" font-size="15" font-weight="800" text-anchor="middle" fill="#0A1628">۲۹٪</text>
<text x="150" y="160" text-anchor="end">بدون رضایت کامل</text>
<rect x="160" y="144" width="124" height="30" rx="7" fill="#E5626E" opacity=".9"/>
<text x="222" y="165" font-size="15" font-weight="800" text-anchor="middle" fill="#0A1628">۱۳٪</text>
</g>
<text x="320" y="252" font-size="12.5" text-anchor="middle" opacity=".72">فقط ۲۹٪ مشتریان B2B کاملاً درگیرند و ۷۱٪ در معرض ریزش‌اند — Gallup</text>
<text x="320" y="280" font-size="12.5" text-anchor="middle" opacity=".72">رضایتِ بالا، تضمینِ درگیری نیست — ۶۰٪ خیلی‌راضی‌ها هم درگیر نیستند</text>
</svg>
</figure>

{info_grid([
 ('۲۹٪','29%','مشتریان B2B که کاملاً درگیرند (گالوپ)','B2B customers who are fully engaged (Gallup)'),
 ('۷۱٪','71%','در معرض ریزش به رقیب — حتی وقتی راضی‌اند','At risk of leaving for a competitor — even when satisfied'),
 ('۲۳٪','23%','پریمیوم مشتریِ درگیر: سهم کیف، سود، درآمد و رشد رابطه','Engaged-customer premium: wallet share, profit, revenue, growth'),
 ('۷۲٪','72%','مشتریِ درگیر بیشتر در شرکت‌هایی با بیشترین تأثیر بر مشتری','More engaged customers at companies with highest customer impact'),
])}

<h2 class="art-h2" data-en="3 · The 23% premium: engagement pays">۳ · پریمیوم ۲۳٪: درگیری، پول می‌سازد</h2>
<p data-en="Gallup's commercial finding is blunt: fully engaged customers represent a 23% premium over the average customer in share of wallet, profitability, revenue and relationship growth. In B2B that premium is not abstract — it is the client who renews without a bidding war, calls you first when a new project opens, and forwards your name to a colleague without being asked. That last behavior is the bridge to referral marketing: engagement does not stop at retention, it manufactures advocacy. An engaged customer is a sales channel you do not pay a commission to.">یافتهٔ تجاری گالوپ صریح است: مشتریِ کاملاً درگیر نسبت به مشتریِ متوسط، در سهم کیف، سودآوری، درآمد و رشد رابطه پریمیوم ۲۳٪ می‌سازد. در B2B این پریمیوم انتزاعی نیست — همان مشتری‌ای است که بدون یک جنگ مناقصه تمدید می‌کند، وقتی پروژهٔ تازه‌ای باز می‌شود اول به شما زنگ می‌زند و بی‌آنکه از او بخواهید، اسم شما را به هم‌صنعتش می‌دهد. همین رفتار آخر، پلِ «بازاریابی ارجاعی» است: درگیری در حفظ مشتری متوقف نمی‌شود، طرفداری علنی تولید می‌کند. مشتریِ درگیر، کانال فروشی است که commission نمی‌دهید.</p>

<h2 class="art-h2" data-en="4 · Why B2B networking is the engagement engine">۴ · چرا شبکه‌سازی B2B موتور درگیری است</h2>
<p data-en="If engagement is rational, emotional and psychological attachment, then the question is mechanical: which repeated touchpoints manufacture that attachment? Gallup's own answer for employee engagement points at managers and rhythm; the same logic runs in reverse for customers. A structured networking program gives a B2B relationship the four ingredients a survey never will: weekly presence (the chapter meeting keeps you in front of the same decision-makers), documented trust (GAINS 1-2-1s turn acquaintance into a documented market), visible integrity (referrals reported openly in the room), and pride (an industry-exclusive seat — I am one of one in my city chapter). Satisfaction is manufactured in the delivery meeting; engagement is manufactured between meetings.">اگر درگیری یعنی پیوند عقلانی، عاطفی و روانی، سؤال مکانیکی است: کدام تماس‌های تکراری این پیوند را می‌سازند؟ پاسخ خودِ گالوپ برای درگیری کارکنان به «مدیر و ریتم» می‌رسد؛ همان منطق برای مشتری هم برعکس اجرا می‌شود. برنامهٔ شبکه‌سازیِ ساختارمند به رابطهٔ B2B چهار ماده‌ای می‌دهد که هیچ پرسش‌نامه‌ای نمی‌دهد: حضور هفتگی (جلسهٔ فصل، شما را هر هفته جلوی همان تصمیم‌گیرنده‌ها می‌گذارد)، اعتمادِ مستند (تک‌به‌تک‌های GAINS آشنایی را به «بازار مستند» تبدیل می‌کند)، صداقتِ دیدنی (ارجاع‌هایی که علنی در جمع گزارش می‌شوند) و غرور (صندلی انحصاری صنعت — «در فصل شهر من، از صنعت من فقط من هستم»). رضایت، در جلسهٔ تحویل ساخته می‌شود؛ درگیری، بینِ جلسات.</p>

<figure class="art-fig reveal fig-wm">
<svg class="art-chart" viewBox="0 0 640 230" role="img" aria-label="مسیر ساختارمند: از تماس تکراری تا پریمیوم و ارجاع">
<text x="320" y="28" font-size="15" font-weight="800" text-anchor="middle" opacity=".9">مسیر شبکه‌سازیِ ساختارمند تا وفاداری — مدل هم‌افزا بر پایهٔ دادهٔ گالوپ</text>
<g font-size="12.5" opacity=".95">
<rect x="468" y="62" width="150" height="72" rx="10" fill="#43D9A3" opacity=".14"/>
<rect x="468" y="62" width="150" height="72" rx="10" fill="none" stroke="#43D9A3" stroke-width="1.5" opacity=".7"/>
<text x="543" y="92" text-anchor="middle" font-weight="800">تماس ساختارمند</text>
<text x="543" y="112" text-anchor="middle" opacity=".75">جلسهٔ هفتگی + تک‌به‌تک</text>
<text x="543" y="128" text-anchor="middle" opacity=".75">دفتر ارجاع</text>
<rect x="316" y="62" width="126" height="72" rx="10" fill="#4FA8F8" opacity=".14"/>
<rect x="316" y="62" width="126" height="72" rx="10" fill="none" stroke="#4FA8F8" stroke-width="1.5" opacity=".7"/>
<text x="379" y="98" text-anchor="middle" font-weight="800">اعتماد مستند</text>
<text x="379" y="118" text-anchor="middle" opacity=".75">شبکهٔ همدیگر را</text>
<text x="379" y="134" text-anchor="middle" opacity=".75">می‌شناسیم</text>
<rect x="168" y="62" width="122" height="72" rx="10" fill="#8B7CF8" opacity=".14"/>
<rect x="168" y="62" width="122" height="72" rx="10" fill="none" stroke="#8B7CF8" stroke-width="1.5" opacity=".7"/>
<text x="229" y="98" text-anchor="middle" font-weight="800">درگیری</text>
<text x="229" y="118" text-anchor="middle" opacity=".75">عقلانی + عاطفی</text>
<text x="229" y="134" text-anchor="middle" opacity=".75">+ روانی</text>
<rect x="20" y="62" width="122" height="72" rx="10" fill="#F8B84F" opacity=".16"/>
<rect x="20" y="62" width="122" height="72" rx="10" fill="none" stroke="#F8B84F" stroke-width="1.5" opacity=".8"/>
<text x="81" y="92" text-anchor="middle" font-weight="800">پریمیوم ۲۳٪</text>
<text x="81" y="112" text-anchor="middle" opacity=".75">+ طرفداری علنی</text>
<text x="81" y="128" text-anchor="middle" opacity=".75">+ ارجاع تازه</text>
<path d="M 468 98 L 444 98" stroke="#85ced1" stroke-width="2.5" fill="none" marker-end="url(#arw)"/>
<path d="M 316 98 L 292 98" stroke="#85ced1" stroke-width="2.5" fill="none" marker-end="url(#arw)"/>
<path d="M 168 98 L 144 98" stroke="#85ced1" stroke-width="2.5" fill="none" marker-end="url(#arw)"/>
</g>
<defs><marker id="arw" markerWidth="8" markerHeight="8" refX="6" refY="4" orient="auto"><path d="M0,0 L8,4 L0,8 z" fill="#85ced1"/></marker></defs>
<text x="320" y="182" font-size="12.5" text-anchor="middle" opacity=".72">مشتریِ درگیر، ۲۳٪ پریمیوم می‌سازد و اولین معرفی‌کنندهٔ شما می‌شود</text>
<text x="320" y="206" font-size="12.5" text-anchor="middle" opacity=".72">بینِ جلسات است که درگیری ساخته می‌شود — نه در جلسهٔ تحویل</text>
</svg>
</figure>

<h2 class="art-h2" data-en="5 · The prescription for Iranian SME owners">۵ · نسخهٔ عملی برای مدیر ایرانی</h2>
<p data-en="Translate the Gallup data into five moves you can start this Monday: one — stop measuring satisfaction alone; add one engagement question to every review: «which of your own suppliers would you introduce to us?» Two — fix one weekly appointment with the same group of decision-makers; variety is for entertainment, repetition is for trust. Three — run two GAINS 1-2-1s a month and write the findings down; undocumented networks do not refer. Four — give one qualified referral per month and report it publicly; engagement is contagious inside a room that scores giving. Five — protect your seat: one industry per chapter means your competitor is not in the room, and your pride — the fourth driver of engagement — has somewhere to live. HamAfza's chapter software exists to run exactly this rhythm: the weekly agenda, the GAINS profiles, the referral ledger and the follow-up cycle of days 1, 7, 14 and 30.">دادهٔ گالوپ را به پنج حرکت ترجمه کنید که از همین دوشنبه شروع می‌شوند: یک — اندازه‌گیریِ رضایتِ تنها را کنار بگذارید؛ به هر بازنگریِ مشتری این سؤال را اضافه کنید: «از تأمین‌کننده‌های خودتان، کدام را به ما معرفی می‌کنید؟» دو — یک قرار ثابتِ هفتگی با همان گروه از تصمیم‌گیرنده‌ها ببندید؛ تنوع برای سرگرمی است، تکرار برای اعتماد. سه — ماهی دو تک‌به‌تک GAINS اجرا کنید و نتیجه را مکتوب کنید؛ شبکهٔ مستندنشده، معرفی نمی‌کند. چهار — ماهی یک ارجاع واجد شرایط بدهید و همان را علنی گزارش کنید؛ درگیری در جمعی که «دادن» را نمره می‌دهد مسری است. پنج — صندلی‌ات را محفوظ نگه دار: از هر صنعت یک عضو یعنی رقیب‌ات در اتاق نیست و غرور — چهارمین محرکِ درگیری — جایی برای زندگی دارد. نرم‌افزار فصل‌های هم‌افزا دقیقاً برای همین ریتم ساخته شده است: دستور جلسهٔ هفتگی، پروفایل‌های GAINS، دفتر ارجاع و چرخهٔ پیگیری روزهای ۱، ۷، ۱۴ و ۳۰.</p>

<p class="reveal" style="margin-top:18px;font-size:.85rem;color:var(--muted);line-height:2">منابع — <a class="author-link" href="https://www.gallup.com/workplace/266258/engagement-competitive-edge.aspx" rel="noopener" target="_blank">Make Customer Engagement Your Competitive Edge (Gallup)</a> · <a class="author-link" href="https://www.gallup.com/workplace/311870/customer-centricity.aspx" rel="noopener" target="_blank">Use a Customer-Centric Strategy to Build Engagement and Loyalty (Gallup)</a></p>
</div></section>'''
    return dict(slug='b2b-networking', old='article-6', special=('مقالهٔ ۰۶', 'Article 06'), pub=dt, read=10, editorial='۴٫۸',
        title_fa='رضایت مشتری فریب می‌دهد؛ شبکه‌سازی B2B وفاداری می‌سازد — دادهٔ گالوپ',
        title_en="Customer satisfaction deceives; B2B networking builds loyalty — Gallup's data",
        desc_fa='دادهٔ گالوپ: از مشتریان B2Bِ خیلی راضی فقط ۴۰٪ کاملاً درگیرند و ۷۱٪ در معرض ریزش‌اند؛ مشتریِ درگیر ۲۳٪ پریمیوم می‌سازد. چگونه شبکه‌سازی B2B ساختارمند — جلسهٔ هفتگی، تک‌به‌تک GAINS و بازاریابی ارجاعی — وفاداری و حفظ مشتری را می‌سازد.',
        desc_en="Gallup: only 40% of very-satisfied B2B customers are fully engaged and 71% are at risk; engaged customers deliver a 23% premium. How structured B2B networking — weekly chapters, GAINS 1-2-1s and referral marketing — builds loyalty and retention.",
        img='/assets/img/b2b-networking-hero.jpg',
        tags=[TAG_TAX['gallup-research'], TAG_TAX['b2b-sales'], TAG_TAX['customer-lifetime-value'], TAG_TAX['referral-marketing'], TAG_TAX['business-trust'], TAG_TAX['structured-networking']],
        faq=[
            ('چرا رضایت مشتری کافی نیست؟','Why is customer satisfaction not enough?',
             'دادهٔ گالوپ: از مشتریان B2Bِ خیلی راضی از مدیر حسابشان فقط ۴۰٪ کاملاً درگیرند و بدون رضایت کامل این عدد به ۱۳٪ می‌رسد؛ رضایت یک نظر است، درگیری رفتارِ خرید مجدد و معرفی است. در مجموع فقط ۲۹٪ مشتریان B2B درگیرند و ۷۱٪ در معرض ریزش‌اند.','Gallup: among B2B customers very satisfied with their account manager, only 40% are fully engaged, dropping to 13% without full satisfaction; satisfaction is an opinion, engagement is repeat-purchase and advocacy behavior. Overall only 29% of B2B customers are engaged and 71% are at risk of churn.'),
            ('«مشتری کاملاً درگیر» یعنی چه؟','What does “fully engaged customer” mean?',
             'طبق تعریف گالوپ، درگیری یعنی پیوند عقلانی، عاطفی و روانی مشتری به برند یا محصول؛ مشتریِ کاملاً درگیر در سهم کیف، سودآوری، درآمد و رشد رابطه پریمیوم ۲۳٪ نسبت به مشتری متوسط می‌سازد.','Per Gallup, engagement is the customer\'s rational, emotional and psychological attachment to a brand or product; fully engaged customers deliver a 23% premium over average customers in share of wallet, profitability, revenue and relationship growth.'),
            ('شبکه‌سازی چگونه وفاداری مشتری می‌سازد؟','How does networking build customer loyalty?',
             'درگیری از تماس‌های تکراریِ ساختارمند ساخته می‌شود: جلسهٔ هفتگی با همان تصمیم‌گیرنده‌ها، تک‌به‌تک‌های مستند GAINS، گزارش علنی ارجاع‌ها و صندلی انحصاری صنعت؛ این چهار ماده، پیوند عقلانی و عاطفی را بینِ جلسات می‌سازند — جایی که رضایتِ تنها به درگیری تبدیل می‌شود.','Engagement is built by repeated structured touchpoints: a weekly meeting with the same decision-makers, documented GAINS 1-2-1s, openly reported referrals and an industry-exclusive seat; these four ingredients create rational and emotional attachment between meetings — exactly where satisfaction turns into engagement.'),
            ('از کجا شروع کنم؟ اولین قدم عملی چیست؟','Where do I start? What is the first practical step?',
             'از همین دوشنبه: یک قرار ثابت هفتگی ببندید، ماهی دو تک‌به‌تک GAINS اجرا و مکتوب کنید، ماهی یک ارجاع واجد شرایط بدهید و علنی گزارشش کنید و به هر بازنگریِ مشتری سؤال معرفی اضافه کنید؛ چرخهٔ پیگیری روزهای ۱، ۷، ۱۴ و ۳۰ را هم روشن نگه دارید.','Start this Monday: fix one weekly appointment, run and document two GAINS 1-2-1s a month, give one qualified referral per month and report it openly, add an introduction question to every customer review, and keep the 1-7-14-30 follow-up cycle running.'),
        ],
        body=body)
