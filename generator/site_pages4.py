#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Pages part 4: chapters.html (فصل‌ها) + academy.html (آکادمی) + guide.html (SEO pillar)."""

CHAPTERS_BODY = f'''
<header class="page-head"><div class="container">
<span class="kicker reveal" data-en="CHAPTERS">فصل‌ها</span>
<h1 class="reveal" data-en-html="Find your <span class='grad-txt'>exclusive seat</span> in a HamAfza chapter">صندلی <span class="grad-txt">انحصاری</span> خود را در یک فصل هم‌افزا پیدا کنید</h1>
<p class="hero-sub reveal" data-en="Like BNI's chapter model — built for Iran: one weekly meeting, one member per industry per chapter. When your seat is taken, your competitor cannot follow you in.">مدل فصل‌های BNI — ساخته‌شده برای ایران: یک جلسهٔ هفتگی، از هر صنعت فقط یک عضو در هر فصل. وقتی صندلی شما پر شود، رقیبتان نمی‌تواند دنبال شما بیاید.</p>
<div class="hero-cta reveal">
<a class="btn btn-primary" href="join.html" data-en="Request an invitation →">درخواست دعوت‌نامه ←</a>
<a class="btn btn-ghost" href="#start" data-en="Start a chapter in your city">فصل شهر خود را راه بیندازید</a>
</div>
</div></header>

<section><div class="container center">
<span class="eyebrow reveal" data-en="HOW CHAPTERS WORK">فصل‌ها چطور کار می‌کنند</span>
<h2 class="sec-title reveal" data-en="A <span class='grad-txt'>60-minute</span> weekly ritual">آیین هفتگی <span class="grad-txt">۶۰ دقیقه‌ای</span></h2>
<div class="grid g4" style="text-align:start;margin-top:30px">
<div class="card reveal"><div class="ic">🪑</div><h3 data-en="Exclusive seats">صندلی انحصاری صنعت</h3><p data-en="One member per industry per chapter — your seat is protected the moment you join.">از هر صنعت فقط یک عضو در هر فصل — صندلی شما لحظه‌ای که عضو شوید محفوظ است.</p></div>
<div class="card reveal"><div class="ic">🚦</div><h3 data-en="Weekly need lights">نور نیاز هفتگی</h3><p data-en="Green: I'm searching. Yellow: I need a resource. Red: sensitive topic, 1-on-1 only.">سبز: دنبال چیزی هستم. زرد: منبع لازم دارم. قرمز: موضوع حساس است، فقط گفتگوی دو‌نفره.</p></div>
<div class="card reveal"><div class="ic">🕺</div><h3 data-en="Structured 1-2-1s">گفتگوهای ساختارمند ۱-۲-۱</h3><p data-en="Every week, two members meet outside the chapter with a GAINS dance card.">هر هفته، دو عضو بیرون از فصل با کارت GAINS همدیگر را عمیق می‌شناسند.</p></div>
<div class="card reveal"><div class="ic">📈</div><h3 data-en="Tracked referrals">ارجاع‌های ردیابی‌شده</h3><p data-en="Every introduction is logged and followed by the 4-touch cycle until a real outcome.">هر معرفی ثبت می‌شود و چرخهٔ پیگیری ۴ تماس تا نتیجهٔ واقعی ادامه دارد.</p></div>
</div>
</div></section>

<section class="alt"><div class="container center">
<span class="eyebrow reveal" data-en="PILOT CHAPTER MAP">نقشهٔ فصل‌های پایلوت</span>
<h2 class="sec-title reveal" data-en="Where we start — <span class='grad-txt'>and who fills the seats</span>">از کجا شروع می‌کنیم — و <span class="grad-txt">چه کسی صندلی‌ها را پر می‌کند</span></h2>
<p class="sec-sub reveal" data-en="Draft pilot map — seats are filled on first-qualified, first-seated. Industry examples show how exclusivity works; your industry may still be open.">نقشهٔ پیش‌نویس پایلوت — صندلی‌ها به ترتیبِ اولویتِ تأیید پر می‌شوند. صنایع نمونه فقط نشان‌دهندهٔ منطق انحصار است؛ ممکن است صنعت شما هنوز آزاد باشد.</p>
<div class="tbl-wrap reveal" style="text-align:start;margin-top:34px">
<table>
<tr><th data-en="Chapter">فصل</th><th data-en="City">شهر</th><th data-en="Meets">جلسه</th><th data-en="Seats">صندلی</th><th data-en="Sample industries (illustrative)">صنایع نمونه (تصویری)</th></tr>
<tr><td><b>فصل ثابت‌قدم</b></td><td data-en="Tehran">تهران</td><td data-en="Tuesdays · 60 min">سه‌شنبه‌ها · ۶۰ دقیقه</td><td data-en="20 founding seats">۲۰ صندلی مؤسس</td><td data-en="Marketing taken · Legal open">مارکتینگ: پر · حقوقی: آزاد</td></tr>
<tr><td><b>فصل هم‌مسیر</b></td><td data-en="Tehran (online-first)">تهران (اول آنلاین)</td><td data-en="Thursdays · 60 min">پنج‌شنبه‌ها · ۶۰ دقیقه</td><td data-en="20 founding seats">۲۰ صندلی مؤسس</td><td data-en="IT taken · Logistics open">فناوری اطلاعات: پر · لجستیک: آزاد</td></tr>
<tr><td><b>فصل به‌ساز</b></td><td data-en="Isfahan">اصفهان</td><td data-en="Online pilot">پایلوت آنلاین</td><td data-en="16 founding seats">۱۶ صندلی مؤسس</td><td data-en="Manufacturing open">تولید: آزاد</td></tr>
<tr><td><b>فصل پارس‌تجارت</b></td><td data-en="Shiraz">شیراز</td><td data-en="Online pilot">پایلوت آنلاین</td><td data-en="16 founding seats">۱۶ صندلی مؤسس</td><td data-en="Distribution open">توزیع: آزاد</td></tr>
</table>
</div>
<p class="reveal" style="color:var(--dim);font-size:.8rem;margin-top:10px" data-en="This is the published draft plan, not a claim of current operation — real seat status is updated weekly.">این برنامهٔ پیش‌نویسِ منتشرشده است، نه ادعای فعالیت جاری — وضعیت واقعی صندلی‌ها هر هفته به‌روز می‌شود.</p>
</div></section>

<section id="start"><div class="container">
<div class="grid g2" style="align-items:center">
<div>
<span class="eyebrow reveal" data-en="START A CHAPTER">راه‌اندازی فصل</span>
<h2 class="sec-title reveal" data-en="Lead the chapter of <span class='grad-txt'>your city</span>">رهبری فصل <span class="grad-txt">شهر خودتان</span> را بپذیرید</h2>
<p class="reveal" style="color:var(--muted);text-align:justify" data-en="Founding Chapter Directors get the founder's playbook, matchmaking team support, and city-level brand ownership. If there is no HamAfza chapter in your city yet, that is not a gap — it is your opportunity.">راهبران مؤسس فصل، پلی‌بوک بنیان‌گذار، پشتیبانی تیم تطبیق و مالکیت برند در سطح شهر می‌گیرند. اگر هنوز فصل هم‌افزا در شهر شما نیست، این یک شکاف نیست — فرصت شماست.</p>
</div>
<div class="card reveal">
<h3 data-en="Four steps to launch">چهار قدم تا راه‌اندازی</h3>
<ol style="color:var(--muted);font-size:.92rem;padding-inline-start:18px;display:grid;gap:8px;margin-top:10px">
<li data-en="Apply as a founding member and complete your GAINS profile.">به‌عنوان عضو مؤسس درخواست بدهید و پروفایل GAINS را کامل کنید.</li>
<li data-en="Pass the verification interview and pick a free industry seat.">مصاحبهٔ اعتبارسنجی را بگذرانید و صندلی صنعت آزاد را انتخاب کنید.</li>
<li data-en="Invite 8–15 verified professionals with our invitation kit.">۸ تا ۱۵ متخصص تأییدشده را با کیت دعوت ما دعوت کنید.</li>
<li data-en="Run the first meeting with the standard 60-minute agenda.">اولین جلسه را با دستور جلسهٔ استاندارد ۶۰ دقیقه‌ای برگزار کنید.</li>
</ol>
<a class="btn btn-primary" href="contact.html" style="margin-top:16px" data-en="Talk to the founder →">صحبت با بنیان‌گذار ←</a>
</div>
</div>
</div>
</section>

<section class="alt"><div class="container center">
<span class="eyebrow reveal" data-en="CHAPTER FAQ">پرسش‌های فصل‌ها</span>
<h2 class="sec-title reveal" data-en="Questions everyone asks">سؤال‌هایی که همه می‌پرسند</h2>
<div class="faq reveal" style="max-width:820px;margin:30px auto 0;text-align:start">
<details><summary data-en="Do I have to attend every week?">آیا باید هر هفته حاضرم؟</summary><p data-en="The chapter works on trust. Members who attend consistently give and get far more referrals — that is why attendance is part of the membership terms.">فصل روی اعتماد کار می‌کند. اعضای حضور مستمر، خیلی بیشتر مرجع می‌دهند و می‌گیرند — به همین دلیل حضور بخشی از شرایط عضویت است.</p></details>
<details><summary data-en="What if my industry seat is taken in my city?">اگر صندلی صنعت من در شهرم پر باشد؟</summary><p data-en="You join the waitlist or another chapter (including online-first ones), and we notify you the day your seat opens.">به لیست انتظار یا فصل دیگری (از جمله فصل‌های آنلاین) می‌روید و روزی که صندلی‌تان باز شود خبرتان می‌کنیم.</p></details>
<details><summary data-en="Can visitors attend before joining?">قبل از عضویت می‌توان مهمان شوم؟</summary><p data-en="Yes — every chapter welcomes verified visitors for up to two meetings before they apply.">بله — هر فصل از مهمان‌های تأییدشده تا دو جلسه قبل از درخواست عضویت استقبال می‌کند.</p></details>
<details><summary data-en="Are online chapters second-class?">فصل‌های آنلاین درجه‌دو هستند؟</summary><p data-en="No. Online chapters run the exact same 60-minute agenda, need lights and 4-touch follow-up — geography decides only where you sit.">نه. فصل‌های آنلاین همان دستور جلسهٔ ۶۰ دقیقه‌ای، نور نیاز و پیگیری ۴ تماس را اجرا می‌کنند — جغرافیا فقط تعیین می‌کند کجا می‌نشینید.</p></details>
</div>
</div></section>
'''

