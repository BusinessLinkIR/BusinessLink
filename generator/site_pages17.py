#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Articles 12–15: knowledge-base batch 2 (every-2-days calendar, Dec 27 2026 → Jan 2 2027)."""
from datetime import datetime
from article_lib import TEHRAN, TAG_TAX, meta_chips, art_hero, quote, info_grid
from site_pages16 import SRC, _src, _svg_bar
globals().update(SRC)


def body_12():
    """سرمایهٔ اجتماعی و اعتماد — شنبه ۶ دی / Saturday Dec 27 2026"""
    dt = datetime(2026, 12, 27, 8, 0, tzinfo=TEHRAN)
    chips = meta_chips(dt, 11, ('مقالهٔ ۱۲', 'Article 12'))
    head = art_hero('/assets/img/hero-handshake.jpg',
        'سرمایهٔ اجتماعی: دارایی نامرئی که资产负债表 شما نشان نمی‌دهد',
        'Social capital: the invisible asset your balance sheet does not show',
        'اعتماد به‌عنوان زیرساخت، سه سطح سرمایهٔ اجتماعی و چراغ‌های فرصت — چرا یک فصل ارجاع، کار یک دپارتمان بازاریابی را می‌کند.',
        'Trust as infrastructure, the three levels of social capital and opportunity lights — why a referral chapter does the work of a marketing department.',
        chips, 'اعتماد به‌عنوان زیرساخت کسب‌وکار')
    body = f'''
{head}
<section id="art-body"><div class="container art-wrap">
<div class="art-tldr reveal">
<h3 data-en="⚡ TL;DR — for entrepreneurs and managers">⚡ خلاصهٔ مقاله برای کارآفرینان و مدیران</h3>
<ul>
<li data-en="Social capital is the stock of trust that lets deals happen without collateral: it does not appear on the balance sheet, but it decides the cost of every transaction.">سرمایهٔ اجتماعی، موجودیِ اعتمادی است که معامله را بی‌واسطهٔ وثیقه ممکن می‌کند؛ در ترازنامه نمی‌آید اما هزینهٔ هر تراکنش را تعیین می‌کند.</li>
<li data-en="Gallup: 71% of B2B customers are at risk of leaving for a competitor — low-trust relationships are the most expensive asset a business owns.">گالوپ: ۷۱٪ مشتریان B2B در معرض ریزش به رقیب‌اند — رابطه‌های کم‌اعتماد، گران‌ترین داراییِ یک کسب‌وکارند.</li>
<li data-en="The chapter is a trust factory: 25 exclusive seats, weekly rhythm, documented referrals — social capital produced on schedule, not by accident.">فصل، کارخانهٔ اعتماد است: ۲۵ صندلی انحصاری، ریتم هفتگی، ارجاع مستند — سرمایهٔ اجتماعیِ تولیدشده سرِ وقت، نه اتفاقی.</li>
</ul>
</div>

<h2 class="art-h2" data-en="1 · The asset you cannot invoice">۱ · دارایی‌ای که نمی‌توان صورتحسابش کرد</h2>
<p data-en="Every Iranian SME owner has felt it: two identical offers, and the deal goes to the supplier whose name came from a trusted friend. The difference is social capital — the accumulated trust that lowers the cost of the next transaction. Economists have measured its reach for decades; for a business it shows up as faster yeses, better payment terms and customers who forgive a mistake. The {bl_struct} engine is a machine for manufacturing exactly this asset, and the {bl_econ} article priced its output.">هر صاحب SME آن را حس کرده: دو پیشنهاد یکسان، و معامله به همان تأمین‌کننده‌ای می‌رود که اسمش از یک دوست مورد اعتماد آمده. تفاوت، سرمایهٔ اجتماعی است — اعتماد انباشته‌ای که هزینهٔ تراکنش بعدی را پایین می‌آورد. اقتصاددان‌ها ده‌ها ست دامنه‌اش را اندازه گرفته‌اند؛ برای یک کسب‌وکار، خودش را با «بله»های سریع‌تر، شرایط پرداخت بهتر و مشتری‌هایی که اشتباه را می‌بخشند نشان می‌دهد. موتور {bl_struct} دقیقاً همین دارایی را تولید می‌کند و مقالهٔ {bl_econ} خروجی‌اش را قیمت‌گذاری کرده است.</p>

{quote('سرمایهٔ مالی، معامله را انجام می‌دهد؛ سرمایهٔ اجتماعی تعیین می‌کند معامله اصلاً شروع شود یا نه.',
'Financial capital closes the deal; social capital decides whether the deal starts at all.',
'— چرا فصل ارجاع کار می‌کند','— why the referral chapter works')}

<h2 class="art-h2" data-en="2 · The three levels of social capital">۲ · سه سطح سرمایهٔ اجتماعی</h2>
<p data-en="Level one — bonding: trust inside your own team and family; strong but small. Level two — bridging: ties across industries and cities; this is where referrals live. Level three — linking: ties to institutions, authorities and large buyers; the level most Iranian SMEs never build. A chapter is engineered for levels two and three: 25 non-competing industries under one roof, plus the institutional credibility of a verified directory and a public referral ledger. Gallup's workplace data ({bl_gsc}) adds the human floor underneath: engagement and trust are the same muscle — a lonely, disengaged founder cannot manufacture trust for a company.">سطح یک — پیوندی: اعتماد داخل تیم و خانوادهٔ خودتان؛ قوی اما کوچک. سطح دو — پل‌زنی: ارتباط بین صنایع و شهرها؛ اینجا ارجاع زندگی می‌کند. سطح سه — پیوند نهادی: ارتباط با سازمان‌ها، نهادها و خریداران بزرگ؛ سطحی که بیشتر SMEهای ایرانی هرگز نمی‌سازند. فصل برای سطوح دو و سه مهندسی شده: ۲۵ صنعت غیررقیب زیر یک سقف، به‌علاوهٔ اعتبار نهادیِ دایرکتوری اعتبارسنجی‌شده و دفتر ارجاع علنی. دادهٔ محیط کار گالوپ ({bl_gsc}) کفِ انسانی‌اش را اضافه می‌کند: درگیری و اعتماد یک ماهیچه‌اند — بنیان‌گذارِ تنها و بی‌درگیر نمی‌تواند برای یک شرکت اعتماد تولید کند.</p>

{_svg_bar('سه سطح سرمایهٔ اجتماعی و بازدهٔ هر سطح',
 [('پیوندی — تیم و خانواده', 33, '#8B7CF8'), ('پل‌زنی — بین صنایع (خانهٔ ارجاع)', 66, '#4FA8F8'), ('نهادی — سازمان‌ها و خریداران بزرگ', 100, '#43D9A3')],
 'فصل ارجاع دقیقاً برای سطوح ۲ و ۳ مهندسی شده است', 'اعتماد انباشته = هزینهٔ تراکنش پایین‌تر')}

<h2 class="art-h2" data-en="3 · Trust as infrastructure">۳ · اعتماد به‌عنوان زیرساخت</h2>
<p data-en="Trust works like a road network: invisible while it works, catastrophic when it fails. Gallup's B2B finding — only 29% of customers fully engaged, 71% at risk — is a map of worn roads; most relationships are one competitor's call away from closure. The repair crew is not a campaign; it is rhythm: the weekly meeting, the {bl_1o1} calendar, the {bl_fu} cycle. Each is a maintenance pass on the road between you and your market.">اعتماد مثل شبکهٔ جاده работает: تا کار می‌کند ناپیداست، وقتی می‌شکند فاجعه است. یافتهٔ B2B گالوپ — فقط ۲۹٪ مشتری کاملاً درگیر، ۷۱٪ در معرض ریسک — نقشهٔ جاده‌های فرسوده است؛ بیشتر رابطه‌ها یک تماسِ رقیب تا بسته‌شدن فاصله دارند. تیم تعمیر، کمپین نیست؛ ریتم است: جلسهٔ هفتگی، تقویم {bl_1o1}، چرخهٔ {bl_fu}. هر کدام یک عبورِ تعمیراتی روی جادهٔ بین شما و بازارتان است.</p>

<h2 class="art-h2" data-en="4 · Opportunity lights: signaling in a low-trust market">۴ · چراغ‌های فرصت: علامت‌دهی در بازار کم‌اعتماد</h2>
<p data-en="In a low-trust market, the most expensive information is «who is ready to buy this week». The opportunity-light ritual makes it public inside the room: red — not now; yellow — carefully; green — open to contact. Signaling converts private knowledge into chapter infrastructure; a green light means 24 members are now actively prospecting for you — a marketing department's work, at the cost of one sentence. In {bl_rm} terms, the light is the trigger station of the referral pipeline.">در بازار کم‌اعتماد، گران‌ترین اطلاعات این است که «این هفته کسی آمادهٔ خرید است». آیین چراغ فرصت آن را داخل اتاق علنی می‌کند: قرمز — فعلاً نه؛ زرد — با احتیاط؛ سبز — آمادهٔ تماس. علامت‌دهی، دانش خصوصی را به زیرساخت فصل تبدیل می‌کند؛ یک چراغ سبز یعنی ۲۴ عضو الان برای شما پروسپکت می‌کنند — کارِ یک دپارتمان بازاریابی، به قیمت یک جمله. به زبان {bl_rm}، چراغ، ایستگاهِ ماشهٔ خط لولهٔ ارجاع است.</p>

<h2 class="art-h2" data-en="5 · Building your balance sheet of trust">۵ · ترازنامهٔ اعتماد خودتان را بسازید</h2>
<p data-en="Audit it like an asset, because it is one. Assets: the 15 people who know exactly what you sell, your documented GAINS profiles, your logged referrals and your public commitments kept. Liabilities: the promises without dates, the unanswered introductions, the meetings that ended without a summary. The {bl_gains} profile is your share certificate; the referral ledger ({bl_econ}) is your statement of account. Quarterly, sit down and read the balance: in social capital, unlike money, the balance grows by spending it — every referral given is a deposit, not a withdrawal.">آن را مثل دارایی ممیزی کنید، چون هست. دارایی‌ها: ۱۵ نفری که دقیقاً می‌دانند چه می‌فروشید، پروفایل‌های GAINS مستند، ارجاع‌های ثبت‌شده و قول‌های علنیِ عمل‌شده. بدهی‌ها: قول‌های بی‌تاریخ، معرفی‌های بی‌پاسخ، جلسه‌هایی که بی‌خلاصه تمام شدند. پروفایل {bl_gains} گواهی سهام شماست؛ دفتر ارجاع ({bl_econ}) صورتحسابتان. هر فصل بنشینید و تراز را بخوانید: در سرمایهٔ اجتماعی برخلاف پول، موجودی با خرج‌کردن زیاد می‌شود — هر ارجاعی که می‌دهید، واریزی است نه برداشت.</p>

{_src(SRC['gallup'] + ' · ' + SRC['gallup_lone'],
      SRC['bl_struct'] + ' · ' + SRC['bl_econ'] + ' · ' + SRC['bl_gsc'] + ' · ' + SRC['bl_1o1'] + ' · ' + SRC['bl_fu'] + ' · ' + SRC['bl_rm'])}
</div></section>'''
    return dict(slug='social-capital-trust', old='article-12', special=('مقالهٔ ۱۲', 'Article 12'), pub=dt, read=11, editorial='۴٫۸',
        title_fa='سرمایهٔ اجتماعی: دارایی نامرئی که ترازنامهٔ شما نشان نمی‌دهد',
        title_en='Social capital: the invisible asset your balance sheet does not show',
        desc_fa='اعتماد به‌عنوان زیرساخت، سه سطح سرمایهٔ اجتماعی (پیوندی، پل‌زنی، نهادی)، چراغ‌های فرصت و ترازنامهٔ اعتماد — چرا فصل ارجاع کار یک دپارتمان بازاریابی را می‌کند.',
        desc_en='Trust as infrastructure, the three levels of social capital, opportunity lights and the balance sheet of trust — why a referral chapter does a marketing department\'s work.',
        img='/assets/img/hero-handshake.jpg',
        tags=[TAG_TAX['social-capital'], TAG_TAX['business-trust'], TAG_TAX['gallup-research'], TAG_TAX['referral-economics'], TAG_TAX['structured-networking']],
        faq=[
            ('سرمایهٔ اجتماعی دقیقاً چیست؟','What exactly is social capital?',
             'موجودیِ اعتمادِ انباشته که هزینهٔ تراکنش‌های بعدی را پایین می‌آورد: «بله»های سریع‌تر، شرایط پرداخت بهتر و بخشش اشتباه؛ در ترازنامه نمی‌آید اما ارزش هر معامله را تعیین می‌کند.','The accumulated stock of trust that lowers the cost of future transactions: faster yeses, better payment terms, forgiven mistakes; invisible on the balance sheet but decisive for every deal.'),
            ('سه سطح سرمایهٔ اجتماعی کدام‌اند؟','What are the three levels of social capital?',
             'پیوندی (تیم و خانواده)، پل‌زنی (بین صنایع و شهرها — خانهٔ ارجاع) و نهادی (ارتباط با سازمان‌ها و خریداران بزرگ)؛ فصل ارجاع دقیقاً برای سطوح ۲ و ۳ مهندسی شده است.','Bonding (team and family), bridging (across industries and cities — where referrals live) and linking (institutions and large buyers); the referral chapter is engineered for levels two and three.'),
            ('چراغ‌های فرصت چه کار می‌کنند؟','What do opportunity lights do?',
             'گران‌ترین اطلاعات بازار — «کی آمادهٔ خرید است» — را داخل فصل علنی می‌کنند: قرمز/زرد/سبز؛ یک چراغ سبز یعنی ۲۴ عضو برای شما پروسپکت می‌کنند با هزینهٔ یک جمله.','They make the market\'s most expensive information — who is ready to buy — public inside the chapter: red/yellow/green; one green light means 24 members are prospecting for you at the cost of one sentence.'),
            ('چرا سرمایهٔ اجتماعی با خرج‌کردن زیاد می‌شود؟','Why does social capital grow by spending it?',
             'هر ارجاع داده‌شده، واریزی است نه برداشت: طرف مقابل اعتماد شما را ثبت می‌کند و شبکه‌اش را به سمت شما باز می‌کند؛ برخلاف پول، گردش اعتماد موجودی را بالا می‌برد.','Every referral given is a deposit, not a withdrawal: the other side registers your trust and opens their network toward you; unlike money, circulating trust raises the balance.'),
        ],
        body=body)


