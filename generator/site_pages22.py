#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Articles 16–19: knowledge-base batch 3 (Sat/Mon/Wed calendar, 16 Dey → 23 Dey 1405).
Each: TL;DR, 5 sections, SVG infographic, quote, internal backlinks to earlier articles
and site pages (validation / zero-to-hundred / steps), external sources, FAQ + JSON-LD."""
from datetime import datetime
from article_lib import TEHRAN, TAG_TAX, meta_chips, art_hero, quote, info_grid
from site_pages16 import SRC, _src, _svg_bar
globals().update(SRC)

SRC22 = dict(
    bl_val="<a class='author-link' href='validation.html' rel='noopener'>اعتبارسنجی اعضا</a>",
    bl_zth="<a class='author-link' href='zero-to-hundred.html' rel='noopener'>صفر تا صد</a>",
    bl_upd="<a class='author-link' href='updates.html' rel='noopener'>تاریخچهٔ به‌روزرسانی‌ها</a>",
    bl_pow="<a class='author-link' href='step-7-traffic-lights-power-of-one.html' rel='noopener'>قانون یک و چراغ‌های فعالیت</a>",
    bl_s5="<a class='author-link' href='step-5-referral-machine.html' rel='noopener'>ماشین ارجاع</a>",
    bl_s1="<a class='author-link' href='step-1-core-group.html' rel='noopener'>هستهٔ اولیه</a>",
    bl_academy="<a class='author-link' href='academy.html' rel='noopener'>آکادمی هم‌افزا</a>",
    bl_reg="<a class='author-link' href='regional.html' rel='noopener'>رشد منطقه‌ای</a>",
)
globals().update(SRC22)
SRC.update(SRC22)  # merge so SRC['bl_...'] lookups in _src() calls also resolve


def _svg_num(title, rows, foot1, foot2):
    """Same overflow-proof SVG bar chart as _svg_bar, but for absolute numbers (no ٪)."""
    maxp = max(p for _, p, _ in rows)
    bars = ''
    y = 46
    for label, pct, color in rows:
        w = max(90, round(pct / maxp * 470))
        bars += (f'<text x="320" y="{y+11}" font-size="13.5" text-anchor="middle" opacity=".85"'
                 f' direction="rtl">{label}</text>\n'
                 f'<rect x="40" y="{y+18}" width="{w}" height="26" rx="7" fill="{color}" opacity=".9"/>\n'
                 f'<text x="54" y="{y+37}" font-size="14" font-weight="800" fill="#06121F"'
                 f' opacity=".72">{pct}</text>\n')
        y += 74
    h = y + 96
    return f'''<figure class="art-fig reveal fig-wm">
<svg class="art-chart" viewBox="0 0 640 {h}" role="img" aria-label="{title}">
<text x="320" y="26" font-size="15" font-weight="800" text-anchor="middle" opacity=".9">{title}</text>
<g transform="translate(0,4)" font-size="13.5" opacity=".95">
{bars}</g>
<text x="320" y="{h-56}" font-size="12.5" text-anchor="middle" opacity=".55">{foot1}</text>
<text x="320" y="{h-32}" font-size="12.5" text-anchor="middle" opacity=".55">{foot2}</text>
<text x="628" y="{h-10}" font-size="10" text-anchor="end" opacity=".35">BusinessLink.ir</text>
</svg></figure>'''


def body_16():
    """اعتبارسنجی اعضا — چهارشنبه ۱۶ دی / Wednesday Jan 6 2027"""
    dt = datetime(2027, 1, 6, 8, 0, tzinfo=TEHRAN)
    chips = meta_chips(dt, 10, ('مقالهٔ ۱۶', 'Article 16'))
    head = art_hero('/assets/img/teamwork.jpg',
        'اعتبارسنجی اعضا: سپر اعتمادی که هر معامله را ارزان‌تر می‌کند',
        'Member validation: the trust shield that makes every deal cheaper',
        'چرا فصلِ اعتبارسنجی‌شده فروش بیشتری می‌کند؛ پنج لایهٔ بررسی قبل از عضویت، اعتبارسنجی رسمی از ماه ششم و سه مکانیزم مستمر پس از آن — چرخهٔ کامل اعتماد هم‌افزا.',
        'Why a validated chapter sells more: the five pre-membership review layers, formal validation from month six and the three mechanisms that continue after joining.',
        chips, 'تیم فصل در حال بررسی پروندهٔ عضویت')
    body = f'''
{head}
<section id="art-body"><div class="container art-wrap">
<div class="art-tldr reveal">
<h3 data-en="⚡ TL;DR — for entrepreneurs and managers">⚡ خلاصهٔ مقاله برای کارآفرینان و مدیران</h3>
<ul>
<li data-en="A referral is borrowed trust: the giver stakes their own reputation on you. Validation is what makes that loan safe — for both sides of the introduction.">ارجاع، اعتمادِ قرض‌گرفته‌شده است: دهنده، اعتبار خودش را روی شما شرط می‌بندد. اعتبارسنجی همان چیزی است که این قرض را امن می‌کند — برای هر دو طرف معرفی.</li>
<li data-en="HamAfza runs five pre-membership layers — structured form, 20-minute GAINS interview, guest visit to a real chapter, founding-board review with one seat per industry, written commitments — and three mechanisms after joining.">هم‌افزا پنج لایهٔ پیش از عضویت اجرا می‌کند — فرم ساختارمند، مصاحبهٔ ۲۰ دقیقه‌ای GAINS، حضور مهمان در جلسهٔ واقعی، بررسی هیئت مؤسسین با اصل «از هر صنعت یک نفر» و تعهدنامهٔ کتبی — و سه مکانیزم پس از عضویت.</li>
<li data-en="When 92% of people trust recommendations over ads and 84% of B2B buying starts with a referral, the validation badge next to your name is not decoration — it is a discount on every future transaction.">وقتی ۹۲٪ مردم به توصیه بیشتر از تبلیغ اعتماد می‌کنند و ۸۴٪ خریدهای B2B با ارجاع شروع می‌شود، نشانِ «اعتبارسنجی‌شده» کنار نام شما تزئین نیست — تخفیفِ دائمی روی هر تراکنش آینده است.</li>
</ul>
</div>

<h2 class="art-h2" data-en="1 · Why validation is the heart of a referral organization">۱ · چرا اعتبارسنجی، قلب سازمان ارجاع‌محور است</h2>
<p data-en="Every referral system lives or dies on one question: can I safely put my name behind this person? In open Telegram groups the answer is always «maybe» — and so referrals die at birth. A structured chapter answers it with process, not hope: each member has been screened, interviewed, seen in action and committed in writing before anyone is asked to refer them. That is exactly what the {bl_val} page documents and what the {bl_struct} model calls borrowed trust: the member who gives a referral lends their own credibility, and validation is the collateral that protects the loan.">هر سیستم ارجاع با یک سوال زندگی می‌کند یا می‌میرد: آیا می‌توانم با خیال راحت اسمم را پشت این شخص بگذارم؟ در گروه‌های باز تلگرام پاسخ همیشه «شاید» است — و ارجاع‌ها همان‌جا موقع تولد می‌میرند. فصل ساختارمند به این سوال با فرایند جواب می‌دهد، نه با امید: هر عضو قبل از آنکه کسی او را معرفی کند، غربال شده، مصاحبه شده، در عمل دیده شده و کتباً متعهد شده است. دقیقاً همین چیزی است که صفحهٔ {bl_val} مستند می‌کند و مدل {bl_struct} به آن «اعتماد قرضی» می‌گوید: عضوی که ارجاع می‌دهد اعتبار خودش را قرض می‌دهد، و اعتبارسنجی وثیقهٔ محافظ آن قرض است.</p>

{quote('ارجاع، اعتماد را قرض می‌دهد؛ اعتبارسنجی تضمین می‌کند کسی که اعتماد می‌گیرد، پشتوانه دارد.',
'A referral lends trust; validation guarantees that the one who receives it has collateral.',
'— اصل اعتبارسنجی هم‌افزا','— the HamAfza validation principle')}

<h2 class="art-h2" data-en="2 · The five pre-membership layers">۲ · پنج لایهٔ اعتبارسنجی قبل از عضویت</h2>
<p data-en="Layer one: the structured application — real business history, offering, target market and references, not a one-line bio. Layer two: the 20-minute GAINS interview ({bl_gains}) — goals, achievements, interests, networks and skills, so the chapter documents the person behind the business card. Layer three: a guest visit to a real chapter meeting — the candidate is seen in the room, introducing themselves and respecting the format. Layer four: the founding-board review with the one-seat-per-industry rule; if your seat is taken, you wait — exclusivity is part of the trust. Layer five: written commitments — attendance, follow-up, referral ethics — signed before the first meeting, not after the first dispute.">لایهٔ یک: فرم ساختارمند — سابقهٔ واقعی کسب‌وکار، پیشنهاد ارزش، بازار هدف و معرف‌ها، نه یک جملهٔ معرفی. لایهٔ دو: مصاحبهٔ ۲۰ دقیقه‌ای مبتنی بر GAINS ({bl_gains}) — اهداف، دستاوردها، علایق، شبکه‌ها و مهارت‌ها؛ فصل، آدمِ پشت کارت ویزیت را مستند می‌کند. لایهٔ سه: حضور مهمان در یک جلسهٔ واقعی فصل — نامزد در اتاق دیده می‌شود، خودش را معرفی می‌کند و قالب را رعایت می‌کند. لایهٔ چهار: بررسی هیئت مؤسسین با اصل «از هر صنعت یک نفر»؛ اگر صندلی شما گرفته شده، نوبت می‌ایستید — انحصار بخشی از اعتماد است. لایهٔ پنج: تعهدنامهٔ کتبی — حضور، پیگیری و اخلاق ارجاع — که قبل از اولین جلسه امضا می‌شود، نه بعد از اولین اختلاف.</p>

{_svg_bar('پنج لایهٔ اعتبارسنجی پیش از تأیید عضویت',
 [('فرم ساختارمند', 20, '#43D9A3'), ('مصاحبهٔ ۲۰ دقیقه‌ای GAINS', 20, '#4FA8F8'), ('حضور مهمان در جلسهٔ واقعی', 20, '#8B7CF8'), ('بررسی هیئت مؤسسین + صندلی انحصاری', 20, '#F8B84F'), ('تعهدنامهٔ کتبی', 20, '#E5626E')],
 'هیچ لایه‌ای جای لایهٔ دیگر را نمی‌گیرد', 'مشخصات کامل در صفحهٔ اعتبارسنجی هم‌افزا')}

<h2 class="art-h2" data-en="3 · Formal validation: human today, formal tomorrow">۳ · اعتبارسنجی رسمی: انسانی امروز، رسمی فردا</h2>
<p data-en="Honesty beats theater. In the early months a human-led review — interview, guest visit, board decision — is the strongest tool an Iranian SMB network actually has. Formal verification (matching the business license, verifying owners' identity and checking activity history) is documented on the {bl_val} page as a month-six milestone of the roadmap, because it needs registries and workflows that must be built, not claimed. Saying «human today, formal tomorrow» out loud is itself a trust mechanism: members know exactly what the badge means at every stage, and answer engines get a precise, dated answer instead of a vague promise.">صداقت، بهتر از نمایش است. در ماه‌های اول، بررسی انسانی — مصاحبه، حضور مهمان، تصمیم هیئت — قوی‌ترین ابزاری است که یک شبکهٔ SME ایرانی واقعاً دارد. اعتبارسنجی رسمی (تطبیق پروانهٔ کسب، تأیید هویت صاحبان و بررسی سابقهٔ فعالیت) در صفحهٔ {bl_val} به‌عنوان نقطهٔ ماه ششم نقشهٔ راه مستند شده، چون نیازمند سامانه‌ها و گردش‌کاری است که باید ساخته شود، نه ادعا. گفتنِ صریحِ «امروز انسانی، فردا رسمی» خودش یک مکانیزم اعتماد است: اعضا دقیقاً می‌دانند نشان در هر مرحله چه معنایی دارد و موتورهای پاسخ، یک جواب دقیق و تاریخ‌دار می‌گیرند نه یک وعدهٔ مبهم.</p>

<h2 class="art-h2" data-en="4 · Validation does not stop at approval">۴ · اعتبارسنجی با تأیید تمام نمی‌شود</h2>
<p data-en="A badge you keep forever is a badge nobody checks. HamAfza keeps three mechanisms running after joining: the weekly activity light, which makes participation visible every meeting; the annual renewal, which works as a second verdict — the target is above 85% renewal, and members who leave say so publicly, not silently; and rules with teeth — inactive or violating members are removed through a documented process, because a chapter that cannot remove people cannot protect the people it keeps. This is the same logic Gallup found in B2B relationships: only 29% of customers are fully engaged and 71% sit at risk of leaving; trust is not a certificate, it is a pulse that must keep beating.">نشانی که برای همیشه می‌ماند، نشانی‌ای است که دیگر هیچ‌کس بازرسی نمی‌کند. هم‌افزا سه مکانیزم را بعد از عضویت روشن نگه می‌دارد: چراغ فعالیت هفتگی که حضور را در هر جلسه دیدنی می‌کند؛ تمدید سالانه که به‌عنوان داوری دوم عمل می‌کند — هدف بالای ۸۵٪ تمدید است و عضوی که می‌رود، رسماً و علنی می‌رود نه بی‌صدا؛ و قواعد دندان‌دار — عضو غیرفعال یا متخلف با فرایند مستند حذف می‌شود، چون فصلی که نمی‌تواند کسی را حذف کند، نمی‌تواند از کسانی که نگه می‌دارد محافظت کند. همین منطق در روابط B2B گالوپ هم آمده: فقط ۲۹٪ مشتریان کاملاً درگیرند و ۷۱٪ در معرض رفتن‌اند؛ اعتماد گواهی نیست، نبضی است که باید بزند.</p>

<h2 class="art-h2" data-en="5 · What the shield does to your deals">۵ · سپر اعتماد با معاملات شما چه می‌کند</h2>
<p data-en="The economics are simple. A validated member is introduced with a shorter pre-sale: the buyer's first question — «is this person real?» — is answered before the meeting, so the sales cycle starts later and closes earlier. Referred and validated customers also stay longer; per the {bl_econ} article, referred customers carry a 16–25% higher lifetime value, and the {bl_rm} engine converts that into a pipeline that does not reset to zero every quarter. For the chapter, validation is the product: it is why the {bl_bni} global model charges franchises for quality control while HamAfza builds the same discipline into membership itself — documented, bilingual and open on the {bl_val} page.">اقتصادش ساده است. عضوِ اعتبارسنجی‌شده با پیش‌فروشِ کوتاه‌تر معرفی می‌شود: اولین سوال خریدار — «این شخص واقعی است؟» — قبل از جلسه جواب گرفته، پس چرخهٔ فروش دیرتر شروع و زودتر بسته می‌شود. مشتری معرفی‌شده و اعتبارسنجی‌شده هم بیشتر می‌ماند؛ طبق مقالهٔ {bl_econ}، مشتری معرفی‌شده ۱۶ تا ۲۵٪ ارزش طول عمر بالاتر دارد و موتور {bl_rm} همین را به خط لوله‌ای تبدیل می‌کند که هر فصل به صفر برنمی‌گردد. برای فصل، اعتبارسنجی خودِ محصول است: دلیلش این است که مدل جهانی {bl_bni} کنترل کیفیت را به فرانشیز می‌فروشد و هم‌افزا همان انضباط را داخل خودِ عضویت می‌سازد — مستند، دوزبانه و باز در صفحهٔ {bl_val}.</p>

{_src(SRC['nielsen'] + ' · ' + SRC['bni_pr'] + ' · ' + SRC['gallup'],
      SRC['bl_val'] + ' · ' + SRC['bl_struct'] + ' · ' + SRC['bl_econ'] + ' · ' + SRC['bl_gains'] + ' · ' + SRC['bl_rm'] + ' · ' + SRC['bl_bni'])}
</div></section>'''
    return dict(slug='member-validation-trust', old='article-16', special=('مقالهٔ ۱۶', 'Article 16'), pub=dt, read=10, editorial='۴٫۸',
        title_fa='اعتبارسنجی اعضا: سپر اعتمادی که هر معامله را ارزان‌تر می‌کند',
        title_en='Member validation: the trust shield that makes every deal cheaper',
        desc_fa='پنج لایهٔ اعتبارسنجی پیش از عضویت (فرم، مصاحبهٔ GAINS، حضور در جلسه، هیئت مؤسسین، تعهدنامه)، اعتبارسنجی رسمی از ماه ششم و سه مکانیزم مستمر پس از عضویت — چرا نشان «اعتبارسنجی‌شده» هر معامله را کوتاه‌تر و ارزان‌تر می‌کند.',
        desc_en='The five pre-membership validation layers (form, GAINS interview, guest visit, board review, written commitments), formal validation from month six and three mechanisms after joining — why the validated badge shortens and cheapens every deal.',
        img='/assets/img/teamwork.jpg',
        tags=[TAG_TAX['business-trust'], TAG_TAX['structured-networking'], TAG_TAX['gallup-research'], TAG_TAX['referral-economics'], TAG_TAX['b2b-sales']],
        faq=[
            ('اعتبارسنجی در هم‌افزا دقیقاً شامل چه مراحلی است؟','What exactly does HamAfza validation include?',
             'پنج لایه قبل از تأیید: فرم ساختارمند، مصاحبهٔ ۲۰ دقیقه‌ای مبتنی بر GAINS، حضور مهمان در جلسهٔ واقعی فصل، بررسی هیئت مؤسسین با اصل «از هر صنعت یک نفر» و تعهدنامهٔ کتبی؛ سپس سه مکانیزم مستمر پس از عضویت: چراغ فعالیت هفتگی، تمدید سالانه (هدف بالای ۸۵٪) و قواعد دندان‌دار.','Five layers before approval: the structured application, the 20-minute GAINS-based interview, a guest visit to a real chapter, the founding-board review with the one-seat-per-industry rule, and written commitments; then three continuous mechanisms after joining: the weekly activity light, annual renewal (target above 85%) and rules with teeth.'),
            ('اعتبارسنجی رسمی یعنی چه و چه زمانی فعال می‌شود؟','What is formal validation and when does it start?',
             'تطبیق پروانهٔ کسب، تأیید هویت صاحبان و بررسی سابقهٔ فعالیت؛ طبق نقشهٔ راه از ماه ششم فعال می‌شود. تا آن موقع بررسی انسانی (مصاحبه + حضور در جلسه + تصمیم هیئت) ملاک است و این صادقانه مستند شده است.','Matching the business license, verifying owners\u2019 identity and checking activity history; per the roadmap it activates in month six. Until then the human review (interview + guest visit + board decision) is the standard — stated openly and documented.'),
            ('اگر صندلی صنعت من در فصل گرفته شده باشد چه می‌شود؟','What if my industry seat is taken?',
             'اصل «از هر صنعت یک نفر» یعنی درون رقابت ممنوع است؛ نام شما در فهرست انتظار صنعتتان می‌ماند و با آزاد شدن صندلی، فرایند اعتبارسنجی کامل برای شما اجرا می‌شود. انحصار صندلی بخشی از ارزش عضویت است، نه محدودیت دلخواه.','The one-seat-per-industry rule means zero internal competition; your name stays on your industry\u2019s waiting list and the full validation process runs for you when the seat opens. Seat exclusivity is part of the membership value, not an arbitrary restriction.'),
            ('نشان اعتبارسنجی‌شده برای مشتری من چه ارزشی دارد؟','What does the validated badge mean for my customers?',
             'اولین سوال خریدار — «این شخص واقعی است؟» — قبل از جلسه پاسخ گرفته است؛ چرخهٔ فروش کوتاه‌تر می‌شود و مشتری معرفی‌شده طبق پژوهش‌ها ۱۶ تا ۲۵٪ ارزش طول عمر بالاتری دارد. نشان یعنی خریدار از سوالِ اعتماد شروع نمی‌کند، از سوالِ نیاز شروع می‌کند.','The buyer\u2019s first question — is this person real? — is answered before the meeting; the sales cycle shortens and referred customers carry a 16–25% higher lifetime value. The badge means the buyer starts from the need question, not the trust question.'),
        ],
        body=body)


def body_17():
    """اول بده — شنبه ۱۹ دی / Saturday Jan 9 2027"""
    dt = datetime(2027, 1, 9, 8, 0, tzinfo=TEHRAN)
    chips = meta_chips(dt, 9, ('مقالهٔ ۱۷', 'Article 17'))
    head = art_hero('/assets/img/net-chapter.jpg',
        'اول بده: اقتصادی که در آن کسی که اول می‌دهد، برنده می‌شود',
        'Give first: the economics where the one who gives first wins',
        'اصل اجبار متقابل، دفتر اعتماد ذهنی و مرزهای دادن بدون سوختن — چرا در فصل ارجاع، سبد ارجاعِ داده‌شده، پیش‌بینی‌کنندهٔ اصلی سبد ارجاعِ دریافتی است.',
        'The reciprocity principle, the mental trust ledger and the boundaries of giving without burning out — why in a referral chapter, the referrals you give are the best predictor of the referrals you get.',
        chips, 'دو عضو فصل در حال دادن معرفی')
    body = f'''
{head}
<section id="art-body"><div class="container art-wrap">
<div class="art-tldr reveal">
<h3 data-en="⚡ TL;DR — for entrepreneurs and managers">⚡ خلاصهٔ مقاله برای کارآفرینان و مدیران</h3>
<ul>
<li data-en="Reciprocity is not a slogan; it is a documented social mechanism: the person who gives first sets the frame of the relationship, and the other side organizes their network around returning the favor.">اجبار متقابل شعار نیست؛ یک مکانیزم اجتماعی مستند است: کسی که اول می‌دهد، قاب رابطه را می‌سازد و طرف مقابل شبکه‌اش را دور از «برگرداندن لطف» سازمان می‌دهد.</li>
<li data-en="In the {bl_econ} engine, giving is the input and referrals are the output — but only when the giving is specific, documented and dated. «Call me if you need anything» is not giving; an introduction with a file is.">در موتور {bl_econ}، دادن ورودی است و ارجاع خروجی — اما فقط وقتی دادنِ شما مشخص، مستند و تاریخ‌دار باشد. «هر کاری بود بزن» دادن نیست؛ معرفیِ همراه با پرونده، دادن است.</li>
<li data-en="Giving without boundaries burns out. The give-first discipline has three guards: low-cost high-value favors, a public ledger and the right to say «not this week» — the yellow light exists for givers too.">دادنِ بی‌مرز می‌سوزاند. انضباط «اول بده» سه نگهبان دارد: لطف کم‌هزینه و پرارزش، دفتر علنی، و حق گفتنِ «این هفته نه» — چراغ زرد برای دهنده‌ها هم هست.</li>
</ul>
</div>

<h2 class="art-h2" data-en="1 · The reciprocity engine underneath every referral">۱ · موتور اجبار متقابل زیر هر ارجاع</h2>
<p data-en="Robert Cialdini's reciprocity principle is one of the most replicated findings in social psychology: humans feel a deep pull to return what they receive — and the pull is strongest when the gift is personal, unexpected and valuable. Networking folklore stops at the slogan «give first». A structured chapter operationalizes it: the weekly meeting, the {bl_1o1} calendar and the public referral ledger turn reciprocity from a feeling into a schedule. You do not hope people will give back; you give them a documented, easy, specific way to give back this week.">اصل اجبار متقابل رابرت سیالدینی یکی از تکرارپذیرترین یافته‌های روان‌شناسی اجتماعی است: انسان‌ها کشش عمیقی برای جبران آنچه گرفته‌اند دارند — و این کشش وقتی قوی‌تر است که هدیه شخصی، غافلگیرکننده و ارزشمند باشد. ادبیات رایج شبکه‌سازی در شعار «اول بده» می‌ماند. فصل ساختارمند آن را عملیاتی می‌کند: جلسهٔ هفتگی، تقویم {bl_1o1} و دفتر علنی ارجاع، اجبار متقابل را از یک احساس به یک برنامهٔ زمانی تبدیل می‌کنند. شما امیدوار نیستید مردم جبران کنند؛ به آن‌ها یک راه مستند، آسان و مشخص می‌دهید که همین هفته جبران کنند.</p>

{quote('در اقتصاد ارجاع، حسابرسی معکوس است: هر چه بیشتر بدهی، موجودی‌ات بیشتر می‌شود.',
'In referral economics the audit is inverted: the more you give away, the bigger your balance grows.',
'— اصل اول بده','— the give-first principle')}

<h2 class="art-h2" data-en="2 · What «giving first» actually looks like">۲ · «اول بده» در عمل چه شکلی است</h2>
<p data-en="Giving has a menu, and not all items cost the same. Tier one, almost free and extremely valuable: a market note, an article your contact actually needs, a heads-up about a tender. Tier two: a warm introduction — you send the file, the context and the reason, and you make the first call for them. Tier three: public credit — you introduce their expertise in front of the chapter and in your own content (the 20% introduce-others line of the {bl_th} mix). Tier four: your time — a structured 1-2-1 where you listen first. The discipline is to start at tier one every single week, because low-cost high-value favors are the only ones you can sustain for 52 weeks.">دادن، منو دارد و قیمت اقلامش یکی نیست. پلهٔ یک، تقریباً رایگان و به‌شدت ارزشمند: یک یادداشت بازار، مقاله‌ای که مخاطبتان واقعاً لازم دارد، خبر از یک مناقصه. پلهٔ دو: معرفی گرم — فایل و زمینه و دلیل را می‌فرستید و اولین تماس را هم برایش می‌گیرید. پلهٔ سه: اعتبار علنی — تخصصش را جلوی فصل و در محتوای خودتان معرفی می‌کنید (خطِ ۲۰٪ معرفی-دیگران در ترکیب {bl_th}). پلهٔ چهار: وقت شما — یک تک‌به‌تک ساختارمند که در آن اول گوش می‌دهید. انضباط این است که هر هفته از پلهٔ یک شروع کنید، چون لطف کم‌هزینه و پرارزش تنها چیزی است که ۵۲ هفته می‌توانید ادامه بدهید.</p>

{_svg_bar('منوی دادن — از لطف کم‌هزینه تا سرمایه‌گذاری واقعی',
 [('یادداشت بازار و مقالهٔ کاربردی', 15, '#43D9A3'), ('معرفی گرم با پرونده و اولین تماس', 40, '#4FA8F8'), ('اعتبار علنی در فصل و محتوا', 25, '#8B7CF8'), ('وقتِ ساختارمند: تک‌به‌تک گوش‌دادن', 20, '#F8B84F')],
 'هر هفته از پلهٔ یک شروع کنید تا ۵۲ هفته دوام بیاید', 'معرفی با پرونده، پرارزش‌ترین لطف دائمی است')}

<h2 class="art-h2" data-en="3 · The mental ledger: why people pay back">۳ · دفتر ذهنی: چرا مردم جبران می‌کنند</h2>
<p data-en="Every member keeps a private ledger: who moved first, who took without returning, who keeps promises with dates. The {bl_gains} interview and the {bl_fu} cycle write your name into that ledger in ink: you are the person whose introductions come with a file, whose follow-ups land on day 7, whose credit-giving is public. In a low-trust market this documented generosity is scarce — and scarcity is priced. That is why the referral economy article calls trust the cheapest currency with the highest exchange rate: a documented giver gets first calls, better terms and the benefit of the doubt in every dispute.">هر عضو یک دفتر خصوصی نگه می‌دارد: کی اول حرکت کرد، کی برد و جبران نکرد، کی قول‌ها را با تاریخ عملی کرد. مصاحبهٔ {bl_gains} و چرخهٔ {bl_fu} اسم شما را با جوهر در آن دفتر می‌نویسند: شما همان کسی هستید که معرفی‌هایش با پرونده می‌آید، پیگیری‌هایش روز ۷ می‌رسد و اعتباردهی‌اش علنی است. در بازار کم‌اعتماد، این بخششِ مستند کمیاب است — و کمیابی قیمت دارد. برای همین مقالهٔ اقتصاد ارجاع اعتماد را ارزان‌ترین ارز با بالاترین نرخ تبدیل می‌نامد: دهندهٔ مستند، اولین تماس‌ها، شرایط بهتر و حقِ تفسیر به نفعش را در هر اختلاف می‌گیرد.</p>

<h2 class="art-h2" data-en="4 · Boundaries: giving without burning out">۴ · مرزها: دادن بدون سوختن</h2>
<p data-en="Give-first fails when it becomes give-always. Three guards keep it sustainable. Guard one: price your favors — give tier-one items freely, gate tier-two introductions on context and fit, and reserve tier-three public credit for members who deserve it. Guard two: keep the ledger public — in the chapter, giving is reported openly, so your generosity is never invisible and your fatigue is never silent. Guard three: use the lights — the same red/yellow/green system that tells buyers when you are open tells givers when to slow down. «Not this week» said honestly protects the relationship; overpromising and vanishing destroys it.">«اول بده» وقتی شکست می‌خورد که «همیشه بده» شود. سه نگهبان آن را پایدار می‌کند. نگهبان یک: برای لطف‌هایتان قیمت بگذارید — پلهٔ یک را آزادانه بدهید، پلهٔ دو را به زمینه و تناسب گره بزنید و پلهٔ سه را فقط برای اعضای شایسته نگه دارید. نگهبان دو: دفتر را علنی نگه دارید — در فصل، دادن گزارش می‌شود تا بخشش شما هیچ‌وقت نامرئی و خستگی شما هیچ‌وقت بی‌صدا نباشد. نگهبان سه: از چراغ‌ها استفاده کنید — همان سامانهٔ قرمز/زرد/سبز که به خریدار می‌گوید کی باز هستید، به دهنده می‌گوید کی سرعت را کم کند. «این هفته نه» با صداقت، رابطه را حفظ می‌کند؛ قولِ بیش از حد و غیبت، نابودش می‌کند.</p>

<h2 class="art-h2" data-en="5 · Measuring the give-first habit">۵ · سنجه‌های عادت «اول بده»</h2>
<p data-en="What gets reported gets repeated. Track four numbers per week: introductions given (with a file, not just a number), value notes sent, public credits given in the meeting, and 1-2-1s where you listened more than you talked. The {bl_pow} ritual — one referral per member per week — is the minimum viable version of this habit, and the {bl_s5} page shows where those introductions flow. After a quarter, compare the columns: the member with the most documented giving is almost always the member with the most received referrals — not because the room is sentimental, but because 24 documented givers have already repaid them and keep repaying.">آنچه گزارش شود، تکرار می‌شود. چهار عدد را هر هفته ثبت کنید: معرفی‌های داده‌شده (با پرونده، نه فقط عدد)، یادداشت‌های ارزشی فرستاده‌شده، اعتباردهی‌های علنی در جلسه و تک‌به‌تک‌هایی که در آن‌ها بیشتر از حرف زدن گوش داده‌اید. آیین {bl_pow} — هر عضو، هر هفته، یک ارجاع — کمینه‌ترین نسخهٔ قابل‌اجرا از این عادت است و صفحهٔ {bl_s5} نشان می‌دهد آن معرفی‌ها به کجا جریان پیدا می‌کنند. بعد از یک فصل، ستون‌ها را مقایسه کنید: عضوی که بیشترین دادنِ مستند را دارد، تقریباً همیشه بیشترین دریافتی را هم دارد — نه به‌خاطر احساساتی بودن اتاق، بلکه چون ۲۴ دهندهٔ مستند قبلاً جبران کرده‌اند و باز هم جبران می‌کنند.</p>

{_src(SRC['bni_pr'] + ' · ' + SRC['gallup_lone'],
      SRC['bl_econ'] + ' · ' + SRC['bl_gains'] + ' · ' + SRC['bl_fu'] + ' · ' + SRC['bl_th'] + ' · ' + SRC['bl_pow'] + ' · ' + SRC['bl_s5'])}
</div></section>'''
    return dict(slug='give-first-economics', old='article-17', special=('مقالهٔ ۱۷', 'Article 17'), pub=dt, read=9, editorial='۴٫۷',
        title_fa='اول بده: اقتصادی که در آن کسی که اول می‌دهد، برنده می‌شود',
        title_en='Give first: the economics where the one who gives first wins',
        desc_fa='اصل اجبار متقابل سیالدینی، منوی چهار پله‌ای دادن، دفتر ذهنی اعتماد و سه نگهبان پایداری — چرا سبد ارجاع داده‌شده، بهترین پیش‌بینی‌کنندهٔ سبد ارجاع دریافتی است.',
        desc_en='Cialdini\u2019s reciprocity principle, the four-tier giving menu, the mental trust ledger and three sustainability guards — why the referrals you give are the best predictor of the referrals you get.',
        img='/assets/img/net-chapter.jpg',
        tags=[TAG_TAX['referral-economics'], TAG_TAX['social-capital'], TAG_TAX['word-of-mouth'], TAG_TAX['business-trust'], TAG_TAX['structured-networking']],
        faq=[
            ('«اول بده» دقیقاً یعنی چه؟','What does “give first” actually mean?',
             'شروع رابطه با ارزش‌رسانی مستند و کم‌هزینه: یادداشت بازار، معرفی گرم با پرونده، اعتبار علنی و وقتِ گوش‌دادن — قبل از هر درخواستی از طرف مقابل؛ و تبدیل این کار به برنامهٔ هفتگی، نه یک حرکت نمایشی در جلسهٔ اول.','Starting the relationship with documented, low-cost value: a market note, a warm introduction with a file, public credit and listening time — before asking anything; and turning it into a weekly rhythm, not a one-off show in the first meeting.'),
            ('چطور اول بدهم بدون آنکه سوخته شوم؟','How do I give first without burning out?',
             'سه نگهبان: قیمت‌گذاری لطف‌ها (پلهٔ یک رایگان، پلهٔ دو مشروط به تناسب)، دفتر علنی فصل تا بخشش‌هایتان دیده شود، و استفاده از چراغ‌های قرمز/زرد/سبز برای گفتنِ صادقانهٔ «این هفته نه».','Three guards: price your favors (tier one free, tier two gated on fit), keep the chapter ledger public so your giving is visible, and use the red/yellow/green lights to say “not this week” honestly.'),
            ('چه چیزی را برای سنجش دادن ثبت کنم؟','What should I track about my giving?',
             'چهار عدد هفتگی: معرفی‌های داده‌شده با پرونده، یادداشت‌های ارزشی، اعتباردهی‌های علنی در جلسه و تک‌به‌تک‌هایی که در آن‌ها بیشتر گوش داده‌اید؛ حداقل قابل‌اجرا، قانون یک است: هر عضو، هر هفته، یک ارجاع.','Four weekly numbers: file-backed introductions given, value notes sent, public credits in the meeting and 1-2-1s where you listened more than talked; the minimum viable version is the power of one — one referral per member per week.'),
            ('چرا دادنِ اول در بازار کم‌اعتماد ایران اثر بیشتری دارد؟','Why does give-first work even better in a low-trust market?',
             'چون بخشش مستند و بدون انتظارِ فوری کمیاب است و کمیابی قیمت دارد؛ دهندهٔ مستند در دفتر ذهنی همه ثبت می‌شود، اولین تماس‌ها و شرایط بهتر را می‌گیرد و در هر ابهام، از حقِ تفسیر به نفعش برخوردار است.','Because documented generosity with no instant expectation is scarce — and scarcity is priced. A documented giver is recorded in everyone’s mental ledger, gets first calls and better terms, and wins the benefit of the doubt in every ambiguity.'),
        ],
        body=body)


def body_18():
    """قانون یک — دوشنبه ۲۱ دی / Monday Jan 11 2027"""
    dt = datetime(2027, 1, 11, 8, 0, tzinfo=TEHRAN)
    chips = meta_chips(dt, 9, ('مقالهٔ ۱۸', 'Article 18'))
    head = art_hero('/assets/img/vid-chapter.jpg',
        'قانون یک: هر هفته، هر عضو، یک ارجاع — ریاضیات سادهٔ اعتماد',
        'The power of one: every member, every week, one referral',
        'اثر مرکب قانون یک در فصل ۲۵ نفره، آیین پیگیری علنی، نقش رئیس فصل و قانون ۷۰٪ گالوپ — کوچک‌ترین عادت ممکن، بزرگ‌ترین خروجی سالانه.',
        'The compounding power of one in a 25-member chapter, the public reporting ritual, the chapter president\u2019s role and Gallup\u2019s 70% rule — the smallest possible habit with the biggest annual output.',
        chips, 'گزارش هفتگی ارجاع‌ها در جلسهٔ فصل')
    body = f'''
{head}
<section id="art-body"><div class="container art-wrap">
<div class="art-tldr reveal">
<h3 data-en="⚡ TL;DR — for entrepreneurs and managers">⚡ خلاصهٔ مقاله برای کارآفرینان و مدیران</h3>
<ul>
<li data-en="The power of one is deliberately small: one documented referral per member per week. Small enough to never skip, big enough to compound — 25 members × 52 weeks = 1,300 documented referrals a year.">قانون یک عمداً کوچک است: هر عضو، هر هفته، یک ارجاع مستند. به‌اندازه‌ای کوچک که هیچ‌وقت رد نشود و به‌اندازه‌ای بزرگ که مرکب شود — ۲۵ عضو × ۵۲ هفته = ۱٬۳۰۰ ارجاع مستند در سال.</li>
<li data-en="The habit survives on visibility, not motivation: the public weekly report, the activity lights and the president\u2019s 10-minute review make giving observable — and observed behavior repeats.">این عادت با دیده‌شدن زنده می‌ماند نه با انگیزه: گزارش علنی هفتگی، چراغ‌های فعالیت و بازبینی ۱۰ دقیقه‌ای رئیس فصل، دادن را مشاهده‌پذیر می‌کنند — و رفتار مشاهده‌شده تکرار می‌شود.</li>
<li data-en="Gallup\u2019s rule of thumb applies to chapters too: the leader explains about 70% of the variance in engagement. A president who runs the ritual beats any motivational speech.">قاعدهٔ گالوپ برای فصل‌ها هم صادق است: رهبر حدود ۷۰٪ پراکندگی درگیری را توضیح می‌دهد. رئیس‌فصلی که آیین را اجرا می‌کند از هر سخنرانی انگیزشی قوی‌تر است.</li>
</ul>
</div>

<h2 class="art-h2" data-en="1 · The simplest commitment that compounds">۱ · ساده‌ترین تعهدی که مرکب می‌شود</h2>
<p data-en="Networking fails at the commitment stage: «refer when you can» becomes «refer never», because «when you can» has no calendar. The power of one — the {bl_pow} ritual borrowed from the global referral model and rebuilt for Iranian SMEs in {bl_struct} — replaces the vague promise with the smallest unit possible: every member brings one documented referral each week. One is psychologically weightless; you can find one qualified introduction in a week without rearranging your life. But multiplied across a 25-seat chapter and 52 weeks, it produces roughly 1,300 documented introductions a year — a sales force of 25 people working part-time for each other, at zero salary.">شبکه‌سازی در مرحلهٔ تعهد شکست می‌خورد: «هر وقت توانستی ارجاع بده» تبدیل به «هرگز» می‌شود، چون «هر وقت توانستی» تقویم ندارد. قانون یک — آیینِ {bl_pow} که از مدل جهانی ارجاع گرفته و برای SMEهای ایرانی در {bl_struct} بازسازی شده — وعدهٔ مبهم را با کوچک‌ترین واحد ممکن عوض می‌کند: هر عضو هر هفته یک ارجاع مستند می‌آورد. «یک» از نظر روانی بی‌وزن است؛ در یک هفته می‌توانید یک معرفی واجد شرایط پیدا کنید بدون آنکه زندگی‌تان را جابه‌جا کنید. اما ضرب در فصل ۲۵ صندلی و ۵۲ هفته، حدود ۱٬۳۰۰ معرفی مستند در سال می‌سازد — یک نیروی فروش ۲۵ نفره که برای همدیگر پاره‌وقت کار می‌کنند، با حقوق صفر.</p>

{_svg_num('اثر مرکب قانون یک — فصل ۲۵ نفره',
 [('یک هفته', 25, '#43D9A3'), ('یک ماه', 100, '#4FA8F8'), ('یک فصل (سه‌ماهه)', 325, '#8B7CF8'), ('یک سال', 1300, '#F8B84F')],
 'هر عضو: ۱ ارجاع مستند در هفته', 'هیچ‌کس «مبلغ بزرگ» نشده؛ همه فقط هفته‌ای یک نفر معرفی کرده‌اند')}

<h2 class="art-h2" data-en="2 · Why «one» is the magic number">۲ · چرا «یک» عدد جادویی است</h2>
<p data-en="Because the enemy of the habit is not laziness — it is the fear of having nothing impressive to bring. Set the bar at five referrals a week and members stay silent at the meeting rather than admit «two». Set it at one, and silence becomes data: if you have nothing to report, that is exactly what you say — and the room hears a yellow light, not a confession. The {bl_gsc} analysis applies here: social capital grows by spending it, and a weekly one-referral pace keeps the spend gentle, sustainable and — most importantly — honest. A ritual that survives bad weeks beats a ritual that only survives good ones.">چون دشمن این عادت تنبلی نیست — ترسِ «چیزی برای نشان دادن ندارم» است. نوار را روی پنج ارجاع در هفته بگذارید و اعضا ترجیح می‌دهند در جلسه ساکت بمانند تا بگویند «دو تا». روی یک بگذارید و سکوت خودش داده می‌شود: اگر چیزی برای گزارش ندارید، دقیقاً همین را می‌گویید و اتاق یک چراغ زرد می‌شنود، نه یک اعتراف. تحلیل {bl_gsc} این‌جا هم کاربرد دارد: سرمایهٔ اجتماعی با خرج‌کردن زیاد می‌شود و ریتمِ هفتگیِ یک-ارجاع، خرج را ملایم، پایدار و — مهم‌تر از همه — صادقانه نگه می‌دارد. آیینی که هفته‌های بد را دوام می‌آورد از آیینی که فقط هفته‌های خوب را دوام می‌آورد قوی‌تر است.</p>

<h2 class="art-h2" data-en="3 · The public report: where the habit is enforced">۳ · گزارش علنی: جایی که عادت اجرایی می‌شود</h2>
<p data-en="The weekly report is the enforcement mechanism — gentle but public. Each member states their referral(s) of the week, the {bl_fu} status of last week's promises (day 1 summary sent? day 7 introduction delivered?) and any green/yellow/red change in their market temperature. The president logs it in the {bl_s5} ledger. Three effects follow: givers get public credit (which feeds reciprocity), takers get visible accountability, and the chapter produces a weekly number it can actually steer. Meetings that end without a report produce no culture; meetings that end with a number produce one.">گزارش هفتگی، مکانیزم اجراست — ملایم اما علنی. هر عضو ارجاع‌های هفته‌اش را می‌گوید، وضعیت {bl_fu} قول‌های هفتهٔ قبل را اعلام می‌کند (خلاصهٔ روز ۱ فرستاده شد؟ معرفی روز ۷ رسید؟) و تغییر قرمز/زرد/سبزِ دمای بازارش را می‌گوید. رئیس فصل در دفتر {bl_s5} ثبت می‌کند. سه اثر بلافاصله می‌آید: دهنده اعتبار علنی می‌گیرد (که سوخت اجبار متقابل است)، بگیرنده پاسخ‌گویی دیدنی می‌شود و فصل یک عدد هفتگی واقعاً قابل‌هدایت تولید می‌کند. جلساتی که بدون گزارش تمام می‌شوند فرهنگی تولید نمی‌کنند؛ جلساتی که با یک عدد تمام می‌شوند، می‌سازند.</p>

<h2 class="art-h2" data-en="4 · The president and the 70% rule">۴ · رئیس فصل و قانون ۷۰٪</h2>
<p data-en="Gallup's long-running workplace research keeps finding the same thing: the manager explains roughly 70% of the variance in team engagement. Chapters are small teams, and the president is the manager. The president who enforces the agenda, models the one-referral habit first, protects the 20-20-20 symmetry of {bl_1o1} meetings and runs the 10-minute numbers review will move the chapter's output more than any speaker series ever could. That is why HamAfza treats the presidency as a documented role with its own dashboard ({bl_lead}) and why the {bl_zth} roadmap places leadership selection early — before volume, culture first.">پژوهش دیرینهٔ محیط کار گالوپ همیشه به یک نتیجه می‌رسد: مدیر حدود ۷۰٪ پراکندگی درگیری تیم را توضیح می‌دهد. فصل‌ها تیم‌های کوچک‌اند و رئیس فصل همان مدیر است. رئیس‌فصلی که دستور جلسه را اجرا می‌کند، خودش اول عادت یک-ارجاع را الگو می‌سازد، تقارن ۲۰-۲۰-۲۰ جلسات {bl_1o1} را حفظ می‌کند و بازبینی ۱۰ دقیقه‌ای اعداد را می‌چرخاند، خروجی فصل را از هر سری سخنرانی بیشتری جابه‌جا می‌کند. برای همین هم‌افزا ریاست را نقشی مستند با داشبورد خودش ({bl_lead}) می‌داند و نقشهٔ راه {bl_zth} انتخاب رهبری را زود می‌گذارد — قبل از حجم، فرهنگ اول است.</p>

<h2 class="art-h2" data-en="5 · When one is not possible: the yellow-light honesty">۵ · وقتی «یک» ممکن نیست: صداقتِ چراغ زرد</h2>
<p data-en="Some weeks produce nothing — the season is slow, your market is quiet, your best contact is traveling. The ritual has a built-in answer: report the truth and set the light. A yellow week said honestly keeps the member's credibility intact and gives the chapter information (this seat needs a {bl_gains} refresh or a different target segment). A fake green — an inflated or recycled «referral» — poisons the ledger, and the {bl_val} mechanisms are designed to catch it: reported referrals get follow-up statuses, and a referral that never becomes contact disappears from the count. The power of one is a honesty habit with a sales output, not a quota with a costume.">بعضی هفته‌ها هیچ تولید نمی‌کنند — فصل کند است، بازارتان ساکت است، بهترین مخاطبتان در سفر است. آیین جوابِ ساخته‌شده دارد: حقیقت را گزارش کن و چراغ را تنظیم کن. هفتهٔ زردِ صادقانه اعتبار عضو را حفظ می‌کند و به فصل اطلاعات می‌دهد (این صندلی به یک به‌روزرسانی {bl_gains} یا قطب بازار متفاوت نیاز دارد). چراغ سبزِ تقلبی — ارجاعِ پُرشده یا بازیافتی — دفتر را مسموم می‌کند و مکانیزم‌های {bl_val} برای گرفتنش طراحی شده‌اند: ارجاع‌های گزارش‌شده وضعیت پیگیری می‌گیرند و ارجاعی که هیچ‌وقت تماس نمی‌شود از شمارش خارج می‌شود. قانون یک، عادتِ صداقت با خروجی فروش است، نه سهمیه‌ای با لباس تناسب‌اندام.</p>

{_src(SRC['gallup'] + ' · ' + SRC['bni_pr'],
      SRC['bl_pow'] + ' · ' + SRC['bl_s5'] + ' · ' + SRC['bl_struct'] + ' · ' + SRC['bl_fu'] + ' · ' + SRC['bl_gsc'] + ' · ' + SRC['bl_lead'] + ' · ' + SRC['bl_zth'] + ' · ' + SRC['bl_val'])}
</div></section>'''
    return dict(slug='power-of-one-rule', old='article-18', special=('مقالهٔ ۱۸', 'Article 18'), pub=dt, read=9, editorial='۴٫۶',
        title_fa='قانون یک: هر هفته، هر عضو، یک ارجاع — ریاضیات سادهٔ اعتماد',
        title_en='The power of one: every member, every week, one referral',
        desc_fa='اثر مرکب قانون یک (۱٬۳۰۰ ارجاع مستند سالانه در فصل ۲۵ نفره)، گزارش علنی هفتگی، قانون ۷۰٪ گالوپ برای رئیس فصل و صداقت چراغ زرد — کوچک‌ترین عادت ممکن با بزرگ‌ترین خروجی.',
        desc_en='The compounding power of one (1,300 documented referrals a year in a 25-member chapter), the public weekly report, Gallup\u2019s 70% rule for the chapter president and yellow-light honesty — the smallest habit with the biggest output.',
        img='/assets/img/vid-chapter.jpg',
        tags=[TAG_TAX['structured-networking'], TAG_TAX['leadership'], TAG_TAX['referral-marketing'], TAG_TAX['follow-up'], TAG_TAX['b2b-sales']],
        faq=[
            ('قانون یک دقیقاً چیست؟','What exactly is the power of one?',
             'هر عضو، هر هفته، یک ارجاع مستند به جلسه می‌آورد؛ کوچک‌ترین تعهد ممکن که در فصل ۲۵ نفره سالانه حدود ۱٬۳۰۰ معرفی مستند تولید می‌کند و هیچ‌وقت از نظر روانی سنگین نیست.','Every member brings one documented referral to the weekly meeting; the smallest possible commitment that produces roughly 1,300 documented introductions a year in a 25-member chapter and is never psychologically heavy.'),
            ('اگر هفته‌ای چیزی برای گزارش نداشته باشم؟','What if I have nothing to report some week?',
             'همین را صادقانه بگویید و چراغ زرد روشن کنید؛ سکوتِ صادقانه اعتبار را حفظ می‌کند و به فصل اطلاعات می‌دهد. ارجاعِ تقلبی یا بازیافتی با مکانیزم‌های اعتبارسنجی و وضعیت‌های پیگیری دفتر، شناسایی و از شمارش حذف می‌شود.','Say exactly that and switch the yellow light on; honest silence preserves credibility and informs the chapter. Fake or recycled referrals are caught by the validation mechanisms and the ledger\u2019s follow-up statuses and drop out of the count.'),
            ('نقش رئیس فصل در قانون یک چیست؟','What is the chapter president\u2019s role in the power of one?',
             'طبق قاعدهٔ گالوپ، رهبر حدود ۷۰٪ درگیری را توضیح می‌دهد: رئیس فصل آیین گزارش علنی را اجرا می‌کند، خودش اول الگو می‌سازد و بازبینی ۱۰ دقیقه‌ای اعداد را می‌چرخاند؛ داشبورد اختصاصی او این نقش را مستند می‌کند.','Per Gallup\u2019s rule, the leader explains about 70% of engagement: the president runs the public reporting ritual, models the habit first and drives the 10-minute numbers review; a dedicated dashboard documents the role.'),
            ('قانون یک چه تفاوتی با سهمیهٔ فروش دارد؟','How is the power of one different from a sales quota?',
             'سهمیه خروجی را می‌خواهد و فشار می‌سازد؛ قانون یک ورودی را می‌سازد و فرهنگ: یک معرفی مستند در هفته عادتِ صداقت با خروجی فروش است، و کیفیت آن با وضعیت‌های پیگیری و تبدیل واقعی سنجیده می‌شود نه با عدد خشک.','A quota demands output and creates pressure; the power of one builds input and culture: one documented introduction a week is an honesty habit with a sales output, and its quality is measured by follow-up statuses and real conversion, not a dry number.'),
        ],
        body=body)


def body_19():
    """دفتر ارجاع — چهارشنبه ۲۳ دی / Wednesday Jan 13 2027"""
    dt = datetime(2027, 1, 13, 8, 0, tzinfo=TEHRAN)
    chips = meta_chips(dt, 10, ('مقالهٔ ۱۹', 'Article 19'))
    head = art_hero('/assets/img/hero-business.jpg',
        'دفتر ارجاع: CRM ساده‌ای که هیچ ارجاعی را گم نمی‌کند',
        'The referral ledger: a simple CRM that loses no referral',
        'چهار ستون دفتر، وضعیت‌های قرمز/زرد/سبز/بسته‌شده، گزارش ماهانهٔ تبدیل و یادآورهای ۱-۷-۱۴-۳۰ — ارجاع را از شفاهی به قابل حسابرسی برسانید.',
        'The four ledger columns, red/yellow/green/closed statuses, the monthly conversion report and the 1-7-14-30 reminders — take referrals from verbal to auditable.',
        chips, 'دفتر ارجاع فصل روی صفحه')
    body = f'''
{head}
<section id="art-body"><div class="container art-wrap">
<div class="art-tldr reveal">
<h3 data-en="⚡ TL;DR — for entrepreneurs and managers">⚡ خلاصهٔ مقاله برای کارآفرینان و مدیران</h3>
<ul>
<li data-en="A referral that is not written down is a referral half-burned: nobody owns it, nobody follows up and nobody can thank the giver. The ledger is the difference between a networking group and a referral machine.">ارجاعی که نوشته نشود، ارجاعی نیمه‌سوخته است: هیچ‌کس مالکش نیست، هیچ‌کس پیگیری نمی‌کند و هیچ‌کس نمی‌تواند از دهنده تشکر کند. دفتر، تفاوت «گروه شبکه‌سازی» و «ماشین ارجاع» است.</li>
<li data-en="Four columns are enough: giver, receiver, status, date. Complexity is the enemy of adoption — a ledger a busy SME owner can update in 60 seconds is a ledger that stays alive.">چهار ستون کافی است: دهنده، گیرنده، وضعیت، تاریخ. پیچیدگی دشمن استفاده است — دفتری که صاحب SME گرفتار در ۶۰ ثانیه به‌روزش کند، دفتری است که زنده می‌ماند.</li>
<li data-en="The monthly conversion report closes the loop: referrals received → contacted in 24h → meetings → customers — and feeds the CLV math (referred customers carry 16–25% higher lifetime value).">گزارش ماهانهٔ تبدیل حلقه را می‌بندد: ارجاع دریافتی ← تماس در ۲۴ ساعت ← جلسه ← مشتری — و ریاضیات CLV را تغذیه می‌کند (مشتری معرفی‌شده ۱۶ تا ۲۵٪ ارزش طول عمر بالاتر دارد).</li>
</ul>
</div>

<h2 class="art-h2" data-en="1 · Why verbal referrals die">۱ · چرا ارجاعِ شفاهی می‌میرد</h2>
<p data-en="The follow-up article documented where 80% of referrals are lost: between meetings. A referral said out loud on Thursday has no owner by Friday — the giver assumes the receiver will call, the receiver assumes the contact will call first, and the contact never hears anything. The {bl_rm} engine needs a spine, and the spine is the ledger: every referral, the moment it is announced in the chapter, gets a row with a name, a status and a date. From that second on, the referral is no longer a favor floating in the air; it is an item with an owner, a deadline and a history.">مقالهٔ پیگیری حرفه‌ای مستند کرد که ۸۰٪ ارجاع‌ها کجا گم می‌شوند: بین جلسات. ارجاعی که چهارشنبه شفاهی گفته می‌شود تا پنجشنبه مالکی ندارد — دهنده فرض می‌کند گیرنده تماس می‌گیرد، گیرنده فرض می‌کند مخاطب زودتر تماس می‌گیرد و مخاطب هیچ‌وقت صدای هیچ‌کس را نمی‌شنود. موتور {bl_rm} به ستون فقرات نیاز دارد و ستون فقرات، دفتر ارجاع است: هر ارجاع، همان لحظهٔ اعلام در فصل، یک ردیف با اسم، وضعیت و تاریخ می‌گیرد. از آن ثانیه به بعد، ارجاع دیگر لطفی معلق در هوا نیست؛ آیتمی است با مالک، مهلت و سابقه.</p>

{quote('آنچه ثبت نشود، تکرار نمی‌شود؛ آنچه تکرار نشود، درآمد نمی‌شود.',
'What is not recorded is not repeated; what is not repeated does not earn.',
'— منطق دفتر ارجاع','— the referral ledger logic')}

<h2 class="art-h2" data-en="2 · Four columns, one habit">۲ · چهار ستون، یک عادت</h2>
<p data-en="Giver (who staked their credibility), receiver (who owes a follow-up), status (where the referral stands right now) and date (when it moved). That is the whole schema — the {bl_econ} engine runs on it. Everything else is decoration that postpones adoption. The discipline lives in the weekly meeting: the president or the secretary updates the ledger live while referrals are reported, and each receiver confirms their new rows before leaving the room. A ledger updated outside the room dies within a month; a ledger updated in the room becomes the chapter's heartbeat.">دهنده (که اعتبارش را شرط بسته)، گیرنده (که پیگیری بر گردنش است)، وضعیت (ارجاع الان کجاست) و تاریخ (کی جابه‌جا شد). کل طرح همین است — موتور {bl_econ} روی همین می‌چرخد. هر چیز دیگری تزئینی است که استفاده را به تعویق می‌اندازد. انضباط در جلسهٔ هفتگی است: رئیس یا منشی، هنگام گزارش ارجاع‌ها دفتر را زنده به‌روز می‌کند و هر گیرنده قبل از خروج از اتاق ردیف‌های جدیدش را تأیید می‌کند. دفتری که بیرون از اتاق به‌روز شود ظرف یک ماه می‌میرد؛ دفتری که داخل اتاق به‌روز شود، نبض فصل می‌شود.</p>

{_svg_num('قیف ارجاع در دفتر — فصل نمونه در یک ماه',
 [('ارجاع ثبت‌شده', 100, '#43D9A3'), ('تماس در ۲۴ ساعت', 85, '#4FA8F8'), ('جلسهٔ فروش', 50, '#8B7CF8'), ('مشتری جدید', 22, '#F8B84F')],
 'هر مرحله یک وضعیت در دفتر دارد و مالک مشخص', 'اعداد فصل نمونه — الگوی سنجش، نه وعدهٔ درآمد')}

<h2 class="art-h2" data-en="3 · Statuses: the four states of a referral">۳ · وضعیت‌ها: چهار حالت هر ارجاع</h2>
<p data-en="Green — fresh and assigned, the receiver has confirmed and the 24-hour clock is running. Yellow — in progress: contact made, meeting scheduled, proposal sent; this is where most referrals sit and where the {bl_fu} cycle does its work. Red — stalled: no contact in 72 hours, or the target is not ready; red rows get discussed in the meeting, not ignored. Closed — either a customer (with a value attached, feeding the {bl_clv} math) or a documented no-show (with a reason, protecting the giver's future judgment). A ledger without statuses is a to-do list; a ledger with statuses is a pipeline you can actually manage.">سبز — تازه و واگذارشده: گیرنده تأیید کرده و ساعت ۲۴ ساعته در جریان است. زرد — در جریان: تماس گرفته شد، جلسه تنظیم شد، پیشنهاد فرستاده شد؛ بیشتر ارجاع‌ها این‌جا هستند و چرخهٔ {bl_fu} همین‌جا کار می‌کند. قرمز — متوقف: ۷۲ ساعت بدون تماس، یا هدف آماده نیست؛ ردیف‌های قرمز در جلسه بررسی می‌شوند، نه نادیده. بسته‌شده — یا مشتری (با ارزش ثبت‌شده که ریاضیات {bl_clv} را تغذیه می‌کند) یا «نه»ی مستند (با دلیل، که قضاوت آیندهٔ دهنده را حفظ می‌کند). دفتر بدون وضعیت، یک فهرست کار است؛ دفتر با وضعیت، خط لوله‌ای است که واقعاً می‌شود مدیریتش کرد.</p>

<h2 class="art-h2" data-en="4 · The monthly report: converting referrals into customers">۴ · گزارش ماهانه: تبدیل ارجاع به مشتری</h2>
<p data-en="Once a month the chapter reads its own numbers aloud: how many referrals entered, how many were contacted within 24 hours, how many became meetings, how many became customers, and what the closed deals are worth. Two signals matter most. Conversion rate: the share of referrals that become customers — low conversion almost always points upstream (vague {bl_gains} profiles, wrong target segments, stale green lights), not downstream. Value per referred customer: the {bl_econ} data says referred customers carry a 16–25% higher lifetime value; your ledger turns that research claim into your own number, which is the only one your P&L cares about.">ماهی یک بار فصل اعدادش را بلند می‌خواند: چند ارجاع وارد شد، چند تا در ۲۴ ساعت تماس گرفتند، چند تا جلسه شدند، چند تا مشتری شدند و معاملات بسته‌شده چقدر می‌ارزند. دو سیگنال مهم‌تر از بقیه است. نرخ تبدیل: سهم ارجاع‌هایی که مشتری می‌شوند — تبدیل پایین تقریباً همیشه به بالادست اشاره دارد (پروفایل‌های مبهم {bl_gains}، قطب‌های بازار اشتباه، چراغ‌های سبز کهنه)، نه پایین‌دست. ارزش هر مشتری معرفی‌شده: دادهٔ {bl_econ} می‌گوید مشتری معرفی‌شده ۱۶ تا ۲۵٪ ارزش طول عمر بالاتر دارد؛ دفتر شما همین ادعای پژوهشی را به عددِ خودتان تبدیل می‌کند — تنها عددی که صورت سود و زیان شما به آن اهمیت می‌دهد.</p>

<h2 class="art-h2" data-en="5 · Light automation: reminders that do the chasing">۵ · اتوماسیون سبک: یادآورهایی که خودشان پیگیری می‌کنند</h2>
<p data-en="The ledger does not need software salesmanship; it needs four timers. Day 1: summary written and sent. Day 7: the promised introduction delivered — or a documented reason why not. Day 14: a value check-in. Day 30: next 1-2-1 booked or the row goes to red and gets reviewed. A shared spreadsheet with conditional formatting, a Telegram group pin or a simple CRM all work — the tool is irrelevant, the timer is sacred. This is also where the digital half of the operation lives: the {bl_zth} roadmap assigns the ledger to week 9 (the referral-machine stage), exactly when the chapter has enough live rows to make a pipeline real.">دفتر به فروشندگی نرم‌افزار نیاز ندارد؛ به چهار تایمر نیاز دارد. روز ۱: خلاصه نوشته و ارسال شد. روز ۷: معرفی وعده‌داده‌شده انجام شد — یا دلیل مستندش ثبت شد. روز ۱۴: چک‌اینِ ارزشمند. روز ۳۰: تک‌به‌تک بعدی رزرو شد یا ردیف قرمز و به بازبینی می‌رود. یک گوگل‌شیت مشترک با قالب‌بندی شرطی، پین گروه تلگرام یا یک CRM ساده، همه کار می‌کنند — ابزار بی‌اهمیت است، تایمر مقدس است. این‌جا همچنین نیمهٔ دیجیتال عملیات است: نقشهٔ راه {bl_zth} دفتر ارجاع را به هفتهٔ ۹ می‌سپارد (مرحلهٔ ماشین ارجاع)، دقیقاً وقتی فصل ردیف‌های زندهٔ کافی برای واقعی شدن خط لوله دارد.</p>

{_src(SRC['wharton'] + ' · ' + SRC['bni_pr'],
      SRC['bl_rm'] + ' · ' + SRC['bl_fu'] + ' · ' + SRC['bl_econ'] + ' · ' + SRC['bl_clv'] + ' · ' + SRC['bl_gains'] + ' · ' + SRC['bl_zth'])}
</div></section>'''
    return dict(slug='referral-ledger-crm', old='article-19', special=('مقالهٔ ۱۹', 'Article 19'), pub=dt, read=10, editorial='۴٫۸',
        title_fa='دفتر ارجاع: CRM ساده‌ای که هیچ ارجاعی را گم نمی‌کند',
        title_en='The referral ledger: a simple CRM that loses no referral',
        desc_fa='چهار ستون دفتر ارجاع (دهنده، گیرنده، وضعیت، تاریخ)، چهار وضعیت سبز/زرد/قرمز/بسته، گزارش ماهانهٔ تبدیل و اتوماسیون سبک ۱-۷-۱۴-۳۰ — تبدیل ارجاع شفاهی به خط لولهٔ قابل حسابرسی.',
        desc_en='The four ledger columns (giver, receiver, status, date), the green/yellow/red/closed statuses, the monthly conversion report and light 1-7-14-30 automation — turning verbal referrals into an auditable pipeline.',
        img='/assets/img/hero-business.jpg',
        tags=[TAG_TAX['referral-marketing'], TAG_TAX['b2b-sales'], TAG_TAX['follow-up'], TAG_TAX['referral-economics'], TAG_TAX['customer-lifetime-value']],
        faq=[
            ('دفتر ارجاع حداقل چه ستون‌هایی لازم دارد؟','What columns does a referral ledger minimally need?',
             'چهار ستون: دهنده، گیرنده، وضعیت (سبز/زرد/قرمز/بسته‌شده) و تاریخ آخرین جابه‌جایی؛ هر چیز بیشتر از این، استفاده را به تعویق می‌اندازد. ابزار (شیت، تلگرام، CRM) مهم نیست؛ به‌روزرسانی زندهٔ داخل جلسه مقدس است.','Four columns: giver, receiver, status (green/yellow/red/closed) and the date of the last move; anything more postpones adoption. The tool (sheet, Telegram, CRM) is irrelevant; live updates inside the meeting are sacred.'),
            ('ارجاع دریافتی را در ۲۴ ساعت اول چه کنم؟','What do I do with a referral in the first 24 hours?',
             'تماس بگیرید، سپس وضعیت را در دفتر به «در جریان» تغییر دهید و خلاصهٔ مکتوب همان روز را برای دهنده بفرستید؛ قاعدهٔ ۱-۷-۱۴-۳۰ از همین تماس اول شروع می‌شود و هر مرحله یک وضعیت در دفتر می‌گیرد.','Call first, switch the ledger status to “in progress”, and send the giver the same-day written summary; the 1-7-14-30 rule starts from this first call and every stage gets a ledger status.'),
            ('نرخ تبدیل ارجاع چطور محاسبه می‌شود؟','How is referral conversion rate calculated?',
             'مشتری‌های جدید حاصل از ارجاع تقسیم بر ارجاع‌های ثبت‌شده در همان دوره؛ گزارش ماهانهٔ فصل همین را با قیف کامل (ثبت‌شده ← تماس ۲۴ ساعت ← جلسه ← مشتری) می‌خواند و افت نرخ را به بالادست (پروفایل‌ها، قطب بازار، چراغ‌ها) ردیابی می‌کند.','New customers from referrals divided by referrals recorded in the same period; the chapter\u2019s monthly report reads it with the full funnel (recorded → 24h contact → meeting → customer) and traces drops upstream (profiles, segments, lights).'),
            ('چرا ارزش مشتری معرفی‌شده بیشتر است؟','Why is a referred customer worth more?',
             'چرخهٔ فروش کوتاه‌تر است، اعتماد از قبل منتقل شده و ریزش کمتر است؛ پژوهش‌های ارجاع ۱۶ تا ۲۵٪ ارزش طول عمر بالاتر نشان می‌دهند و دفتر ارجاع همین ادعا را به عدد اختصاصی کسب‌وکار شما تبدیل می‌کند.','The sales cycle is shorter, trust arrives pre-transferred and churn is lower; referral research shows a 16–25% higher lifetime value and the ledger turns that claim into your own business\u2019s number.'),
        ],
        body=body)
