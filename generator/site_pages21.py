# -*- coding: utf-8 -*-
"""v2.19 — صفحهٔ اختصاصی «اعتبارسنجی» (validation.html)
تمام ادعاهای این صفحه از مطالب مستند سایتی برگرفته شده: روال ۵ مرحله‌ای عضویت
(site_pages2)، مصاحبهٔ اعتبارسنجی ۲۰ دقیقه‌ای GAINS (step-2)، اعتبارسنجی رسمی از
ماه ششم (roadmap)، چراغ فعالیت و تمدید سالانه (step-7)، اصل «از هر صنعت یک نفر».
"""

VALID_FAQ = [
    ('مصاحبهٔ اعتبارسنجی دقیقاً چه چیزی را می‌سنجد؟',
     'پنج چیز: شفافیت خدمات، ظرفیت پذیرش مشتری جدید، کیفیت شبکهٔ فعلی، تعهد به حضور هفتگی و فرهنگ ارجاع‌دهی — نه فقط اعتبار کسب‌وکار.'),
    ('اگر صندلی صنعت من در فصل قبلاً پر شده باشد چه می‌شود؟',
     'به لیست انتظار همان فصل یا فصل دیگری در شهرتان می‌روید؛ گزینهٔ سوم، راه‌اندازی فصل دوم همان شهر است. نتیجه: صفر تعارض صندلی پس از تأیید.'),
    ('اعتبارسنجی رسمی (پروانه و هویت) چه زمانی فعال می‌شود؟',
     'در فاز فعلی، اعتبارسنجی انسانی است: مصاحبهٔ ۲۰ دقیقه‌ای، جلسهٔ مهمانی و بررسی هیئت مؤسسین. اعتبارسنجی رسمی — تطابق پروانهٔ کسب، هویت صاحبان و سابقهٔ فعالیت — از ماه ششم نقشهٔ راه فعال می‌شود و نشان رسمی روی پروفایل می‌نشیند.'),
    ('چرا تمدید سالانه هم بخشی از اعتبارسنجی است؟',
     'چون کیفیت شبکه پویاست. تمدید، داوری دوم است: عضوی که سالی را بدون فعالیت گذرانده باشد، صندلی خود را به کسی با ظرفیت واقعی می‌دهد. هدف، تمدید سالانه بالای ۸۵٪ و حذف اعضای غیرفعال است.'),
]

VALID_FAQ_EN = [
    ('What does the validation interview actually measure?',
     'Five things: clarity of services, capacity for new customers, quality of the current network, commitment to weekly attendance, and referral culture — not just business credibility.'),
    ('What if my industry seat is already taken?',
     'You join that chapter\'s waitlist or another chapter in your city; the third option is launching the city\'s second chapter. The result: zero seat conflicts after approval.'),
    ('When does formal validation (license and identity) go live?',
     'In the current phase validation is human: the 20-minute interview, the guest visit and the board review. Formal validation — business-license match, owners\' identity and activity history — goes live in month six of the roadmap and puts an official badge on the profile.'),
    ('Why is annual renewal part of validation?',
     'Because network quality is dynamic. Renewal is the second verdict: a member who spent the year inactive gives the seat to someone with real capacity. The target is renewal above 85% and removal of inactive members.'),
]