def body_13():
    """مرجعیت صنعتی — دوشنبه ۸ دی / Monday Dec 29 2026"""
    dt = datetime(2026, 12, 29, 8, 0, tzinfo=TEHRAN)
    chips = meta_chips(dt, 12, ('مقالهٔ ۱۳', 'Article 13'))
    head = art_hero('/assets/img/personal-brand.jpg',
        'مرجعیت صنعتی (Thought Leadership): روشی که خریدار B2B از شما شروع می‌کند',
        'Thought leadership: the method that makes the B2B buyer start with you',
        'انتشار هدفمند دانش، محتوای ۴۰-۲۵-۲۰-۱۵ و اتصال آن به شبکهٔ ارجاع — چرا مرجعیت، قیمتی ندارد که رقیب بتواند بدهد.',
        'Publishing knowledge on purpose, the 40-25-20-15 content mix and wiring it to the referral network — why authority has no price a competitor can match.',
        chips, 'ارائهٔ دانش در جمع حرفه‌ای')
    body = f'''
{head}
<section id="art-body"><div class="container art-wrap">
<div class="art-tldr reveal">
<h3 data-en="⚡ TL;DR — for entrepreneurs and managers">⚡ خلاصهٔ مقاله برای کارآفرینان و مدیران</h3>
<ul>
<li data-en="Thought leadership is not posting more; it is being the one whose name enters the buyer's mind before the vendor list exists.">مرجعیت صنعتی، بیشتر پست‌گذاشتن نیست؛ این است که اسم شما قبل از فهرست فروشندگان، وارد ذهن خریدار شده باشد.</li>
<li data-en="The 40-25-20-15 mix keeps authority high: teach 40%, behind-the-scenes 25%, introduce others 20%, direct offers only 15%.">ترکیب ۴۰-۲۵-۲۰-۱۵ اقتدار را نگه می‌دارد: ۴۰٪ آموزش، ۲۵٪ پشت‌صحنه، ۲۰٪ معرفی دیگران، فقط ۱۵٪ پیشنهاد مستقیم.</li>
<li data-en="Authority converts the network's trust into inbound: the {bl_struct} chapter gives you 25 amplifiers; thought leadership gives them something to amplify.">مرجعیت، اعتماد شبکه را به ورودی تبدیل می‌کند: فصل {bl_struct} ۲۵ تقویت‌کننده به شما می‌دهد؛ مرجعیت به آن‌ها چیزی برای تقویت کردن.</li>
</ul>
</div>

<h2 class="art-h2" data-en="1 · Why the buyer's shortlist forms before you hear about it">۱ · چرا فهرست نهایی خریدار قبل از آنکه خبردار شوید شکل می‌گیرد</h2>
<p data-en="B2B buyers arrive at the first meeting with a shortlist already written — by their network, not by Google. Thought leadership is the discipline of being inside that shortlist before the tender exists. It is not about volume; a procurement manager who has read two of your sharp market notes will carry your name into rooms you have never entered. That is why {bl_pb} (the personal layer) and this article (the strategy layer) matter more for an SME than any ad budget: ads rent attention, authority owns it.">خریداران B2B با فهرست نهاییِ از قبل نوشته‌شده به اولین جلسه می‌آیند — نوشتهٔ شبکه‌شان، نه گوگل. مرجعیت صنعتی، نظمِ آن است که قبل از وجود مناقصه، داخل آن فهرست باشید. بحث حجم نیست؛ مدیر خریدی که دو یادداشت تیز بازار شما را خوانده، اسمتان را به اتاق‌هایی می‌برد که هیچ‌وقت واردشان نشده‌اید. برای همین {bl_pb} (لایهٔ شخصی) و این مقاله (لایهٔ استراتژی) برای یک SME از هر بودجهٔ تبلیغاتی مهم‌ترند: تبلیغ توجه را اجاره می‌کند، مرجعیت مالکش می‌شود.</p>

{quote('تبلیغ، توجه را اجاره می‌کند؛ مرجعیت، مالکش می‌شود. فرقشان در سرقفلی است.',
'Ads rent attention; authority owns it. The difference is the key money.',
'— استراتژی محتوای هم‌افزا','— HamAfza\'s content strategy')}

<h2 class="art-h2" data-en="2 · The 40-25-20-15 content mix">۲ · ترکیب محتوای ۴۰-۲۵-۲۰-۱۵</h2>
<p data-en="The fastest way to destroy authority is to sound like a brochure. The HamAfza mix: 40% teaching — frameworks, numbers, how-tos from your own market (this knowledge base you are reading is the model); 25% behind-the-scenes — how you actually run the business, including failures; 20% introducing others — members of your chapter, their wins, their expertise; 15% direct offers — anchored to dates and real capacity. The 20% line is the referral engine in disguise: every public introduction you make inside your content is a {bl_rm} move that the chapter ledger later collects.">سریع‌ترین راه نابودی اقتدار، شبیه بروشور شدن است. ترکیب هم‌افزا: ۴۰٪ آموزش — چارچوب‌ها، اعداد، روش‌ها از بازار خودتان (پایگاه دانشی که می‌خوانید همین مدل است)؛ ۲۵٪ پشت‌صحنه — کسب‌وکارتان را واقعاً چطور اجرا می‌کنید، با شکست‌ها؛ ۲۰٪ معرفی دیگران — اعضای فصل، موفقیت‌ها و تخصص‌هایشان؛ ۱۵٪ پیشنهاد مستقیم — لنگرشده به تاریخ و ظرفیت واقعی. خطِ ۲۰٪ در پوشش، همان موتور ارجاع است: هر معرفی علنی در محتوای شما، یک حرکت {bl_rm} است که دفتر فصل بعداً جمعش می‌کند.</p>

{_svg_bar('ترکیب محتوای ۴۰-۲۵-۲۰-۱۵ برای مرجعیت صنعتی',
 [('آموزش (چارچوب‌ها و اعداد)', 40, '#43D9A3'), ('پشت‌صحنهٔ کسب‌وکار', 25, '#4FA8F8'), ('معرفی دیگران (موتور ارجاع)', 20, '#8B7CF8'), ('پیشنهاد مستقیم (تاریخ‌دار)', 15, '#F8B84F')],
 'خریدار به کسی اعتماد می‌کند که آموزش داده، نه کسی که فقط فروخته', 'هر معرفی علنی، بعداً در دفتر ارجاع فصل جمع می‌شود')}

<h2 class="art-h2" data-en="3 · Authority compounds through the network">۳ · مرجعیت از شبکه مرکب می‌شود</h2>
<p data-en="A solo content creator shouts into the void; a chapter member publishes into an amplifier. Twenty-five non-competing professionals, each carrying your framework into their own customer conversations, is a distribution no Iranian SME can buy. Gallup's engagement logic ({bl_b2b}) applies again: a decision-maker who repeatedly meets your name attached to useful knowledge forms the rational-emotional attachment that engagement is made of. The {bl_gains} 1-2-1s give you the material — every documented member is a story, a case, a market insight to publish with permission.">تولیدکنندهٔ محتوای تنها به خلأ فریاد می‌زند؛ عضو فصل به تقویت‌کننده منتشر می‌کند. بیست‌وپنج حرفه‌ای غیررقیب که هر کدام چارچوب شما را به گفتگوهای مشتریان خودشان می‌برند، توزیعی است که هیچ SME ایرانی نمی‌تواند بخرد. منطق درگیری گالوپ ({bl_b2b}) دوباره اجرا می‌شود: تصمیم‌گیری که مکرر اسم شما را به دانشِ مفیدِ چسبیده می‌بیند، همان پیوند عقلانی-عاطفی را می‌سازد که جنس درگیری است. تک‌به‌تک‌های {bl_gains} مادهٔ خام را می‌دهند — هر عضو مستند، یک داستان، یک پرونده و یک بینش بازار برای انتشارِ با اجازه است.</p>

<h2 class="art-h2" data-en="4 · The authority-referral flywheel">۴ · چرخ‌دندهٔ مرجعیت–ارجاع</h2>
<p data-en="The flywheel runs in four strokes. Stroke one: publish a sharp, useful framework. Stroke two: teach it in the chapter — your weekly education slot is a test lab. Stroke three: members repeat it in their own networks (the 20% introduce-others content trains them how). Stroke four: the referrals arrive pre-qualified — the buyer already speaks your language. Then the referrals themselves become content (case studies with permission), and the wheel spins faster. This is why the {bl_struct} model pairs the meeting ritual with a knowledge base instead of an ad budget.">چرخ‌دنده در چهار زمان می‌چرخد. زمان یک: یک چارچوب تیز و مفید منتشر کنید. زمان دو: در فصل آموزشش بدهید — جایگاه آموزشی هفتگی‌تان آزمایشگاه است. زمان سه: اعضا آن را در شبکه‌های خودشان تکرار می‌کنند (محتوای ۲۰٪ معرفی-دیگران، روشش را به آن‌ها یاد می‌دهد). زمان چهار: ارجاع‌ها از قبل واجد شرایط می‌رسند — خریدار زبان شما را از قبل صحبت می‌کند. بعد خود ارجاع‌ها محتوا می‌شوند (پروندهٔ موفقیت با اجازه) و چرخ تندتر می‌چرخد. برای همین مدل {bl_struct} آیین جلسه را با پایگاه دانش جفت می‌کند، نه با بودجهٔ تبلیغات.</p>

<h2 class="art-h2" data-en="5 · The 90-day authority plan">۵ · برنامهٔ ۹۰ روزهٔ مرجعیت</h2>
<p data-en="Month one — pick one battle: the single question your market asks that you answer better than anyone; write the definitive 2,000-word answer (this is also your SEO/GEO flagship). Month two — decompose it: one framework, three numbers, five FAQs, one talk; test the talk in your chapter's education slot. Month three — distribute through the network: let members quote you, collect two case studies from referrals, and measure inbound — not by likes, but by how many first meetings start with «I read your piece».">ماه اول — یک جبهه انتخاب کنید: آن سؤال واحدی که بازارتان می‌پرسد و شما بهتر از همه جوابش را می‌دهید؛ پاسخ قطعیِ ۲۰۰۰-کلمه‌ای‌اش را بنویسید (این پرچم SEO/GEO شما هم هست). ماه دوم — تجزیه‌اش کنید: یک چارچوب، سه عدد، پنج پرسش پرتکرار، یک ارائه؛ ارائه را در جایگاه آموزشی فصل تست کنید. ماه سوم — از شبکه توزیع کنید: اجازه دهید اعضا نقل‌قولتان کنند، دو پروندهٔ موفقیت از ارجاع‌ها جمع کنید و ورودی را اندازه بگیرید — نه با لایک، با تعداد جلساتی که با «مطلب شما را خواندم» شروع می‌شوند.</p>

{_src(SRC['gallup'],
      SRC['bl_pb'] + ' · ' + SRC['bl_struct'] + ' · ' + SRC['bl_rm'] + ' · ' + SRC['bl_gains'] + ' · ' + SRC['bl_b2b'])}
</div></section>'''
    return dict(slug='thought-leadership-b2b', old='article-13', special=('مقالهٔ ۱۳', 'Article 13'), pub=dt, read=12, editorial='۴٫۹',
        title_fa='مرجعیت صنعتی: روشی که خریدار B2B از شما شروع می‌کند',
        title_en='Thought leadership: the method that makes the B2B buyer start with you',
        desc_fa='ترکیب محتوای ۴۰-۲۵-۲۰-۱۵، چرخ‌دندهٔ مرجعیت–ارجاع و برنامهٔ ۹۰ روزه — چگونه دانش منتشرشده، خریدار را قبل از مناقصه به شما لنگر می‌کند.',
        desc_en='The 40-25-20-15 content mix, the authority-referral flywheel and the 90-day plan — how published knowledge anchors the buyer to you before the tender exists.',
        img='/assets/img/personal-brand.jpg',
        tags=[TAG_TAX['thought-leadership'], TAG_TAX['personal-branding'], TAG_TAX['referral-marketing'], TAG_TAX['b2b-sales'], TAG_TAX['gains-profiling']],
        faq=[
            ('مرجعیت صنعتی چیست؟','What is thought leadership?',
             'نظمِ انتشار دانشِ تخصصی به‌گونه‌ای که اسم شما قبل از فهرست فروشندگان وارد ذهن خریدار شود؛ خریدار B2B با فهرست از قبل نوشته‌شده به جلسه می‌آید — نوشتهٔ شبکه‌اش، نه گوگل.','The discipline of publishing expert knowledge so your name enters the buyer\'s mind before the vendor list exists; B2B buyers arrive with a pre-written shortlist — written by their network, not Google.'),
            ('ترکیب ۴۰-۲۵-۲۰-۱۵ چیست؟','What is the 40-25-20-15 mix?',
             '۴۰٪ آموزش (چارچوب و اعداد)، ۲۵٪ پشت‌صحنه، ۲۰٪ معرفی دیگران (موتور ارجاع پنهان) و فقط ۱۵٪ پیشنهاد مستقیم؛ این ترکیب مانع شبیه‌شدن به بروشور می‌شود.','40% teaching (frameworks and numbers), 25% behind-the-scenes, 20% introducing others (the hidden referral engine) and only 15% direct offers; the mix keeps you from sounding like a brochure.'),
            ('مرجعیت چه ربطی به ارجاع دارد؟','What does authority have to do with referrals?',
             'چرخ‌دندهٔ مرجعیت–ارجاع: محتوا → آموزش در فصل → تکرار توسط ۲۵ عضو در شبکه‌های خودشان → ارجاعِ از قبل واجد شرایط؛ ارجاع‌ها خودشان پروندهٔ موفقیت می‌شوند و چرخ تندتر می‌چرخد.','The authority-referral flywheel: content → teaching it in the chapter → 25 members repeating it in their networks → pre-qualified referrals; the referrals become case studies and the wheel spins faster.'),
            ('مرجعیت را چطور اندازه بگیرم؟','How do I measure thought leadership?',
             'نه با لایک؛ با تعداد جلسات اولی که با «مطلب شما را خواندم» شروع می‌شوند، تعداد نقل‌قول‌های اعضا و سهم ارجاع‌های رسیده بدون درخواست از شما.','Not with likes; count first meetings that start with «I read your piece», member quotations, and the share of referrals arriving without you asking.'),
        ],
        body=body)


