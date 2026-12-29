#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Articles 20–23: knowledge-base batch 4 (Sat/Mon/Wed calendar, 26 Dey 1405 → 3 Bahman 1405).
Each: TL;DR, 5 sections, SVG infographic, quote, internal backlinks to earlier articles
and site pages (events / academy / zero-to-hundred / steps), external sources, FAQ + JSON-LD."""
from datetime import datetime
from article_lib import TEHRAN, TAG_TAX, meta_chips, art_hero, quote, info_grid
from site_pages16 import SRC, _src, _svg_bar
from site_pages22 import SRC22, _svg_num
globals().update(SRC)
globals().update(SRC22)


def body_20():
    """رویدادها و نمایشگاه‌ها — شنبه ۲۶ دی / Saturday Jan 16 2027"""
    dt = datetime(2027, 1, 16, 8, 0, tzinfo=TEHRAN)
    chips = meta_chips(dt, 9, ('مقالهٔ ۲۰', 'Article 20'))
    head = art_hero('/assets/img/net-event.jpg',
        'از نمایشگاه تا فصل: تبدیل کارت ویزیت به ارجاع واقعی',
        'From expo to chapter: turning business cards into real referrals',
        'سه هدف برای هر رویداد، آیین ۲۴ ساعت بعد، نقص‌های شبکه‌سازی رودررو و جایگاه فصل به‌عنوان دنبالهٔ دائمی رویداد — نقشهٔ کامل تبدیل جمعیت به خط لوله.',
        'Three goals per event, the 24-hour ritual, the gaps of face-to-face networking and the chapter as the event\u2019s permanent sequel — the full map from crowds to pipeline.',
        chips, 'غرفه‌دار در حال گفتگو با بازدیدکننده')
    body = f'''
{head}
<section id="art-body"><div class="container art-wrap">
<div class="art-tldr reveal">
<h3 data-en="⚡ TL;DR — for entrepreneurs and managers">⚡ خلاصهٔ مقاله برای کارآفرینان و مدیران</h3>
<ul>
<li data-en="The bitter math of expos: hundreds of cards, zero follow-up. A business card without a next step is a receipt for a transaction that never happened.">ریاضی تلخ نمایشگاه‌ها: صدها کارت، صفر پیگیری. کارت ویزیت بدون قدم بعدی، رسیدِ معامله‌ای است که هرگز انجام نشد.</li>
<li data-en="Go to every event with three goals: two scheduled follow-ups, one public credit, one valuable note to send. Depth beats breadth — the 84% of B2B buyers who start with a referral never met you at a booth.">به هر رویداد با سه هدف بروید: دو پیگیری برنامه‌ریزی‌شده، یک اعتباردهی علنی، یک یادداشت ارزشمند برای ارسال. عمق از پهنا قوی‌تر است — ۸۴٪ خریداران B2B که کارشان با ارجاع شروع می‌شود، شما را در غرفه ندیده‌اند.</li>
<li data-en="The event gives you a spark; the chapter gives you oxygen. A single meeting cannot keep a relationship alive — the weekly rhythm of {bl_struct} can, which is why every serious networker graduates from events to a chapter.">رویداد جرقه می‌دهد؛ فصل اکسیژن. یک جلسه نمی‌تواند رابطه را زنده نگه دارد — ریتم هفتگی {bl_struct} می‌تواند؛ برای همین هر شبکه‌ساز جدی از رویداد به فصل ارتقا می‌یابد.</li>
</ul>
</div>

<h2 class="art-h2" data-en="1 · The bitter math of expos and conferences">۱ · ریاضی تلخ نمایشگاه‌ها و همایش‌ها</h2>
<p data-en="Iranian SME owners invest real money in expos: booth fees, staff hours, printed brochures. The output is usually a stack of cards that slowly migrates from the desk drawer to the trash. The failure is not in the event — it is in the missing pipeline. Networking at an expo collects raw material: names, contexts, first impressions. Converting that material requires exactly what most owners skip: the 24-hour follow-up, the 7-day promise, the 14-day value note — the {bl_fu} cycle, applied to event contacts instead of chapter members. Without it, the {bl_econ} of referrals never even starts.">صاحبان SME ایرانی پول واقعی در نمایشگاه‌ها می‌ریزند: اجارهٔ غرفه، ساعت‌های تیم، بروشور. خروجی معمولاً یک دسته کارت است که آرام از کشوی میز به سطل زباله مهاجرت می‌کند. شکست در رویداد نیست — در خط لولهٔ جاافتاده است. شبکه‌سازی در نمایشگاه مادهٔ خام جمع می‌کند: اسم‌ها، زمینه‌ها، تاثیرات اول. تبدیل آن ماده به معامله نیازمند همان چیزی است که بیشتر صاحبان کسب‌وکار رد می‌کنند: پیگیری ۲۴ ساعته، قول ۷ روزه، یادداشت ارزش ۱۴ روزه — چرخهٔ {bl_fu}، این بار روی مخاطبان رویداد نه اعضای فصل. بدون آن، اقتصاد ارجاع ({bl_econ}) اصلاً روشن نمی‌شود.</p>

{quote('رویداد، شبکه را روشن می‌کند؛ فصل، شبکه را روشن نگه می‌دارد.',
'An event switches the network on; a chapter keeps it on.',
'— توصیهٔ رویداد هم‌افزا','— the HamAfza events advice')}

<h2 class="art-h2" data-en="2 · Three goals for every event">۲ · سه هدف برای هر رویداد</h2>
<p data-en="Walk in with written goals, or walk out with cards only. Goal one: two scheduled follow-ups — conversations that end with a specific next step and a date («I will send you the supplier list on Sunday»). Goal two: one public credit — you mention someone's expertise to a third person or in your content; giving before asking is the {bl_gains} discipline applied in public. Goal three: one valuable note to send — a market insight, a lead, an article — that makes your name mean «useful», not «booth number 42». Three goals are few enough to achieve at every event and many enough to compound over a year of attendance.">با اهداف مکتوب وارد شوید، وگرنه فقط با کارت خارج می‌شوید. هدف یک: دو پیگیری برنامه‌ریزی‌شده — گفتگوهایی که با قدم مشخص و تاریخ تمام می‌شوند («یکشنبه فهرست تأمین‌کننده‌ها را می‌فرستم»). هدف دو: یک اعتباردهی علنی — تخصص کسی را به نفر سومی می‌گویید یا در محتوایتان می‌آورید؛ دادن قبل از خواستن، همان انضباط {bl_gains} در ملأ عام است. هدف سه: یک یادداشت ارزشمند برای ارسال — بینش بازار، یک سرنخ، یک مقاله — که اسم شما را معنای «مفید» بدهد، نه «غرفهٔ ۴۲». سه هدف، کم‌تر از آن است که هیچ‌وقت انجام نشود و زیادتر از آن است که در یک سال حضور، مرکب نشود.</p>

{_svg_num('قیف رویداد — از کارت ویزیت تا ارجاع (فصل نمونه)',
 [('کارت و مکالمهٔ معنادار', 100, '#43D9A3'), ('پیگیری ۲۴ ساعته', 60, '#4FA8F8'), ('تک‌به‌تک برنامه‌ریزی‌شده', 30, '#8B7CF8'), ('ارجاع واقعی', 12, '#F8B84F')],
 'هر مرحله، خودش را در دفتر ارجاع ثبت می‌کند', 'بدون پیگیری، قیف در همان ردیف اول می‌ترکد')}

<h2 class="art-h2" data-en="3 · The 24-hour ritual">۳ · آیین ۲۴ ساعت بعد</h2>
<p data-en="The 24 hours after an event decide whether the event was an investment or a costume party. Same-day: write the summary — who you met, what they need, what you promised — exactly like the same-day summary of a {bl_1o1}. Within 24 hours: the follow-up messages go out, each one referencing a specific detail from the conversation («the shipping problem you mentioned»). Within a week: the first promised value lands. The rule that keeps this alive: no contact is written into your CRM or ledger without a next action and a date — a row without a next step is a card in a drawer with extra steps.">۲۴ ساعت بعد از رویداد تصمیم می‌گیرد که آن رویداد سرمایه‌گذاری بود یا مهمانی لباس‌پوشیدنی. همان روز: خلاصه را بنویسید — چه کسانی را دیدید، چه می‌خواهند، چه قولی دادید — دقیقاً مثل خلاصهٔ همان‌روزِ یک {bl_1o1}. ظرف ۲۴ ساعت: پیام‌های پیگیری ارسال می‌شود، هر پیام به جزئی مشخص از گفتگو اشاره می‌کند («همان مشکل حمل‌ونقل که گفتید»). ظرف یک هفته: اولین ارزشِ قول‌داده‌شده می‌رسد. قانونی که این را زنده نگه می‌دارد: هیچ مخاطبی بدون قدم بعدی و تاریخ وارد CRM یا دفتر شما نمی‌شود — ردیف بدون قدم بعدی، همان کارت کشو است با چند قدم اضافه.</p>

<h2 class="art-h2" data-en="4 · Why the chapter is the event's permanent sequel">۴ · چرا فصل، دنبالهٔ دائمی رویداد است</h2>
<p data-en="A conference gives you a spark; sparks die without oxygen. The oxygen is rhythm: the same faces, weekly, with roles and reports — the {bl_struct} meeting. A contact met at an expo becomes valuable when they see you repeatedly, watch you keep small promises, and receive your referrals before being asked for theirs. That is why HamAfza chapters run open-guest sessions precisely around regional events ({bl_s1}): the expo fills the top of the funnel, the chapter converts it. Members who treat events as their pipeline's ignition and the chapter as its engine report a pipeline that no longer resets to zero each quarter — the compounding effect of {bl_gsc} at work.">همایش جرقه می‌دهد؛ جرقه بدون اکسیژن می‌میرد. اکسیژن ریتم است: چهره‌های تکراری، هفتگی، با نقش و گزارش — جلسهٔ {bl_struct}. مخاطبی که در نمایشگاه دیدید وقتی ارزشمند می‌شود که او را مکرر ببیند، قول‌های کوچکتان را عملی ببیند و قبل از آنکه از او ارجاع بخواهید، ارجاع بگیرد. برای همین فصل‌های هم‌افزا جلسات مهمان‌پذیر را دقیقاً حول رویدادهای منطقه‌ای می‌گذارند ({bl_s1}): نمایشگاه بالای قیف را پر می‌کند، فصل تبدیلش می‌کند. اعضایی که رویداد را جرقهٔ خط لوله و فصل را موتورش می‌بینند، خط لوله‌ای گزارش می‌کنند که دیگر هر فصل به صفر برنمی‌گردد — اثر مرکب {bl_gsc} در عمل.</p>

<h2 class="art-h2" data-en="5 · The HamAfza event checklist">۵ · چک‌لیست رویداد هم‌افزا</h2>
<p data-en="Before: three written goals, updated {bl_gains} of your own business (what you ask for must be specific), green light on. During: listen first, introduce others second, pitch last and briefly; book 1-2-1s on the spot. After: same-day summary, 24-hour follow-ups, value note within a week, every contact a ledger row with a next step. Quarterly: read the funnel — which events actually produce referrals for your business? The {bl_academy} training module walks new members through this checklist with real Iranian expo scenarios, and the results land in the {bl_s5} ledger where the whole chapter can see them.">قبل: سه هدف مکتوب، {bl_gains} به‌روزشدهٔ کسب‌وکار خودتان (چه می‌خواهید باید مشخص باشد)، چراغ سبز. حین: اول گوش بدهید، دوم معرفی کنید، آخر و کوتاه بفروشید؛ تک‌به‌تک‌ها را همان‌جا رزرو کنید. بعد: خلاصهٔ همان روز، پیگیری‌های ۲۴ ساعته، یادداشت ارزش تا یک هفته، و هر مخاطب یک ردیف دفتر با قدم بعدی. فصلی: قیف را بخوانید — کدام رویدادها واقعاً برای کسب‌وکار شما ارجاع تولید می‌کنند؟ ماژول آموزشی {bl_academy} این چک‌لیست را با سناریوهای واقعی نمایشگاه‌های ایران مرور می‌کند و نتایج در دفتر {bl_s5} می‌نشیند تا کل فصل ببیند.</p>

{_src(SRC['nielsen'] + ' · ' + SRC['bni_pr'],
      SRC['bl_fu'] + ' · ' + SRC['bl_gains'] + ' · ' + SRC['bl_struct'] + ' · ' + SRC['bl_s1'] + ' · ' + SRC['bl_s5'] + ' · ' + SRC['bl_academy'])}
</div></section>'''
    return dict(slug='events-to-referrals', old='article-20', special=('مقالهٔ ۲۰', 'Article 20'), pub=dt, read=9, editorial='۴٫۷',
        title_fa='از نمایشگاه تا فصل: تبدیل کارت ویزیت به ارجاع واقعی',
        title_en='From expo to chapter: turning business cards into real referrals',
        desc_fa='ریاضی تلخ نمایشگاه‌ها، سه هدف برای هر رویداد، آیین ۲۴ ساعت بعد و جایگاه فصل ارجاع به‌عنوان دنبالهٔ دائمی رویداد — نقشهٔ کامل تبدیل کارت ویزیت به خط لوله.',
        desc_en='The bitter math of expos, three goals for every event, the 24-hour ritual and the referral chapter as the event\u2019s permanent sequel — the complete map from business cards to pipeline.',
        img='/assets/img/net-event.jpg',
        tags=[TAG_TAX['b2b-sales'], TAG_TAX['structured-networking'], TAG_TAX['social-capital'], TAG_TAX['word-of-mouth'], TAG_TAX['follow-up']],
        faq=[
            ('در نمایشگاه چه هدفی بگذارم؟','What goals should I set for an expo?',
             'سه هدف مکتوب: دو گفتگو با قدم و تاریخ بعدی، یک اعتباردهی علنی برای کسی که حاضر نیست و یک یادداشت ارزشمند برای ارسال ظرف یک هفته؛ پهنا قربانی عمق می‌شود.','Three written goals: two conversations with a dated next step, one public credit for a present member and one valuable note to send within a week; depth beats breadth.'),
            ('بعد از رویداد چه کار کنم که کارت‌ها نمی‌میرند؟','What should I do after the event so cards do not die?',
             'خلاصهٔ همان روز، پیگیری ۲۴ ساعته با اشاره به جزئیات گفتگو، اولین ارزش قول‌داده‌شده تا یک هفته و ثبت هر مخاطب در دفتر با قدم بعدی و تاریخ؛ قانون: بدون قدم بعدی، ردیف ثبت نمی‌شود.','Same-day summary, 24-hour follow-up referencing conversation details, the first promised value within a week, and every contact recorded in the ledger with a next step and date; the rule: no next step, no row.'),
            ('فصل چه چیز به رویداد اضافه می‌کند؟','What does the chapter add over events?',
             'ریتم و اعتماد تکرارشونده: چهره‌های ثابت هفتگی، گزارش علنی، ارجاع‌هایی که قبل از خواستن می‌رسند و دفتری که هیچ معرفی‌ای را گم نمی‌کند؛ رویداد جرقه است، فصل اکسیژن.','Rhythm and repeatable trust: the same weekly faces, public reporting, referrals that arrive before being asked and a ledger that loses nothing; the event is the spark, the chapter is the oxygen.'),
            ('چطور بفهمم کدام رویداد ارزش هزینه دارد؟','How do I know which events are worth the cost?',
             'قیف هر رویداد را فصلی بخوانید: از هر نمایشگاه چند مخاطب وارد دفتر شدند، چند تک‌به‌تک شدند و چند ارجاع تولید کردند؛ رویدادهایی که دنبالهٔ فصلی دارند همیشه قیف کامل‌تری می‌سازند.','Read each event\u2019s funnel quarterly: how many contacts entered the ledger, became 1-2-1s and produced referrals; events with a chapter follow-up always build the more complete funnel.'),
        ],
        body=body)


def body_21():
    """شبکه‌سازی دیجیتال — دوشنبه ۲۸ دی / Monday Jan 18 2027"""
    dt = datetime(2027, 1, 18, 8, 0, tzinfo=TEHRAN)
    chips = meta_chips(dt, 10, ('مقالهٔ ۲۱', 'Article 21'))
    head = art_hero('/assets/img/hero-academy.jpg',
        'شبکه‌سازی دیجیتال برای بازار ایران: LinkedIn، فصل آنلاین و تلفیق درست',
        'Digital networking for the Iranian market: LinkedIn, online chapters and the right hybrid',
        'چرا مجازی به‌تنهایی اعتماد نمی‌سازد، LinkedIn به‌عنوان ویترین مرجعیت، ساختار فصل آنلاین هم‌افزا و تلفیق آنلاین-حضوری که ارجاع واجد شرایط می‌سازد.',
        'Why virtual alone cannot build trust, LinkedIn as the authority storefront, the HamAfza online-chapter structure and the online-offline hybrid that produces qualified referrals.',
        chips, 'جلسهٔ آنلاین فصل با دوربین‌های روشن')
    body = f'''
{head}
<section id="art-body"><div class="container art-wrap">
<div class="art-tldr reveal">
<h3 data-en="⚡ TL;DR — for entrepreneurs and managers">⚡ خلاصهٔ مقاله برای کارآفرینان و مدیران</h3>
<ul>
<li data-en="Digital reaches far but trusts shallow: Gallup's engagement data (global 20%, one in five employees lonely daily) shows remote contact without rhythm produces audiences, not allies.">دیجیتال دور می‌رسد اما سطحی اعتماد می‌سازد: دادهٔ درگیری گالوپ (۲۰٪ جهانی، یکی از هر پنج کارمند با تنهایی روزانه) نشان می‌دهد تماس راه‌دورِ بدون ریتم، تماشاگر تولید می‌کند نه هم‌پیمان.</li>
<li data-en="LinkedIn (and any professional feed) is the storefront of your {bl_pb}: it does not close deals — it pre-answers the buyer's first question so the chapter's referral lands on a shelf that looks open for business.">لینکدین (و هر فید حرفه‌ای) ویترین {bl_pb} شماست: معامله را نمی‌بندد — اولین سوال خریدار را از پیش پاسخ می‌دهد تا ارجاعِ فصل روی ویترینی فرود بیاید که ظاهرش «باز» است.</li>
<li data-en="The winning hybrid for Iranian SMEs: discover online, verify in the chapter, deepen in person. The online chapter keeps the weekly rhythm across cities; the in-person 1-2-1s build the trust that referrals ride on.">ترکیب برنده برای SMEهای ایرانی: کشف آنلاین، تأیید در فصل، عمق حضوری. فصل آنلاین ریتم هفتگی را بین شهرها نگه می‌دارد؛ تک‌به‌تک‌های حضوری اعتمادی می‌سازند که ارجاع روی آن سوار می‌شود.</li>
</ul>
</div>

<h2 class="art-h2" data-en="1 · Why virtual alone does not build trust">۱ · چرا مجازی به‌تنهایی اعتماد نمی‌سازد</h2>
<p data-en="The pandemic proved digital networking scales; the years after proved it does not bond by itself. Gallup's research on workplace loneliness — one in five employees feeling lonely daily, global engagement stuck at 20% — describes the networking equivalent precisely: thousands of weak ties, zero allies. A like is not a relationship; a saved contact is not a referral source. Trust needs repetition with accountability — someone expecting you next week, a role you hold, a number you report. That is exactly what the weekly {bl_struct} ritual supplies, online or offline, and what the open feed cannot.">دوران کروناثابت کرد شبکه‌سازی دیجیتال مقیاس‌پذیر است؛ سال‌های بعد ثابت کرد که به‌تنهایی پیوند نمی‌زند. پژوهش گالوپ دربارهٔ تنهایی محیط کار — یکی از هر پنج کارمند با احساس تنهایی روزانه، درگیری جهانی گیرکرده روی ۲۰٪ — معادل شبکه‌سازی‌اش را دقیق توصیف می‌کند: هزاران رابطهٔ ضعیف، صفر هم‌پیمان. یک لایک رابطه نیست؛ مخاطب ذخیره‌شده، منبع ارجاع نیست. اعتماد به تکرارِ همراه با پاسخ‌گویی نیاز دارد — کسی که هفتهٔ بعد منتظر شماست، نقشی که دارید، عددی که گزارش می‌کنید. دقیقاً همان چیزی که آیین هفتگی {bl_struct} تأمین می‌کند، آنلاین یا حضوری، و فید باز نمی‌تواند.</p>

{quote('لینکدین می‌گوید «او کیست»؛ فصل می‌گوید «او چکار کرده». ارجاع از دومی می‌آید.',
'LinkedIn says who they are; the chapter says what they did. Referrals come from the second one.',
'— منطق تلفیق آنلاین-حضوری','— the online-offline hybrid logic')}

<h2 class="art-h2" data-en="2 · LinkedIn as the storefront of authority">۲ · لینکدین به‌عنوان ویترین مرجعیت</h2>
<p data-en="A referral is a transfer of trust, and the buyer checks the shelf before calling. Your profile and feed are that shelf: a bilingual headline that says who you serve and how, recommendations from chapter members instead of generic endorsements, and content following the 40-25-20-15 mix from the {bl_th} article — teaching first, behind-the-scenes second, introducing members third (the referral engine in disguise), offers last and dated. None of this closes deals; all of it removes friction. When a member introduces you and the buyer opens your profile, the {bl_pb} layer either confirms the referral or quietly cancels it. Keep the shelf stocked: update monthly, respond within 24 hours, archive your recommendations publicly.">ارجاع، انتقال اعتماد است و خریدار قبل از تماس، ویترین را بازرسی می‌کند. پروفایل و فید شما همان ویترین است: تیتر دوزبانه که بگوید چه کسی را خدمت می‌کنید و چطور، توصیه‌نامه‌های اعضای فصل به‌جای تاییدیه‌های عمومی، و محتوایی با ترکیب ۴۰-۲۵-۲۰-۱۵ از مقالهٔ {bl_th} — اول آموزش، بعد پشت‌صحنه، سوم معرفی اعضا (همان موتور ارجاع در پوشش)، آخر پیشنهاد و تاریخ‌دار. هیچ‌کدام معامله را نمی‌بندد؛ همه‌شان اصطکاک را حذف می‌کنند. وقتی عضوی شما را معرفی می‌کند و خریدار پروفایل را باز می‌کند، لایهٔ {bl_pb} یا ارجاع را تأیید می‌کند یا بی‌سر‌وصدا لغو. ویترین را پر نگه دارید: به‌روزرسانی ماهانه، پاسخ ظرف ۲۴ ساعت، توصیه‌نامه‌ها علنی.</p>

<h2 class="art-h2" data-en="3 · The HamAfza online chapter">۳ · فصل آنلاین هم‌افزا</h2>
<p data-en="Cities without a critical mass of members still deserve the structure. The HamAfza online chapter keeps the full weekly agenda: open with numbers and lights, education slot, 60-second member pitches, referral report, closing commitments — cameras on, cameras always on. The one-seat-per-industry rule holds the same, so an online member in Shiraz is still the only print-shop voice in their room. What changes is the depth channel: online 1-2-1s happen more frequently and shorter, and each online member commits to one in-person 1-2-1 per month when distance allows. The {bl_academy} onboarding module teaches the online etiquette explicitly — because a muted camera is the digital equivalent of the person reading emails at the back of the room.">شهرهایی که جرم عضویشان به حد نصاب نرسیده، باز هم شایستهٔ ساختارند. فصل آنلاین هم‌افزا دستور جلسهٔ هفتگی کامل را نگه می‌دارد: شروع با اعداد و چراغ‌ها، جایگاه آموزش، معرفی‌های ۶۰ ثانیه‌ای، گزارش ارجاع، تعهدات پایانی — دوربین‌ها روشن، همیشه روشن. اصل «از هر صنعت یک نفر» هم همان است، پس عضو آنلاین شیرازی باز هم تنها صدای چاپخانه در اتاقش است. چیزی که عوض می‌شود کانال عمق است: تک‌به‌تک‌های آنلاین کوتاه‌تر و پرتکرارترند و هر عضو آنلاین در ماه یک تک‌به‌تک حضوری تعهد می‌کند وقتی فاصله اجازه دهد. ماژول آنبوردینگ {bl_academy} ادب آنلاین را صریح آموزش می‌دهد — چون دوربین خاموش، معادل دیجیتالِ آدمی است که ته اتاق ایمیل می‌خواند.</p>

{_svg_bar('سهم کانال‌ها در ساختن ارجاع واجد شرایط (فصل نمونه)',
 [('حضوری — جلسه و تک‌به‌تک', 55, '#43D9A3'), ('آنلاین — ویترین و کشف', 30, '#4FA8F8'), ('رویداد و نمایشگاه', 15, '#8B7CF8')],
 'کشف آنلاین، تأیید در فصل، عمق حضوری', 'هیچ کانالی به‌تنهایی قیف را کامل نمی‌کند')}

<h2 class="art-h2" data-en="4 · The hybrid funnel: discover online, verify in chapter, deepen in person">۴ · قیف تلفیقی: کشف آنلاین، تأیید در فصل، عمق حضوری</h2>
<p data-en="The channels are not rivals; they are stages. Stage one — discovery: the feed and the online chapter's guest sessions surface people you would never meet in your city. Stage two — verification: the chapter does what no profile can — it has watched the person keep promises, give referrals and hold their seat for weeks; the {bl_val} layers add the human screen. Stage three — depth: the in-person 1-2-1 (20-20-20), the same-day summary, the {bl_fu} cycle. referrals that skip stage two feel risky; referrals that skip stage three stay shallow. The funnel chart above is the operating model: no single channel should own more than the model allows, and each quarter the {bl_econ} report checks the balance.">کانال‌ها رقیب نیستند؛ مراحل‌اند. مرحلهٔ یک — کشف: فید و جلسات مهمان‌پذیر فصل آنلاین، آدم‌هایی را رو می‌کند که در شهر خودتان هرگز ملاقات نمی‌کردید. مرحلهٔ دو — تأیید: فصل کاری را می‌کند که هیچ پروفایلی از عهده‌اش برنمی‌آید — هفته‌ها دیده که این شخص قول‌ها را عملی کرده، ارجاع داده و صندلی‌اش را نگه داشته؛ لایه‌های {bl_val} غربال انسانی را اضافه می‌کنند. مرحلهٔ سه — عمق: تک‌به‌تک حضوری (۲۰-۲۰-۲۰)، خلاصهٔ همان روز، چرخهٔ {bl_fu}. ارجاعی که مرحلهٔ دو را رد می‌کند پرریسک به نظر می‌رسد؛ ارجاعی که مرحلهٔ سه را رد کند سطحی می‌ماند. نمودار قیف بالا مدل عملیاتی است: هیچ کانالی بیش از سهم مدل صاحب قیف نمی‌شود و گزارش فصلی {bl_econ} تعادل را بازبینی می‌کند.</p>

<h2 class="art-h2" data-en="5 · Digital hygiene for networkers">۵ · بهداشت دیجیتال برای شبکه‌سازها</h2>
<p data-en="Five habits keep the digital half clean. One: a bilingual profile — the buyer of your referral may be more comfortable in either language, and half your market reads English vendor lists. Two: the 24-hour reply rule, even if the reply is «Thursday». Three: archive every referral conversation so the {bl_s5} ledger row has evidence. Four: introduce others weekly in public — the 20% line that keeps your feed from becoming a brochure. Five: an annual digital audit with your 1-2-1 partner: outdated headline, dead links, stale recommendations. The {bl_upd} page documents how these standards evolve with the platform, so members know the bar is a moving one — on purpose.">پنج عادت نیمهٔ دیجیتال را تمیز نگه می‌دارد. یک: پروفایل دوزبانه — خریدارِ ارجاع شما به هر زبانی راحت‌تر است و نیمهٔ بازار شما فهرست فروشندگان انگلیسی می‌خواند. دو: قانون پاسخ ۲۴ ساعته، حتی اگر پاسخ «پنجشنبه» باشد. سه: آرشیو هر گفتگوی ارجاع تا ردیف دفتر {bl_s5} مدرک داشته باشد. چهار: معرفی دیگران به‌صورت هفتگی و علنی — همان خط ۲۰٪ که فید شما را از بروشورشدن نجات می‌دهد. پنج: آدیت دیجیتال سالانه با شریک تک‌به‌تک: تیتر کهنه، لینک مرده، توصیه‌نامهٔ قدیمی. صفحهٔ {bl_upd} ثبت می‌کند این استانداردها با پلتفرم چطور جلو می‌روند تا اعضا بدانند نوار عمداً متحرک است.</p>

{_src(SRC['gallup_lone'] + ' · ' + SRC['gallup'] + ' · ' + SRC['nielsen'],
      SRC['bl_pb'] + ' · ' + SRC['bl_th'] + ' · ' + SRC['bl_struct'] + ' · ' + SRC['bl_val'] + ' · ' + SRC['bl_fu'] + ' · ' + SRC['bl_academy'] + ' · ' + SRC['bl_upd'])}
</div></section>'''
    return dict(slug='digital-networking-iran', old='article-21', special=('مقالهٔ ۲۱', 'Article 21'), pub=dt, read=10, editorial='۴٫۶',
        title_fa='شبکه‌سازی دیجیتال برای بازار ایران: LinkedIn، فصل آنلاین و تلفیق درست',
        title_en='Digital networking for the Iranian market: LinkedIn, online chapters and the right hybrid',
        desc_fa='چرا مجازی به‌تنهایی اعتماد نمی‌سازد (دادهٔ گالوپ)، لینکدین به‌عنوان ویترین مرجعیت با ترکیب ۴۰-۲۵-۲۰-۱۵، ساختار فصل آنلاین هم‌افزا و قیف تلفیقی «کشف آنلاین، تأیید در فصل، عمق حضوری».',
        desc_en='Why virtual alone cannot build trust (Gallup data), LinkedIn as the authority storefront with the 40-25-20-15 mix, the HamAfza online-chapter structure and the hybrid funnel: discover online, verify in chapter, deepen in person.',
        img='/assets/img/hero-academy.jpg',
        tags=[TAG_TAX['personal-branding'], TAG_TAX['thought-leadership'], TAG_TAX['structured-networking'], TAG_TAX['business-trust'], TAG_TAX['word-of-mouth']],
        faq=[
            ('آیا شبکه‌سازی آنلاین در ایران جواب می‌دهد؟','Does online networking work in Iran?',
             'بله — اما نه به‌تنهایی: آنلاین برای کشف و ویترین عالی است و فصل آنلاین هم‌افزا ریتم هفتگی را بین شهرها نگه می‌دارد؛ اما اعتمادِ ارجاع‌ساز در تک‌به‌تک حضوری و تأیید فصل کامل می‌شود.','Yes — but not alone: online is excellent for discovery and as a storefront, and the HamAfza online chapter keeps the weekly rhythm across cities; referral-grade trust is completed by the in-person 1-2-1 and the chapter\u2019s verification.'),
            ('پروفایل لینکدین من چه نقشی در ارجاع دارد؟','What role does my LinkedIn profile play in referrals?',
             'خریدار قبل از تماس ویترین را بازرسی می‌کند؛ پروفایل دوزبانه به‌روز با توصیه‌نامه‌های اعضای فصل و محتوای ۴۰-۲۵-۲۰-۱۵، ارجاع را تأیید یا لغو می‌کند.','The buyer inspects the storefront before calling; an up-to-date bilingual profile with chapter members\u2019 recommendations and 40-25-20-15 content either confirms the referral or quietly cancels it.'),
            ('فصل آنلاین چه تفاوتی با گروه تلگرامی دارد؟','How is an online chapter different from a Telegram group?',
             'گروه، ریتم و پاسخ‌گویی ندارد؛ فصل آنلاین دستور جلسهٔ کامل، چراغ‌های فعالیت، گزارش علنی ارجاع، صندلی انحصاری صنعت و تک‌به‌تک‌های ساختارمند دارد — همان ساختار حضوری با کانال متفاوت.','A group has no rhythm or accountability; the online chapter runs the full agenda, activity lights, public referral reports, exclusive industry seats and structured 1-2-1s — the same offline structure with a different channel.'),
            ('ترکیب درست آنلاین و حضوری چیست؟','What is the right online/offline mix?',
             'قیف سه‌مرحله‌ای: کشف آنلاین (فید و جلسات مهمان)، تأیید در فصل (هفته‌ها رفتار مشاهده‌شده + اعتبارسنجی)، عمق حضوری (تک‌به‌تک ۲۰-۲۰-۲۰ و چرخهٔ پیگیری)؛ فصل نمونه حدود ۵۵٪ حضوری، ۳۰٪ آنلاین و ۱۵٪ رویداد می‌بیند.','A three-stage funnel: discovery online (feed and guest sessions), verification in the chapter (weeks of observed behavior + validation), depth in person (the 20-20-20 1-2-1 and follow-up cycle); a sample chapter sees about 55% in-person, 30% online and 15% events.'),
        ],
        body=body)


def body_22():
    """صفر تا صد فصل — چهارشنبه ۳۰ دی / Wednesday Jan 20 2027"""
    dt = datetime(2027, 1, 20, 8, 0, tzinfo=TEHRAN)
    chips = meta_chips(dt, 11, ('مقالهٔ ۲۲', 'Article 22'))
    head = art_hero('/assets/img/hero-chapters.jpg',
        'صفر تا صد فصل: نقشهٔ راه عملیاتی ۱۲ هفته',
        'Chapter zero to hundred: the operational 12-week roadmap',
        'منطق «۹۰ روز یا بازنگری مدل»، هفته‌های ۱-۴ هستهٔ اولیه، هفته‌های ۵-۸ آیین جلسه و تک‌به‌تک‌ها، هفته‌های ۹-۱۲ ماشین ارجاع و قانون یک — با آستانه‌های سنجش در هر مرحله.',
        'The “90 days or revise the model” logic, weeks 1–4 core group, weeks 5–8 meeting ritual and 1-2-1s, weeks 9–12 the referral machine and the power of one — with measurement gates at every stage.',
        chips, 'جلسهٔ هستهٔ اولیهٔ فصل جدید')
    body = f'''
{head}
<section id="art-body"><div class="container art-wrap">
<div class="art-tldr reveal">
<h3 data-en="⚡ TL;DR — for entrepreneurs and managers">⚡ خلاصهٔ مقاله برای کارآفرینان و مدیران</h3>
<ul>
<li data-en="A chapter is a 90-day product with a return policy: «90 days or revise the model». The 12-week roadmap on {bl_zth} turns that promise into weekly gates you can actually measure.">فصل، محصولی ۹۰ روزه با حق بازگشت است: «۹۰ روز یا بازنگری مدل». نقشهٔ ۱۲ هفته‌ایِ {bl_zth} همین قول را به دروازه‌های هفتگی قابل‌سنجش تبدیل می‌کند.</li>
<li data-en="The sequence matters more than the speed: seats before meetings, meetings before referrals, referrals before scale. Chapters that invert the order become Telegram groups with chairs.">ترتیب از سرعت مهم‌تر است: صندلی قبل از جلسه، جلسه قبل از ارجاع، ارجاع قبل از مقیاس. فصل‌هایی که ترتیب را برعکس می‌کنند، گروه تلگرامی با صندلی می‌شوند.</li>
<li data-en="Each stage has a numeric gate: 8 committed seats by week 4, one documented 1-2-1 per member by week 8, and a live {bl_s5} ledger with green referrals by week 12. Miss the gate, diagnose — do not just push harder.">هر مرحله دروازهٔ عددی دارد: ۸ صندلی متعهد تا هفتهٔ ۴، یک تک‌به‌تک مستند از هر عضو تا هفتهٔ ۸، و دفتر زندهٔ {bl_s5} با ارجاع سبز تا هفتهٔ ۱۲. دروازه را از دست دادید؟ تشخیص بدهید — فقط فشار بیشتر نه.</li>
</ul>
</div>

<h2 class="art-h2" data-en="1 · The 90-day logic">۱ · منطق ۹۰ روز</h2>
<p data-en="Most networking groups die between week 6 and week 12, when novelty fades and the ritual has not yet produced its first visible results. The HamAfza answer is contractual: commit for 90 days, measure weekly, and at day 90 either the numbers justify continuing or the model gets revised in front of everyone — the same «90 days or revise» clause documented on the {bl_zth} page and in the {bl_upd} timeline. This protects members from zombie chapters and protects the model from wishful thinking. The 12-week roadmap below is that clause, operationalized: three stages, three gates, one weekly number that cannot lie — the {bl_s5} ledger.">بیشتر گروه‌های شبکه‌سازی بین هفتهٔ ۶ و ۱۲ می‌میرند، وقتی تازگی می‌رود و آیین هنوز اولین نتایج دیدنی را تولید نکرده. پاسخ هم‌افزا قراردادی است: ۹۰ روز متعهد شوید، هفتگی بسنجید، و روز ۹۰ یا اعداد ادامه را توجیه می‌کنند یا مدل جلوی همه بازنگری می‌شود — همان بند «۹۰ روز یا بازنگری» که در صفحهٔ {bl_zth} و تایم‌لاین {bl_upd} مستند است. این، اعضا را از فصل‌های زامبی و مدل را از خوش‌خیالی محافظت می‌کند. نقشهٔ ۱۲ هفته‌ای پایین، همان بندِ عملیاتی‌شده است: سه مرحله، سه دروازه، یک عدد هفتگی که نمی‌تواند دروغ بگوید — دفتر {bl_s5}.</p>

{quote('فصل را در جلسه‌ها نسازید؛ در صندلی‌ها بسازید. جلسه، صندلی‌ها را به نمایش می‌گذارد.',
'Do not build the chapter in the meetings; build it in the seats. Meetings only display the seats.',
'— اصل ترتیب در نقشهٔ راه','— the sequencing principle of the roadmap')}

<h2 class="art-h2" data-en="2 · Weeks 1–4: the core group and the seats">۲ · هفته‌های ۱ تا ۴: هستهٔ اولیه و صندلی‌ها</h2>
<p data-en="Stage one is recruitment with a filter, not a crowd. The {bl_s1} guide walks the founder through building a core group of 8–12 non-competing professionals: one seat per industry, each candidate passing the {bl_val} layers (structured form, GAINS interview, guest visit, board review, written commitments). The gate at week 4: eight committed seats with signed commitments and a proposed meeting time that all eight can actually attend. Chapters that skip the filter — filling seats with «anyone warm» — pay for it later: the {bl_gains} profiles stay shallow, referrals stay vague and the first renewal season empties the room.">مرحلهٔ یک، جذب با غربال است نه جمع‌کردن جمعیت. راهنمای {bl_s1} بنیان‌گذار را در ساختن هستهٔ ۸ تا ۱۲ نفرهٔ غیررقیب همراهی می‌کند: از هر صنعت یک صندلی، هر نامزد از لایه‌های {bl_val} می‌گذرد (فرم ساختارمند، مصاحبهٔ GAINS، حضور مهمان، بررسی هیئت، تعهدنامهٔ کتبی). دروازهٔ هفتهٔ ۴: هشت صندلی متعهد با تعهدنامهٔ امضاشده و زمان جلسه‌ای که هر هشت نفر واقعاً می‌توانند حاضر شوند. فصل‌هایی که غربال را رد می‌کنند — صندلی‌ها را با «هر کسی که گرم است» پر می‌کنند — بعداً هزینه‌اش را می‌دهند: پروفایل‌های {bl_gains} سطحی می‌مانند، ارجاع‌ها مبهم می‌مانند و اولین فصل تمدید، اتاق را خالی می‌کند.</p>

{_svg_bar('نقشهٔ ۱۲ هفته — سه مرحله، سه دروازه',
 [('هفته‌های ۱–۴ — هستهٔ اولیه و صندلی‌ها', 33, '#43D9A3'), ('هفته‌های ۵–۸ — آیین جلسه و تک‌به‌تک‌ها', 33, '#4FA8F8'), ('هفته‌های ۹–۱۲ — ماشین ارجاع و قانون یک', 34, '#8B7CF8')],
 'در پایان هر مرحله یک دروازهٔ عددی', '۹۰ روز یا بازنگری مدل — قراردادی، نه شعار')}

<h2 class="art-h2" data-en="3 · Weeks 5–8: the meeting ritual and the 1-2-1s">۳ · هفته‌های ۵ تا ۸: آیین جلسه و تک‌به‌تک‌ها</h2>
<p data-en="Stage two installs the rhythm. The six-part 60-minute agenda runs every week — numbers and lights, education slot, member pitches, referral report, commitments, close — with the president ({bl_lead}) enforcing time and symmetry. In parallel, every member books their first {bl_1o1} rounds: 20-20-20 format, same-day written summaries, the give-get map at the end. The gate at week 8: each member has documented at least one 1-2-1 and the {bl_gains} profiles of the whole core group live in the chapter's shared library. This is also where the education module of the {bl_academy} gets its real audience — the weekly slot turns training into culture.">مرحلهٔ دو، ریتم را نصب می‌کند. دستور جلسهٔ شش‌بخشیِ ۶۰ دقیقه‌ای هر هفته اجرا می‌شود — اعداد و چراغ‌ها، جایگاه آموزش، معرفی اعضا، گزارش ارجاع، تعهدات، بستن — با رئیس فصل ({bl_lead}) که زمان و تقارن را اجرا می‌کند. هم‌زمان هر عضو اولین دورهای {bl_1o1} را رزرو می‌کند: قالب ۲۰-۲۰-۲۰، خلاصهٔ مکتوب همان روز، نقشهٔ بده-بگیر در پایان. دروازهٔ هفتهٔ ۸: هر عضو دست‌کم یک تک‌به‌تک مستند کرده و پروفایل‌های {bl_gains} کل هسته در کتابخانهٔ مشترک فصل است. این‌جا همچنین ماژول آموزشی {bl_academy} مخاطب واقعی‌اش را می‌یابد — جایگاه هفتگی، آموزش را به فرهنگ تبدیل می‌کند.</p>

<h2 class="art-h2" data-en="4 · Weeks 9–12: the referral machine and the power of one">۴ · هفته‌های ۹ تا ۱۲: ماشین ارجاع و قانون یک</h2>
<p data-en="Stage three switches the machine on. The {bl_s5} ledger goes live — every referral a row with giver, receiver, status, date — and the {bl_pow} habit becomes official: one documented referral per member per week, reported publicly. Green and yellow lights get read aloud; red rows get diagnosed (stale profiles, wrong segments) instead of ignored. The gate at week 12: a live ledger with referrals that have moved through statuses, at least one closed deal or documented qualified meeting per seat, and a renewal conversation scheduled for day 90. Chapters that reach this gate have a pipeline; chapters that fake it have a diary.">مرحلهٔ سه، ماشین را روشن می‌کند. دفتر {bl_s5} زنده می‌شود — هر ارجاع یک ردیف با دهنده، گیرنده، وضعیت، تاریخ — و عادت {bl_pow} رسمی می‌شود: هر عضو هر هفته یک ارجاع مستند، گزارش‌شده علنی. چراغ‌های سبز و زرد بلند خوانده می‌شوند؛ ردیف‌های قرمز تشخیص می‌گیرند (پروفایل کهنه، قطب بازار اشتباه) نه نادیده. دروازهٔ هفتهٔ ۱۲: دفتر زنده با ارجاع‌هایی که وضعیت‌ها را طی کرده‌اند، دست‌کم یک معاملهٔ بسته یا جلسهٔ واجد شرایط مستند برای هر صندلی، و گفتگوی تمدید رزروشده برای روز ۹۰. فصل‌هایی که به این دروازه می‌رسند خط لوله دارند؛ فصل‌هایی که جعل می‌کنند خاطرات دارند.</p>

<h2 class="art-h2" data-en="5 · Day 90: continue, revise, or close with dignity">۵ · روز ۹۰: ادامه، بازنگری، یا بستنِ آبرومند</h2>
<p data-en="The 90th day is not a graduation; it is an audit. Three outcomes are legitimate. Continue: the gates were met and the members vote to expand toward the 25-seat target — the regional growth path documented in the {bl_reg} plan. Revise: one gate failed and the diagnosis is known (wrong meeting time, weak GAINS work, a seat that should be re-opened) — fix it and re-run one cycle. Close: the numbers say the model does not work in this city yet; close the chapter openly, release the commitments, and let members carry their documented profiles into future chapters. What is never legitimate is the fourth outcome — pretending, running a hollow ritual and calling it networking. The {bl_upd} timeline records every chapter's day-90 decision, because a network that publishes its numbers deserves numbers that are true.">روز ۹۰ فارغ‌التحصیلی نیست؛ حسابرسی است. سه خروجی مشروع است. ادامه: دروازه‌ها برده شدند و اعضا به سمت هدف ۲۵ صندلی رأی به گسترش می‌دهند — مسیر رشد منطقه‌ای در طرح {bl_reg}. بازنگری: یک دروازه از دست رفت و تشخیص معلوم است (زمان جلسهٔ اشتباه، کار ضعیف GAINS، صندلی‌ای که باید بازشود) — اصلاح و یک چرخهٔ دیگر. بستن: اعداد می‌گویند مدل در این شهر هنوز جواب نمی‌دهد؛ فصل را علنی ببندید، تعهدات را آزاد کنید و اعضا پروفایل‌های مستندشان را به فصل‌های آینده ببرند. هرگز مشروع نیست خروجی چهارم — تظاهر، آیین توخالی و نامیدنش شبکه‌سازی. تایم‌لاین {bl_upd} تصمیم روز ۹۰ هر فصل را ثبت می‌کند، چون شبکه‌ای که اعدادش را منتشر می‌کند، لایق اعدادِ راست است.</p>

{_src(SRC['bni'] + ' · ' + SRC['bni_pr'],
      SRC['bl_zth'] + ' · ' + SRC['bl_s1'] + ' · ' + SRC['bl_s5'] + ' · ' + SRC['bl_val'] + ' · ' + SRC['bl_lead'] + ' · ' + SRC['bl_1o1'] + ' · ' + SRC['bl_gains'] + ' · ' + SRC['bl_pow'] + ' · ' + SRC['bl_reg'])}
</div></section>'''
    return dict(slug='chapter-launch-12-weeks', old='article-22', special=('مقالهٔ ۲۲', 'Article 22'), pub=dt, read=11, editorial='۴٫۹',
        title_fa='صفر تا صد فصل: نقشهٔ راه عملیاتی ۱۲ هفته',
        title_en='Chapter zero to hundred: the operational 12-week roadmap',
        desc_fa='منطق قراردادی ۹۰ روز، سه مرحله با دروازه‌های عددی (۸ صندلی تا هفتهٔ ۴، تک‌به‌تک مستند هر عضو تا هفتهٔ ۸، دفتر زندهٔ ارجاع تا هفتهٔ ۱۲) و سه خروجی مشروع روز ۹۰: ادامه، بازنگری، بستن آبرومند.',
        desc_en='The contractual 90-day logic, three stages with numeric gates (8 committed seats by week 4, a documented 1-2-1 per member by week 8, a live referral ledger by week 12) and the three legitimate day-90 outcomes: continue, revise, or close with dignity.',
        img='/assets/img/hero-chapters.jpg',
        tags=[TAG_TAX['structured-networking'], TAG_TAX['leadership'], TAG_TAX['one-on-one'], TAG_TAX['gains-profiling'], TAG_TAX['referral-economics']],
        faq=[
            ('چرا دقیقاً ۱۲ هفته؟','Why exactly 12 weeks?',
             '۹۰ روز کوتاه‌ترین بازه‌ای است که ریتم، اعتماد و اولین نتایج قابل‌سنجش همزمان ظاهر می‌شوند؛ سه مرحلهٔ چهار هفته‌ای با دروازهٔ عددی، مدل «۹۰ روز یا بازنگری» را قابل اجرا می‌کند.','90 days is the shortest span where rhythm, trust and first measurable results all appear; three four-week stages with numeric gates make the “90 days or revise” model operational.'),
            ('هفتهٔ ۴ چه چیزی باید داشته باشد؟','What must exist by week 4?',
             'دروازهٔ اول: هشت صندلی متعهد از صنایع غیررقیب، هر نامزد با لایه‌های اعتبارسنجی کامل (فرم، مصاحبهٔ GAINS، حضور مهمان، بررسی هیئت، تعهدنامهٔ کتبی) و زمان جلسه‌ای که همه می‌توانند حاضر شوند.','Gate one: eight committed seats from non-competing industries, every candidate through the full validation layers (form, GAINS interview, guest visit, board review, written commitments) and a meeting time all can attend.'),
            ('هفتهٔ ۸ چه چیزی باید داشته باشد؟','What must exist by week 8?',
             'دروازهٔ دوم: دستور جلسهٔ شش‌بخشی در حال اجرا با رئیس فصل مستند، و هر عضو با دست‌کم یک تک‌به‌تک ۲۰-۲۰-۲۰ مستند؛ پروفایل‌های GAINS هسته در کتابخانهٔ مشترک فصل.','Gate two: the six-part agenda running with a documented president, and every member with at least one documented 20-20-20 1-2-1; the core group\u2019s GAINS profiles in the chapter\u2019s shared library.'),
            ('اگر در روز ۹۰ اعداد نرسید چه کنم؟','What if the numbers fall short on day 90?',
             'سه خروجی مشروع وجود دارد: ادامه (دروازه‌ها برده شدند)، بازنگری (یک دروازه از دست رفت و تشخیص معلوم است — اصلاح و یک چرخهٔ دیگر) یا بستن آبرومند با آزادسازی تعهدات؛ خروجی غیرمشروع، آیین توخالی و تظاهر به شبکه‌سازی است.','Three legitimate outcomes: continue (gates met), revise (one gate missed with a known diagnosis — fix and re-run one cycle), or close with dignity by releasing commitments; the illegitimate outcome is a hollow ritual pretending to network.'),
        ],
        body=body)


def body_23():
    """داشبورد شبکه‌سازی — شنبه ۳ بهمن / Saturday Jan 23 2027"""
    dt = datetime(2027, 1, 23, 8, 0, tzinfo=TEHRAN)
    chips = meta_chips(dt, 10, ('مقالهٔ ۲۳', 'Article 23'))
    head = art_hero('/assets/img/hero-canvas.jpg',
        'داشبورد شبکه‌سازی: هشت عددی که هر هفته باید ببینید',
        'The networking dashboard: eight numbers to review every week',
        'از شعار تا سنجه: هشت سنجهٔ هستهٔ فصل، قیف تبدیل ارجاع، آیین بازبینی ۱۰ دقیقه‌ای رئیس فصل و اتصال اعداد به CLV مشتری معرفی‌شده.',
        'From slogan to metric: the chapter\u2019s eight core numbers, the referral conversion funnel, the president\u2019s 10-minute review ritual and wiring the numbers to referred-customer CLV.',
        chips, 'داشبورد هفتگی فصل روی تخته')
    body = f'''
{head}
<section id="art-body"><div class="container art-wrap">
<div class="art-tldr reveal">
<h3 data-en="⚡ TL;DR — for entrepreneurs and managers">⚡ خلاصهٔ مقاله برای کارآفرینان و مدیران</h3>
<ul>
<li data-en="A chapter without numbers is a book club with business cards. Eight weekly numbers turn «we have a great atmosphere» into a pipeline you can steer, staff and scale.">فصل بدون عدد، کلوپ کتاب با کارت ویزیت است. هشت عدد هفتگی، «فضایمان عالیه» را به خط لوله‌ای تبدیل می‌کند که می‌شود هدایتش کرد، نیرو دادش و مقیاسش داد.</li>
<li data-en="The eight: referrals given, referrals received, 1-2-1s held, summaries sent on day 1, green lights open, referral→customer conversion, revenue per referred customer, weekly active members.">هشت عدد: ارجاع داده‌شده، ارجاع دریافتی، تک‌به‌تک‌های برگزارشده، خلاصه‌های روز ۱، چراغ‌های سبز باز، تبدیل ارجاع به مشتری، درآمد هر مشتری معرفی‌شده، اعضای فعال هفته.</li>
<li data-en="The numbers exist to be read aloud: the president's 10-minute review every week is the ritual that turns data into culture — and Gallup's 70% rule says this ritual is mostly the president's job.">اعداد برای بلندخوانی وجود دارند: بازبینی ۱۰ دقیقه‌ای هفتگیِ رئیس فصل، آیینی است که داده را به فرهنگ تبدیل می‌کند — و قانون ۷۰٪ گالوپ می‌گوید این آیین عمدتاً کار رئیس فصل است.</li>
</ul>
</div>

<h2 class="art-h2" data-en="1 · Why networking without numbers stays a slogan">۱ · چرا شبکه‌سازی بدون عدد شعار می‌ماند</h2>
<p data-en="Every chapter starts with energy and ends with entropy, unless something in the weekly ritual resists drift. Numbers are that resistance. The {bl_pow} article showed how one referral per member compounds into 1,300 a year; the {bl_s5} article showed how the ledger keeps none of them from falling through the cracks. This article closes the loop with the reading side: a fixed set of eight numbers, reviewed in ten minutes every week, that tells the chapter — and each member — whether the machine is actually running or just sounding good. Everything measurable in the {bl_struct} model flows from these eight; anything not on the list is either decoration or next quarter's problem.">هر فصل با انرژی شروع و با آنتروپی تمام می‌شود، مگر چیزی در آیین هفتگی در برابر انحراف مقاومت کند. اعداد همان مقاومت‌اند. مقالهٔ {bl_pow} نشان داد چطور هر عضوِ هفته‌ایِ یک ارجاع به ۱٬۳۰۰ در سال مرکب می‌شود؛ مقالهٔ {bl_s5} نشان داد چطور دفتر هیچ‌کدام را از لای شکاف رد نمی‌کند. این مقاله حلقه را از سمت خواندن می‌بندد: مجموعهٔ ثابتی از هشت عدد، مرورشده در ده دقیقه هر هفته، که به فصل — و به هر عضو — می‌گوید ماشین واقعاً روشن است یا فقط صدا می‌دهد. در مدل {bl_struct} هر چیز قابل‌سنجش از این هشت عدد درمی‌آید؛ هر چیز که در فهرست نیست یا تزئین است یا مسئلهٔ فصل بعد.</p>

{quote('اعداد را بلند بخوانید؛ فرهنگ همان چیزی است که در جلسه با صدای بلند تکرار می‌شود.',
'Read the numbers aloud; culture is whatever gets repeated loudly in the room.',
'— آیین بازبینی هفتگی','— the weekly review ritual')}

<h2 class="art-h2" data-en="2 · The eight core numbers">۲ · هشت سنجهٔ هسته</h2>
<p data-en="They split into three groups. Input (what the chapter manufactures): referrals given, 1-2-1s held, day-1 summaries sent — the habit metrics from {bl_pow} and {bl_fu}. Stock (what exists right now): open green lights, weekly active members — the market temperature from {bl_gsc}. Output (what pays the rent): referrals received, referral-to-customer conversion, and revenue per referred customer — the last two feeding directly into the {bl_clv} math, where referred customers carry a 16–25% higher lifetime value. Eight numbers, ten minutes, one whiteboard: the chapter's weekly meeting gains a scoreboard that makes both praise and diagnosis specific.">در سه گروه می‌شکنند. ورودی (آنچه فصل تولید می‌کند): ارجاع داده‌شده، تک‌به‌تک‌های برگزارشده، خلاصه‌های روز ۱ — سنجه‌های عادت از {bl_pow} و {bl_fu}. موجودی (الان چه هست): چراغ‌های سبز باز، اعضای فعال هفته — دمای بازار از {bl_gsc}. خروجی (آنچه اجاره می‌دهد): ارجاع دریافتی، تبدیل ارجاع به مشتری، درآمد هر مشتری معرفی‌شده — دو مورد آخر مستقیم به ریاضیات {bl_clv} وصل‌اند، جایی که مشتری معرفی‌شده ۱۶ تا ۲۵٪ ارزش طول عمر بالاتر دارد. هشت عدد، ده دقیقه، یک تخته: جلسهٔ هفتگی فصل تابلوی امتیازات می‌گیرد که ستایش و تشخیص را هر دو مشخص می‌کند.</p>

{info_grid([
 ('ارجاع داده‌شده','Referrals given','هدف: هر عضو ≥۱ در هفته — گزارش علنی در جلسه','Target: each member ≥1 weekly — reported publicly'),
 ('ارجاع دریافتی','Referrals received','هر ارجاع یک ردیف دفتر با وضعیت و مالک','Every referral one ledger row with status and owner'),
 ('تک‌به‌تک‌ها','1-2-1s held','قالب ۲۰-۲۰-۲۰ با خلاصهٔ همان روز','20-20-20 format with the same-day summary'),
 ('خلاصه‌های روز ۱','Day-1 summaries','سندِ تبدیل آشنایی به بازار مستند','The document that turns an acquaintance into a market'),
 ('چراغ‌های سبز','Open green lights','ظرفیت خرید فعالِ همین هفته در فصل','This week\u2019s live buying capacity in the chapter'),
 ('تبدیل ارجاع','Referral conversion','سهم ارجاع‌هایی که مشتری می‌شوند','Share of referrals that become customers'),
 ('درآمد هر مشتری معرفی‌شده','Revenue per referred customer','خروجی واقعی؛ ۱۶–۲۵٪ بالاتر از مشتری تبلیغاتی','The real output; 16–25% above ad customers'),
 ('اعضای فعال هفته','Weekly active members','نبض فصل؛ زیر ۸۵٪ یعنی زنگ خطر','The chapter\u2019s pulse; below 85% is an alarm'),
])}

<h2 class="art-h2" data-en="3 · The funnel: from referral to revenue">۳ · قیف: از ارجاع تا درآمد</h2>
<p data-en="The dashboard reads the funnel the {bl_s5} ledger already records. Referrals enter as rows; the receiver must touch them within 24 hours; meetings follow; some become customers with a value attached. In a healthy chapter the drops happen for known reasons: no contact in 24 hours (owner discipline), no meeting (segment or offer mismatch), no customer (offer or trust gap — check the {bl_val} badge and the {bl_gains} freshness). The monthly {bl_econ} report reads the same funnel from the value side: how much revenue entered through referrals, and what the average referred customer is worth versus other channels. When the two views disagree, trust the ledger — it is the only source with dates and owners.">داشبورد همان قیفی را می‌خواند که دفتر {bl_s5} ثبت می‌کند. ارجاع‌ها به‌صورت ردیف وارد می‌شوند؛ گیرنده باید ظرف ۲۴ ساعت لمسشان کند؛ جلسه‌ها می‌آیند؛ بعضی با ارزشی ثبت‌شده مشتری می‌شوند. در فصل سالم، افت‌ها دلیلِ شناخته دارند: بدون تماس در ۲۴ ساعت (انضباط مالک)، بدون جلسه (ناهماهنگی قطب بازار یا پیشنهاد)، بدون مشتری (شکاف پیشنهاد یا اعتماد — نشان {bl_val} و تازگی {bl_gains} را چک کنید). گزارش ماهانهٔ {bl_econ} همان قیف را از سمت ارزش می‌خواند: چقدر درآمد از مسیر ارجاع وارد شد و مشتری معرفی‌شدهٔ متوسط در برابر کانال‌های دیگر چقدر می‌ارزد. وقتی دو دید اختلاف دارند، به دفتر اعتماد کنید — تنها منبعی است که تاریخ و مالک دارد.</p>

{_svg_num('داشبورد نمونهٔ ماهانهٔ فصل ۲۵ نفره',
 [('ارجاع داده‌شده (هدف: ≥۱۰۰)', 100, '#43D9A3'), ('تک‌به‌تک برگزارشده', 80, '#4FA8F8'), ('خلاصهٔ روز ۱ ارسالی', 75, '#8B7CF8'), ('مشتری جدید از ارجاع', 18, '#F8B84F')],
 'اعداد نمونهٔ عملیاتی برای کالیبره‌کردن داشبورد خودتان', 'روند نسبت به عددِ مطلق مهم‌تر است')}

<h2 class="art-h2" data-en="4 · The 10-minute review ritual">۴ · آیین بازبینی ۱۰ دقیقه‌ای</h2>
<p data-en="Numbers nobody reads decorate spreadsheets. The ritual: same slot every week, first ten minutes of the meeting, president runs it. Read the eight numbers aloud — last week versus this week, trend arrows allowed, explanations banned until the end. Celebrate one input metric (who moved the most introductions) and one output metric (which referral became a customer, and thank the giver publicly — the {bl_econ} reciprocity engine refuels on public credit). Then pick exactly one diagnosis: the number that moved the wrong way gets a cause and an owner before the meeting closes. Gallup's manager-effect finding — roughly 70% of engagement variance explained by the leader — lands here: the ritual is cheap, but it only works when the president treats it as non-negotiable.">عددی که کسی نخواند، گوگل‌شیت را تزئین می‌کند. آیین: همین جایگاه هر هفته، ده دقیقهٔ اول جلسه، به اجرای رئیس فصل. هشت عدد بلند خوانده می‌شود — هفتهٔ قبل در برابر این هفته، فلش روند مجاز، توضیح تا آخر ممنوع. یک سنجهٔ ورودی جشن گرفته می‌شود (چه کسی بیشترین معرفی را جابه‌جا کرد) و یک سنجهٔ خروجی (کدام ارجاع مشتری شد و دهنده علنی تشکر می‌گیرد — موتور اجبار متقابل {bl_econ} با اعتبار علنی سوخت‌گیری می‌کند). بعد دقیقاً یک تشخیص انتخاب می‌شود: عددی که مسیر اشتباه رفت، قبل از بسته‌شدن جلسه صاحب دلیل و صاحب کار می‌شود. یافتهٔ اثر مدیر در گالوپ — حدود ۷۰٪ پراکندگی درگیری به رهبر — همین‌جا می‌نشیند: آیین ارزان است، اما فقط وقتی کار می‌کند که رئیس فصل آن را غیرقابل مذاکره بداند.</p>

<h2 class="art-h2" data-en="5 · From dashboard to decisions">۵ · از داشبورد تا تصمیم</h2>
<p data-en="The dashboard earns its keep in decisions. Weekly active members sliding for three weeks? The {bl_lead} president books a {bl_1o1} round with the quiet seats before the fourth week. Green lights piling up without conversion? The {bl_gains} profiles are stale — schedule a refresh round, exactly what the {bl_th} flywheel calls «the chapter as a test lab». Referral conversion below the chapter's own history? Read the funnel, find the stage, assign an owner. And when a quarter closes with numbers trending up, the {bl_reg} plan uses them as the seed data for the next city — because expansion built on dashboards copies systems, while expansion built on enthusiasm copies vibes.">داشبورد در تصمیم‌ها اثبات می‌شود. اعضای فعال هفته سه هفته در افت؟ رئیس {bl_lead} قبل از هفتهٔ چهارم یک دور تک‌به‌تک {bl_1o1} با صندلی‌های ساکت رزرو می‌کند. چراغ‌های سبز انباشته بدون تبدیل؟ پروفایل‌های {bl_gains} کهنه‌اند — دور به‌روزرسانی بگذارید، همان‌جا که چرخ‌دندهٔ {bl_th} می‌گوید «فصل، آزمایشگاه است». تبدیل ارجاع زیر سابقهٔ خودِ فصل؟ قیف را بخوانید، مرحله را پیدا کنید، صاحب کار بدهید. و وقتی فصلی با روند صعودی بسته می‌شود، طرح {bl_reg} همان اعداد را به‌عنوان دادهٔ بذر شهر بعدی استفاده می‌کند — چون گسترشی که روی داشبورد بنا شود، سیستم را کپی می‌کند و گسترشی که روی هیجان بنا شود، حس‌وحال را.</p>

{_src(SRC['gallup'] + ' · ' + SRC['wharton'] + ' · ' + SRC['bni_pr'],
      SRC['bl_pow'] + ' · ' + SRC['bl_s5'] + ' · ' + SRC['bl_clv'] + ' · ' + SRC['bl_gsc'] + ' · ' + SRC['bl_fu'] + ' · ' + SRC['bl_val'] + ' · ' + SRC['bl_lead'] + ' · ' + SRC['bl_reg'])}
</div></section>'''
    return dict(slug='networking-dashboard', old='article-23', special=('مقالهٔ ۲۳', 'Article 23'), pub=dt, read=10, editorial='۴٫۸',
        title_fa='داشبورد شبکه‌سازی: هشت عددی که هر هفته باید ببینید',
        title_en='The networking dashboard: eight numbers to review every week',
        desc_fa='هشت سنجهٔ هستهٔ فصل ارجاع (ورودی، موجودی، خروجی)، قیف تبدیل ارجاع به درآمد، آیین بازبینی ۱۰ دقیقه‌ای با قانون ۷۰٪ گالوپ و اتصال داشبورد به CLV مشتری معرفی‌شده.',
        desc_en='The referral chapter\u2019s eight core metrics (input, stock, output), the referral-to-revenue funnel, the 10-minute review ritual with Gallup\u2019s 70% rule and wiring the dashboard to referred-customer CLV.',
        img='/assets/img/hero-canvas.jpg',
        tags=[TAG_TAX['referral-economics'], TAG_TAX['b2b-sales'], TAG_TAX['leadership'], TAG_TAX['structured-networking'], TAG_TAX['customer-lifetime-value']],
        faq=[
            ('هشت سنجهٔ داشبورد فصل کدام‌اند؟','What are the chapter dashboard\u2019s eight metrics?',
             'ارجاع داده‌شده، ارجاع دریافتی، تک‌به‌تک‌های برگزارشده، خلاصه‌های روز ۱، چراغ‌های سبز باز، تبدیل ارجاع به مشتری، درآمد هر مشتری معرفی‌شده و اعضای فعال هفته؛ در سه گروه ورودی/موجودی/خروجی.','Referrals given, referrals received, 1-2-1s held, day-1 summaries sent, open green lights, referral-to-customer conversion, revenue per referred customer and weekly active members; grouped as input / stock / output.'),
            ('آیین بازبینی چطور اجرا می‌شود؟','How is the weekly review run?',
             'ده دقیقهٔ اول جلسه، اجرا توسط رئیس فصل: هشت عدد بلندخوانی می‌شود، یک سنجهٔ ورودی و یک خروجی جشن می‌گیرد و دقیقاً یک تشخیص با دلیل و صاحب کار بسته می‌شود؛ قانون ۷۰٪ گالوپ نقش رئیس را تعیین می‌کند.','First ten minutes of the meeting, run by the president: the eight numbers read aloud, one input and one output metric celebrated, exactly one diagnosis closed with a cause and an owner; Gallup\u2019s 70% rule defines the president\u2019s role.'),
            ('تبدیل ارجاع پایین یعنی چه؟','What does low referral conversion mean?',
             'تقریباً همیشه مشکل بالادست است: پروفایل‌های GAINS کهنه، قطب بازار اشتباه یا چراغ سبز بی‌پشتوانه؛ قیف را مرحله‌به‌مرحله بخوانید تا مرحلهٔ نشتی پیدا شود و صاحب کار بگیرد.','Almost always upstream: stale GAINS profiles, wrong target segments or unsupported green lights; read the funnel stage by stage to find the leak and assign an owner.'),
            ('داشبورد به کدام صفحات و مقالات وصل است؟','Which pages and articles does the dashboard connect to?',
             'دفتر ارجاع (مقالهٔ ۱۹)، قانون یک (مقالهٔ ۱۸)، CLV مشتری معرفی‌شده، چراغ‌های فرصت، داشبورد رئیس فصل و نقشهٔ رشد منطقه‌ای — همه با بک‌لینک داخلی از همین مقاله در دسترس‌اند.','The referral ledger (article 19), the power of one (article 18), referred-customer CLV, opportunity lights, the president dashboard and the regional growth plan — all reachable through internal links from this article.'),
        ],
        body=body)
