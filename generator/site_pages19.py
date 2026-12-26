#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""بازطراحی جامع «دربارهٔ ما» و «رشد منطقه‌ای» — حرفه‌ای، دوزبانه، با بک‌لینک داخلی و FAQ."""

ABOUT_BODY_V2 = '''
<style>
.about-tl{position:relative;margin:34px 0 8px;padding-inline-start:26px;border-inline-start:2px solid var(--line)}
.about-tl li{list-style:none;position:relative;padding:0 0 22px 0}
.about-tl li:before{content:"";position:absolute;inset-inline-start:-34px;top:6px;width:14px;height:14px;border-radius:50%;background:var(--accText);box-shadow:0 0 0 4px rgba(133,206,209,.18)}
.about-tl b{display:block;margin-bottom:4px}
.about-tl span{color:var(--muted);font-size:.92rem;line-height:1.9}
.goal-row{display:grid;grid-template-columns:110px 1fr;gap:14px;align-items:center;padding:12px 0;border-bottom:1px dashed var(--line)}
.goal-row b{font-size:1.5rem;color:var(--accText)}
.govern li{margin:0 0 10px 0;color:var(--muted);line-height:2}
.pillars .card{height:100%}
.about-quote{border:1px solid var(--line);border-inline-start:4px solid var(--accText);border-radius:14px;padding:18px 22px;color:var(--muted);line-height:2.1;font-size:.98rem;background:var(--surface)}
</style>

<header class="page-head"><div class="container">
<span class="kicker reveal" data-en="ABOUT HAMAFZA">دربارهٔ هم‌افزا</span>
<h1 class="reveal" data-en-html="Building Iran's largest <span class='grad-txt'>networking organization</span> — one introduction at a time">در حال ساختن <span class="grad-txt">بزرگ‌ترین سازمان شبکه‌سازی ایران</span> — با هر معرفی که اتفاق می‌افتد</h1>
<p class="hero-sub reveal" data-en="HamAfza (BusinessLink.ir) is a professional B2B networking organization: city chapters with exclusive industry seats, structured weekly meetings, a referral engine with real tracking, and an academy — software-first, bilingual, and measured by numbers, not slogans.">هم‌افزا (BusinessLink.ir) یک سازمان حرفه‌ای شبکه‌سازی B2B است: فصل‌های شهری با صندلی انحصاری صنعت، جلسات هفتگی ساختارمند، موتور ارجاع با ردیابی واقعی و آکادمی — نرم‌افزارمحور، دوزبانه و سنجیده با عدد، نه شعار.</p>
<div class="hero-cta reveal">
<a class="btn btn-primary" href="join.html" data-en="Join — 100 founding seats">عضویت — ۱۰۰ صندلی مؤسس</a>
<a class="btn btn-ghost" href="zero-to-hundred.html" data-en="How a chapter is built">فصل چطور ساخته می‌شود</a>
</div>
</div></header>

<section><div class="container">
<div class="grid g2">
  <div>
    <span class="eyebrow reveal" data-en="OUR STORY">داستان ما</span>
    <h2 class="sec-title reveal" data-en-html="From a pattern we saw, <span class='grad-txt'>to a system we built</span>">از الگویی که دیدیم، <span class="grad-txt">به سیستمی که ساختیم</span></h2>
    <p class="reveal" style="color:var(--muted);line-height:2.1" data-en="Iran's best B2B deals pass through introductions: nobody buys from a stranger in a cold DM; they buy from the vendor their trusted peer just praised. Global referral networks proved this engine over 40 years — 17.4 million logged referrals and $26.4 billion of member business in a single year. HamAfza took that proven engine, removed the paper and the franchise fees, and rebuilt it software-first for the Iranian market: the portal, the referral engine, the president dashboard and the academy all live on BusinessLink.ir.">بهترین معاملات B2B ایران از مسیر «معرفی» می‌گذرد: هیچ‌کس به غریبه در دایرکت سرد اعتماد نمی‌کند؛ از فروشنده‌ای می‌خرد که هم‌صنعتِ مورد اعتمادش همین حالا تعریفش را گفته. شبکه‌های ارجاع جهانی همین موتور را چهل سال اثبات کرده‌اند — ۱۷٫۴ میلیون ارجاع ثبت‌شده و ۲۶٫۴ میلیارد دلار کسب‌وکار اعضا در یک سال. هم‌افزا همان موتور اثبات‌شده را برداشت، کاغذ و هزینهٔ فرانشیز را حذف کرد و برای بازار ایران نرم‌افزارمحور بازساخت: پورتال، موتور ارجاع، داشبورد رئیس فصل و آکادمی، همه روی BusinessLink.ir زندگی می‌کنند.</p>
    <p class="reveal" style="color:var(--muted);line-height:2.1" data-en="We started in Qazvin on purpose: a mid-sized city where the pilot can be watched closely, measured honestly and corrected fast — before the model scales to twelve cities.">عمداً از قزوین شروع کردیم: شهری متوسط که پایلوتش را می‌شود از نزدیک دید، صادقانه اندازه گرفت و سریع اصلاح کرد — قبل از آنکه مدل به دوازده شهر مقیاس بگیرد.</p>
  </div>
  <div>
    <span class="eyebrow reveal" data-en="VISION &amp; MISSION">چشم‌انداز و مأموریت</span>
    <div class="card reveal" style="border-color:rgba(45,212,168,.4)">
      <h3 data-en="🎯 Vision">🎯 چشم‌انداز</h3>
      <p data-en="1,000 verified members in 12 cities — the default place where Iranian B2B deals begin.">۱٬۰۰۰ عضو اعتبارسنجی‌شده در ۱۲ شهر — مکان پیش‌فرضِ شروع معاملات B2B ایران.</p>
      <h3 style="margin-top:16px" data-en="🧭 Mission">🧭 مأموریت</h3>
      <p data-en="Turn chance-based introductions into an engineered, accountable process.">تبدیل معرفی‌های شانسی به فرایندی مهندسی‌شده و پاسخگو.</p>
      <h3 style="margin-top:16px" data-en="📐 The method">📐 روش ما</h3>
      <p data-en="Benchmark on the world's best referral playbook, run it software-first, publish the numbers either way.">الگو را از بهترین پلی‌بوک ارجاع جهان می‌گیریم، نرم‌افزارمحور اجرایش می‌کنیم و اعدادش را هر طور که شد منتشر می‌کنیم.</p>
    </div>
    <ul class="about-tl reveal" style="margin-top:26px">
      <li><b data-en="The idea — the one-seat rule">ایده — قاعدهٔ «از هر صنعت یک نفر»</b><span data-en="Why does referral die inside Telegram groups? Because three brokers compete in the same room.">چرا ارجاع در گروه‌های تلگرامی می‌میرد؟ چون سه مشاور املاک در یک اتاق با هم رقابت می‌کنند.</span></li>
      <li><b data-en="MVP — the portal and the referral engine">MVP — پورتال و موتور ارجاع</b><span data-en="Referral in 30 seconds, four-state tracking, no paper — the engine first.">ارجاع در ۳۰ ثانیه، ردیابی چهار وضعیتی، بدون کاغذ — اول موتور.</span></li>
      <li><b data-en="The founding chapter of Qazvin">فصل بنیان‌گذار قزوین</b><span data-en="Weekly meetings with the global standard agenda — the model under a real microscope.">جلسات هفتگی با دستور جلسهٔ استاندارد جهانی — مدل زیر میکروسکوپ واقعی.</span></li>
      <li><b data-en="The knowledge base">پایگاه دانش</b><span data-en="Every Saturday, Monday and Wednesday at 08:00 — a full article on referral networking.">هر شنبه، دوشنبه و چهارشنبه ساعت ۰۸:۰۰ — یک مقالهٔ کامل دربارهٔ شبکه‌سازی ارجاعی.</span></li>
      <li><b data-en="Twelve cities">دوازده شهر</b><span data-en="The pilot decides the playbook; the playbook scales.">پایلوت پلی‌بوک را تصمیم می‌گیرد؛ پلی‌بوک مقیاس می‌گیرد.</span></li>
    </ul>
  </div>
</div>

<div class="stats reveal" style="margin-top:40px">
  <div class="stat"><b data-en="100">۱۰۰</b><span data-en="Founding members — first cohort">عضو مؤسس — نسل اول</span></div>
  <div class="stat"><b data-en="60">۶۰</b><span data-en="Days to the first real contract">روز تا اولین قرارداد واقعی</span></div>
  <div class="stat"><b data-en="90">۹۰</b><span data-en="Day pilot — or the model gets revised">روز پایلوت — وگرنه مدل بازنگری می‌شود</span></div>
  <div class="stat"><b data-en="12">۱۲</b><span data-en="Target cities in year one">شهر هدف در سال اول</span></div>
</div>
</div></section>

<section class="alt"><div class="container">
<span class="eyebrow reveal" data-en="WHAT WE RUN">چه چیزی اجرا می‌کنیم</span>
<h2 class="sec-title reveal" data-en-html="Four pillars, <span class='grad-txt'>one engine</span>">چهار ستون، <span class="grad-txt">یک موتور</span></h2>
<div class="grid g4 pillars" style="margin-top:34px">
  <a class="card reveal" href="chapters.html" style="text-decoration:none"><div class="ic">🏛️</div><h3 data-en="City chapters">فصل‌های شهری</h3><p data-en="One exclusive seat per industry, weekly 60-minute meetings with a fixed global agenda.">از هر صنعت یک صندلی انحصاری، جلسهٔ هفتگی ۶۰ دقیقه‌ای با دستور جلسهٔ ثابت جهانی.</p></a>
  <a class="card reveal" href="referral.html" style="text-decoration:none"><div class="ic">⚙️</div><h3 data-en="The referral engine">موتور ارجاع</h3><p data-en="30-second qualified referral form, four-state tracking to the contract, TYFCB balance.">فرم ارجاع واجد شرایط ۳۰ ثانیه‌ای، ردیابی چهار وضعیتی تا قرارداد، تراز TYFCB.</p></a>
  <a class="card reveal" href="member.html" style="text-decoration:none"><div class="ic">🧑‍💼</div><h3 data-en="Member portal">پورتال عضو</h3><p data-en="GAINS profiles, the seven-step onboarding path, traffic lights — everything computed from real data.">پروفایل GAINS، مسیر هفت‌گام ورود، چراغ فعالیت — همه از دادهٔ واقعی.</p></a>
  <a class="card reveal" href="academy.html" style="text-decoration:none"><div class="ic">🎓</div><h3 data-en="The academy">آکادمی</h3><p data-en="A four-level path from guest to senior connector — training is part of membership.">مسیر چهار سطحی از مهمان تا اتصال‌گر ارشد — آموزش جزء عضویت است.</p></a>
</div>
</div></section>

<section><div class="container center">
<span class="eyebrow reveal" data-en="VALUES">ارزش‌ها</span>
<h2 class="sec-title reveal" data-en-html="Four rules that <span class='grad-txt'>never bend</span>">چهار قاعده‌ای که <span class="grad-txt">هرگز نمی‌شکنند</span></h2>
<div class="grid g4" style="margin-top:36px;text-align:start">
  <div class="card reveal"><div class="ic">🪑</div><h3 data-en="One seat per industry">یک صندلی برای هر صنعت</h3><p data-en="Competition stays outside; cooperation lives inside.">رقابت بیرونِ اتاق می‌ماند تا همکاری داخلش نفس بکشد.</p></div>
  <div class="card reveal"><div class="ic">🔒</div><h3 data-en="Consent before exposure">رضایت قبل از دیده‌شدن</h3><p data-en="Nothing is shared without both parties' explicit consent.">هیچ‌چیز بدون رضایت صریح هر دو طرف به اشتراک گذاشته نمی‌شود.</p></div>
  <div class="card reveal"><div class="ic">📊</div><h3 data-en="Publish the numbers">اعداد را منتشر کن</h3><p data-en="MVP in 60 days, pilot in 90 — and we report publicly either way.">MVP در ۶۰ روز، پایلوت در ۹۰ — و نتیجه را رسا گزارش می‌کنیم.</p></div>
  <div class="card reveal"><div class="ic">🤝</div><h3 data-en="Givers gain">دهندگان، برندگان‌اند</h3><p data-en="Standing is earned by referring others first.">اعتبار با «اول ارجاع دادن» ساخته می‌شود.</p></div>
</div>
</div></section>

<section class="alt"><div class="container" style="max-width:860px">
<span class="eyebrow reveal" data-en="WHY IRAN NEEDS THIS">چرا ایران این را لازم دارد</span>
<h2 class="sec-title reveal" data-en-html="The trust deficit is a <span class='grad-txt'>tax on every deal</span>">کسری اعتماد، <span class="grad-txt">مالیاتِ هر معامله</span> است</h2>
<p class="reveal" style="color:var(--muted);line-height:2.1" data-en="In a market where ad channels start at zero trust, every sale pays the trust tax: longer negotiations, discounts to compensate doubt, and deals lost to whoever the buyer already knew. Referrals invert the economics — the seller arrives pre-trusted. Nielsen's research shows 92% of consumers trust recommendations from people they know above all advertising; the Harvard Business Review study of 10,000+ bank customers measured a 16% higher lifetime value for referred customers. Our knowledge base documents these numbers weekly — in Persian, with sources.">در بازاری که کانال‌های تبلیغاتی با اعتماد صفر شروع می‌کنند، هر فروش «مالیات اعتماد» می‌پردازد: مذاکرهٔ طولانی‌تر، تخفیف برای جبران شک، و معامله‌ای که می‌رود سراغ کسی که خریدار از قبل می‌شناخت. ارجاع، این اقتصاد را برعکس می‌کند — فروشنده از قبل مورد اعتماد وارد می‌شود. پژوهش نیلسن نشان می‌دهد ۹۲٪ مصرف‌کنندگان به توصیهٔ آدم‌های آشنا بیشتر از هر تبلیغی اعتماد دارند؛ مطالعهٔ هاروارد بیزینس ریویو روی بیش از ۱۰ هزار مشتری بانکی، ۱۶٪ ارزش عمر بیشتر برای مشتری معرفی‌شده اندازه گرفت. پایگاه دانش ما همین اعداد را هر هفته فارسی و با منبع مستند می‌کند.</p>
<div class="about-quote reveal" data-en="Trust is rented in advertising and owned in referrals — we are building the ownership market.">اعتماد در تبلیغ «اجاره‌ای» است و در ارجاع «مالکیت‌دار» — ما بازارِ مالکیت را می‌سازیم.</div>
<p class="reveal" style="margin-top:16px"><a class="zth-tool" href="knowledge.html" data-en="Browse the knowledge base →">پایگاه دانش ←</a><a class="zth-tool" href="why.html" data-en="Honest comparison: HamAfza vs. Telegram groups &amp; LinkedIn →">مقایسهٔ صادقانه ←</a></p>
</div></section>

<section><div class="container center">
<span class="eyebrow reveal" data-en="THE FOUNDER">بنیان‌گذار</span>
<h2 class="sec-title reveal" data-en-html="The person <span class='grad-txt'>behind HamAfza</span>">آدمِ پشتِ <span class="grad-txt">هم‌افزا</span></h2>
<div class="card reveal founder-card" style="text-align:start;margin-top:30px">
  <img class="founder-photo" src="/assets/img/amir.png" alt="امیر متفکر — بنیان‌گذار هم‌افزا" loading="lazy">
  <div style="flex:1;min-width:260px">
    <h3 data-en-html="Amir Motefaker — Founder">امیر متفکر — بنیان‌گذار</h3>
    <p style="color:var(--muted);line-height:2;font-weight:700" data-en="Over 30 years of experience in networking and business development — and 30+ years of watching good businesses lose to better-connected ones.">بیش از ۳۰ سال تجربهٔ شبکه‌سازی و توسعهٔ کسب‌وکار — و ۳۰ سال تماشای این‌که کسب‌وکارهای خوب از بهتر-وصل‌شده‌ها می‌بازند.</p>
    <p style="color:var(--muted);line-height:2" data-en="Amir runs the founding chapter of Qazvin personally: he chairs the weekly meeting, reviews the referral balance every month, and writes the knowledge base — the same system he asks members to run, he runs first.">امیر شخصاً فصل بنیان‌گذار قزوین را اجرا می‌کند: جلسهٔ هفتگی را اداره می‌کند، تراز ارجاع را هر ماه مرور می‌کند و پایگاه دانش را می‌نویسد — همان سیستمی که از اعضا می‌خواهد اجرا کنند، اول خودش اجرایش می‌کند.</p>
    <div class="founder-links">
      <a class="fbtn" href="https://www.linkedin.com/in/amirmotefaker" target="_blank" rel="noopener" aria-label="LinkedIn"><svg viewBox="0 0 24 24"><path d="M4.98 3.5C4.98 4.88 3.87 6 2.5 6S0 4.88 0 3.5 1.12 1 2.5 1s2.48 1.12 2.48 2.5zM.2 8h4.6v14.8H.2V8zm7.6 0h4.4v2h.1c.6-1.1 2.1-2.3 4.3-2.3 4.6 0 5.4 3 5.4 6.9v8.2h-4.6v-7.3c0-1.7 0-4-2.4-4s-2.8 1.9-2.8 3.9v7.4H7.8V8z"/></svg><span data-en="LinkedIn">لینکدین</span></a>
      <a class="fbtn" href="https://amirmotefaker.ir" target="_blank" rel="noopener" aria-label="Website"><svg viewBox="0 0 24 24"><path d="M12 2a10 10 0 1 0 0 20 10 10 0 0 0 0-20zm7.9 9h-3.1a15.6 15.6 0 0 0-1.2-5.5A8 8 0 0 1 19.9 11zM12 4c.8 1.2 1.9 3.5 2.2 7H9.8C10.1 7.5 11.2 5.2 12 4zM4.1 13h3.1c.2 2.3.7 4.3 1.2 5.5A8 8 0 0 1 4.1 13zm3.1-2H4.1a8 8 0 0 1 4.3-5.5C7.9 6.7 7.4 8.7 7.2 11zm2.6 2h4.2c-.3 3.5-1.4 5.8-2.1 7-.8-1.2-1.9-3.5-2.1-7zm5.9 5.5c.5-1.2 1-3.2 1.2-5.5h3.1a8 8 0 0 1-4.3 5.5z"/></svg><span data-en="Personal website">وب‌سایت شخصی</span></a>
    </div>
  </div>
</div>
</div></section>

<section class="alt"><div class="container" style="max-width:860px">
<span class="eyebrow reveal" data-en="GOVERNANCE &amp; ROADMAP">حاکمیت و نقشهٔ راه</span>
<h2 class="sec-title reveal" data-en-html="How we stay <span class='grad-txt'>honest</span> — and where we go next">چطور «صادق» می‌مانیم — و به کجا می‌رویم</h2>
<div class="grid g2" style="margin-top:30px;text-align:start">
  <div class="card reveal govern">
    <h3 data-en="Governance, in writing">حاکمیت، مکتوب</h3>
    <ul>
      <li data-en="Every referral is logged with an owner and a date — no verbal networking.">هر ارجاع با مالک و تاریخ ثبت می‌شود — شبکه‌سازی شفاهی وجود ندارد.</li>
      <li data-en="Traffic lights are computed from portal data; nobody is colored by friendship.">چراغ فعالیت از دادهٔ پورتال ساخته می‌شود؛ هیچ‌کس با رابطه رنگ نمی‌گیرد.</li>
      <li data-en="Privacy is by design: no phone number is ever published; consent precedes any introduction.">حریم خصوصی طراحی‌محور است: شماره‌ای منتشر نمی‌شود؛ رضایت قبل از هر معرفی است.</li>
      <li data-en="The pilot's numbers are public — including the ugly ones.">اعداد پایلوت عمومی است — حتی زشت‌هایش.</li>
    </ul>
  </div>
  <div class="card reveal govern">
    <h3 data-en="The 12-city roadmap">نقشهٔ راه دوازده‌شهر</h3>
    <ul>
      <li data-en="Phase 1 — Qazvin: the founding chapter, 25 seats, 90-day pilot.">فاز ۱ — قزوین: فصل بنیان‌گذار، ۲۵ صندلی، پایلوت ۹۰ روزه.</li>
      <li data-en="Phase 2 — Karaj and Tehran: the model proves it travels.">فاز ۲ — البرز و تهران: مدل ثابت می‌کند سفر می‌کند.</li>
      <li data-en="Phase 3 — Isfahan, Shiraz, Mashhad, Tabriz: four chapters, one playbook.">فاز ۳ — اصفهان، شیراز، مشهد، تبریز: چهار فصل، یک پلی‌بوک.</li>
      <li data-en="Phase 4 — 1,000 members, the national directory and the regional program.">فاز ۴ — ۱٬۰۰۰ عضو، دایرکتوری ملی و برنامهٔ منطقه‌ای.</li>
    </ul>
  </div>
</div>
</div></section>

<section><div class="container" style="max-width:860px">
<span class="eyebrow reveal" data-en="FAQ">پرسش‌های متداول</span>
<h2 class="sec-title reveal" data-en-html="Questions we <span class='grad-txt'>actually get</span>">سؤال‌هایی که <span class="grad-txt">واقعاً می‌پرسند</span></h2>
<div class="zth-faq reveal"><h3 data-en="Is HamAfza a franchise of BNI?">هم‌افزا فرانشیز BNI است؟</h3><p data-en="No. The playbook is benchmarked on the world's best referral model, but HamAfza is an independent Iranian organization with its own platform, its own cost model for SMEs, and no foreign franchise fee.">نه. پلی‌بوک روی بهترین مدل ارجاع جهان benchmark شده، اما هم‌افزا سازمانی مستقل و ایرانی است با پلتفرم خودش، مدل هزینهٔ متناسب با SMEهای ایرانی و بدون هزینهٔ فرانشیز خارجی.</p>
<h3 data-en="Who can join?">چه کسی می‌تواند عضو شود؟</h3><p data-en="Business owners and decision-makers who pass the 20-minute validation interview and take an open industry seat. One seat per industry per chapter — the waitlist decides the rest.">صاحبان کسب‌وکار و تصمیم‌گیرنده‌هایی که مصاحبهٔ اعتبارسنجی ۲۰ دقیقه‌ای را پاس کنند و صندلی آزاد صنعتشان را بگیرند. از هر صنعت یک صندلی در هر فصل — لیست انتظار بقیه را تصمیم می‌گیرد.</p>
<h3 data-en="What does membership cost?">هزینهٔ عضویت چقدر است؟</h3><p data-en="Founding members join free during the pilot; paid tiers and their exact numbers are published transparently on the membership page and in the business plan.">اعضای مؤسس در دورهٔ پایلوت رایگان‌اند؛ سطوح پولی و اعداد دقیقشان شفاف در صفحهٔ عضویت و بیزینس پلن منتشر شده است.</p>
<h3 data-en="How fast do I get a referral?">چه قدر سریع ارجاع می‌گیرم؟</h3><p data-en="The honest answer: it depends on your give-first behavior. Members who complete onboarding and hold weekly 1-2-1s typically see the first logged referral within 30 to 60 days.">پاسخ صادقانه: به رفتار «اول بده» شما بستگی دارد. اعضایی که آموزش ورود را کامل می‌کنند و تک‌به‌تک هفتگی می‌گیرند، معمولاً نخستین ارجاع ثبت‌شده را بین ۳۰ تا ۶۰ روز می‌بینند.</p></div>
</div></section>

<section class="alt"><div class="container center">
  <div class="cta-box reveal">
    <h2 class="sec-title" data-en-html="Want to build <span class='grad-txt'>with us</span>?">می‌خواهید با ما <span class="grad-txt">بسازید</span>؟</h2>
    <div style="display:flex;gap:12px;justify-content:center;flex-wrap:wrap;margin-top:18px">
      <a class="btn btn-primary" href="join.html" data-en="Apply for membership →">درخواست عضویت ←</a>
      <a class="btn btn-ghost" href="contact.html" data-en="Talk to us directly">مستقیم با ما حرف بزنید</a>
      <a class="btn btn-ghost" href="business.html" data-en="Read the business plan">بیزینس پلن را بخوانید</a>
    </div>
  </div>
</div></section>

<section><div class="container" style="max-width:860px">
<span class="eyebrow reveal" data-en="EXPLORE MORE">بیشتر بدانید</span>
<div class="zth-foot reveal" style="display:flex;gap:10px;flex-wrap:wrap;margin-top:14px">
<a class="zth-tool" href="zero-to-hundred.html" data-en="Zero to hundred — the chapter playbook">صفر تا صد — پلی‌بوک ساخت فصل ←</a>
<a class="zth-tool" href="step-1-core-group.html" data-en="Step 1: Core group &amp; chapter birth">گام ۱: هستهٔ اولیه و تولد فصل ←</a>
<a class="zth-tool" href="referral-economics.html" data-en="Article: Referral economics">مقالهٔ اقتصاد ارجاع ←</a>
<a class="zth-tool" href="start-a-chapter.html" data-en="Start a chapter in your city">تأسیس فصل در شهر شما ←</a>
<a class="zth-tool" href="regional.html" data-en="Regional growth — National Director program">رشد منطقه‌ای و برنامهٔ National Director ←</a>
</div>
</div></section>
'''