ACADEMY_BODY = f'''
<header class="page-head"><div class="container">
<span class="kicker reveal" data-en="HAMAFZA ACADEMY">آکادمی هم‌افزا</span>
<h1 class="reveal" data-en-html="Networking is a <span class='grad-txt'>learnable skill</span>">شبکه‌سازی یک مهارت <span class="grad-txt">قابل‌یادگیری</span> است</h1>
<p class="hero-sub reveal" data-en="BNI proved that structured education makes members earn 2x more referrals. HamAfza Academy brings the same learning path to Iran — workshops, weekly articles, expert fireside chats and a certification track.">BNI اثبات کرد که آموزش ساختارمند ارجاع‌ها را چند برابر می‌کند. آکادمی هم‌افزا همین مسیر یادگیری را برای ایران می‌سازد — کارگاه، مقالهٔ هفتگی، گفتگوی تخصصی و مسیر گواهینامه.</p>
<div class="hero-cta reveal">
<a class="btn btn-primary" href="join.html" data-en="Unlock the academy →">ورود به آکادمی ←</a>
<a class="btn btn-ghost" href="knowledge.html" data-en="Read this week's article">مقالهٔ این هفته</a>
</div>
</div></header>

<section><div class="container center">
<span class="eyebrow reveal" data-en="THE LEARNING PATH">مسیر یادگیری</span>
<h2 class="sec-title reveal" data-en="From <span class='grad-txt'>guest</span> to Master Connector">از <span class="grad-txt">مهمان</span> تا اتصال‌گر ارشد</h2>
<div class="grid g4" style="text-align:start;margin-top:30px">
<div class="card reveal"><div class="ic">🥉</div><h3 data-en="Level 1 · Visitor">سطح ۱ · مهمان</h3><p data-en="Join two meetings as a verified guest, learn the 60-minute agenda and the GAINS method.">دو جلسه به‌عنوان مهمان تأییدشده؛ دستور جلسهٔ ۶۰ دقیقه‌ای و روش GAINS را یاد می‌گیرید.</p></div>
<div class="card reveal"><div class="ic">🥈</div><h3 data-en="Level 2 · Member">سطح ۲ · عضو</h3><p data-en="Complete your GAINS profile, run your first need light and first structured 1-2-1.">پروفایل GAINS کامل، اولین نور نیاز و اولین گفتگوی ساختارمند ۱-۲-۱.</p></div>
<div class="card reveal"><div class="ic">🥇</div><h3 data-en="Level 3 · Referral Pro">سطح ۳ · حرفه‌ای ارجاع</h3><p data-en="Give 10 tracked referrals, master the 4-touch follow-up cycle and the follow-up CRM.">۱۰ ارجاع ردیابی‌شده بدهید؛ چرخهٔ ۴ تماس و CRM پیگیری را مسلط شوید.</p></div>
<div class="card reveal"><div class="ic">🏆</div><h3 data-en="Level 4 · Master Connector">سطح ۴ · اتصال‌گر ارشد</h3><p data-en="Lead a 1-2-1 program or a chapter committee — the highest member rank, earned not bought.">رهبری برنامهٔ ۱-۲-۱ یا کمیتهٔ فصل — بالاترین رتبهٔ عضویت که با عمل به دست می‌آید، نه با پول.</p></div>
</div>
</div></section>

<section class="alt"><div class="container center">
<span class="eyebrow reveal" data-en="FORMATS">قالب‌های آموزش</span>
<h2 class="sec-title reveal" data-en="Four formats, <span class='grad-txt'>one weekly rhythm</span>">چهار قالب، <span class="grad-txt">یک ریتم هفتگی</span></h2>
<div class="tbl-wrap reveal" style="text-align:start;margin-top:34px">
<table>
<tr><th data-en="Format">قالب</th><th data-en="Cadence">تناوب</th><th data-en="What you get">چه می‌گیرید</th></tr>
<tr><td><b data-en="GAINS Workshop">کارگاه GAINS</b></td><td data-en="Monthly">ماهانه</td><td data-en="A complete one-page GAINS profile that lets others sell for you">پروفایل GAINS یک‌صفحه‌ای کامل که به دیگران اجازهٔ فروش از طرف شما را می‌دهد</td></tr>
<tr><td><b data-en="Weekly article">مقالهٔ هفتگی</b></td><td data-en="Every Wednesday">هر چهارشنبه</td><td data-en="One practical B2B networking article, bilingual, no fluff">یک مقالهٔ کاربردی دوزبانهٔ شبکه‌سازی B2B، بدون حاشیه</td></tr>
<tr><td><b data-en="Expert fireside chat">گفتگوی تخصصی</b></td><td data-en="Monthly">ماهانه</td><td data-en="Live conversation with a specialist — contracts, export, tax, branding">گفتگوی زنده با متخصص — قرارداد، صادرات، مالیات، برندینگ</td></tr>
<tr><td><b data-en="Industry session">نشست تخصصی صنایع</b></td><td data-en="Monthly">ماهانه</td><td data-en="Deep-dive with industry peers: trends, partnerships, shared opportunities">نشست عمیق با هم‌صنعت‌ها: روندها، شراکت‌ها، فرصت‌های مشترک</td></tr>
</table>
</div>
<p class="reveal" style="color:var(--muted);font-size:.92rem;margin-top:20px" data-en="Education is included in membership — the academy is how members earn referrals, not how we earn fees.">آموزش جزء عضویت است — آکادمی راهِ کسب ارجاع توسط اعضاست، نه راه درآمد ما.</p>
</div></section>

<section><div class="container">
<div class="cta-box reveal">
<h2 class="sec-title" data-en-html="Your network is your <span class='grad-txt'>net worth</span> — train it">شبکهٔ شما، <span class="grad-txt">ارزش خالص</span> شماست — تمرینش کنید</h2>
<a class="btn btn-primary" href="join.html" data-en="Join HamAfza">عضویت در هم‌افزا</a>
</div>
</div>
</section>
'''