def body_14():
    """رئیس فصل — سه‌شنبه ۱۰ دی / Wednesday Dec 31 2026"""
    dt = datetime(2026, 12, 31, 8, 0, tzinfo=TEHRAN)
    chips = meta_chips(dt, 11, ('مقالهٔ ۱۴', 'Article 14'))
    head = art_hero('/assets/img/hero-chapter-lead.jpg',
        'رئیس فصل: شغلی که ۷۰٪ موفقیت فصل شما را تعیین می‌کند',
        'The chapter president: the role that decides 70% of your chapter\'s success',
        'دادهٔ گالوپ (۷۰٪ نوسان درگیری از مدیر)، دستور جلسهٔ شش‌بخشی، قانون یک و آیین پیگیری — شغل واقعی رئیس فصل چیست؟',
        'Gallup\'s 70% manager variance, the six-part agenda, the Power of One and the follow-up ritual — what a chapter president actually does.',
        chips, 'رئیس فصل در حال رهبری جلسه')
    body = f'''
{head}
<section id="art-body"><div class="container art-wrap">
<div class="art-tldr reveal">
<h3 data-en="⚡ TL;DR — for entrepreneurs and managers">⚡ خلاصهٔ مقاله برای کارآفرینان و مدیران</h3>
<ul>
<li data-en="Gallup: managers account for at least 70% of the variance in team engagement — in a referral chapter, the president is that manager.">گالوپ: مدیران دست‌کم ۷۰٪ نوسان درگیری تیم را توضیح می‌دهند — در فصل ارجاع، رئیس فصل همان مدیر است.</li>
<li data-en="The president does not sell; the president owns the rhythm: agenda, lights, referrals, follow-up, Power of One, 1-2-1 calendar.">رئیس فصل نمی‌فروشد؛ مالکِ ریتم است: دستور جلسه، چراغ‌ها، ارجاع‌ها، پیگیری، قانون یک، تقویم تک‌به‌تک.</li>
<li data-en="A chapter with rhythm out-produces a chapter with talent: same 25 people, different system, different revenue.">فصلِ دارای ریتم از فصلِ دارای استعداد جلو می‌زند: همان ۲۵ نفر، سیستمِ متفاوت، درآمد متفاوت.</li>
</ul>
</div>

<h2 class="art-h2" data-en="1 · The 70% rule, translated for chapters">۱ · قانون ۷۰٪، ترجمه‌شده برای فصل</h2>
<p data-en="Gallup has reported for years that managers account for at least 70% of the variance in team engagement. A referral chapter is a team whose «engagement» shows up as referrals given, follow-ups kept and seats retained. Translate the rule and it stings: most struggling chapters do not have a member problem, they have a rhythm problem — nobody owns the agenda, so nobody owns the outcome. The {bl_struct} model institutionalizes the fix: the president role is designed, elected and trained, exactly because 70% of the result lives there.">گالوپ سال‌هاست گزارش می‌کند که مدیران دست‌کم ۷۰٪ نوسان درگیری تیم را توضیح می‌دهند. فصل ارجاع، تیمی است که «درگیری»‌اش خودش را به‌صورت ارجاع داده‌شده، پیگیری انجام‌شده و صندلی حفظ‌شده نشان می‌دهد. قانون را ترجمه کنید تِلخ می‌شود: بیشتر فصل‌های دست‌وپاگیر مشکلِ عضو ندارند، مشکل ریتم دارند — کسی مالک دستور جلسه نیست، پس کسی مالک نتیجه هم نیست. مدل {bl_struct} نسخه را نهادینه می‌کند: نقش رئیس فصل طراحی، انتخاب و آموزش داده می‌شود، دقیقاً چون ۷۰٪ نتیجه همان‌جاست.</p>

{quote('فصلِ دارای ریتم از فصلِ دارای استعداد جلو می‌زند: همان ۲۵ نفر، سیستمِ متفاوت، درآمد متفاوت.',
'A chapter with rhythm out-produces a chapter with talent: same 25 people, different system, different revenue.',
'— درس ۷۰٪ گالوپ برای فصل‌ها','— Gallup\'s 70% lesson for chapters')}

<h2 class="art-h2" data-en="2 · The six-part agenda">۲ · دستور جلسهٔ شش‌بخشی</h2>
<p data-en="The weekly meeting runs on rails, not improvisation: one — open with wins (referrals closed since last week, publicly thanked); two — education slot (a member teaches a framework — the {bl_th} flywheel in action); three — opportunity lights (red/yellow/green declarations); four — referral passes (qualified ones read aloud with need, timing, budget); five — follow-up review (the public ledger — promises kept and missed); six — close with the Power of One (each member commits to one introduction before next week). The agenda is the product; everything else in {bl_struct} is packaging.">جلسهٔ هفتگی روی ریل اجرا می‌شود نه بداهه: یک — شروع با بردها (ارجاع‌های بسته‌شده از هفتهٔ پیش، با تشکر علنی)؛ دو — جایگاه آموزش (یک عضو چارچوب درس می‌دهد — چرخ‌دندهٔ {bl_th} در عمل)؛ سه — چراغ‌های فرصت (اعلام قرمز/زرد/سبز)؛ چهار — ارجاع‌ها (واجد شرایط‌ها با نیاز، زمان، بودجه بلند خوانده می‌شوند)؛ پنج — بازبینی پیگیری (دفتر علنی — قول‌های عمل‌شده و عمل‌نشده)؛ شش — بستن با قانون یک (هر عضو به یک معرفی قبل از هفتهٔ بعد متعهد می‌شود). دستور جلسه، خودِ محصول است؛ بقیهٔ {bl_struct} بسته‌بندی است.</p>

{_svg_bar('دستور جلسهٔ شش‌بخشی هفتگی — تخصیص زمان جلسهٔ ۹۰ دقیقه‌ای',
 [('بردها و تشکر علنی', 15, '#43D9A3'), ('جایگاه آموزش', 25, '#4FA8F8'), ('چراغ‌های فرصت', 15, '#8B7CF8'), ('ارائهٔ ارجاع‌های واجد شرایط', 20, '#F8B84F'), ('بازبینی علنی پیگیری', 15, '#85ced1'), ('قانون یک + بستن', 10, '#E5626E')],
 'ریتم، محصولِ فصل است — دستور جلسه فقط بسته‌بندی نیست', 'رئیس فصل مالک همین ریل‌هاست: ۷۰٪ نتیجه اینجاست')}

<h2 class="art-h2" data-en="3 · The Power of One">۳ · قانون یک</h2>
<p data-en="The Power of One is the chapter's minimum viable rhythm: every member leaves every meeting owning exactly one dated commitment — one introduction, one 1-2-1 booked, or one referral passed. Twenty-five members × one commitment × 48 weeks is 1,200 dated commitments a year; even at a 30% close rate that is a referral economy no ad budget matches (the {bl_econ} math). The president's job is to make the number public, track it without apology and celebrate the givers — because what gets celebrated gets repeated.">قانون یک، حداقلِ زنده‌بودن ریتم فصل است: هر عضو از هر جلسه با دقیقاً یک تعهد تاریخ‌دار بیرون می‌رود — یک معرفی، یک تک‌به‌تک رزروشده یا یک ارجاع داده‌شده. ۲۵ عضو × یک تعهد × ۴۸ هفته می‌شود ۱۲۰۰ تعهد تاریخ‌دار در سال؛ حتی با نرخ بسته‌شدن ۳۰٪، این اقتصادی است که هیچ بودجهٔ تبلیغاتی جوابش را نمی‌دهد (ریاضیات {bl_econ}). کار رئیس فصل این است که عدد را علنی کند، بدون خجالت ردیابیش کند و «دهندگان» را جشن بگیرد — چون آنچه جشن گرفته می‌شود، تکرار می‌شود.</p>

<h2 class="art-h2" data-en="4 · The follow-up ritual, run in public">۴ · آیین پیگیری، اجراشده در جمع</h2>
<p data-en="The {bl_fu} cycle is private discipline; the president makes it chapter infrastructure. In slot five of every meeting, the ledger is read: promised introductions and their dates, kept or missed. The mechanism is not shame — it is visibility: a member who promised and forgot gets one gentle public reminder, and the commitment usually materializes by the next meeting. Gallup's manager research explains why this works: the variance in engagement lives with the person who notices. The president is the person who notices.">چرخهٔ {bl_fu} انضباطِ خصوصی است؛ رئیس فصل آن را به زیرساخت فصل تبدیل می‌کند. در جایگاه پنج هر جلسه، دفتر خوانده می‌شود: معرفی‌های وعده‌داده‌شده و تاریخ‌هایشان، عمل‌شده یا عمل‌نشده. مکانیزم خجالت نیست — دید‌پذیری است: عضوی که قول داده و فراموش کرده، یک یادآوریِ علنیِ ملایم می‌گیرد و معمولاً تعهد تا جلسهٔ بعد محقق می‌شود. پژوهش مدیران گالوپ توضیح می‌دهد چرا این کار می‌کند: نوسان درگیری با کسی است که «متوجه می‌شود». رئیس فصل همان کسی است که متوجه می‌شود.</p>

<h2 class="art-h2" data-en="5 · Becoming one: the 90-day presidency ramp">۵ · تبدیل‌شدن به رئیس: مسیر ۹۰ روزه</h2>
<p data-en="Month one — learn the rails: run the six-part agenda to the minute, book your own {bl_1o1}s first (the president models the behavior), read the ledger every week. Month two — own the numbers: publish the chapter's referral stats monthly, chase the missed commitments privately, train the education slot presenters. Month three — multiply: identify and coach your successor, because a chapter that depends on one personality is a chapter with a single point of failure. The role rotates; the rhythm is the asset that stays.">ماه اول — ریل‌ها را یاد بگیرید: دستور جلسهٔ شش‌بخشی را دقیقه‌به‌دقیقه اجرا کنید، اول خودتان {bl_1o1}ها را رزرو کنید (رئیس، رفتار را الگوسازی می‌کند)، هر هفته دفتر را بخوانید. ماه دوم — مالک اعداد شوید: آمار ارجاع فصل را ماهانه منتشر کنید، قول‌های عمل‌نشده را خصوصی پیگیری کنید، ارائه‌دهندگان جایگاه آموزش را تربیت کنید. ماه سوم — تکثیر کنید: جانشین‌تان را پیدا و مربی‌گری کنید، چون فصلی که به یک شخصیت وابسته است، فصلِ دارایِ یک نقطهٔ شکست است. نقش می‌چرخد؛ ریتم همان دارایی است که می‌ماند.</p>

{_src(SRC['gallup'],
      SRC['bl_struct'] + ' · ' + SRC['bl_fu'] + ' · ' + SRC['bl_econ'] + ' · ' + SRC['bl_1o1'] + ' · ' + SRC['bl_th'] + ' · ' + SRC['bl_gsc'])}
</div></section>'''
    return dict(slug='chapter-president', old='article-14', special=('مقالهٔ ۱۴', 'Article 14'), pub=dt, read=11, editorial='۴٫۸',
        title_fa='رئیس فصل: شغلی که ۷۰٪ موفقیت فصل شما را تعیین می‌کند',
        title_en='The chapter president: the role that decides 70% of your chapter\'s success',
        desc_fa='قانون ۷۰٪ گالوپ برای فصل‌ها، دستور جلسهٔ شش‌بخشی، قانون یک و آیین پیگیری علنی — کار واقعی رئیس فصل و مسیر ۹۰ روزهٔ تسلط بر آن.',
        desc_en='Gallup\'s 70% rule for chapters, the six-part agenda, the Power of One and the public follow-up ritual — the chapter president\'s real job and the 90-day ramp.',
        img='/assets/img/hero-chapter-lead.jpg',
        tags=[TAG_TAX['leadership'], TAG_TAX['structured-networking'], TAG_TAX['gallup-research'], TAG_TAX['referral-economics'], TAG_TAX['follow-up']],
        faq=[
            ('رئیس فصل واقعاً چه کار می‌کند؟','What does a chapter president actually do?',
             'مالکِ ریتم است: دستور جلسهٔ شش‌بخشی را اجرا می‌کند، چراغ‌های فرصت را مدیریت می‌کند، دفتر ارجاع را علنی می‌خواند و قانون یک را ردیابی می‌کند؛ گالوپ می‌گوید مدیرِ این ریتم، ۷۰٪ نتیجه را توضیح می‌دهد.','Owns the rhythm: runs the six-part agenda, manages opportunity lights, reads the referral ledger publicly and tracks the Power of One; Gallup says the manager of that rhythm explains 70% of the outcome.'),
            ('دستور جلسهٔ شش‌بخشی چیست؟','What is the six-part agenda?',
             'بردها و تشکر علنی، جایگاه آموزش، چراغ‌های فرصت، ارائهٔ ارجاع‌های واجد شرایط، بازبینی علنی پیگیری و قانون یک؛ جلسه روی این ریل‌ها اجرا می‌شود نه بداهه.','Wins and public thanks, the education slot, opportunity lights, qualified referral passes, the public follow-up review and the Power of One; the meeting runs on these rails, not on improvisation.'),
            ('قانون یک چیست؟','What is the Power of One?',
             'هر عضو از هر جلسه با یک تعهد تاریخ‌دار بیرون می‌رود: یک معرفی، یک تک‌به‌تک یا یک ارجاع؛ ۲۵ عضو × ۴۸ هفته = ۱۲۰۰ تعهد سالانه — حداقلِ زنده‌ماندن ریتم فصل.','Every member leaves every meeting with one dated commitment: an introduction, a 1-2-1 or a referral; 25 members × 48 weeks = 1,200 commitments a year — the chapter\'s minimum viable rhythm.'),
            ('چرا فصل باید رئیس داشته باشد؟','Why does a chapter need a president?',
             'چون نوسان درگیری و نتیجه با «کسی که متوجه می‌شود» گره خورده (گالوپ)؛ فصلِ بی‌مالک، عضوِ بی‌سرپرست تولید می‌کند و عضوِ بی‌سرپرست کم‌رنگ می‌شود و می‌رود.','Because engagement and outcome variance are tied to the person who notices (Gallup); an ownerless chapter produces orphaned members, and orphaned members fade and leave.'),
        ],
        body=body)