REGIONAL_BODY_V2 = '''
<style>
.rg-grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(230px,1fr));gap:16px;margin-top:30px}
.rg-flag{font-size:1.7rem;margin-bottom:8px}
.lang-note{font-size:.8rem;color:var(--dim);margin-top:4px}
</style>

<header class="page-head"><div class="container">
<span class="kicker reveal" data-en="REGIONAL GROWTH">رشد منطقه‌ای</span>
<h1 class="reveal" data-en-html="Beyond Iran: the <span class='grad-txt'>National Director</span> partnership">فراتر از ایران: همکاری <span class="grad-txt">National Director</span></h1>
<p class="hero-sub reveal" data-en="One exclusive National Director per country — the proven franchise-grade model for taking HamAfza beyond Iran: Arabic and Turkish markets first, with the full technology, training and playbook already built.">از هر کشور یک National Director انحصاری — مدل آزمودهٔ فرانچایزگرِد برای بردن هم‌افزا فراتر از ایران: اول بازارهای عربی و ترکی، با فناوری، آموزش و پلی‌بوکِ کاملِ از قبل ساخته‌شده.</p>
<div class="hero-cta reveal">
<a class="btn btn-primary" href="contact.html" data-en="Talk — subject: National Director">گفت‌وگو — موضوع: National Director</a>
<a class="btn btn-ghost" href="start-a-chapter.html" data-en="See the chapter playbook">پلی‌بوک ساخت فصل</a>
</div>
</div></header>

<section><div class="container" style="max-width:880px">
<span class="eyebrow reveal" data-en="THE MODEL">مدل همکاری</span>
<h2 class="sec-title reveal" data-en-html="What exactly does a <span class='grad-txt'>National Director</span> get?">National Director دقیقاً <span class="grad-txt">چه می‌گیرد؟</span></h2>
<p class="reveal" style="color:var(--muted);line-height:2.1" data-en="An exclusive, contractual right to found and run HamAfza in one country or region — the same structure global referral networks used to expand across 78 countries. You bring the market, the network and the local leadership; HamAfza brings the platform, the playbook and the standards. The rights and obligations fit on a one-page agreement — no legal maze.">حق انحصاری و قراردادیِ تأسیس و بهره‌برداری از هم‌افزا در یک کشور یا منطقه — همان ساختاری که شبکه‌های ارجاع جهانی برای رسیدن به ۷۸ کشور استفاده کردند. شما بازار، شبکه و رهبری محلی را می‌آورید؛ هم‌افزا پلتفرم، پلی‌بوک و استانداردها را. حقوق و تعهدات در یک قرارداد یک‌صفحه‌ای جا می‌شود — بدون هزارتوی حقوقی.</p>
<div class="rg-grid reveal">
  <div class="card"><div class="ic rg-flag">🔐</div><h3 data-en="Territorial exclusivity">انحصار سرزمینی</h3><p data-en="One National Director per country — no second franchise competes with you, ever.">از هر کشور یک National Director — هیچ فرانشیز دومی هرگز با شما رقابت نمی‌کند.</p></div>
  <div class="card"><div class="ic">🧰</div><h3 data-en="The full platform">پلتفرم کامل</h3><p data-en="Member portal, referral engine with TYFCB, president dashboard, academy — multilingual and live today.">پورتال عضو، موتور ارجاع با TYFCB، داشبورد رئیس فصل، آکادمی — چندزبانه و همین امروز فعال.</p></div>
  <div class="card"><div class="ic">🎓</div><h3 data-en="Training &amp; certification">آموزش و گواهی</h3><p data-en="From the guest meeting to the four-level academy — your launch team trains the same way founding members do.">از جلسهٔ مهمان تا آکادمی چهار سطحی — تیم راه‌اندازی شما دقیقاً مثل اعضای مؤسس آموزش می‌بیند.</p></div>
  <div class="card"><div class="ic">📈</div><h3 data-en="The proven playbook">پلی‌بوک اثبات‌شده</h3><p data-en="The zero-to-hundred map, seat design, the 90-day pilot and traffic-light accountability — tested in the founding chapter.">نقشهٔ صفر تا صد، طراحی صندلی، پایلوت ۹۰ روزه و پاسخ‌گویی چراغ فعالیت — آزموده در فصل بنیان‌گذار.</p></div>
</div>
</div></section>

<section class="alt"><div class="container" style="max-width:880px">
<span class="eyebrow reveal" data-en="WHO QUALIFIES">چه کسی واجد شرایط است</span>
<h2 class="sec-title reveal" data-en-html="The profile of a <span class='grad-txt'>country partner</span>">پروفایل <span class="grad-txt">شریک کشوری</span></h2>
<p class="reveal" style="color:var(--muted);line-height:2.1" data-en="We are not selling a logo; we are choosing the person who will chair a country's first chapter. The profile: an established entrepreneur or executive with a real B2B network in the target market, the capital and patience to run a 90-day pilot, fluency in running meetings (we train you), and a long-term commitment — this is a five-year asset, not a side experiment.">ما «لوگو» نمی‌فروشیم؛ کسی را انتخاب می‌کنیم که نخستین فصل یک کشور را اداره خواهد کرد. پروفایل: کارآفرین یا مدیر اجرایی جاافتاده با شبکهٔ واقعی B2B در بازار هدف، سرمایه و صبوری برای اجرای پایلوت ۹۰ روزه، مهارت ادارهٔ جلسه (که شما را آموزش می‌دهیم) و تعهد بلندمدت — این یک دارایی پنج‌ساله است، نه آزمایشی کنارِ کار.</p>
<ul class="reveal" style="color:var(--muted);list-style:disc;padding-inline-start:22px;line-height:2.2">
<li data-en="Priority markets: Turkey, UAE, Iraq, Oman and Persian-speaking diaspora hubs.">بازارهای اولویت‌دار: ترکیه، امارات، عراق، عمان و کانون‌های فارسی‌زبانان.</li>
<li data-en="Not for: lead brokers, event organizers without membership systems, or anyone expecting ad-revenue models.">مناسبِ: دلال سرنخ، برگزارکنندهٔ رویداد بدون سیستم عضویت، یا کسی که مدل «درآمد از تبلیغ» دارد نیست.</li>
</ul>
</div></section>

<section><div class="container" style="max-width:880px">
<span class="eyebrow reveal" data-en="THE PATH">مسیر همکاری</span>
<h2 class="sec-title reveal" data-en-html="Four steps from first talk to <span class='grad-txt'>launch</span>">چهار گام از اولین گفت‌وگو تا <span class="grad-txt">لانچ</span></h2>
<ul class="about-tl reveal">
<li><b data-en="1 · The 20-minute call">۱ · تماس ۲۰ دقیقه‌ای</b><span data-en="Your market, your network, your first city — and the honest numbers on both sides.">بازار شما، شبکهٔ شما، اولین شهر شما — و اعداد صادقانه از هر دو طرف.</span></li>
<li><b data-en="2 · The letter of intent">۲ · نامهٔ نیت</b><span data-en="Territory, exclusivity, commitments — one page.">سرزمین، انحصار، تعهدات — یک صفحه.</span></li>
<li><b data-en="3 · The training window">۳ · پنجرهٔ آموزش</b><span data-en="You and your launch team run the founding chapter's process inside the platform — hands-on.">شما و تیم راه‌اندازی، فرایند فصل بنیان‌گذار را روی پلتفرم اجرا می‌کنید — عملی.</span></li>
<li><b data-en="4 · Launch in your first city">۴ · لانچ در شهر اول</b><span data-en="Core group, rehearsals, official launch — with our team on the dashboard next to yours.">هستهٔ اولیه، جلسات آزمایشی، لانچ رسمی — تیم ما کنار داشبورد شماست.</span></li>
</ul>
</div></section>

<section class="alt"><div class="container">
<div class="grid g2" style="text-align:start">
  <div>
    <span class="eyebrow reveal" data-en="ARABIC VERSION">النسخة العربية</span>
    <h2 class="sec-title reveal" lang="ar">هم‌افزا — «من كل مهنة، شخص واحد»</h2>
    <p class="reveal" style="color:var(--muted);text-align:justify" dir="rtl" lang="ar">هم‌افزا شبكة أعمال إيرانية تُبنى على قاعدة واحدة بسيطة: في كل فصل، مقعد واحد فقط لكل مهنة. يجتمع الأعضاء المُعتمَدون أسبوعياً في جلسات مدتها ستون دقيقة، ويُسجَّل كل إحالة في بوابة الأعضاء ويُتتبَّع حتى العقد، ويقدّم كل فصل تقريراً شهرياً. بدأت الرحلة من مدينة قزوين وخطة الطريق تمتد إلى اثنتي عشرة مدينة. الآن نفتح باب الشراكة الإقليمية بنموذج «المدير الوطني»: الحق الحصري لتأسيس وتشغيل هم‌افزا في بلدك أو منطقتك، مع التدريب الكامل، ولوحة قيادة الرئيس، ومحرك الإحالات، والدعم التقني على بنية تحتية مجانية دائمة.</p>
    <ul class="reveal" dir="rtl" lang="ar" style="color:var(--muted);list-style:disc;padding-inline-start:20px;font-size:.9rem">
    <li>شراكة حصرية: مدير وطني واحد لكل بلد — على غرار النموذج العالمي المُجرَّب</li>
    <li>تدريب متكامل: من جلسة الضيوف إلى أكاديمية المستويات الأربعة</li>
    <li>التقنية جاهزة اليوم: بوابة الأعضاء، محرك الإحالات، لوحة الرئيس، والأكاديمية — متعددة اللغات</li>
    <li>الحقوق والالتزامات في اتفاق من صفحة واحدة — بدون تعقيد قانوني</li>
    </ul>
    <p class="lang-note reveal" dir="rtl" lang="ar">للتفاوض بالعربية: راسلنا على واتساب 989127893644+</p>
  </div>
  <div>
    <span class="eyebrow reveal" data-en="TURKISH VERSION">Türkçe Versiyon</span>
    <h2 class="sec-title reveal" lang="tr">HamAfza — «Her meslekten bir kişi»</h2>
    <p class="reveal" style="color:var(--muted);text-align:justify" dir="ltr" lang="tr">HamAfza, tek bir basit kural üzerine kurulu İranlı bir iş ağıdır: her şubede her meslekten yalnızca bir kişi bulunur. Onaylanmış üyeler her hafta altmış dakikalık toplantılarda bir araya gelir; her yönlendirme üye portaline kaydedilir ve sözleşmeye kadar takip edilir; her şube aylık rapor verir. Yolculuk Kazvin şehrinden başladı ve yol haritası on iki şehre uzanıyor. Şimdi bölgesel ortaklık kapımızı «Ulusal Direktör» modeliyle açıyoruz: ülkenizde veya bölgenizde HamAfza'yı kurma ve işletme münhasır hakkı — eksiksiz eğitim, şube başkanının kontrol paneli, yönlendirme motoru ve kalıcı, ücretsiz altyapı üzerinde teknik destek dahil.</p>
    <ul class="reveal" dir="ltr" lang="tr" style="color:var(--muted);list-style:disc;padding-inline-start:20px;font-size:.9rem">
    <li>Münhasır ortaklık: her ülke için tek bir Ulusal Direktör — dünya çapında denenmiş franchise modeli</li>
    <li>Uçtan uca eğitim: misafir toplantısından dört seviyeli akademiye</li>
    <li>Teknoloji bugün hazır: üye portalı, yönlendirme motoru, başkan paneli ve akademi — çok dilli</li>
    <li>Haklar ve yükümlülükler tek sayfalık sözleşmede — hukuki karmaşıklık yok</li>
    </ul>
    <p class="lang-note reveal" dir="ltr" lang="tr">Türkçe görüşme için: WhatsApp +98 912 789 3644</p>
  </div>
</div>
</div></section>

<section><div class="container" style="max-width:880px">
<span class="eyebrow reveal" data-en="FAQ">پرسش‌های متداول</span>
<h2 class="sec-title reveal" data-en-html="Partner questions, <span class='grad-txt'>straight answers</span>">پرسش‌های شرکا، <span class="grad-txt">پاسخ‌های رک</span></h2>
<div class="zth-faq reveal">
<h3 data-en="Do I pay a franchise fee upfront?">فرانشیز را از ابتدا می‌پردازم؟</h3><p data-en="No upfront buy-in for the pilot phase: the model is revenue-based — the National Director's share of chapter and partner revenues is defined in the one-page agreement.">برای فاز پایلوت پرداخت اولیه نیست: مدل بر پایهٔ درآمد است — سهم National Director از درآمد فصل‌ها و پارتنرها در قرارداد یک‌صفحه‌ای تعریف می‌شود.</p>
<h3 data-en="Who owns the platform in my country?">در کشور من پلتفرم متعلق به کیست؟</h3><p data-en="The platform stays HamAfza's infrastructure; the National Director holds the operating rights for their territory and full access to their members' data — under the same privacy rules we run in Iran.">پلتفرم زیرساخت هم‌افزا می‌ماند؛ National Director حق بهره‌برداری سرزمینی و دسترسی کامل دادهٔ اعضای خودش را دارد — با همان قواعد حریم خصوصی که در ایران اجرا می‌کنیم.</p>
<h3 data-en="Can I start with one city?">می‌توانم با یک شهر شروع کنم؟</h3><p data-en="Yes — the country exclusivity covers the roadmap, but the launch order is yours: one city, one founding chapter, then scale.">بله — انحصار کشوری کل مسیر را پوشش می‌دهد ولی ترتیب لانچ با شماست: یک شهر، یک فصل بنیان‌گذار، بعد مقیاس.</p>
<h3 data-en="What support do I get after launch?">بعد از لانچ چه پشتیبانی می‌گیرم؟</h3><p data-en="Monthly playbook reviews with the founding team, president-dashboard mentoring for your first three chapter presidents, and the academy for every member.">مرور ماهانهٔ پلی‌بوک با تیم بنیان‌گذار، منتورینگ داشبورد رئیس فصل برای سه رئیس اول شما، و آکادمی برای تک‌تک اعضا.</p>
</div>
<div class="cta-box reveal" style="margin-top:34px">
<h2 class="sec-title" data-en-html="Talk to the <span class='grad-txt'>founder</span> directly">مستقیم با <span class="grad-txt">بنیان‌گذار</span> گفت‌وگو کنید</h2>
<div style="display:flex;gap:12px;justify-content:center;flex-wrap:wrap;margin-top:18px">
<a class="btn btn-primary" href="contact.html" data-en="Contact — subject: National Director">تماس — موضوع: National Director</a>
<a class="btn btn-ghost" href="zero-to-hundred.html" data-en="Read the zero-to-hundred map first">اول نقشهٔ صفر تا صد را بخوانید</a>
</div>
</div>
</div></section>
'''