GUIDE_BODY = f'''
<header class="page-head"><div class="container">
<span class="kicker reveal" data-en="THE COMPLETE GUIDE — 2026">راهنمای کامل — ۱۴۰۵</span>
<h1 class="reveal" data-en-html="B2B Networking in Iran: <span class='grad-txt'>the complete practical guide</span>">شبکه‌سازی B2B در ایران: <span class="grad-txt">راهنمای کامل و عملی</span></h1>
<p class="hero-sub reveal" data-en="Everything a founder, sales manager or freelancer needs: why referrals beat cold outreach, how the tools compare, the GAINS method, the 4-touch follow-up cycle — and a checklist you can run this week.">هر آنچه یک بنیان‌گذار، مدیر فروش یا فریلنسر لازم دارد: چرا ارجاع از سرد تماس قوی‌تر است، مقایسهٔ ابزارها، روش GAINS، چرخهٔ پیگیری ۴ تماس — و یک چک‌لیست برای همین هفته.</p>
</div></header>

<section><div class="container" style="max-width:880px">
<span class="eyebrow reveal" data-en="01 · WHY REFERRALS WIN">۰۱ · چرا ارجاع برنده است</span>
<h2 class="sec-title reveal" data-en="Warm introductions close <span class='grad-txt'>many times more deals</span>">معرفی گرم، <span class="grad-txt">چندین برابر</span> قرارداد می‌بندد</h2>
<p class="reveal" style="color:var(--muted);text-align:justify" data-en="Across networking ecosystems worldwide, a large share of B2B business flows through referrals — BNI members alone reported 17.8M referrals and $26.7B of member-generated business in recent years. In Iran the pattern is even stronger: buyers trust a shared acquaintance far more than an ad or a cold DM. The problem was never the value of referrals — it was that nobody systematized them for the Iranian market.">در اکوسیستم‌های شبکه‌سازی جهان، سهم بزرگی از کسب‌وکار B2B از مسیر ارجاع جریان می‌یابد — اعضای BNI به‌تنهایی در سال‌های اخیر ۱۷٫۸ میلیون ارجاع و ۲۶٫۷ میلیارد دلار کسب‌وکار اعضا را گزارش کرده‌اند. در ایران این الگو قوی‌تر است: خریدار به یک آشناي مشترک خیلی بیشتر از تبلیغ یا دایرکت سرد اعتماد می‌کند. مشکل هرگز ارزش ارجاع نبود — مشکل این بود که کسی آن را برای بازار ایران نظام‌مند نکرده بود.</p>

<span class="eyebrow reveal" data-en="02 · TOOL COMPARISON" style="display:block;margin-top:44px">۰۲ · مقایسهٔ ابزارها</span>
<h2 class="sec-title reveal" data-en="Telegram, LinkedIn, events — <span class='grad-txt'>or a real organization?</span>">تلگرام، لینکدین، رویداد — <span class="grad-txt">یا یک سازمان واقعی؟</span></h2>
<div class="tbl-wrap reveal" style="text-align:start;margin-top:30px">
<table>
<tr><th data-en="Channel">کانال</th><th data-en="Reach">دسترسی</th><th data-en="Trust">اعتماد</th><th data-en="Follow-up">پیگیری</th><th data-en="Best use">بهترین کاربرد</th></tr>
<tr><td data-en="Telegram groups">گروه‌های تلگرامی</td><td class="yes">✓✓</td><td class="no">✗</td><td class="no">✗</td><td data-en="Broadcasting, quick answers">اطلاع‌رسانی، پاسخ سریع</td></tr>
<tr><td data-en="LinkedIn">لینکدین</td><td class="yes">✓</td><td class="yes">✓</td><td class="no">✗</td><td data-en="Personal brand, credibility">برند شخصی، اعتبار</td></tr>
<tr><td data-en="One-off events">رویدادهای یک‌باره</td><td class="yes">✓</td><td class="yes">✓✓</td><td class="no">✗</td><td data-en="First contact">تماس اول</td></tr>
<tr><td><b>هم‌افزا</b></td><td class="yes">✓✓</td><td class="yes">✓✓✓</td><td class="yes">✓✓✓</td><td data-en="Weekly referral engine">موتور هفتگی ارجاع</td></tr>
</table>
</div>

<span class="eyebrow reveal" data-en="03 · THE GAINS METHOD" style="display:block;margin-top:44px">۰۳ · روش GAINS</span>
<h2 class="sec-title reveal" data-en="A profile that lets <span class='grad-txt'>others sell for you</span>">پروفایلی که به <span class="grad-txt">دیگران اجازهٔ فروش از طرف شما</span> می‌دهد</h2>
<p class="reveal" style="color:var(--muted);text-align:justify" data-en="GAINS = Goals, Accomplishments, Interests, Network, Skills. A member with a complete one-page GAINS can be represented accurately by every other member — that is the difference between a business card and a referral engine. Write your goals as numbers, list recent wins, be specific about who you want to meet.">GAINS = اهداف، دستاوردها، علایق، شبکه، مهارت‌ها. عضوی با پروفایل GAINS کاملِ یک‌صفحه‌ای را می‌توان دقیقاً توسط هر عضو دیگری معرفی کرد — این همان تفاوتِ کارت ویزیت با موتور ارجاع است. اهداف را عددی بنویسید، بردهای اخیر را فهرست کنید و دقیق بگویید می‌خواهید چه کسی را ببینید.</p>

<span class="eyebrow reveal" data-en="04 · THE 4-TOUCH FOLLOW-UP" style="display:block;margin-top:44px">۰۴ · پیگیری ۴ تماس</span>
<h2 class="sec-title reveal" data-en="The cycle that turns introductions <span class='grad-txt'>into contracts</span>">چرخه‌ای که معرفی‌ها را <span class="grad-txt">به قرارداد تبدیل می‌کند</span></h2>
<ul class="reveal" style="color:var(--muted);padding-inline-start:20px;display:grid;gap:8px;margin-top:18px">
<li data-en="Day 1 — mutual introduction with consent and a clear meeting goal.">روز ۱ — معرفی متقابل با رضایت دو طرف و هدف مشخص جلسه.</li>
<li data-en="Day 7 — first meeting; record the other side's real needs.">روز ۷ — جلسهٔ اول؛ ثبت نیازهای واقعی طرف مقابل.</li>
<li data-en="Day 14 — concrete proposal or referral to the right third party.">روز ۱۴ — پیشنهاد مشخص یا ارجاع به طرف سوم مناسب.</li>
<li data-en="Day 30 — close the loop: contract, partnership, or a recorded lesson.">روز ۳۰ — بستن حلقه: قرارداد، شراکت یا یک درس ثبت‌شده.</li>
</ul>

<span class="eyebrow reveal" data-en="05 · THIS WEEK'S CHECKLIST" style="display:block;margin-top:44px">۰۵ · چک‌لیست همین هفته</span>
<div class="card reveal" style="text-align:start;margin-top:18px">
<ul style="list-style:none;display:grid;gap:10px;color:var(--muted);font-size:.93rem">
<li>☑ <span data-en="Write your business need as a number (range, capacity, deadline).">نیاز کسب‌وکار خود را عددی بنویسید (بازه، ظرفیت، مهلت).</span></li>
<li>☑ <span data-en="Summarize your GAINS on one page.">GAINS خود را در یک صفحه خلاصه کنید.</span></li>
<li>☑ <span data-en="Find 3 people in your network who could sell on your behalf.">۳ نفر از شبکه‌تان را پیدا کنید که از طرف شما بفروشند.</span></li>
<li>☑ <span data-en="Put 4 follow-up touches in the calendar for every upcoming introduction.">برای هر معرفیِ پیشِ‌رو، ۴ تماس پیگیری در تقویم بگذارید.</span></li>
</ul>
<a class="btn btn-primary" href="join.html" style="margin-top:18px" data-en="Or let HamAfza run this for you →">یا بگذارید هم‌افزا این را برای شما اجرا کند ←</a>
</div>

<span class="eyebrow reveal" data-en="FAQ" style="display:block;margin-top:44px">پرسش‌های پرتکرار</span>
<div class="faq reveal" style="text-align:start;margin-top:16px">
<details><summary data-en="What is B2B networking in simple words?">شبکه‌سازی B2B به زبان ساده چیست؟</summary><p data-en="Building a structured system of trusted business relationships that regularly bring you clients, partners and resources — instead of waiting for luck.">ساختن یک سیستم ساختارمند از روابط کسب‌وکاریِ قابل‌اعتماد که مرتب مشتری، شریک و منبع برایتان می‌آورد — به‌جای منتظر ماندن برای شانس.</p></details>
<details><summary data-en="Does structured networking work in Iran?">آیا شبکه‌سازی ساختارمند در ایران جواب می‌دهد؟</summary><p data-en="The referral model is proven in 78 countries by BNI over 40 years. Iran has the culture (dowr-ha, anjoman-ha) but never had the structure — that is exactly what HamAfza builds.">مدل ارجاع در ۷۸ کشور و طی ۴۰ سال توسط BNI اثبات شده است. ایران فرهنگش را دارد (دورها، انجمن‌ها) اما ساختارش را نداشت — هم‌افزا دقیقاً همین را می‌سازد.</p></details>
<details><summary data-en="How is HamAfza different from Telegram groups?">هم‌افزا چه فرقی با گروه‌های تلگرامی دارد؟</summary><p data-en="Verification, exclusive industry seats, weekly structured meetings, need lights, 1-2-1s and an owned follow-up cycle — everything groups don't have.">اعتبارسنجی، صندلی انحصاری صنعت، جلسات هفتگی ساختارمند، نور نیاز، گفتگوهای ۱-۲-۱ و چرخهٔ پیگیری مالکیت‌دار — همهٔ چیزهایی که گروه‌ها ندارند.</p></details>
</div>
</div></section>
'''
