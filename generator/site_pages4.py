#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Pages part 4: chapters.html (فصل‌ها) + academy.html (آکادمی) + guide.html (SEO pillar)."""

CHAPTERS_BODY = f'''
<header class="page-head"><div class="container">
<span class="kicker reveal" data-en="CHAPTERS">فصل‌ها</span>
<h1 class="reveal" data-en-html="Find your <span class='grad-txt'>exclusive seat</span> in a HamAfza chapter">صندلی <span class="grad-txt">انحصاری</span> خود را در یک فصل هم‌افزا پیدا کنید</h1>
<p class="hero-sub reveal" data-en="The proven chapter model — built for Iran: one weekly meeting, one member per industry per chapter. When your seat is taken, your competitor cannot follow you in.">مدل فصل اثبات‌شدهٔ جهانی — ساخته‌شده برای ایران: یک جلسهٔ هفتگی، از هر صنعت فقط یک عضو در هر فصل. وقتی صندلی شما پر شود، رقیبتان نمی‌تواند دنبال شما بیاید.</p>
<div class="hero-cta reveal">
<a class="btn btn-primary" href="find-a-chapter.html" data-en="Find your chapter →">فصل خود را پیدا کنید ←</a>
<a class="btn btn-ghost" href="start-a-chapter.html" data-en="Start a chapter in your city">فصل شهر خود را راه بیندازید</a>
</div>
</div></header>

<section><div class="container center">
<span class="eyebrow reveal" data-en="HOW CHAPTERS WORK">فصل‌ها چطور کار می‌کنند</span>
<h2 class="sec-title reveal" data-en-html="A <span class='grad-txt'>60-minute</span> weekly ritual">آیین هفتگی <span class="grad-txt">۶۰ دقیقه‌ای</span></h2>
<div class="grid g4" style="text-align:start;margin-top:30px">
<div class="card reveal"><div class="ic">🪑</div><h3 data-en="Exclusive seats">صندلی انحصاری صنعت</h3><p data-en="One member per industry per chapter — your seat is protected the moment you join.">از هر صنعت فقط یک عضو در هر فصل — صندلی شما لحظه‌ای که عضو شوید محفوظ است.</p></div>
<div class="card reveal"><div class="ic">🚦</div><h3 data-en="Weekly need lights">نور نیاز هفتگی</h3><p data-en="Green: I'm searching. Yellow: I need a resource. Red: sensitive topic, 1-on-1 only.">سبز: دنبال چیزی هستم. زرد: منبع لازم دارم. قرمز: موضوع حساس است، فقط گفتگوی دو‌نفره.</p></div>
<div class="card reveal"><div class="ic">🕺</div><h3 data-en="Structured 1-2-1s">گفتگوهای ساختارمند ۱-۲-۱</h3><p data-en="Every week, two members meet outside the chapter with a GAINS dance card.">هر هفته، دو عضو بیرون از فصل با کارت GAINS همدیگر را عمیق می‌شناسند.</p></div>
<div class="card reveal"><div class="ic">📈</div><h3 data-en="Tracked referrals">ارجاع‌های ردیابی‌شده</h3><p data-en="Every introduction is logged and followed by the 4-touch cycle until a real outcome.">هر معرفی ثبت می‌شود و چرخهٔ پیگیری ۴ تماس تا نتیجهٔ واقعی ادامه دارد.</p></div>
</div>
</div></section>

<section class="alt"><div class="container center">
<span class="eyebrow reveal" data-en="PILOT CHAPTER MAP">نقشهٔ فصل‌های پایلوت</span>
<h2 class="sec-title reveal" data-en-html="Where we start — <span class='grad-txt'>and who fills the seats</span>">از کجا شروع می‌کنیم — و <span class="grad-txt">چه کسی صندلی‌ها را پر می‌کند</span></h2>
<p class="sec-sub reveal" data-en="Draft pilot map — seats are filled on first-qualified, first-seated. Industry examples show how exclusivity works; your industry may still be open.">نقشهٔ پیش‌نویس پایلوت — صندلی‌ها به ترتیبِ اولویتِ تأیید پر می‌شوند. صنایع نمونه فقط نشان‌دهندهٔ منطق انحصار است؛ ممکن است صنعت شما هنوز آزاد باشد.</p>
<div class="tbl-wrap reveal" style="text-align:start;margin-top:34px">
<table>
<tr><th data-en="Chapter">فصل</th><th data-en="City">شهر</th><th data-en="Meets">جلسه</th><th data-en="Seats">صندلی</th><th data-en="Sample industries (illustrative)">صنایع نمونه (تصویری)</th></tr>
<tr><td><b data-en="Qazvin Chapter (Founding City) ★">فصل قزوین — شهر بنیان‌گذار ★</b></td><td data-en="Qazvin">قزوین</td><td data-en="Saturdays · 60 min">شنبه‌ها · ۶۰ دقیقه</td><td data-en="20 founding seats">۲۰ صندلی مؤسس</td><td data-en="Marketing taken · Legal/Insurance open">مارکتینگ: پر · حقوقی و بیمه: آزاد</td></tr>
<tr><td><b data-en="Toos Chapter">فصل توس</b></td><td data-en="Mashhad">مشهد</td><td data-en="Mondays · online pilot">دوشنبه‌ها · پایلوت آنلاین</td><td data-en="16 founding seats">۱۶ صندلی مؤسس</td><td data-en="Saffron export open">زعفران و صادرات: آزاد</td></tr>
<tr><td><b data-en="Ark Chapter">فصل ارک</b></td><td data-en="Tabriz">تبریز</td><td data-en="Mondays · online pilot">دوشنبه‌ها · پایلوت آنلاین</td><td data-en="16 founding seats">۱۶ صندلی مؤسس</td><td data-en="Machinery open">صنایع ماشینی: آزاد</td></tr>
<tr><td><b data-en="Alborz Chapter">فصل البرز</b></td><td data-en="Alborz">البرز</td><td data-en="Tuesdays · online pilot">سه‌شنبه‌ها · پایلوت آنلاین</td><td data-en="16 founding seats">۱۶ صندلی مؤسس</td><td data-en="Logistics open">لجستیک: آزاد</td></tr>
<tr><td><b data-en="Sabet-Ghadam Chapter">فصل ثابت‌قدم</b></td><td data-en="Tehran">تهران</td><td data-en="Tuesdays · 60 min">سه‌شنبه‌ها · ۶۰ دقیقه</td><td data-en="20 founding seats">۲۰ صندلی مؤسس</td><td data-en="Marketing taken · Legal open">مارکتینگ: پر · حقوقی: آزاد</td></tr>
<tr><td><b data-en="Ham-Masir Chapter">فصل هم‌مسیر</b></td><td data-en="Tehran (online-first)">تهران (اول آنلاین)</td><td data-en="Thursdays · 60 min">پنج‌شنبه‌ها · ۶۰ دقیقه</td><td data-en="20 founding seats">۲۰ صندلی مؤسس</td><td data-en="IT taken · Logistics open">فناوری اطلاعات: پر · لجستیک: آزاد</td></tr>
<tr><td><b data-en="Beh-Saz Chapter">فصل به‌ساز</b></td><td data-en="Isfahan">اصفهان</td><td data-en="Online pilot">پایلوت آنلاین</td><td data-en="16 founding seats">۱۶ صندلی مؤسس</td><td data-en="Manufacturing open">تولید: آزاد</td></tr>
<tr><td><b data-en="Pars-Tejarat Chapter">فصل پارس‌تجارت</b></td><td data-en="Shiraz">شیراز</td><td data-en="Online pilot">پایلوت آنلاین</td><td data-en="16 founding seats">۱۶ صندلی مؤسس</td><td data-en="Distribution open">توزیع: آزاد</td></tr>
</table>
</div>
<p class="reveal" style="color:var(--dim);font-size:.8rem;margin-top:10px" data-en="This is the published draft plan, not a claim of current operation — real seat status is updated weekly.">این برنامهٔ پیش‌نویسِ منتشرشده است، نه ادعای فعالیت جاری — وضعیت واقعی صندلی‌ها هر هفته به‌روز می‌شود.</p>
</div></section>

<section id="start"><div class="container">
<div class="grid g2" style="align-items:center">
<div>
<span class="eyebrow reveal" data-en="START A CHAPTER">راه‌اندازی فصل</span>
<h2 class="sec-title reveal" data-en-html="Lead the chapter of <span class='grad-txt'>your city</span>">رهبری فصل <span class="grad-txt">شهر خودتان</span> را بپذیرید</h2>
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
<a class="btn btn-primary" href="start-a-chapter.html" style="margin-top:16px" data-en="Four steps in detail →">چهار گام به تفصیل ←</a>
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

ACADEMY_BODY = f'''<style>
.vid-grid{{display:grid;grid-template-columns:repeat(auto-fill,minmax(240px,1fr));gap:14px;margin-top:30px;text-align:start}}
.vid-card{{background:var(--surface);border:1px solid var(--line);border-radius:14px;overflow:hidden;transition:.25s;display:block}}
.vid-card:hover{{transform:translateY(-4px);border-color:#2DD4A8;box-shadow:0 14px 34px rgba(0,0,0,.3)}}
.vc-thumb{{position:relative;aspect-ratio:16/9;overflow:hidden}}
.vc-thumb img{{width:100%;height:100%;object-fit:cover;display:block}}
.vc-play{{position:absolute;inset:0;display:flex;align-items:center;justify-content:center;font-size:1.6rem;color:#fff;background:rgba(4,10,18,.35);opacity:0;transition:.2s}}
.vid-card:hover .vc-play{{{{opacity:1}}}}
.vid-card b{{{{display:block;padding:12px 14px 4px;font-size:.86rem;line-height:1.7;color:var(--txt)}}}}
.vid-card small{{{{display:block;padding:0 14px 12px;font-size:.7rem;color:var(--muted);line-height:1.7}}}}
</style>


<header class="page-head"><div class="container">
<span class="kicker reveal" data-en="HAMAFZA ACADEMY">آکادمی هم‌افزا</span>
<h1 class="reveal" data-en-html="Networking is a <span class='grad-txt'>learnable skill</span>">شبکه‌سازی یک مهارت <span class="grad-txt">قابل‌یادگیری</span> است</h1>
<p class="hero-sub reveal" data-en="Structured education multiplies referrals — HamAfza Academy brings that learning path to Iran.">آموزش ساختارمند، ارجاع‌ها را چند برابر می‌کند — آکادمی هم‌افزا همین مسیر یادگیری را برای ایران می‌سازد.</p>
<div class="hero-cta reveal">
<a class="btn btn-primary" href="join.html" data-en="Unlock the academy →">ورود به آکادمی ←</a>
<a class="btn btn-ghost" href="knowledge.html" data-en="Read this week's article">مقالهٔ این هفته</a>
</div>
</div></header>

<section><div class="container center">
<span class="eyebrow reveal" data-en="THE LEARNING PATH">مسیر یادگیری</span>
<h2 class="sec-title reveal" data-en-html="From <span class='grad-txt'>guest</span> to Master Connector">از <span class="grad-txt">مهمان</span> تا اتصال‌گر ارشد</h2>
<div class="grid g4" style="text-align:start;margin-top:30px">
<div class="card reveal"><div class="ic">🥉</div><h3 data-en="Level 1 · Visitor">سطح ۱ · مهمان</h3><p data-en="Join two meetings as a verified guest, learn the 60-minute agenda and the GAINS method.">دو جلسه به‌عنوان مهمان تأییدشده؛ دستور جلسهٔ ۶۰ دقیقه‌ای و روش GAINS را یاد می‌گیرید.</p></div>
<div class="card reveal"><div class="ic">🥈</div><h3 data-en="Level 2 · Member">سطح ۲ · عضو</h3><p data-en="Complete your GAINS profile, run your first need light and first structured 1-2-1.">پروفایل GAINS کامل، اولین نور نیاز و اولین گفتگوی ساختارمند ۱-۲-۱.</p></div>
<div class="card reveal"><div class="ic">🥇</div><h3 data-en="Level 3 · Referral Pro">سطح ۳ · حرفه‌ای ارجاع</h3><p data-en="Give 10 tracked referrals, master the 4-touch follow-up cycle and the follow-up CRM.">۱۰ ارجاع ردیابی‌شده بدهید؛ چرخهٔ ۴ تماس و CRM پیگیری را مسلط شوید.</p></div>
<div class="card reveal"><div class="ic">🏆</div><h3 data-en="Level 4 · Master Connector">سطح ۴ · اتصال‌گر ارشد</h3><p data-en="Lead a 1-2-1 program or a chapter committee — the highest member rank, earned not bought.">رهبری برنامهٔ ۱-۲-۱ یا کمیتهٔ فصل — بالاترین رتبهٔ عضویت که با عمل به دست می‌آید، نه با پول.</p></div>
</div>
</div></section>

<section class="alt"><div class="container center">
<span class="eyebrow reveal" data-en="FORMATS">قالب‌های آموزش</span>
<h2 class="sec-title reveal" data-en-html="Four formats, <span class='grad-txt'>one weekly rhythm</span>">چهار قالب، <span class="grad-txt">یک ریتم هفتگی</span></h2>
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

<section class="alt"><div class="container center">
<span class="eyebrow reveal" data-en="VIDEO LIBRARY — FROM THE GLOBAL HQ CHANNEL">ویدئوتک — از کانال رسمی دفتر مرکزی جهانی شبکه‌سازی</span>
<h2 class="sec-title reveal" data-en-html="Learn from <span class='grad-txt'>real member stories</span>">از <span class="grad-txt">داستان‌های واقعی اعضا</span> بیاموزید</h2>
<p class="sec-sub reveal" data-en="Ten selected videos from the official global networking channel — click each card to watch on YouTube; subtitles: CC → auto-translate → Persian.">۱۰ ویدئوی منتخب از کانال رسمی جهانی — روی هر کارت کلیک کنید تا در یوتیوب باز شود؛ برای زیرنویس فارسی: دکمهٔ CC ← مترجم خودکار ← فارسی.</p>
<div class="vid-grid">
<a class="vid-card reveal" href="https://www.youtube.com/watch?v=0fw6HlwdTUg" target="_blank" rel="noopener">
<div class="vc-thumb"><img src="https://i.ytimg.com/vi/0fw6HlwdTUg/maxresdefault.jpg" onerror="this.onerror=null;this.src='https://i.ytimg.com/vi/0fw6HlwdTUg/hqdefault.jpg'" alt="چطور یک ارجاع به قرارداد ۱٫۵ میلیون دلاری تبدیل شد — داستان Hydro Pools" loading="lazy"><span class="vc-play">▶</span></div>
<b data-en="How One BNI Referral Turned Into $1.5 Million | Hydro Pools and Pavers">چطور یک ارجاع به قرارداد ۱٫۵ میلیون دلاری تبدیل شد — داستان Hydro Pools</b>
<small data-en="Watch on YouTube — subtitles: CC → auto-translate → Persian">تماشا در یوتیوب — زیرنویس: دکمهٔ CC ← مترجم خودکار ← فارسی</small>
</a>
<a class="vid-card reveal" href="https://www.youtube.com/watch?v=SpogHCX3Ly4" target="_blank" rel="noopener">
<div class="vc-thumb"><img src="https://i.ytimg.com/vi/SpogHCX3Ly4/maxresdefault.jpg" onerror="this.onerror=null;this.src='https://i.ytimg.com/vi/SpogHCX3Ly4/hqdefault.jpg'" alt="بهترین اتفاق کسب‌وکارم — داستان دانکن وبستر" loading="lazy"><span class="vc-play">▶</span></div>
<b data-en="By Far the Best Thing I've Ever Done: Duncan Webster's Story | BNI Franchise Stories">بهترین اتفاق کسب‌وکارم — داستان دانکن وبستر</b>
<small data-en="Watch on YouTube — subtitles: CC → auto-translate → Persian">تماشا در یوتیوب — زیرنویس: دکمهٔ CC ← مترجم خودکار ← فارسی</small>
</a>
<a class="vid-card reveal" href="https://www.youtube.com/watch?v=ywzrK7bFz6w" target="_blank" rel="noopener">
<div class="vc-thumb"><img src="https://i.ytimg.com/vi/ywzrK7bFz6w/maxresdefault.jpg" onerror="this.onerror=null;this.src='https://i.ytimg.com/vi/ywzrK7bFz6w/hqdefault.jpg'" alt="اول بده، بعد بگیر — داستان اد ویلسون" loading="lazy"><span class="vc-play">▶</span></div>
<b data-en="Show Up to Give: Ed Wilson's Story | BNI Franchise Stories">اول بده، بعد بگیر — داستان اد ویلسون</b>
<small data-en="Watch on YouTube — subtitles: CC → auto-translate → Persian">تماشا در یوتیوب — زیرنویس: دکمهٔ CC ← مترجم خودکار ← فارسی</small>
</a>
<a class="vid-card reveal" href="https://www.youtube.com/watch?v=tASBou947i0" target="_blank" rel="noopener">
<div class="vc-thumb"><img src="https://i.ytimg.com/vi/tASBou947i0/maxresdefault.jpg" onerror="this.onerror=null;this.src='https://i.ytimg.com/vi/tASBou947i0/hqdefault.jpg'" alt="چون یک ارجاع می‌تواند همه‌چیز را عوض کند" loading="lazy"><span class="vc-play">▶</span></div>
<b data-en="Because One Referral Can Change Everything">چون یک ارجاع می‌تواند همه‌چیز را عوض کند</b>
<small data-en="Watch on YouTube — subtitles: CC → auto-translate → Persian">تماشا در یوتیوب — زیرنویس: دکمهٔ CC ← مترجم خودکار ← فارسی</small>
</a>
<a class="vid-card reveal" href="https://www.youtube.com/watch?v=p-LVEtlFH04" target="_blank" rel="noopener">
<div class="vc-thumb"><img src="https://i.ytimg.com/vi/p-LVEtlFH04/maxresdefault.jpg" onerror="this.onerror=null;this.src='https://i.ytimg.com/vi/p-LVEtlFH04/hqdefault.jpg'" alt="داستان رندی — مسابقهٔ ویدئویی شبکه‌سازان" loading="lazy"><span class="vc-play">▶</span></div>
<b data-en="Top 3: BNI Accelerate Video Contest: Randy's Story">داستان رندی — مسابقهٔ ویدئویی شبکه‌سازان</b>
<small data-en="Watch on YouTube — subtitles: CC → auto-translate → Persian">تماشا در یوتیوب — زیرنویس: دکمهٔ CC ← مترجم خودکار ← فارسی</small>
</a>
<a class="vid-card reveal" href="https://www.youtube.com/watch?v=-RoJ4vHByaA" target="_blank" rel="noopener">
<div class="vc-thumb"><img src="https://i.ytimg.com/vi/-RoJ4vHByaA/maxresdefault.jpg" onerror="this.onerror=null;this.src='https://i.ytimg.com/vi/-RoJ4vHByaA/hqdefault.jpg'" alt="داستان اریک — مسابقهٔ ویدئویی شبکه‌سازان" loading="lazy"><span class="vc-play">▶</span></div>
<b data-en="Top 3: BNI Accelerate Video Contest: Eric's Story">داستان اریک — مسابقهٔ ویدئویی شبکه‌سازان</b>
<small data-en="Watch on YouTube — subtitles: CC → auto-translate → Persian">تماشا در یوتیوب — زیرنویس: دکمهٔ CC ← مترجم خودکار ← فارسی</small>
</a>
<a class="vid-card reveal" href="https://www.youtube.com/watch?v=HtO_ed6PvI8" target="_blank" rel="noopener">
<div class="vc-thumb"><img src="https://i.ytimg.com/vi/HtO_ed6PvI8/maxresdefault.jpg" onerror="this.onerror=null;this.src='https://i.ytimg.com/vi/HtO_ed6PvI8/hqdefault.jpg'" alt="داستان فرد — مسابقهٔ ویدئویی شبکه‌سازان" loading="lazy"><span class="vc-play">▶</span></div>
<b data-en="Top 3: BNI Accelerate Video Contest: Fred's Story">داستان فرد — مسابقهٔ ویدئویی شبکه‌سازان</b>
<small data-en="Watch on YouTube — subtitles: CC → auto-translate → Persian">تماشا در یوتیوب — زیرنویس: دکمهٔ CC ← مترجم خودکار ← فارسی</small>
</a>
<a class="vid-card reveal" href="https://www.youtube.com/watch?v=l9Onxm5WaSc" target="_blank" rel="noopener">
<div class="vc-thumb"><img src="https://i.ytimg.com/vi/l9Onxm5WaSc/maxresdefault.jpg" onerror="this.onerror=null;this.src='https://i.ytimg.com/vi/l9Onxm5WaSc/hqdefault.jpg'" alt="ریکاپ کنوانسیون جهانی ۲۰۲۶ — موناکو" loading="lazy"><span class="vc-play">▶</span></div>
<b data-en="BNI Global Convention 2026 Recap | Monaco">ریکاپ کنوانسیون جهانی ۲۰۲۶ — موناکو</b>
<small data-en="Watch on YouTube — subtitles: CC → auto-translate → Persian">تماشا در یوتیوب — زیرنویس: دکمهٔ CC ← مترجم خودکار ← فارسی</small>
</a>
<a class="vid-card reveal" href="https://www.youtube.com/watch?v=TlOT1vNzROY" target="_blank" rel="noopener">
<div class="vc-thumb"><img src="https://i.ytimg.com/vi/TlOT1vNzROY/maxresdefault.jpg" onerror="this.onerror=null;this.src='https://i.ytimg.com/vi/TlOT1vNzROY/hqdefault.jpg'" alt="مقصد کنوانسیون جهانی ۲۰۲۸ اعلام شد" loading="lazy"><span class="vc-play">▶</span></div>
<b data-en="The Secret Is Out: 2028 BNI Global Convention Destination Revealed">مقصد کنوانسیون جهانی ۲۰۲۸ اعلام شد</b>
<small data-en="Watch on YouTube — subtitles: CC → auto-translate → Persian">تماشا در یوتیوب — زیرنویس: دکمهٔ CC ← مترجم خودکار ← فارسی</small>
</a>
<a class="vid-card reveal" href="https://www.youtube.com/watch?v=EUuWdA_8G5c" target="_blank" rel="noopener">
<div class="vc-thumb"><img src="https://i.ytimg.com/vi/EUuWdA_8G5c/hqdefault.jpg" alt="هایلایت‌های کنفرانس ملی اندونزی ۲۰۲۶" loading="lazy"><span class="vc-play">▶</span></div>
<b data-en="Highlights from the BNI Indonesia National Conference 2026 | Jakarta, Indonesia">هایلایت‌های کنفرانس ملی اندونزی ۲۰۲۶</b>
<small data-en="Watch on YouTube — subtitles: CC → auto-translate → Persian">تماشا در یوتیوب — زیرنویس: دکمهٔ CC ← مترجم خودکار ← فارسی</small>
</a>
</div>
<div class="reveal" style="margin-top:22px"><a class="btn btn-ghost" href="https://youtube.com/@bniofficialchannelglobalhq" target="_blank" rel="noopener" data-en="📺 Browse the full YouTube channel →">📺 مرور کامل کانال یوتیوب ←</a></div>
</div></section>

<section><div class="container">
<div class="cta-box reveal">
<h2 class="sec-title" data-en-html="Your network is your <span class='grad-txt'>net worth</span> — train it">شبکهٔ شما، <span class="grad-txt">ارزش خالص</span> شماست — تمرینش کنید</h2>
<a class="btn btn-primary" href="join.html" data-en="Join HamAfza">عضویت در هم‌افزا</a>
</div>
</div>
</section>
'''

GUIDE_BODY = '''
<style>
/* ---- v2.9 guide ---- */
.gains-grid{display:grid;grid-template-columns:repeat(5,1fr);gap:10px;margin:26px 0 6px}
@media(max-width:960px){.gains-grid{grid-template-columns:repeat(3,1fr)}}
@media(max-width:560px){.gains-grid{grid-template-columns:1fr 1fr}}
.gains{background:var(--surface);border:1.6px solid var(--line);border-radius:14px;padding:16px 13px;text-align:center;position:relative;overflow:hidden;transition:.25s}
.gains:hover{transform:translateY(-4px);border-color:#2DD4A8;box-shadow:0 14px 34px rgba(0,0,0,.3)}
.gains .gi{font-size:1.5rem}
.gains b{display:block;margin:8px 0 3px;font-size:.92rem}
.gains small{color:var(--muted);font-size:.72rem;line-height:1.7;display:block}
.lights{display:grid;grid-template-columns:repeat(3,1fr);gap:12px;margin:24px 0 6px}
@media(max-width:760px){.lights{grid-template-columns:1fr}}
.light-card{border-radius:16px;padding:18px;border:1.6px solid var(--line);background:var(--surface);position:relative;overflow:hidden}
.light-card .dot{width:34px;height:34px;border-radius:50%;display:flex;align-items:center;justify-content:center;font-weight:900;color:#fff;margin-bottom:10px}
.light-card h4{font-size:.95rem;font-weight:800;margin-bottom:6px}
.light-card p{color:var(--muted);font-size:.82rem;line-height:1.8}
.lc-r .dot{background:#E5626E}.lc-y .dot{background:#F6B352}.lc-g .dot{background:#2DD4A8}
.lc-r{border-inline-start:4px solid #E5626E}.lc-y{border-inline-start:4px solid #F6B352}.lc-g{border-inline-start:4px solid #2DD4A8}
.tl{position:relative;margin:26px 0;padding-inline-start:34px}
.tl::before{content:"";position:absolute;inset-inline-start:12px;top:8px;bottom:8px;width:3px;background:linear-gradient(180deg,#2DD4A8,#4FA8F8,#8B7CF8,#F6B352);border-radius:3px}
.tl-item{position:relative;padding:10px 0 22px}
.tl-item::before{content:"";position:absolute;inset-inline-start:-29px;top:16px;width:15px;height:15px;border-radius:50%;background:var(--surface2);border:3.5px solid #2DD4A8;box-shadow:0 0 0 4px color-mix(in srgb,#2DD4A8 12%,transparent)}
.tl-item b{font-size:.95rem}
.tl-item p{color:var(--muted);font-size:.86rem;line-height:1.9;margin-top:5px}
.tl-day{display:inline-block;background:color-mix(in srgb,#2DD4A8 16%,var(--surface2));color:var(--txt);border-radius:999px;padding:3px 12px;font-size:.74rem;font-weight:800;margin-bottom:7px}
.mist{display:grid;gap:10px;margin:24px 0;counter-reset:mist}
.mist-item{display:flex;gap:14px;background:var(--surface);border:1px solid var(--line);border-radius:14px;padding:15px 18px;align-items:flex-start}
.mist-item::before{counter-increment:mist;content:counter(mist,decimal);font-weight:900;font-size:1.25rem;color:#E5626E;opacity:.85;flex:none;width:34px;height:34px;background:color-mix(in srgb,#E5626E 13%,var(--surface2));border-radius:10px;display:flex;align-items:center;justify-content:center}
.mist-item div b{font-size:.92rem}
.mist-item div p{color:var(--muted);font-size:.82rem;line-height:1.8;margin-top:4px}
.agenda{display:grid;grid-template-columns:repeat(6,1fr);gap:8px;margin:24px 0}
@media(max-width:900px){.agenda{grid-template-columns:repeat(3,1fr)}}
@media(max-width:540px){.agenda{grid-template-columns:repeat(2,1fr)}}
.ag-step{background:var(--surface);border:1px solid var(--line);border-radius:12px;padding:12px 10px;text-align:center;position:relative}
.ag-step b{display:block;font-size:1.05rem;color:#2DD4A8}
.ag-step span{font-size:.74rem;color:var(--muted);line-height:1.6;display:block;margin-top:4px}
</style>

<header class="page-head hero-full" style="background-image:url('/assets/img/guide-hero.jpg')"><div class="container">
<span class="kicker reveal" data-en="THE COMPLETE GUIDE — 2026">راهنمای کامل — ۱۴۰۵</span>
<h1 class="reveal" data-en-html="B2B Networking in Iran: <span class='grad-txt'>the complete practical guide</span>">شبکه‌سازی B2B در ایران: <span class="grad-txt">راهنمای کامل و عملی</span></h1>
<p class="hero-sub reveal" data-en="Everything a founder, sales manager or freelancer needs: why referrals beat cold outreach, the GAINS method, the 60-minute 1-2-1, need lights, the 4-touch follow-up cycle, seven deadly mistakes — and a checklist you can run this week.">هر آنچه یک بنیان‌گذار، مدیر فروش یا فریلنسر لازم دارد: چرا ارجاع از سرد تماس قوی‌تر است، روش GAINS، گفتگوی ۶۰ دقیقه‌ای، چراغ‌های فرصت، چرخهٔ پیگیری ۴ تماس، هفت اشتباه مرگبار — و چک‌لیستی برای همین هفته.</p>
<div class="hero-cta reveal"><a class="btn btn-primary" href="#g-guide" data-en="Start from the beginning →">از ابتدا شروع کنید ←</a><a class="btn btn-ghost" href="#g-checklist" data-en="I know the theory — checklist please">نظریه را بلدم — چک‌لیست بده</a></div>
</div></header>

<section id="g-guide"><div class="container" style="max-width:900px">
<span class="eyebrow reveal" data-en="01 · WHY REFERRALS WIN">۰۱ · چرا ارجاع برنده است</span>
<h2 class="sec-title reveal" data-en-html="Warm introductions close <span class='grad-txt'>many times more deals</span>">معرفی گرم، <span class="grad-txt">چندین برابر</span> قرارداد می‌بندد</h2>
<p class="reveal" style="color:var(--muted);text-align:justify" data-en="Across networking ecosystems worldwide, a large share of B2B business flows through referrals — the largest global referral networks reported 17.8M referrals and $26.7B of member-generated business in recent years. In Iran the pattern is even stronger: buyers trust a shared acquaintance far more than an ad or a cold DM. The problem was never the value of referrals — it was that nobody systematized them for the Iranian market.">در اکوسیستم‌های شبکه‌سازی جهان، سهم بزرگی از کسب‌وکار B2B از مسیر ارجاع جریان می‌یابد — بزرگ‌ترین شبکه‌های ارجاع جهان در سال‌های اخیر ۱۷٫۸ میلیون ارجاع و ۲۶٫۷ میلیارد دلار کسب‌وکار اعضا را گزارش کرده‌اند. در ایران این الگو قوی‌تر است: خریدار به یک آشنای مشترک خیلی بیشتر از تبلیغ یا دایرکت سرد اعتماد می‌کند. مشکل هرگز ارزش ارجاع نبود — مشکل این بود که کسی آن را برای بازار ایران نظام‌مند نکرده بود.</p>
<div class="stats reveal" style="margin-top:22px">
<div class="stat"><b>۹۲٪</b><span data-en="Trust a friend's recommendation over any ad">اعتماد به توصیهٔ آشنا، بیش از هر تبلیغ</span></div>
<div class="stat"><b>۸۴٪</b><span data-en="B2B purchases start with a referral">خریدهای B2B با ارجاع شروع می‌شود</span></div>
<div class="stat"><b>+۱۶٪</b><span data-en="Lifetime value of a referred customer">ارزش عمر مشتریِ معرفی‌شده</span></div>
</div>

<span class="eyebrow reveal" data-en="02 · TOOL COMPARISON" style="display:block;margin-top:44px">۰۲ · مقایسهٔ ابزارها</span>
<h2 class="sec-title reveal" data-en-html="Telegram, LinkedIn, events — <span class='grad-txt'>or a real organization?</span>">تلگرام، لینکدین، رویداد — <span class="grad-txt">یا یک سازمان واقعی؟</span></h2>
<div class="tbl-wrap reveal" style="text-align:start;margin-top:30px">
<table>
<tr><th data-en="Channel">کانال</th><th data-en="Reach">دسترسی</th><th data-en="Trust">اعتماد</th><th data-en="Follow-up">پیگیری</th><th data-en="Best use">بهترین کاربرد</th></tr>
<tr><td data-en="Telegram groups">گروه‌های تلگرامی</td><td class="yes">✓✓</td><td class="no">✗</td><td class="no">✗</td><td data-en="Broadcasting, quick answers">اطلاع‌رسانی، پاسخ سریع</td></tr>
<tr><td data-en="LinkedIn">لینکدین</td><td class="yes">✓</td><td class="yes">✓</td><td class="no">✗</td><td data-en="Personal brand, credibility">برند شخصی، اعتبار</td></tr>
<tr><td data-en="One-off events">رویدادهای یک‌باره</td><td class="yes">✓</td><td class="yes">✓✓</td><td class="no">✗</td><td data-en="First contact">تماس اول</td></tr>
<tr><td><b data-en="HamAfza">هم‌افزا</b></td><td class="yes">✓✓</td><td class="yes">✓✓✓</td><td class="yes">✓✓✓</td><td data-en="Weekly referral engine">موتور هفتگی ارجاع</td></tr>
</table>
</div>
<p class="reveal" style="color:var(--muted);font-size:.88rem;margin-top:14px" data-en="Rule of thumb: use all of them — but never rely on a channel you do not own a rhythm inside. Telegram and LinkedIn are meeting places; a chapter is a system.">قاعده: از همه استفاده کنید — اما هیچ‌وقت روی کانالی که «ریتم» داخلش ندارید حساب باز نکنید. تلگرام و لینکدین «محل ملاقات‌اند»؛ فصل، «سیستم» است.</p>

<span class="eyebrow reveal" data-en="03 · THE GAINS METHOD" style="display:block;margin-top:44px">۰۳ · روش GAINS</span>
<h2 class="sec-title reveal" data-en-html="A profile that lets <span class='grad-txt'>others sell for you</span>">پروفایلی که به <span class="grad-txt">دیگران اجازهٔ فروش از طرف شما</span> می‌دهد</h2>
<p class="reveal" style="color:var(--muted);text-align:justify" data-en="GAINS = Goals, Accomplishments, Interests, Networks, Skills. A member with a complete one-page GAINS can be represented accurately by every other member — that is the difference between a business card and a referral engine. Fill the five fields below for yourself; this is the same profile the HamAfza matching engine runs on.">GAINS = اهداف، دستاوردها، علایق، شبکه‌ها، مهارت‌ها. عضوی با پروفایل GAINS کاملِ یک‌صفحه‌ای را می‌توان دقیقاً توسط هر عضو دیگری معرفی کرد — این همان تفاوتِ کارت ویزیت با موتور ارجاع است. پنج فیلد زیر را برای خودتان پر کنید؛ همین پروفایل، ورودی موتور تطبیق هم‌افزا هم هست.</p>
<div class="gains-grid reveal">
<div class="gains"><span class="gi">🎯</span><b data-en="Goals">اهداف</b><small data-en="Numeric: “2 distributors in Isfahan by Mehr”">عددی: «۲ توزیع‌کننده در اصفهان تا مهر»</small></div>
<div class="gains"><span class="gi">🏆</span><b data-en="Accomplishments">دستاوردها</b><small data-en="Recent wins others can quote">بردهای اخیری که دیگران می‌توانند نقل کنند</small></div>
<div class="gains"><span class="gi">💡</span><b data-en="Interests">علایق</b><small data-en="Human glue: what you enjoy talking about">چسب انسانی: از گفتن دربارهٔ چه چیزی لذت می‌برید</small></div>
<div class="gains"><span class="gi">🕸️</span><b data-en="Networks">شبکه‌ها</b><small data-en="Associations, chambers, alumni, groups">انجمن‌ها، اتاق بازرگانی، دانشگاه، گروه‌ها</small></div>
<div class="gains"><span class="gi">🧰</span><b data-en="Skills">مهارت‌ها</b><small data-en="What you can teach or give the chapter">چه چیزی می‌توانید به فصل آموزش یا هدیه بدهید</small></div>
</div>

<span class="eyebrow reveal" data-en="04 · THE 60-MINUTE 1-2-1" style="display:block;margin-top:44px">۰۴ · گفتگوی تک‌به‌تک ۶۰ دقیقه‌ای</span>
<h2 class="sec-title reveal" data-en-html="The exact split that turns a coffee <span class='grad-txt'>into a pipeline</span>">همین تقسیم دقیق است که یک قهوه را <span class="grad-txt">به خط تولید تبدیل می‌کند</span></h2>
<div class="agenda reveal">
<div class="ag-step"><b>۵′</b><span data-en="Warm-up — human first">گرم‌کردن — اول آدم</span></div>
<div class="ag-step"><b>۱۰′</b><span data-en="Your goals + needs, numeric">اهداف و نیازهای شما، عددی</span></div>
<div class="ag-step"><b>۱۰′</b><span data-en="Their goals + needs, numeric">اهداف و نیازهای او، عددی</span></div>
<div class="ag-step"><b>۱۰′</b><span data-en="GAINS exchange — fill both profiles">تبادل GAINS — پرکردن هر دو پروفایل</span></div>
<div class="ag-step"><b>۱۰′</b><span data-en="Give-get map: “who can I introduce you to?”">نقشهٔ بده‌بگیر: «چه کسی را به تو معرفی کنم؟»</span></div>
<div class="ag-step"><b>۵′</b><span data-en="Close: one commitment + calendar">جمع‌بندی: یک تعهد + تقویم</span></div>
</div>
<p class="reveal" style="color:var(--muted);font-size:.88rem" data-en="The golden rule: whoever holds the meeting asks the first numeric question. The point is not coffee — it is leaving with one documented, dated commitment for both sides.">قاعدهٔ طلایی: هر که «میزبان» جلسه است، اولین سؤال عددی را او می‌پرسد. ماجرا قهوه نیست — خروجی، یک تعهد مستند و تاریخ‌دار برای هر دو طرف است.</p>

<span class="eyebrow reveal" data-en="05 · OPPORTUNITY LIGHTS" style="display:block;margin-top:44px">۰۵ · چراغ‌های فرصت</span>
<h2 class="sec-title reveal" data-en-html="Declare your market temperature <span class='grad-txt'>every week</span>">دمای بازار خود را <span class="grad-txt">هر هفته اعلام کنید</span></h2>
<p class="reveal" style="color:var(--muted);text-align:justify" data-en="Before every weekly meeting, each member announces one color. That single habit is what kills referral misfires: nobody sends a hot lead to a member who is underwater this month, and nobody forgets a member who just opened a new market.">قبل از هر جلسهٔ هفتگی، هر عضو یک رنگ اعلام می‌کند. همین یک عادت است که «ارجاع سوخته» را از بین می‌برد: کسی سرنخ داغ را به عضوی که این ماه زیر آب است نمی‌فرستد و کسی عضوی را که تازه بازاری باز کرده فراموش نمی‌کند.</p>
<div class="lights reveal">
<div class="light-card lc-r"><span class="dot">●</span><h4 data-en="Red — not now">قرمز — فعلاً نه</h4><p data-en="Capacity is full or the market is closed. Explicitly say what you are busy with — this protects your reputation and the chapter's time.">ظرفیت پر است یا بازار بسته. بگویید مشغول چه هستید — این اعتبار شما و وقت فصل را حفظ می‌کند.</p></div>
<div class="light-card lc-y"><span class="dot">●</span><h4 data-en="Yellow — with care">زرد — با احتیاط</h4><p data-en="Open only to specific, prepared opportunities. Name the exact type of contact you accept.">فقط به فرصت‌های مشخص و آماده‌شده باز است. نوع دقیق تماسی را که می‌پذیرید اعلام کنید.</p></div>
<div class="light-card lc-g"><span class="dot">●</span><h4 data-en="Green — open to contact">سبز — آمادهٔ تماس</h4><p data-en="Hunting mode: announce exactly what you want this week — numbers make referrals precise.">حالت شکار: دقیق بگویید این هفته چه می‌خواهید — عدد، ارجاع را دقیق می‌کند.</p></div>
</div>

<span class="eyebrow reveal" data-en="06 · THE 4-TOUCH FOLLOW-UP" style="display:block;margin-top:44px">۰۶ · پیگیری ۴ تماس</span>
<h2 class="sec-title reveal" data-en-html="The cycle that turns introductions <span class='grad-txt'>into contracts</span>">چرخه‌ای که معرفی‌ها را <span class="grad-txt">به قرارداد تبدیل می‌کند</span></h2>
<div class="tl reveal">
<div class="tl-item"><span class="tl-day" data-en="Day 1">روز ۱</span><b data-en="Mutual introduction — with consent and a clear meeting goal">معرفی متقابل — با رضایت دو طرف و هدف مشخص جلسه</b><p data-en="The referrer writes a three-line bridge message: who you are, why this contact, one concrete reason to reply. Consent first — a referral without consent is debt, not capital.">معرف یک پیام سه‌خطی پل می‌نویسد: شما که هستید، چرا این تماس، یک دلیل مشخص برای پاسخ دادن. اول رضایت — ارجاعِ بدون رضایت، بدهی است نه سرمایه.</p></div>
<div class="tl-item"><span class="tl-day" data-en="Day 7">روز ۷</span><b data-en="First meeting — record the other side's real needs">جلسهٔ اول — ثبت نیازهای واقعی طرف مقابل</b><p data-en="Run the 60-minute 1-2-1 from section 04. Listen more than you talk; write the needs down as numbers while they are still warm.">همان گفتگوی ۶۰ دقیقه‌ای بخش ۰۴ را اجرا کنید. بیشتر بشنوید تا حرف بزنید؛ نیازها را همان لحظه عددی بنویسید.</p></div>
<div class="tl-item"><span class="tl-day" data-en="Day 14">روز ۱۴</span><b data-en="Concrete proposal — or a warm referral to the right third party">پیشنهاد مشخص — یا ارجاع گرم به طرف سوم مناسب</b><p data-en="Either a scoped offer or an honest “I am not the right one — but this member of my network is”. Both outcomes create trust; silence does not.">یا یک پیشنهاد با محدودهٔ مشخص، یا یک «من دقیق‌ترین نیستم — اما این عضو شبکه‌ام هست». هر دو اعتماد می‌سازند؛ سکوت نه.</p></div>
<div class="tl-item"><span class="tl-day" data-en="Day 30">روز ۳۰</span><b data-en="Close the loop — contract, partnership, or a recorded lesson">بستن حلقه — قرارداد، شراکت یا یک درس ثبت‌شده</b><p data-en="Report the outcome back to the referrer. This single message is what makes people refer you again: closed loops compound.">نتیجه را به معرّف گزارش کنید. همین یک پیام است که باعث می‌شود دوباره شما را معرفی کنند: حلقه‌های بسته، مرکب می‌شوند.</p></div>
</div>

<span class="eyebrow reveal" data-en="07 · SEVEN DEADLY MISTAKES" style="display:block;margin-top:44px">۰۷ · هفت اشتباه مرگبار</span>
<h2 class="sec-title reveal" data-en-html="What quietly kills <span class='grad-txt'>most networking careers</span>">چه چیزی بی‌سر‌و‌صدا <span class="grad-txt">اکثر شبکه‌سازی‌ها را می‌کشد</span></h2>
<div class="mist reveal">
<div class="mist-item"><div><b data-en="Selling in the first meeting">فروش در همان جلسهٔ اول</b><p data-en="A 1-2-1 is for understanding, not pitching. The deal comes in week 4, not minute 4.">تک‌به‌تک برای فهمیدن است، نه ارائه. معامله هفتهٔ چهارم اتفاق می‌افتد، نه دقیقهٔ چهارم.</p></div></div>
<div class="mist-item"><div><b data-en="Keeping your need in your head">نگه‌داشتن نیاز در ذهن</b><p data-en="If nobody can repeat your need as a number, nobody can sell for you.">اگر هیچ‌کس نتواند نیاز شما را به‌صورت عدد تکرار کند، هیچ‌کس نمی‌تواند از طرف شما بفروشد.</p></div></div>
<div class="mist-item"><div><b data-en="Collecting cards instead of conversations">جمع‌آوری کارت به‌جای گفتگو</b><p data-en="500 contacts without rhythm is noise. 20 people you meet weekly is an engine.">۵۰۰ مخاطب بدون ریتم، نویز است. ۲۰ آدمی که هر هفته می‌بینید، موتور است.</p></div></div>
<div class="mist-item"><div><b data-en="Referring without consent">ارجاع بدون رضایت</b><p data-en="Sharing someone's number without asking is how trust dies in one message.">دادن شمارهٔ کسی بدون اجازه، همان یک پیام است که اعتماد را می‌کشد.</p></div></div>
<div class="mist-item"><div><b data-en="Letting follow-up die">مرگ پیگیری</b><p data-en="80% of introductions die between day 1 and day 7 — exactly because nobody owns the touch.">۸۰٪ معرفی‌ها بین روز ۱ و ۷ می‌میرند — دقیقاً چون هیچ‌کس مالک تماس نیست.</p></div></div>
<div class="mist-item"><div><b data-en="Only taking, never giving">فقط گرفتن، هرگز دادن</b><p data-en="Givers gain is not a slogan: the members with the most referrals given are the ones with the most received.">دهندگان برندگان‌اند، شعار نیست: اعضایی که بیشترین ارجاع را داده‌اند، بیشترین را می‌گیرند.</p></div></div>
<div class="mist-item"><div><b data-en="Going where your competitor sits">رفتن جایی که رقیب شما نشسته</b><p data-en="In mixed groups you guard your words. In an industry-exclusive seat you can finally be fully honest.">در گروه‌های مخلوط حرف‌تان را نگه می‌دارید. در صندلی انحصاری صنعت، بالاخره می‌توانید کاملاً صادق باشید.</p></div></div>
</div>

<span class="eyebrow reveal" id="g-checklist" data-en="08 · THIS WEEK'S CHECKLIST" style="display:block;margin-top:44px">۰۸ · چک‌لیست همین هفته</span>
<div class="card reveal" style="text-align:start;margin-top:18px">
<ul style="list-style:none;display:grid;gap:10px;color:var(--muted);font-size:.93rem">
<li>☑ <span data-en="Write your business need as a number (range, capacity, deadline).">نیاز کسب‌وکار خود را عددی بنویسید (بازه، ظرفیت، مهلت).</span></li>
<li>☑ <span data-en="Summarize your GAINS on one page.">GAINS خود را در یک صفحه خلاصه کنید.</span></li>
<li>☑ <span data-en="Find 3 people in your network who could sell on your behalf.">۳ نفر از شبکه‌تان را پیدا کنید که از طرف شما بفروشند.</span></li>
<li>☑ <span data-en="Put 4 follow-up touches in the calendar for every upcoming introduction.">برای هر معرفیِ پیشِ‌رو، ۴ تماس پیگیری در تقویم بگذارید.</span></li>
<li>☑ <span data-en="Declare your market temperature (red / yellow / green) to your network.">دمای بازار خود (قرمز / زرد / سبز) را به شبکه اعلام کنید.</span></li>
</ul>
<a class="btn btn-primary" href="join.html" style="margin-top:18px" data-en="Or let HamAfza run this for you →">یا بگذارید هم‌افزا این را برای شما اجرا کند ←</a>
</div>

<span class="eyebrow reveal" data-en="FAQ" style="display:block;margin-top:44px">پرسش‌های پرتکرار</span>
<div class="faq reveal" style="text-align:start;margin-top:16px">
<details><summary data-en="What is B2B networking in simple words?">شبکه‌سازی B2B به زبان ساده چیست؟</summary><p data-en="Building a structured system of trusted business relationships that regularly bring you clients, partners and resources — instead of waiting for luck.">ساختن یک سیستم ساختارمند از روابط کسب‌وکاریِ قابل‌اعتماد که مرتب مشتری، شریک و منبع برایتان می‌آورد — به‌جای منتظر ماندن برای شانس.</p></details>
<details><summary data-en="Does structured networking work in Iran?">آیا شبکه‌سازی ساختارمند در ایران جواب می‌دهد؟</summary><p data-en="The referral model has been proven in 78 countries over 40 years. Iran has the culture (dowr-ha, anjoman-ha) but never had the structure — that is exactly what HamAfza builds.">مدل ارجاع طی ۴۰ سال در ۷۸ کشور اثبات شده است. ایران فرهنگش را دارد (دورها، انجمن‌ها) اما ساختارش را نداشت — هم‌افزا دقیقاً همین را می‌سازد.</p></details>
<details><summary data-en="How long until the first real result?">اولین نتیجهٔ واقعی کی می‌آید؟</summary><p data-en="Give it 90 days: the first month builds profiles and trust, the second brings first introductions, the third brings the first documented deal or partnership. Anyone promising faster is selling noise.">۹۰ روز بدهید: ماه اول ساختن پروفایل و اعتماد است، ماه دوم اولین معرفی‌ها، ماه سوم اولین قرارداد یا شراکت مستند. هر کس سریع‌تر وعده داد، نویز می‌فروشد.</p></details>
<details><summary data-en="How is HamAfza different from Telegram groups?">هم‌افزا چه فرقی با گروه‌های تلگرامی دارد؟</summary><p data-en="Verification, exclusive industry seats, weekly structured meetings, need lights, 1-2-1s and an owned follow-up cycle — everything groups don't have.">اعتبارسنجی، صندلی انحصاری صنعت، جلسات هفتگی ساختارمند، نور نیاز، گفتگوهای تک‌به‌تک و چرخهٔ پیگیری مالکیت‌دار — همهٔ چیزهایی که گروه‌ها ندارند.</p></details>
</div>

<div class="hero-cta reveal" style="margin-top:40px">
<a class="btn btn-primary" href="join.html" data-en="Apply for membership →">درخواست عضویت ←</a>
<a class="btn btn-ghost" href="why.html" data-en="🧪 Test your network first">🧪 اول شبکه‌ام را تست کن</a>
</div>
</div></section>
'''