def body_15():
    """مدل BNI و ایران — پنجشنبه ۱۲ دی / Friday Jan 2 2027"""
    dt = datetime(2027, 1, 2, 8, 0, tzinfo=TEHRAN)
    chips = meta_chips(dt, 12, ('مقالهٔ ۱۵', 'Article 15'))
    head = art_hero('/assets/img/chapter-meeting.jpg',
        'مدل BNI و درس‌های آن برای بازار ایران: چه چیزی قابل کپی است و چه چیزی نه',
        'The BNI model and its lessons for Iran: what is copyable and what is not',
        'اعداد جهانی BNI (۲۶٫۴ میلیارد دلار، ۱۷٫۴ میلیون ارجاع)، راز «Givers Gain»، و بومی‌سازی مدل برای بازار ایران — چرا هم‌افزا مسیر ایرانیِ همان منطق است.',
        'BNI\'s global numbers ($26.4B, 17.4M referrals), the «Givers Gain» secret, and localizing the model for Iran — why HamAfza is the Iranian path of the same logic.',
        chips, 'جلسهٔ هفتگی فصل')
    body = f'''
{head}
<section id="art-body"><div class="container art-wrap">
<div class="art-tldr reveal">
<h3 data-en="⚡ TL;DR — for entrepreneurs and managers">⚡ خلاصهٔ مقاله برای کارآفرینان و مدیران</h3>
<ul>
<li data-en="BNI members passed more than 17.4 million referrals generating $26.4B in a single year — proof that structure, not charisma, scales trust.">اعضای BNI در یک سال بیش از ۱۷٫۴ میلیون ارجاع رد و بدل کردند که ۲۶٫۴ میلیارد دلار درآمد ساخت — مدرکِ اینکه ساختار، نه کاریزما، اعتماد را مقیاس می‌دهد.</li>
<li data-en="The core is «Givers Gain»: the member who gives qualified referrals first, receives the most — reciprocity engineered into a weekly ritual.">هسته‌اش «Givers Gain» است: عضوی که اول ارجاع واجد شرایط می‌دهد، بیشترین را می‌گیرد — جواب‌مثلگیِ مهندسی‌شده در آیینی هفتگی.</li>
<li data-en="HamAfza is the localization of that logic: same structure — exclusive seats, weekly rhythm, referral ledger — tuned for Iranian SME realities.">هم‌افزا بومی‌سازی همان منطق است: همان ساختار — صندلی انحصاری، ریتم هفتگی، دفتر ارجاع — کوک‌شده برای واقعیت‌های SME ایرانی.</li>
</ul>
</div>

<h2 class="art-h2" data-en="1 · The numbers behind the world's largest referral machine">۱ · اعداد پشتِ بزرگ‌ترین ماشین ارجاع جهان</h2>
<p data-en="Founded by Ivan Misner in 1985, BNI now reports 350,000+ members in 11,800+ weekly chapters across 78 countries. Its mid-year 2025 report counted more than $12.8B in member-generated revenue through 8.7M referrals in twelve months; the full-year figure reached $26.4B through more than 17.4M referrals. Read those numbers as an Iranian SME owner: the machine's fuel is not advertising — it is a weekly ritual and a ledger. The full economics live in {bl_econ}; here we take the machine apart to see which parts cross the border and which do not.">BNI که ایوان میزنر در ۱۹۸۵ تأسیسش کرد، امروز بیش از ۳۵۰ هزار عضو در ۱۱۸۰۰+ فصل هفتگی در ۷۸ کشور گزارش می‌کند. گزارش نیم‌سال ۲۰۲۵ش در دوازده ماه بیش از ۱۲٫۸ میلیارد دلار درآمد تولیدشده توسط اعضا از طریق ۸٫۷ میلیون ارجاع شمرد؛ عدد کل سال به ۲۶٫۴ میلیارد دلار از طریق بیش از ۱۷٫۴ میلیون ارجاع رسید. این اعداد را به‌عنوان صاحب SME ایرانی بخوانید: سوخت این ماشین تبلیغ نیست — آیینی هفتگی و یک دفتر است. اقتصاد کاملش در {bl_econ} آمده؛ اینجا ماشین را باز می‌کنیم تا ببینیم کدام قطعات از مرز عبور می‌کنند و کدام‌ها نه.</p>

{info_grid([
 ('۱۹۸۵','1985','سال تأسیس BNI توسط ایوان میزنر','BNI founded by Ivan Misner'),
 ('۷۸','78','کشور — بیش از ۱۱٬۸۰۰ فصل هفتگی','Countries — 11,800+ weekly chapters'),
 ('۱۷٫۴M','17.4M','ارجاع رد و بدل‌شده در یک سال (گزارش BNI)','Referrals passed in one year (BNI report)'),
 ('۲۶٫۴B','$26.4B','درآمد تولیدشده برای اعضا در همان دوره','Member-generated revenue in the same period'),
])}

<h2 class="art-h2" data-en="2 · «Givers Gain»: the one-line operating system">۲ · «Givers Gain»: سیستم‌عاملِ یک‌جمله‌ای</h2>
<p data-en="BNI's philosophy compresses into two words: Givers Gain. The member who gives qualified referrals first receives the most over time — not as a moral slogan, but as a market mechanism: giving creates documented trust, and documented trust is the currency referrals are paid in (the {bl_sc} analysis). The weekly meeting is where the mechanism runs: passes are public, so giving is visible, and visibility drives reciprocity. HamAfza translated the line as «اول بده» and wired it into the {bl_struct} ritual at the same place — the Power of One commitment.">فلسفهٔ BNI در دو کلمه جمع می‌شود: Givers Gain — «دهنده می‌برد». عضوی که اول ارجاع واجد شرایط می‌دهد، در طول زمان بیشترین را می‌گیرد — نه به‌عنوان شعار اخلاقی، بلکه به‌عنوان مکانیزم بازار: دادن، اعتماد مستند می‌سازد و اعتماد مستند همان ارزی است که ارجاع با آن پرداخت می‌شود (تحلیل {bl_sc}). جلسهٔ هفتگی محل اجرای مکانیزم است: ارجاع‌ها علنی‌اند، پس دادن دیده می‌شود، و دیده‌شدن جواب‌مثلگی را می‌رانَد. هم‌افزا همین خط را «اول بده» ترجمه کرد و در همان‌جای آیین {bl_struct} سیم‌کشی‌اش کرد — تعهد قانون یک.</p>

{quote('دهنده می‌برد — نه چون جهان عادل است، چون دادنِ علنی، اعتماد مستند می‌سازد و اعتماد مستند، ارزِ ارجاع است.',
'Givers gain — not because the world is fair, but because public giving builds documented trust, and documented trust is the currency referrals are paid in.',
'— ترجمهٔ هم‌افزا از فلسفهٔ BNI','— HamAfza\'s translation of BNI\'s philosophy')}

<h2 class="art-h2" data-en="3 · What copies well — and what does not">۳ · چه چیزی خوب کپی می‌شود و چه چیزی نه</h2>
<p data-en="What crosses any border intact: the exclusive seat (one industry per chapter), the weekly meeting with a fixed agenda, the referral ledger, the {bl_1o1} culture and the education slot — these are protocol, not culture. What needs localization for Iran: meeting culture (punctuality and agenda discipline need stronger scaffolding), payment habits (annual subscriptions are harder sells in an inflationary market — hence HamAfza's success-fee model), and trust scaffolding (verified profiles and public ledgers matter more where institutional trust is thin — the {bl_gsc} argument). HamAfza's «صفر تا صد» program is exactly this localization layer.">آنچه از هر مرزی سالم عبور می‌کند: صندلی انحصاری (از هر صنعت یک نفر در هر فصل)، جلسهٔ هفتگی با دستور جلسهٔ ثابت، دفتر ارجاع، فرهنگ {bl_1o1} و جایگاه آموزش — این‌ها پروتکل‌اند، نه فرهنگ. آنچه برای ایران به بومی‌سازی نیاز دارد: فرهنگ جلسه (نظمِ ساعت و دستور جلسه به داربست محکم‌تری نیاز دارد)، عادت‌های پرداخت (اشتراک سالانه در بازار تورمی سخت‌تر فروخته می‌شود — از این رو مدل کارمزد موفقیت هم‌افزا)، و داربست اعتماد (پروفایل اعتبارسنجی‌شده و دفتر علنی جایی که اعتماد نهادی کم است، اهمیت بیشتری دارد — استدلال {bl_gsc}). برنامهٔ «صفر تا صد» هم‌افزا دقیقاً همین لایهٔ بومی‌سازی است.</p>

{_svg_bar('مدل BNI: چه چیزی مستقیم کپی می‌شود و چه چیزی بومی‌سازی؟',
 [('پروتکل (صندلی انحصاری/جلسه/دفتر/۱-۲-۱)', 80, '#43D9A3'), ('ریتم و نظم جلسه — نیاز به داربست قوی‌تر', 60, '#4FA8F8'), ('مدل پرداخت — کارمزد موفقیت به‌جای اشتراک سنگین', 60, '#8B7CF8'), ('داربست اعتماد (پروفایل/دفتر علنی)', 100, '#F8B84F')],
 'پروتکل از مرز عبور می‌کند؛ فرهنگ و پرداخت باید بومی‌سازی شود', 'هم‌افزا: همان منطق، کوک‌شده برای واقعیت SME ایرانی')}

<h2 class="art-h2" data-en="4 · Why Iran is structurally under-networked">۴ · چرا ایران ساختاراً کم‌شبکه است</h2>
<p data-en="Decades of sanctions and informal-economy habits pushed Iranian B2B relationships into two safe but low-yield shapes: family-trust circles (bonding capital, level one) and transactional bazaar ties. The missing layer is exactly level two — bridging capital between non-competing industries ({bl_sc}). That is the structural gap a referral chapter fills, and why the model's ceiling here is arguably higher than in mature markets: the trust infrastructure is scarcer, so the first structured provider in a city captures the whole premium. Gallup's engagement data ({bl_gsc}, {bl_b2b}) suggests the human demand is already there — people are lonelier and hungrier for professional belonging than ever.">دهه‌ها تحریم و عادتِ اقتصاد غیررسمی، رابطه‌های B2B ایرانی را به دو شکلِ امن اما کم‌بازده هل داده: حلقه‌های اعتماد خانوادگی (سرمایهٔ پیوندی، سطح یک) و روابط معاملاتیِ بازار. لایهٔ غایب دقیقاً سطح دو است — سرمایهٔ پل‌زنی بین صنایع غیررقیب ({bl_sc}). همین شکافِ ساختاری است که فصل ارجاع پر می‌کند و به همین دلیل سقف مدل اینجا استدلالاً بالاتر از بازارهای بالغ است: زیرساخت اعتماد کمیاب‌تر است، پس اولین ارائه‌دهندهٔ ساختارمند یک شهر کل پریمیوم را تصاحب می‌کند. دادهٔ درگیری گالوپ ({bl_gsc}، {bl_b2b}) می‌گوید تقاضای انسانی از قبل آنجاست — مردم از همیشه تنهاتر و تشنه‌ترِ تعلقِ حرفه‌ای‌اند.</p>

<h2 class="art-h2" data-en="5 · The HamAfza adaptation, in one table">۵ · بومی‌سازی هم‌افزا در یک نگاه</h2>
<p data-en="BNI global: franchise-driven expansion, rigid annual fees, English-language rituals. HamAfza: city chapters with Persian-first rituals, the three-tier subscription plus a 1–3% success fee (de-risking membership in an inflationary market — priced in {bl_econ}), verified member profiles, the {bl_fu} discipline wired into the president's dashboard, and a free knowledge base (this article is part of it) doing the {bl_th} work that BNI does through paid consultants. The logic is identical — structure over charisma; the implementation is Iranian. And the first-mover seats in each city chapter are, quite literally, the scarce asset.">BNI جهانی: توسعهٔ فرانشیزی، حق عضویت سالانهٔ خشک، آیین‌های انگلیسی‌زبان. هم‌افزا: فصل‌های شهری با آیین‌های فارسی‌اول، اشتراک سه‌سطحی به‌علاوهٔ کارمزد موفقیت ۱–۳٪ (کاهش ریسک عضویت در بازار تورمی — قیمت‌گذاری در {bl_econ})، پروفایل‌های اعتبارسنجی‌شده، انضباط {bl_fu} سیم‌کشی‌شده در داشبورد رئیس فصل، و پایگاه دانش رایگان (این مقاله بخشی از آن است) که کار {bl_th} را انجام می‌دهد — همان کاری که BNI با مشاور پولی می‌کند. منطق یکسان است — ساختار بر کاریزما؛ پیاده‌سازی ایرانی. و صندلی‌های نسل اول هر فصل شهری، به‌معنای واقعی، همان دارایی کمیاب‌اند.</p>

{_src(SRC['bni'] + ' · ' + SRC['bni_pr'],
      SRC['bl_econ'] + ' · ' + SRC['bl_sc'] + ' · ' + SRC['bl_struct'] + ' · ' + SRC['bl_fu'] + ' · ' + SRC['bl_th'] + ' · ' + SRC['bl_b2b'] + ' · ' + SRC['bl_gsc'])}
</div></section>'''
    return dict(slug='bni-model-iran', old='article-15', special=('مقالهٔ ۱۵', 'Article 15'), pub=dt, read=12, editorial='۴٫۹',
        title_fa='مدل BNI و درس‌های آن برای بازار ایران: چه چیزی قابل کپی است و چه چیزی نه',
        title_en='The BNI model and its lessons for Iran: what is copyable and what is not',
        desc_fa='اعداد جهانی BNI (۲۶٫۴ میلیارد دلار درآمد، ۱۷٫۴ میلیون ارجاع)، فلسفهٔ Givers Gain و بومی‌سازی مدل برای ایران — چرا هم‌افزا مسیر ایرانیِ همان منطق ساختار بر کاریزماست.',
        desc_en='BNI\'s global numbers ($26.4B revenue, 17.4M referrals), the Givers Gain philosophy and localizing the model for Iran — why HamAfza is the Iranian path of the same structure-over-charisma logic.',
        img='/assets/img/chapter-meeting.jpg',
        tags=[TAG_TAX['structured-networking'], TAG_TAX['referral-economics'], TAG_TAX['word-of-mouth'], TAG_TAX['business-trust'], TAG_TAX['b2b-sales']],
        faq=[
            ('BNI چیست و چه اعدادی دارد؟','What is BNI and what are its numbers?',
             'شبکهٔ جهانی ارجاع که ایوان میزنر در ۱۹۸۵ تأسیس کرد: ۳۵۰هزار+ عضو، ۱۱٬۸۰۰+ فصل هفتگی، ۷۸ کشور؛ در یک سال بیش از ۱۷٫۴ میلیون ارجاع و ۲۶٫۴ میلیارد دلار درآمد برای اعضا.','The global referral network founded by Ivan Misner in 1985: 350,000+ members, 11,800+ weekly chapters, 78 countries; more than 17.4M referrals and $26.4B member revenue in one year.'),
            ('«Givers Gain» یعنی چه؟','What does «Givers Gain» mean?',
             'فلسفهٔ یک‌جمله‌ای BNI: دهنده می‌برد؛ عضوی که اول ارجاع واجد شرایط می‌دهد، در طول زمان بیشترین را می‌گیرد — مکانیزم بازار است نه شعار اخلاقی، چون دادنِ علنی اعتماد مستند می‌سازد.','BNI\'s one-line philosophy: the giver wins; the member who gives qualified referrals first receives the most over time — a market mechanism, not a moral slogan, because public giving builds documented trust.'),
            ('چه چیزی از مدل BNI برای ایران قابل استفاده است؟','What part of the BNI model works for Iran?',
             'پروتکل‌ها مستقیم کپی می‌شوند: صندلی انحصاری، جلسهٔ هفتگی با دستور ثابت، دفتر ارجاع، فرهنگ ۱-۲-۱ و جایگاه آموزش؛ اما ریتم جلسه، مدل پرداخت (کارمزد موفقیت به‌جای اشتراک سنگین) و داربست اعتماد باید بومی‌سازی شوند.','The protocols copy directly: exclusive seats, the fixed-agenda weekly meeting, the referral ledger, the 1-2-1 culture and the education slot; but meeting rhythm, the payment model (success fee instead of heavy subscriptions) and trust scaffolding must be localized.'),
            ('فرق هم‌افزا با BNI چیست؟','What is the difference between HamAfza and BNI?',
             'منطق یکسان است (ساختار بر کاریزما) اما پیاده‌سازی ایرانی: فصل‌های شهری فارسی‌اول، اشتراک سه‌سطحی + کارمزد موفقیت ۱–۳٪، پروفایل اعتبارسنجی‌شده، داشبورد رئیس فصل و پایگاه دانش رایگان.','The logic is identical (structure over charisma) but the implementation is Iranian: Persian-first city chapters, three-tier subscription + a 1–3% success fee, verified profiles, a president dashboard and a free knowledge base.'),
        ],
        body=body)