VALID_BODY = '''
<header class="page-head"><div class="container">
<span class="kicker reveal" data-en="MEMBER VALIDATION">اعتبارسنجی اعضا</span>
<h1 class="reveal" data-en-html="HamAfza <span class='grad-txt'>validation</span> — the trust layer no Iranian B2B platform has">اعتبارسنجی در <span class="grad-txt">هم‌افزا</span>؛ لایهٔ اعتمادی که هیچ پلتفرم B2B ایرانی ندارد</h1>
<p class="hero-sub reveal" data-en="Every HamAfza member passes five validation layers before approval — application form, 20-minute human interview, guest visit to a real chapter, founding-board review and a written commitment. And validation does not stop after joining: weekly activity lights, annual renewal as a second verdict and removal of inactive members keep the network clean. Here is exactly how it works.">قبل از تأیید هر عضو، پنج لایهٔ اعتبارسنجی طی می‌شود: فرم عضویت، مصاحبهٔ انسانی ۲۰ دقیقه‌ای، حضور مهمان در یک جلسهٔ واقعی فصل، بررسی هیئت مؤسسین و تعهدنامهٔ کتبی. و اعتبارسنجی با عضویت تمام نمی‌شود: چراغ فعالیت هفتگی، تمدید سالانه به‌عنوان داوری دوم و حذف اعضای غیرفعال، شبکه را پاک نگه می‌دارد. این صفحه، دقیقاً توضیح می‌دهد هم‌افزا برای اعتبارسنجی درست و دقیق چه کارهایی انجام می‌دهد.</p>
<div class="hero-cta reveal">
<a class="btn btn-primary" href="join.html" data-en="Start: Membership Request">شروع کنید: درخواست عضویت</a>
<a class="btn btn-ghost" href="#layers" data-en="See the 5 validation layers">دیدن ۵ لایهٔ اعتبارسنجی ↓</a>
</div>
<div class="kpi-row reveal">
<div class="card kpi"><span class="ic">🎙️</span><span class="kpi-n" data-en="20 min">۲۰ دقیقه</span><span data-en="human validation interview">مصاحبهٔ اعتبارسنجی انسانی</span></div>
<div class="card kpi"><span class="ic">📐</span><span class="kpi-n" data-en="5 criteria">۵ معیار</span><span data-en="what the interview measures">آنچه مصاحبه می‌سنجد</span></div>
<div class="card kpi"><span class="ic">🗓️</span><span class="kpi-n" data-en="≈ 1 week">≈ ۱ هفته</span><span data-en="application to verdict, end to end">از درخواست تا نتیجه</span></div>
<div class="card kpi"><span class="ic">🚫</span><span class="kpi-n" data-en="0 seat conflicts">۰ تعارض صندلی</span><span data-en="after approval, by rule">پس از تأیید، طبق قاعده</span></div>
</div>
</div></header>

<section id="why"><div class="container">
<div class="sec-title reveal" data-en="Why validation is HamAfza's backbone">چرا اعتبارسنجی، ستون فقرات هم‌افزاست</div>
<p class="sec-sub reveal" data-en="In Iranian B2B, trust is the bottleneck: deals stall because nobody knows who is really behind the other name. HamAfza is built so that no member ever meets an unverified counterpart.">در بازار B2B ایران، اعتماد گلوگاه اصلی است: معامله‌ها به همین دلیل متوقف می‌شوند که کسی نمی‌داند پشت آن نامِ دیگر چه کسی واقعاً ایستاده. هم‌افزا طوری ساخته شده که هیچ عضوی هرگز با طرف مقابلِ اعتبارسنجی‌نشده روبه‌رو نشود.</p>
<div class="grid g3">
<div class="card reveal"><span class="ic">📟</span><h3 data-en="Telegram groups: wide but unverified">گروه‌های تلگرامی: وسیع اما بی‌اعتبار</h3><p data-en="They give wide access but zero structure — full of ad noise, no identity verification and no follow-up mechanism. A referral there is a shot in the dark.">دسترسی وسیع دارند اما بدون ساختارند؛ پر از نویز تبلیغاتی، بدون اعتبارسنجی هویت و بدون هیچ مکانیزم پیگیری. معرفی در آن‌ها، شلیک در تاریکی است.</p></div>
<div class="card reveal"><span class="ic">🧩</span><h3 data-en="Verified profile on both sides">پروفایل اعتبارسنجی‌شده، برای هر دو طرف</h3><p data-en="In HamAfza every profile is validated: real identity, real track record. Both sides of any referral know exactly who they are dealing with — before the first call.">در هم‌افزا هر پروفایل اعتبارسنجی می‌شود: هویت واقعی، سابقهٔ واقعی. هر دو طرفِ هر معرفی دقیقاً می‌دانند با چه کسی طرف‌اند — قبل از اولین تماس.</p></div>
<div class="card reveal"><span class="ic">💎</span><h3 data-en="Network quality is the product">کیفیت شبکه، خودِ محصول است</h3><p data-en="Rigorous validation and removal of inactive members is not an HR chore — it is the product. A clean, verified network is what members actually pay for.">اعتبارسنجی سخت‌گیرانه و حذف اعضای غیرفعال، یک کار اداری نیست — خودِ محصول است. شبکهٔ پاک و اعتبارسنجی‌شده، همان چیزی است که اعضا در واقع بابتش هزینه می‌دهند.</p></div>
</div>
</div></section>

<section class="alt" id="layers"><div class="container">
<div class="sec-title reveal" data-en="The five validation layers before approval">پنج لایهٔ اعتبارسنجی، قبل از تأیید عضویت</div>
<p class="sec-sub reveal" data-en="Each layer catches what the previous one could not — from structured data to human judgment to the founding board's verdict.">هر لایه همان چیزی را می‌گیرد که لایهٔ قبلی نمی‌توانست — از دادهٔ ساختارمند تا قضاوت انسانی تا رأی نهایی هیئت مؤسسین.</p>
<div class="grid g3">
<div class="card reveal"><span class="ic">📝</span><h3 data-en="Layer 1 — Structured application form">لایهٔ ۱ — فرم عضویت ساختارمند</h3><p data-en="A four-step wizard instead of a free-text form: role, city, industry, years in business, team size, the 90-day goal and the referral types you need. Technical validation from day one — mobile number format, required fields, industry and city taxonomy — so the board reviews complete, comparable files, not empty claims.">به‌جای فرم آزاد، یک ویزارد چهار مرحله‌ای: نقش، شهر، صنعت، سابقهٔ کسب‌وکار، اندازهٔ تیم، هدف ۹۰ روزه و انواع معرفی موردنیاز. اعتبارسنجی فنی از روز اول — قالب شمارهٔ موبایل، فیلدهای الزامی، رده‌بندی صنعت و شهر — تا هیئت، پروندهٔ کامل و قابل‌مقایسه ببیند، نه ادعای خالی.</p></div>
<div class="card reveal"><span class="ic">🎙️</span><h3 data-en="Layer 2 — The 20-minute human interview">لایهٔ ۲ — مصاحبهٔ انسانی ۲۰ دقیقه‌ای</h3><p data-en="Every applicant goes through a 20-minute validation interview built on GAINS. It measures five things: clarity of services, capacity to accept new customers, quality of the current network, commitment to weekly attendance and referral culture — not just business credibility. Founders are selected through this interview, not through acquaintanceship.">هر متقاضی مصاحبهٔ اعتبارسنجی ۲۰ دقیقه‌ای مبتنی بر GAINS را می‌گذراند که پنج چیز را می‌سنجد: شفافیت خدمات، ظرفیت پذیرش مشتری جدید، کیفیت شبکهٔ فعلی، تعهد به حضور هفتگی و فرهنگ ارجاع‌دهی — نه فقط اعتبار کسب‌وکار. بنیان‌گذاران با همین مصاحبه انتخاب می‌شوند، نه با آشنایی.</p></div>
<div class="card reveal"><span class="ic">🪑</span><h3 data-en="Layer 3 — Guest visit to a real chapter">لایهٔ ۳ — حضور مهمان در یک جلسهٔ واقعی</h3><p data-en="Before approval, the applicant attends one real weekly chapter meeting as a guest. In 60 minutes the chapter sees the person in action: how they introduce their business, how they listen and how they fit the room's referral culture. The applicant also sees the system from inside before committing.">قبل از تأیید، متقاضی به‌عنوان مهمان در یک جلسهٔ هفتگی واقعیِ فصل حضور می‌یابد. فصل در ۶۰ دقیقه، آدم را در عمل می‌بیند: کسب‌وکارش را چطور معرفی می‌کند، چطور گوش می‌دهد و با فرهنگ ارجاعِ جلسه چه نسبتی دارد. متقاضی هم قبل از تعهد، سیستم را از داخل می‌بیند.</p></div>
<div class="card reveal"><span class="ic">⚖️</span><h3 data-en="Layer 4 — Founding-board review + one seat per industry">لایهٔ ۴ — بررسی هیئت مؤسسین + اصل «از هر صنعت یک نفر»</h3><p data-en="The founding board reviews three things: identity, track record and industry-seat capacity. The one-exclusive-seat-per-industry rule means a member never shares the room — or the referral flow — with a direct competitor. If the seat is taken: waitlist, another chapter in the city, or launching the city's second chapter. The measured result: zero seat conflicts after approval.">هیئت مؤسسین سه چیز را بررسی می‌کند: هویت، سابقه و ظرفیت صندلی صنعت. قاعدهٔ «از هر صنعت فقط یک صندلی» یعنی هیچ عضوی هرگز با رقیب مستقیم هم‌اتاق یا هم‌جریانِ ارجاع نمی‌شود. اگر صندلی پر باشد: لیست انتظار، فصل دیگر شهر یا راه‌اندازی فصل دوم. نتیجهٔ اندازه‌گیری‌شده: صفر تعارض صندلی پس از تأیید.</p></div>
<div class="card reveal"><span class="ic">🤝</span><h3 data-en="Layer 5 — Written commitments before onboarding">لایهٔ ۵ — تعهدنامهٔ کتبی قبل از ورود</h3><p data-en="Approval comes with explicit commitments the applicant accepts in writing: identity verification, confidentiality rules, weekly attendance and the success-fee rule — a fee only on deals actually closed through the HamAfza path. Clear rules up front mean no ambiguity later.">تأیید همراه با تعهدات صریحی است که متقاضی به‌صورت کتبی می‌پذیرد: اعتبارسنجی هویت، قواعد رازداری، حضور هفتگی و قاعدهٔ کارمزد موفقیت — کارمزد فقط به قراردادهایی تعلق می‌گیرد که واقعاً از مسیر هم‌افزا بسته شوند. قاعدهٔ شفاف از روز اول، یعنی ابهامی بعداً پیش نمی‌آید.</p></div>
<div class="card reveal"><span class="ic">🏁</span><h3 data-en="Onboarding — GAINS workshop">رونمایی — کارگاه GAINS</h3><p data-en="Once all five layers pass, the member is onboarded with the GAINS workshop and a verified profile goes live in the member directory. The full journey — form, interview, guest visit, board review, onboarding — takes about one week; every application gets an answer within 7 days, and 60–70% of applications convert to membership.">بعد از گذر از هر پنج لایه، عضو با کارگاه GAINS راه‌اندازی می‌شود و پروفایل اعتبارسنجی‌شده‌اش در دایرکتوری اعضا منتشر می‌گردد. کل مسیر — فرم، مصاحبه، جلسهٔ مهمانی، بررسی هیئت، راه‌اندازی — حدود یک هفته طول می‌کشد؛ به هر درخواست زیر ۷ روز پاسخ داده می‌شود و ۶۰ تا ۷۰٪ درخواست‌ها به عضویت می‌رسند.</p></div>
</div>
</div></section>

<section id="flow"><div class="container">
<div class="sec-title reveal" data-en="Your path, step by step">مسیر شما، گام به گام</div>
<div class="grid g4">
<div class="card reveal"><span class="ic">1️⃣</span><h3 data-en="Application form">فرم درخواست</h3><p data-en="The 4-step wizard — about 5 minutes, saved locally as you go.">ویزارد ۴ مرحله‌ای — حدود ۵ دقیقه، با ذخیرهٔ خودکار در مسیر.</p></div>
<div class="card reveal"><span class="ic">2️⃣</span><h3 data-en="20-minute call">تماس ۲۰ دقیقه‌ای</h3><p data-en="The GAINS-based validation interview with the HamAfza team.">مصاحبهٔ اعتبارسنجی مبتنی بر GAINS با تیم هم‌افزا.</p></div>
<div class="card reveal"><span class="ic">3️⃣</span><h3 data-en="Guest visit">جلسهٔ مهمانی</h3><p data-en="One real weekly chapter meeting, before any decision.">یک جلسهٔ هفتگی واقعی فصل، قبل از هر تصمیمی.</p></div>
<div class="card reveal"><span class="ic">4️⃣</span><h3 data-en="Board review + seat">بررسی هیئت + صندلی</h3><p data-en="Identity, track record, industry-seat capacity — then your seat is locked.">هویت، سابقه، ظرفیت صندلی صنعت — و بعد صندلی شما قطعی می‌شود.</p></div>
</div>
</div></section>

<section class="alt" id="formal"><div class="container">
<div class="sec-title reveal" data-en="Formal validation — month six of the roadmap">اعتبارسنجی رسمی — ماه ششم نقشهٔ راه</div>
<div class="grid g2">
<div class="card reveal"><span class="ic">📑</span><h3 data-en="What formal validation checks">اعتبارسنجی رسمی چه چیزهایی را بررسی می‌کند</h3><p data-en="Three official checks on top of the human layers: business-license match, identity of the business owners, and verifiable activity history. From month six, a member passing formal validation receives an official badge on their directory profile.">روی لایه‌های انسانی، سه بررسی رسمی اضافه می‌شود: تطابق پروانهٔ کسب، هویت صاحبان کسب‌وکار و سابقهٔ فعالیت قابل‌استناد. از ماه ششم، عضوی که اعتبارسنجی رسمی را بگذراند، نشان رسمی روی پروفایلش در دایرکتوری می‌گیرد.</p></div>
<div class="card reveal"><span class="ic">🔍</span><h3 data-en="Honest today, stricter tomorrow">امروز صادقانه، فردا سخت‌گیرانه‌تر</h3><p data-en="In the pilot phase, validation is human — and we say so openly. The human layers run from day one; the formal license-and-identity layer is scheduled, not improvised. Every member knows exactly which badge their profile carries.">در فاز پایلوت، اعتبارسنجی انسانی است — و همین را صادقانه می‌گوییم. لایه‌های انسانی از روز اول فعال‌اند؛ لایهٔ رسمی پروانه و هویت، زمان‌بندی‌شده است نه بداهه. هر عضو دقیقاً می‌داند پروفایلش چه نشانی دارد.</p></div>
</div>
</div></section>

<section id="continuous"><div class="container">
<div class="sec-title reveal" data-en="Validation does not stop at approval — the three continuous mechanisms">اعتبارسنجی با تأیید تمام نمی‌شود — سه مکانیزم مستمر</div>
<div class="grid g3">
<div class="card reveal"><span class="ic">🚦</span><h3 data-en="Weekly activity lights">چراغ فعالیت هفتگی</h3><p data-en="Every member's contribution — referrals given, one-to-ones held, attendance — is tracked weekly in the portal and shown as green, yellow or red. Inactivity is visible to everyone, immediately.">سهم هر عضو — ارجاع داده‌شده، تک‌به‌تک‌ها، حضور — هفتگی در پورتال ثبت و به‌صورت سبز، زرد یا قرمز نمایش داده می‌شود. بی‌فعالیتی بلافاصله و برای همه دیده می‌شود.</p></div>
<div class="card reveal"><span class="ic">🔁</span><h3 data-en="Annual renewal — the second verdict">تمدید سالانه — داوری دوم</h3><p data-en="Renewal is not a payment reminder; it is a second validation. A member who spent the year inactive gives the seat to someone with real capacity. The target: annual renewal above 85%.">تمدید، یک یادآوری پرداخت نیست؛ اعتبارسنجی دوباره است. عضوی که سالی را بدون فعالیت گذرانده، صندلی را به کسی با ظرفیت واقعی می‌دهد. هدف: تمدید سالانه بالای ۸۵٪.</p></div>
<div class="card reveal"><span class="ic">🧹</span><h3 data-en="Rules with teeth">قواعد دندان‌دار</h3><p data-en="Written commitments are enforced: confidentiality, weekly attendance, success-fee honesty. Inactive or rule-breaking members are removed — because network quality is the product, protecting it is non-negotiable.">تعهدنامه‌های کتبی اجرا می‌شوند: رازداری، حضور هفتگی، صداقت در کارمزد موفقیت. اعضای غیرفعال یا متخلف حذف می‌شوند — چون کیفیت شبکه خودِ محصول است، از آن کوتاه نمی‌آییم.</p></div>
</div>
</div></section>

<section id="gains"><div class="container">
<div class="sec-title reveal" data-en="What validated membership gives you">آنچه عضویتِ اعتبارسنجی‌شده به شما می‌دهد</div>
<div class="grid g4">
<div class="card kpi reveal"><span class="ic">🛡️</span><span class="kpi-n" data-en="Verified profile">پروفایل اعتبارسنجی‌شده</span><span data-en="in the member directory">در دایرکتوری اعضا</span></div>
<div class="card kpi reveal"><span class="ic">🔇</span><span class="kpi-n" data-en="Zero noise">شبکهٔ بدون نویز</span><span data-en="no anonymous accounts, no ad spam">بدون حساب ناشناس و تبلیغ</span></div>
<div class="card kpi reveal"><span class="ic">🎯</span><span class="kpi-n" data-en="Qualified referrals">معرفی‌های هدفمند</span><span data-en="between validated members only">فقط میان اعضای اعتبارسنجی‌شده</span></div>
<div class="card kpi reveal"><span class="ic">🏆</span><span class="kpi-n" data-en="Exclusive seat">صندلی انحصاری صنعت</span><span data-en="no direct competitor in your chapter">بدون رقیب مستقیم در فصل شما</span></div>
</div>
</div></section>

<section class="alt" id="faq"><div class="container">
<div class="sec-title reveal" data-en="FAQ">پرسش‌های پرتکرار</div>
<div class="grid g2">
<div class="card reveal"><h3 data-en="What does the validation interview actually measure?">مصاحبهٔ اعتبارسنجی دقیقاً چه چیزی را می‌سنجد؟</h3><p data-en="Five things: clarity of services, capacity for new customers, quality of the current network, commitment to weekly attendance, and referral culture — not just business credibility.">پنج چیز: شفافیت خدمات، ظرفیت پذیرش مشتری جدید، کیفیت شبکهٔ فعلی، تعهد به حضور هفتگی و فرهنگ ارجاع‌دهی — نه فقط اعتبار کسب‌وکار.</p></div>
<div class="card reveal"><h3 data-en="What if my industry seat is already taken?">اگر صندلی صنعت من در فصل قبلاً پر شده باشد چه می‌شود؟</h3><p data-en="You join that chapter's waitlist or another chapter in your city; the third option is launching the city's second chapter. The result: zero seat conflicts after approval.">به لیست انتظار همان فصل یا فصل دیگری در شهرتان می‌روید؛ گزینهٔ سوم، راه‌اندازی فصل دوم همان شهر است. نتیجه: صفر تعارض صندلی پس از تأیید.</p></div>
<div class="card reveal"><h3 data-en="When does formal validation (license and identity) go live?">اعتبارسنجی رسمی (پروانه و هویت) چه زمانی فعال می‌شود؟</h3><p data-en="In the current phase validation is human. Formal validation — business-license match, owners' identity and activity history — goes live in month six of the roadmap and puts an official badge on the profile.">در فاز فعلی، اعتبارسنجی انسانی است. اعتبارسنجی رسمی — تطابق پروانهٔ کسب، هویت صاحبان و سابقهٔ فعالیت — از ماه ششم نقشهٔ راه فعال می‌شود و نشان رسمی روی پروفایل می‌نشیند.</p></div>
<div class="card reveal"><h3 data-en="Why is annual renewal part of validation?">چرا تمدید سالانه هم بخشی از اعتبارسنجی است؟</h3><p data-en="Because network quality is dynamic. Renewal is the second verdict: a member who spent the year inactive gives the seat to someone with real capacity.">چون کیفیت شبکه پویاست. تمدید، داوری دوم است: عضوی که سالی را بدون فعالیت گذرانده باشد، صندلی خود را به کسی با ظرفیت واقعی می‌دهد.</p></div>
</div>
</div></section>

<section><div class="container"><div class="cta-box reveal">
<h3 data-en="Ready to be validated and take your seat?">آماده‌اید اعتبارسنجی شوید و صندلی‌تان را بگیرید؟</h3>
<p data-en="One exclusive seat per industry, five validation layers, weekly referral meetings — the full system is already running in the portal. Start with the membership request; the 20-minute interview is the next step.">از هر صنعت فقط یک صندلی، پنج لایهٔ اعتبارسنجی، جلسات هفتگی ارجاع — کل سیستم همین حالا در پورتال اجرا می‌شود. با درخواست عضویت شروع کنید؛ گام بعدی، همان مصاحبهٔ ۲۰ دقیقه‌ای است.</p>
<a class="btn btn-primary" href="join.html" data-en="Request membership">درخواست عضویت</a>
</div></div></section>
'''

def valid_jsonld():
    import json as _json
    qs = []
    for (q, a), (qe, ae) in zip(VALID_FAQ, VALID_FAQ_EN):
        qs.append(_json.dumps({'@type': 'Question', 'name': q,
                               'acceptedAnswer': {'@type': 'Answer', 'text': a}}, ensure_ascii=False))
    faq = ('<script type="application/ld+json">\n{"@context":"https://schema.org","@type":"FAQPage",'
           '"inLanguage":"fa","name":"اعتبارسنجی در هم‌افزا",'
           '"description":"پنج لایهٔ اعتبارسنجی عضویت در هم‌افزا: فرم ساختارمند، مصاحبهٔ انسانی ۲۰ دقیقه‌ای، جلسهٔ مهمانی، بررسی هیئت مؤسسین و تعهدنامهٔ کتبی؛ به‌همراه اعتبارسنجی رسمی از ماه ششم و مکانیزم‌های مستمر پس از عضویت.",'
           '"mainEntity":[' + ','.join(qs) + ']}\n</script>')
    return faq
