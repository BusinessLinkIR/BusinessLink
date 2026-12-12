#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Pages part 1: index, why, features, events."""
from site_lib import SITE

# =============== INDEX ===============
INDEX_FAQ = [
    ('چرا برای چیزی که در گروه‌های تلگرامی رایگان است، پرداخت کنم؟',
     'گروه‌های تلگرامی رایگان اما بدون ساختار، پر از نویز تبلیغاتی و بدون پیگیری نتیجه‌اند. در هم‌افزا، اعضا اعتبارسنجی می‌شوند، فرصت‌ها ساختارمند ثبت می‌شوند، تطبیق توسط تیم متخصص انجام می‌شود و هر معرفی تا رسیدن به نتیجه پیگیری می‌شود. شما هزینهٔ «نتیجه» را می‌دهید، نه هزینهٔ «عضویت در یک گروه دیگر».',
     'Telegram groups are free but unstructured, full of ad noise, and with no outcome tracking. In HamAfza, members are verified, opportunities are structured, matching is done by a specialist team, and every introduction is followed up until a real outcome.'),
    ('اعضای هم‌افزا چگونه اعتبارسنجی می‌شوند؟',
     'در نسل اول، عضویت فقط از مسیر دعوت شخصی و شبکهٔ حرفه‌ای موجود انجام می‌شود — نه ثبت‌نام باز. از ماه ششم به بعد، سیستم اعتبارسنجی رسمی (تطابق پروانهٔ کسب، هویت صاحبان، سابقهٔ فعالیت) فعال می‌شود تا کیفیت شبکه حفظ بماند.',
     'The first cohort is invitation-only. From month six, an official verification system activates (business license match, owner identity, activity history).'),
    ('مدل درآمدی هم‌افزا چگونه کار می‌کند؟',
     'در ۱۲ ماه اول، تمرکز روی خدمات تطبیق و معرفی هدفمند بر پایهٔ قرارداد پروژه‌ای یا موفقیت‌محور است — سریع‌ترین ارزش قابل اثبات. اشتراک حرفه‌ای از ماه ششم فعال می‌شود. در فاز پایلوت، خدمات تطبیق برای اعضای مؤسس رایگان است.',
     'In the first 12 months the focus is matchmaking services on a project or success-fee basis. Professional subscriptions activate from month six. During the pilot, matchmaking is free for founding members.'),
    ('چه زمانی باید اولین نتیجهٔ واقعی را ببینم؟',
     'هدف اعلام‌شدهٔ MVP ما روشن است: تولید اولین معرفی هدفمند منجر به قرارداد تجاری واقعی، در کمتر از ۶۰ روز پس از راه‌اندازی. اگر در پایلوت ۹۰ روزه این اتفاق نیفتد، مدل بازنگری می‌شود — نه اینکه بی‌تفاوت ادامه یابد.',
     'Our stated MVP goal: the first targeted introduction leading to a real business contract within 60 days of launch. If the 90-day pilot fails, the model gets revised.'),
    ('آیا اطلاعات کسب‌وکار من محفوظ می‌ماند؟',
     'بله. فرصت‌ها فقط با رضایت هر دو طرف به طرف مقابل معرفی می‌شوند؛ هیچ فرصتی بدون اجازهٔ شما منتشر نمی‌شود. سیاست حریم خصوصی از روز اول با نظر مشاور حقوقی تدوین شده است.',
     'Yes. Opportunities are introduced to the other side only with both parties\' consent; nothing is published without your permission.'),
    ('شرط عضویت در نسل اول چیست؟',
     'ظرفیت نسل اول ۱۰۰ عضو مؤسس است و اولویت با کسب‌وکارهای B2B خدماتی ۱۰ تا ۵۰ نفره در تهران، اصفهان و فارس است. اعضای نسل اول از خدمات تطبیق رایگان در ماه‌های اول بهره می‌برند و در شکل‌گیری فرهنگ و استانداردهای شبکه نقش مستقیم دارند.',
     'The first cohort is capped at 100 founding members, prioritizing B2B service businesses of 10-50 people in Tehran, Isfahan and Fars.'),
]

EN_QUESTIONS = {
    'چرا برای چیزی که': 'Why pay for something Telegram groups offer for free?',
    'اعضای هم‌افزا چگونه': 'How are HamAfza members verified?',
    'مدل درآمدی هم‌افزا': "How does HamAfza's revenue model work?",
    'چه زمانی باید': 'When will I see my first real outcome?',
    'آیا اطلاعات کسب‌وکار': 'Is my business information kept confidential?',
    'شرط عضویت در نسل اول': 'What does it take to join the first cohort?',
}

def faq_html():
    items = []
    for q, a, en_a in INDEX_FAQ:
        en_q = next((v for k, v in EN_QUESTIONS.items() if q.startswith(k)), q)
        items.append(f'''<details class="reveal"><summary><span data-en="{en_q}">{q}</span> <span class="chev">＋</span></summary>
<div class="ans" data-en="{en_a}">{a}</div></details>''')
    return ''.join(items)

INDEX_BODY = f'''
<header class="hero-video" id="heroVideo">
  <video autoplay muted loop playsinline preload="auto" aria-hidden="true" poster="/assets/img/hamafza-hero-poster.jpg">
    <source src="/assets/video/hamafza-hero.mp4" type="video/mp4">
  </video>
  <div class="hv-shade"></div>
  <div class="container hs-content center">
    <span class="kicker" data-en="Iran's largest networking organization — under construction">بزرگ‌ترین سازمان شبکه‌سازی ایران — در حال ساختن</span>
    <h1 data-en-html="HamAfza — where <span class='grad-txt'>connections</span> become <span class='grad-txt'>opportunities</span>">هم‌افزا؛ جایی که <span class="grad-txt">ارتباط</span> به <span class="grad-txt">فرصت</span> تبدیل می‌شود</h1>
    <p class="hero-sub" data-en="Iran's professional networking organization — a verified B2B community, human matchmaking and weekly referral meetings, bilingual.">سازمان شبکه‌سازی حرفه‌ای ایران — جامعهٔ B2B اعتبارسنجی‌شده، تطبیق هدفمند انسانی و جلسات هفتگی ارجاع، دوزبانه.</p>
    <div class="hero-cta">
      <a class="btn btn-primary" href="join.html" data-en="Request Membership">درخواست عضویت</a>
      <a class="btn btn-ghost" href="why.html" data-en="Why HamAfza?">چرا هم‌افزا؟</a>
      <a class="btn btn-ghost" href="events.html" data-en="Upcoming Events">رویدادهای پیش‌رو</a>
    </div>
    <div style="margin-top:24px;display:flex;gap:10px;flex-wrap:wrap;justify-content:center">
      <span class="hs-tag" data-en="✅ Verified members">✅ اعضای اعتبارسنجی‌شده</span>
      <span class="hs-tag" data-en="🤝 Human matchmaking">🤝 تطبیق انسانی</span>
      <span class="hs-tag" data-en="🔒 Full confidentiality">🔒 محرمانگی کامل</span>
      <span class="hs-tag" data-en="🌐 Persian + English">🌐 فارسی + انگلیسی</span>
    </div>
  </div>
</header>

<section id="video">
  <div class="container center">
    <span class="eyebrow reveal" data-en="30-SECOND INTRO">معرفی در ۳۰ ثانیه</span>
    <h2 class="sec-title reveal" data-en-html="HamAfza <span class='grad-txt'>in one look</span>">هم‌افزا در <span class="grad-txt">یک نگاه</span></h2>
    <p class="sec-sub reveal" data-en="Thirty seconds to understand what we are building: exclusive seats, weekly referral ritual, warm introductions, follow-up until a real outcome.">سی ثانیه برای فهمیدن آنچه می‌سازیم: صندلی انحصاری، آیین هفتگی ارجاع، معرفی گرم و پیگیری تا نتیجهٔ واقعی.</p>
    <video class="reveal" controls preload="metadata" playsinline poster="/assets/img/hamafza-video-poster.jpg" style="width:100%;max-width:940px;aspect-ratio:16/9;border-radius:20px;border:1px solid var(--line);display:block;margin:26px auto 10px;background:#0A1622">
      <source src="/assets/video/hamafza-intro.mp4" type="video/mp4">
      <span data-en="Your browser does not support video playback.">مرورگر شما پخش ویدئو را پشتیبانی نمی‌کند.</span>
    </video>
    <p class="reveal" style="color:var(--dim);font-size:.82rem" data-en="HamAfza intro video — 30 seconds, Persian.">ویدئوی معرفی هم‌افزا — ۳۰ ثانیه، فارسی.</p>
  </div>
</section>

<section class="alt" id="who">
  <div class="container center">
    <span class="eyebrow reveal" data-en="WHO IS IT FOR">هم‌افزا به درد چه کسانی می‌خورد؟</span>
    <h2 class="sec-title reveal" data-en-html="Built for those who sell <span class='grad-txt'>B2B</span> — not for everyone">ساخته‌شده برای کسانی که <span class="grad-txt">B2B</span> می‌فروشند — نه برای همه</h2>
    <p class="sec-sub reveal" data-en="HamAfza protects the quality of its network with a clear filter: the right members in, the wrong fit out. This is a working tool for people who need real business outcomes.">هم‌افزا کیفیت شبکه‌اش را با یک فیلتر شفاف حفظ می‌کند: عضوِ درست داخل، گزینهٔ نامناسب بیرون. این ابزارِ کارِ کسانی است که به نتیجهٔ تجاری واقعی نیاز دارند.</p>
    <div class="grid g2" style="text-align:start">
      <div class="card reveal" style="border-color:rgba(45,212,168,.35)">
        <h3 style="color:var(--accText)" data-en="✅ HamAfza is for you if…">✅ هم‌افزا برای شماست اگر…</h3>
        <ul class="who-list">
<li class="who-item"><span class="who-ic who-yes">🏭</span><span data-en="B2B owner or manager — services, manufacturing, tech, distribution">صاحب یا مدیر کسب‌وکار B2B — خدمات، تولید، فناوری، توزیع</span></li>
<li class="who-item"><span class="who-ic who-yes">🎯</span><span data-en="Sales manager with a numeric target and no reliable lead pipeline">مدیر فروش با هدف عددی و بدون مسیر سرنخ مطمئن</span></li>
<li class="who-item"><span class="who-ic who-yes">🏗️</span><span data-en="Agency, studio or consultant seeking project-based clients">آژانس، استودیو یا مشاورِ دنبالِ مشتری پروژه‌محور</span></li>
<li class="who-item"><span class="who-ic who-yes">🚀</span><span data-en="B2B startup founder looking for first contracts and partners">بنیان‌گذار استارتاپ B2B در جست‌وجوی قرارداد و شریک</span></li>
<li class="who-item"><span class="who-ic who-yes">📦</span><span data-en="Importer, brand owner or manufacturer seeking a sales network">واردکننده، صاحب برند یا تولیدکننده به‌دنبال شبکهٔ فروش</span></li>
<li class="who-item"><span class="who-ic who-yes">🎓</span><span data-en="Senior freelancer: legal, finance, marketing, engineering">فریلنسر حرفه‌ای: حقوقی، مالی، مارکتینگ، مهندسی</span></li>
        </ul>
      </div>
      <div class="card reveal" style="border-color:rgba(229,72,77,.3)">
        <h3 style="color:#E5626E" data-en="❌ HamAfza is NOT for you if…">❌ هم‌افزا برای شما نیست اگر…</h3>
        <ul class="who-list">
<li class="who-item"><span class="who-ic who-no">🆓</span><span data-en="Looking for free content, not a real working network">دنبال محتوای رایگان، نه یک شبکهٔ کاری واقعی</span></li>
<li class="who-item"><span class="who-ic who-no">⚡</span><span data-en="Expecting instant sales with no follow-up or trust-building">منتظر فروش فوری بدون پیگیری و اعتمادسازی</span></li>
<li class="who-item"><span class="who-ic who-no">🛒</span><span data-en="Mass B2C consumer product with no B2B interaction">کالای مصرفی انبوه B2C بدون تعامل B2B</span></li>
<li class="who-item"><span class="who-ic who-no">📢</span><span data-en="Planning mass advertising or member spam">قصد تبلیغ انبوه یا اسپم به اعضا</span></li>
<li class="who-item"><span class="who-ic who-no">🕶️</span><span data-en="Anonymous — everyone here uses real identity and records">ناشناس — این‌جا همه با هویت و سابقهٔ واقعی‌اند</span></li>
        </ul>
      </div>
    </div>
  </div>
</section>

<section>
  <div class="container center">
    <span class="eyebrow reveal" data-en="HAMAFZA IN PICTURES">هم‌افزا در یک نگاه</span>
    <h2 class="sec-title reveal" data-en-html="This is what <span class='grad-txt'>real networking</span> looks like">این است شکلی که <span class="grad-txt">شبکه‌سازی واقعی</span> دارد</h2>
    <div class="photo-strip">
      <a href="join.html"><figure><img src="/assets/img/net-connect.jpg" alt="معرفی گرم دو متخصص" loading="lazy"><figcaption data-en="Warm introductions">معرفی‌های گرم</figcaption></figure></a>
      <a href="events.html"><figure><img src="/assets/img/net-event.jpg" alt="ایونت شبکه‌سازی" loading="lazy"><figcaption data-en="Monthly events">ایونت ماهانه</figcaption></figure></a>
      <a href="chapters.html"><figure><img src="/assets/img/net-chapter.jpg" alt="نشست فصل هفتگی" loading="lazy"><figcaption data-en="Weekly chapters">فصل‌های هفتگی</figcaption></figure></a>
      <a href="features.html"><figure><img src="/assets/img/net-one2one.jpg" alt="گفتگوی ساختارمند یک‌به‌یک" loading="lazy"><figcaption data-en="Structured 1-2-1s">گفتگوهای ۱-۲-۱</figcaption></figure></a>
    </div>
  </div>
</section>

<section class="alt">
  <div class="container center">
    <span class="eyebrow reveal" data-en="VERSION 1.0 TARGETS">اهداف نسخهٔ ۱.۰</span>
    <h2 class="sec-title reveal" data-en-html="Clear numbers, <span class='grad-txt'>no vague promises</span>">اعداد شفاف، <span class="grad-txt">بدون وعدهٔ مبهم</span></h2>
    <p class="sec-sub reveal" data-en="We publish our targets openly — measurable and accountable. These are the stated goals of the 90-day pilot and the first year.">اهدافمان را شفاف منتشر می‌کنیم — قابل‌اندازه‌گیری و پاسخگو. این‌ها اهداف اعلام‌شدهٔ پایلوت ۹۰ روزه و سال اول است.</p>
    <div class="stats">
      <div class="stat reveal"><b data-en="100">۱۰۰</b><span data-en="Founding members — first cohort (capped)">عضو مؤسس — نسل اول (ظرفیت محدود)</span></div>
      <div class="stat reveal"><b data-en="60">۶۰</b><span data-en="Days to the first real contract — MVP goal">روز تا اولین قرارداد واقعی — هدف MVP</span></div>
      <div class="stat reveal"><b data-en="90">۹۰</b><span data-en="Day pilot — or the model gets revised">روز پایلوت — وگرنه مدل بازنگری می‌شود</span></div>
      <div class="stat reveal"><b data-en="12">۱۲</b><span data-en="Target cities in year one">شهر هدف در سال اول</span></div>
    </div>
  </div>
</section>

<section class="alt" id="features">
  <div class="container center">
    <span class="eyebrow reveal" data-en="PLATFORM">امکانات</span>
    <h2 class="sec-title reveal" data-en-html="Everything the best networking tools worldwide do well — <span class='grad-txt'>rebuilt for Iran</span>">هرچه بهترین ابزارهای شبکه‌سازی دنیا خوب انجام می‌دهند — <span class="grad-txt">بازطراحی‌شده برای ایران</span></h2>
    <p class="sec-sub reveal" data-en="A structured opportunity hub, a verified member directory, human matchmaking, weekly referral meetings with industry-exclusive seats, GAINS profiles, community Q&A, events and specialized sessions.">مرکز فرصت ساختارمند، دایرکتوری اعضای اعتبارسنجی‌شده، تطبیق انسانی هدفمند، جلسات هفتگی ارجاع با صندلی انحصاری هر صنعت، پروفایل GAINS، پرسش‌وپاسخ جامعه، رویدادها و نشست‌های تخصصی.</p>
    <div class="grid g3" style="text-align:start">
      <div class="card reveal"><div class="ic">🎯</div><h3 data-en="Structured B2B Opportunity Hub">مرکز فرصت B2B ساختارمند</h3><p data-en="Every opportunity is recorded with a numeric need, capacity and priority — not a vague post.">هر فرصت با نیاز عددی، ظرفیت و اولویت ثبت می‌شود — نه یک پست مبهم.</p></div>
      <div class="card reveal"><div class="ic">🛡️</div><h3 data-en="Verified Member Directory">دایرکتوری اعضای اعتبارسنجی‌شده</h3><p data-en="Invitation-only first cohort; official verification (license, identity, history) from month six.">نسل اول فقط دعوتی؛ اعتبارسنجی رسمی (پروانه، هویت، سابقه) از ماه ششم.</p></div>
      <div class="card reveal"><div class="ic">🤝</div><h3 data-en="Human-Powered Targeted Matchmaking">تطبیق هدفمند انسانی</h3><p data-en="A specialist team matches needs to capacities and introduces both sides directly.">تیم متخصص نیازها را به ظرفیت‌ها تطبیق می‌دهد و دو طرف را مستقیم معرفی می‌کند.</p></div>
      <div class="card reveal"><div class="ic">🔁</div><h3 data-en="Weekly Referral Meetings">جلسات هفتگی ارجاع</h3><p data-en="Structured weekly meetings: education, 60-second introductions, referrals, follow-up.">جلسات هفتگی ساختارمند: آموزش، معرفی ۶۰ ثانیه‌ای، ارجاع‌ها، پیگیری.</p></div>
      <div class="card reveal"><div class="ic">🪑</div><h3 data-en="Industry-Exclusive Seats">صندلی انحصاری هر صنعت</h3><p data-en="One member per industry in each chapter — your competitors are not in the room.">در هر فصل فقط یک عضو از هر صنعت — رقبای مستقیم شما در اتاق نیستند.</p></div>
      <div class="card reveal"><div class="ic">🎪</div><h3 data-en="Events, Sessions & Firesides">رویدادها، نشست‌ها و گفتگوهای تخصصی</h3><p data-en="Monthly networking events, industry deep-dives and expert fireside chats — online and in-person.">ایونت شبکه‌سازی ماهانه، نشست‌های تخصصی صنایع و گفتگوهای تخصصی با متخصصان — حضوری و آنلاین.</p></div>
    </div>
    <div class="reveal" style="margin-top:26px"><a class="btn btn-ghost" href="features.html" data-en="See all features →">مشاهدهٔ همهٔ امکانات ←</a>
      <a class="btn btn-ghost" href="chapters.html" style="margin-inline-start:8px" data-en="Chapters &amp; seats →">فصل‌ها و صندلی‌ها ←</a>
      <a class="btn btn-ghost" href="academy.html" style="margin-inline-start:8px" data-en="Academy →">آکادمی ←</a></div>
  </div>
</section>

<section id="process">
  <div class="container center">
    <span class="eyebrow reveal" data-en="HOW IT WORKS">روال کار</span>
    <h2 class="sec-title reveal" data-en-html="From connection to contract, <span class='grad-txt'>in four steps</span>">از ارتباط تا قرارداد، <span class="grad-txt">در چهار قدم</span></h2>
    <div class="steps" style="margin-top:44px;text-align:start">
      <div class="step reveal"><h3 data-en="Introduce">معرفی</h3><p data-en="Build your verified profile: needs, capacities and cooperation priorities — in Persian or English.">پروفایل اعتبارسنجی‌شدهٔ خود را بسازید: نیازها، ظرفیت‌ها و اولویت‌های همکاری — به فارسی یا انگلیسی.</p></div>
      <div class="step reveal"><h3 data-en="Match">تطبیق</h3><p data-en="Our team and the smart-connect engine surface the most relevant members for you.">تیم ما و موتور تطبیق هوشمند، مرتبط‌ترین اعضا را برای شما پیدا می‌کنند.</p></div>
      <div class="step reveal"><h3 data-en="Connect">ارتباط</h3><p data-en="A trusted, targeted introduction — direct dialogue with the decision-maker, no intermediaries.">یک معرفی هدفمند و مورد اعتماد — گفت‌وگوی مستقیم با تصمیم‌گیرنده، بدون واسطه.</p></div>
      <div class="step reveal"><h3 data-en="Follow up">پیگیری</h3><p data-en="The 4-touch follow-up cycle runs until a real outcome: contract, partnership or a clear no.">چرخهٔ پیگیری ۴ تماس تا رسیدن به نتیجهٔ واقعی ادامه پیدا می‌کند: قرارداد، شراکت یا یک «نه» شفاف.</p></div>
    </div>
  </div>
</section>

<section class="alt">
  <div class="container center">
    <span class="eyebrow reveal" data-en="EVENTS">رویدادها</span>
    <h2 class="sec-title reveal" data-en-html="More than a platform — <span class='grad-txt'>a real organization</span>">بیش از یک پلتفرم — <span class="grad-txt">یک سازمان واقعی</span></h2>
    <p class="sec-sub reveal" data-en="Monthly networking events, industry sessions and expert fireside chats, plus the weekly referral meetings of each chapter.">ایونت شبکه‌سازی ماهانه، نشست‌های تخصصی صنایع و گفتگوهای تخصصی با متخصصان، به‌علاوهٔ جلسات هفتگی ارجاع هر فصل.</p>
    <div class="grid g3" style="text-align:start">
      <div class="card reveal"><div class="ic">🎪</div><h3 data-en="Monthly Networking Event">ایونت شبکه‌سازی ماهانه</h3><p data-en="Structured matchmaking night — meet verified members face to face.">شب تطبیق ساختارمند — دیدار حضوری با اعضای اعتبارسنجی‌شده.</p></div>
      <div class="card reveal"><div class="ic">🧠</div><h3 data-en="Industry Deep-Dive Session">نشست تخصصی صنایع</h3><p data-en="A member presents their business for 10 minutes; the chapter brainstorms leads for them.">یک عضو ۱۰ دقیقه کسب‌وکارش را ارائه می‌کند؛ فصل برایش ایده و سرنخ تولید می‌کند.</p></div>
      <div class="card reveal"><div class="ic">🔥</div><h3 data-en="Expert Fireside Chat">گفتگوی تخصصی</h3><p data-en="Unfiltered conversations with Iran's top operators on sales, growth and B2B.">گفت‌وگوی بی‌واسطه با اپراتورهای برتر ایران دربارهٔ فروش، رشد و B2B.</p></div>
    </div>
    <div class="reveal" style="margin-top:26px"><a class="btn btn-ghost" href="events.html" data-en="Event calendar →">تقویم رویدادها ←</a></div>
  </div>
</section>

<section>
  <div class="container center">
    <span class="eyebrow reveal" data-en="FAQ">سؤالات متداول</span>
    <h2 class="sec-title reveal" data-en-html="Questions you're <span class='grad-txt'>definitely asking</span>">پرسش‌هایی که <span class="grad-txt">حتماً برای شما پیش می‌آید</span></h2>
    <div style="max-width:820px;margin:0 auto;text-align:start;margin-top:34px">
    {faq_html()}
    </div>
  </div>
</section>

<section class="alt">
  <div class="container">
    <div class="cta-box reveal">
      <h2 class="sec-title" data-en-html="The first cohort is capped at <span class='grad-txt'>100 members</span>">ظرفیت نسل اول: فقط <span class="grad-txt">۱۰۰ عضو مؤسس</span></h2>
      <p class="sec-sub" style="margin-bottom:26px" data-en="Founding members get free matchmaking during the pilot and a direct role in shaping the network's culture. When the seats are gone, the door closes until the next cohort.">اعضای مؤسس در دورهٔ پایلوت از تطبیق رایگان بهره می‌برند و در شکل‌گیری فرهنگ شبکه نقش مستقیم دارند. صندلی‌ها که پر شود، در تا نسل بعدی بسته است.</p>
      <a class="btn btn-primary" href="join.html" data-en="Request your seat now →">همین حالا صندلی خود را بخواهید ←</a>
    </div>
  </div>
</section>
'''

# =============== WHY ===============
WHY_BODY = '''
<header class="art-hero art-hero-full" style="background-image:url('/assets/img/why-hero.jpg')">
  <div class="hs-shade" style="background:linear-gradient(to top,rgba(4,10,18,.97) 0%,rgba(4,10,18,.6) 48%,rgba(7,11,20,.2) 100%)"></div>
  <div class="container">
    <span class="kicker reveal" data-en="WHY HAMAFZA">چرا هم‌افزا؟</span>
    <h1 class="reveal" data-en-html="Because <span class='grad-txt'>1 + 1 &gt; 2</span> — when the connection is engineered">چون <span class="grad-txt" dir="ltr">۱ + ۱ &gt; ۲</span> — وقتی ارتباط مهندسی شده باشد</h1>
    <p class="hero-sub reveal" style="max-width:760px" data-en="Synergy = the right people in one room — with structure, trust and follow-up.">هم‌افزایی = آدم‌های درست در یک اتاق — با ساختار، اعتماد و پیگیری.</p>
    <div class="hero-cta reveal"><a class="btn btn-primary" href="#quiz" data-en="🧪 Test your current network">🧪 شبکهٔ فعلی‌تان را تست کنید</a><a class="btn btn-ghost" href="#compare" data-en="Skip to the honest comparison">برو به مقایسهٔ صادقانه</a></div>
  </div>
  <a class="art-scroll-hint" href="#proof" aria-label="ادامه"><span></span></a>
</header>
<section class="alt" style="padding:44px 0">
  <div class="container center">
    <span class="eyebrow reveal" data-en="FOUR NUMBERS THAT END THE DEBATE">چهار عددی که بحث را تمام می‌کنند</span>
    <h2 class="sec-title reveal" data-en-html="Referral is not a feeling — <span class='grad-txt'>it is arithmetic</span>">ارجاع یک «حس» نیست — <span class="grad-txt">یک حساب ساده است</span></h2>
    <div class="kill-grid">
      <div class="kill reveal"><b>۹۲٪</b><span data-en="Trust people place in a friend's recommendation — more than any ad (Nielsen)">اعتماد مردم به توصیهٔ یک آشنا — بیشتر از هر تبلیغ (Nielsen)</span></div>
      <div class="kill reveal"><b>۸۴٪</b><span data-en="Of B2B buying decisions start with a referral (LinkedIn)">از تصمیم‌های خرید B2B با یک ارجاع شروع می‌شود (LinkedIn)</span></div>
      <div class="kill reveal"><b>+۱۶٪</b><span data-en="Higher lifetime value of referred customers (Harvard Business Review, 10,000+ customers)">ارزش عمر بیشتر مشتریِ معرفی‌شده (HBR، بیش از ۱۰ هزار مشتری)</span></div>
      <div class="kill reveal"><b>۳۰۰</b><span data-en="Documented trust exchanges a 25-member chapter builds in one year — the HamAfza math">تبادل مستند اعتمادِ یک فصل ۲۵ نفره در یک سال — حساب هم‌افزا</span></div>
    </div>
    <div class="fig-wm reveal"><svg class="kill-chart reveal" viewBox="0 0 640 250" role="img" aria-label="نمودار ارزش عمر مشتری معرفی‌شده در برابر تبلیغاتی">
<text x="320" y="26" font-size="15" font-weight="800" text-anchor="middle" fill="currentColor" opacity=".9" data-en="Customer LTV (baseline: ad-acquired customer = 100)">ارزش عمر مشتری (پایه: مشتری تبلیغاتی = ۱۰۰)</text>
<line x1="90" y1="185" x2="590" y2="185" stroke="currentColor" stroke-opacity=".25" stroke-width="2"/>
<rect x="150" y="135" width="150" height="50" rx="10" fill="#8B7CF8" opacity=".9"/>
<text x="225" y="122" font-size="16" font-weight="800" text-anchor="middle" fill="#8B7CF8">۱۰۰</text>
<text x="225" y="212" font-size="13.5" text-anchor="middle" fill="currentColor" opacity=".75" data-en="Ad-acquired">مشتریِ تبلیغاتی</text>
<rect x="390" y="95" width="150" height="90" rx="10" fill="#2DD4A8"/>
<text x="465" y="82" font-size="16" font-weight="800" text-anchor="middle" fill="#2DD4A8" data-en="116 to 125">۱۱۶ تا ۱۲۵</text>
<text x="465" y="212" font-size="13.5" text-anchor="middle" fill="currentColor" opacity=".75" data-en="Referred">مشتریِ معرفی‌شده</text>
<text x="320" y="242" font-size="12" text-anchor="middle" fill="currentColor" opacity=".55" data-en="Source: Harvard Business Review study, 2011 — 10,000+ customers">مطالعهٔ هاروارد بیزینس ریویو، ۲۰۱۱ — بیش از ۱۰ هزار مشتری</text>
</svg></div>
    <p class="reveal" style="color:var(--dim);font-size:.8rem" data-en="Sources: Nielsen global trust survey · LinkedIn B2B buying report · Schmitt, Skiera &amp; Van den Bulte, Harvard Business Review 2011. All three are independent studies — not our claims.">منبع‌ها: نظرسنجی اعتماد Nielsen، گزارش خرید B2B لینکدین، مطالعهٔ ۲۰۱۱ هاروارد بیزینس ریویو (اشمیت، اسکیرا و فان دن بولته). هر سه مطالعهٔ مستقل‌اند — نه ادعای ما.</p>
  </div>
</section>
<div id="proof"></div>

<section>
  <div class="container center">
    <span class="eyebrow reveal" data-en="GLOBAL PROOF">اثبات جهانی</span>
    <h2 class="sec-title reveal" data-en-html="This model already works — <span class='grad-txt'>in 78 countries</span>">این مدل همین حالا کار می‌کند — <span class="grad-txt">در ۷۸ کشور</span></h2>
    <p class="sec-sub reveal" data-en="The weekly referral chapter model has proven itself across four decades and 78 countries: structured weekly meetings create serious business. These are the numbers we benchmark against, not numbers we invented:">مدل «فصل هفتگی ارجاع» طی چهار دهه در ۷۸ کشور اثبات شده است: جلسات هفتگی ساختارمند، کسب‌وکار جدی می‌سازند. این اعداد ما را برای بنچمارک، نه اعدادی که ساخته باشیم:</p>
    <div class="stats">
      <div class="stat reveal"><b data-en="355K+">۳۵۵ هزار+</b><span data-en="Members in global referral networks (2026)">عضو در شبکه‌های ارجاع جهانی (۲۰۲۶)</span></div>
      <div class="stat reveal"><b data-en="11,800+">۱۱٬۸۰۰+</b><span data-en="Weekly chapters">فصل هفتگی</span></div>
      <div class="stat reveal"><b data-en="17.8M">۱۷٫۸ میلیون</b><span data-en="Member referrals reported">ارجاع گزارش‌شدهٔ اعضا</span></div>
      <div class="stat reveal"><b data-en="$26.7B">۲۶٫۷ میلیارد دلار</b><span data-en="Member-generated business">کسب‌وکار تولیدی اعضا</span></div>
    </div>
    <p class="reveal" style="color:var(--dim);font-size:.8rem" data-en="Source: public self-reported statistics of global referral networks, 2026. Iran — with all its trading culture — still has no equivalent. We are building it.">منبع: آمار عمومی خوداظهاری شبکه‌های ارجاع جهانی، ۲۰۲۶. ایران — با همهٔ فرهنگ تجاری‌اش — هنوز معادلش را ندارد. ما در حال ساختنش هستیم.</p>
  </div>
</section>

<section class="alt">
  <div class="container center">
    <span class="eyebrow reveal" data-en="THE SYNERGY FORMULA">فرمول هم‌افزایی</span>
    <h2 class="sec-title reveal" data-en-html="<span class='grad-txt'>1 + 1 &gt; 2</span>, engineered">مهندسی‌شدهٔ <span class="grad-txt" dir="ltr">۱ + ۱ &gt; ۲</span></h2>
    <div class="syn-line reveal" data-en-html="<b>🏢 Your business</b> + <b>🤝 One verified network</b> = <b>🚀 <span class='grad-txt'>A pipeline that never sleeps</span></b>"><b>🏢 کسب‌وکار شما</b><span class="syn-op">+</span><b>🤝 یک شبکهٔ تأییدشده</b><span class="syn-op">=</span><b>🚀 <span class="grad-txt">پایپ‌لاینی که هرگز نمی‌خوابد</span></b></div>
    <div class="grid g3" style="text-align:start;margin-top:36px">
      <div class="card reveal"><div class="ic">🎲</div><h3 data-en="Introductions stop being luck">معرفی‌ها دیگر شانسی نیستند</h3><p data-en="Numeric needs, verified profiles and human matchmaking replace lottery-style word of mouth.">نیاز عددی، پروفایل تأییدشده و تطبیق انسانی جای بخت‌آزماییِ دهان‌به‌دهان را می‌گیرد.</p></div>
      <div class="card reveal"><div class="ic">🔊</div><h3 data-en="Signal beats noise">سیگنال بر نویز می‌چربد</h3><p data-en="No ad-walls: one industry per chapter means every handshake matters.">بدون دیوار تبلیغ: از هر صنعت یک عضو — هر دست‌دادن اهمیت دارد.</p></div>
      <div class="card reveal"><div class="ic">🔁</div><h3 data-en="Follow-up is owned">پیگیری مالکیت دارد</h3><p data-en="The 4-touch cycle (day 1 / 7 / 14 / 30) runs until a contract, partnership or a clear no.">چرخهٔ ۴ تماس (روز ۱/۷/۱۴/۳۰) تا قرارداد، شراکت یا «نه» شفاف ادامه دارد.</p></div>
    </div>
  </div>
</section>

<section id="quiz">
  <div class="container center">
    <span class="eyebrow reveal" data-en="INTERACTIVE TEST">تست تعاملی</span>
    <h2 class="sec-title reveal" data-en-html="Does your current network <span class='grad-txt'>actually work?</span>">آیا شبکهٔ فعلی شما <span class="grad-txt">واقعاً کار می‌کند؟</span></h2>
    <p class="sec-sub reveal" data-en="Five honest questions. No email required, nothing is stored — the score appears instantly.">پنج سؤال صادقانه. ایمیل نمی‌خواهیم، چیزی ذخیره نمی‌شود — امتیاز همان لحظه می‌آید.</p>
    <div class="quiz reveal" id="quizBox">
      <p class="quiz-hint" data-en="Tick every statement that is TRUE for you — each tick = 1 point out of 5. Answers are calculated only in your browser; nothing is sent or stored.">هر جمله‌ای که دربارهٔ شما «درست» است را تیک بزنید — هر تیک = ۱ امتیاز از ۵. پاسخ‌ها فقط در مرورگر شما محاسبه می‌شود؛ هیچ‌چیز ارسال یا ذخیره نمی‌شود.</p>
      <label><input type="checkbox" class="qk"> <span data-en="I can name 3 people in my network who could sell for me right now">الان می‌توانم ۳ نفر از شبکه‌ام را نام ببرم که از طرف من بفروشند</span></label>
      <label><input type="checkbox" class="qk"> <span data-en="My business need is written as a number (range, capacity, deadline)">نیاز کسب‌وکارم را عددی نوشته‌ام (بازه، ظرفیت، مهلت)</span></label>
      <label><input type="checkbox" class="qk"> <span data-en="Someone owns the follow-up of every introduction I make">پیگیری هر معرفیِ من مالک مشخص دارد</span></label>
      <label><input type="checkbox" class="qk"> <span data-en="I meet my core network on a fixed weekly rhythm">شبکهٔ اصلی‌ام را با ریتم ثابتِ هفتگی می‌بینم</span></label>
      <label><input type="checkbox" class="qk"> <span data-en="My industry seat is protected — competitors can't join my network table">صندلی صنعت من محفوظ است — رقیب نمی‌تواند سر میز شبکه‌ام بیاید</span></label>
      <div class="quiz-act">
        <button class="btn btn-primary" onclick="quizScore()" data-en="Show my score">امتیاز من را نشان بده</button>
        <div id="quizOut" style="font-weight:900;font-size:1.15rem"></div>
      </div>
    </div>
  </div>
</section>

<section class="alt" id="compare">
  <div class="container center">
    <span class="eyebrow reveal" data-en="THE HONEST COMPARISON">مقایسهٔ صادقانه</span>
    <h2 class="sec-title reveal" data-en-html="HamAfza vs. everything else <span class='grad-txt'>you've tried</span>">هم‌افزا در برابر <span class="grad-txt">هر چیز دیگری که امتحان کرده‌اید</span></h2>
    <p class="sec-sub reveal" data-en="Including the options you already use. We list what they do well — and what only an organization with weekly structure can do.">از جمله گزینه‌هایی که امروز برای ارتباط تجاری دارید. هرچه آن‌ها خوب انجام می‌دهند را می‌نویسیم — و هرچه فقط یک سازمان با ساختار هفتگی می‌تواند انجام دهد.</p>
    <div class="tbl-wrap reveal">
      <table>
        <tr><th data-en="Capability">قابلیت</th><th data-en="HamAfza">هم‌افزا</th><th data-en="Telegram groups">گروه تلگرامی</th><th data-en="LinkedIn">لینکدین</th><th data-en="Typical event">رویداد معمول</th><th data-en="Iranian matching platforms">پلتفرم‌های تطبیق ایرانی</th></tr>
        <tr><td data-en="Structured opportunity records (numeric need, capacity, priority)">ثبت ساختارمند فرصت‌ها (نیاز عددی، ظرفیت، اولویت)</td><td class="yes">✓</td><td class="no">✗</td><td class="no">✗</td><td class="no">✗</td><td class="yes">✓</td></tr>
        <tr><td data-en="Verified members (identity, license, track record)">اعتبارسنجی اعضا (هویت، پروانه، سابقه)</td><td class="yes">✓</td><td class="no">✗</td><td class="no">✗</td><td class="no">✗</td><td class="yes">✓</td></tr>
        <tr><td data-en="Human-powered targeted matchmaking">تطبیق هدفمند انسانی</td><td class="yes">✓</td><td class="no">✗</td><td class="no">✗</td><td class="no">✗</td><td class="yes">✓</td></tr>
        <tr><td data-en="Weekly chapter meetings on a fixed agenda">جلسهٔ هفتگی فصل با دستور جلسهٔ ثابت</td><td class="yes">✓</td><td class="no">✗</td><td class="no">✗</td><td class="no">✗</td><td class="no">✗</td></tr>
        <tr><td data-en="Exclusive industry seat (competitor-proof)">صندلی انحصاری صنعت (مقاوم به رقیب)</td><td class="yes">✓</td><td class="no">✗</td><td class="no">✗</td><td class="no">✗</td><td class="no">✗</td></tr>
        <tr><td data-en="Owned follow-up cycle until a real outcome">چرخهٔ پیگیری مالکیت‌دار تا نتیجهٔ واقعی</td><td class="yes">✓</td><td class="no">✗</td><td class="no">✗</td><td class="no">✗</td><td class="no">✗</td></tr>
        <tr><td data-en="Weekly need lights + structured 1-2-1s">نور نیاز هفتگی + گفتگوهای ساختارمند ۱-۲-۱</td><td class="yes">✓</td><td class="no">✗</td><td class="no">✗</td><td class="no">✗</td><td class="no">✗</td></tr>
        <tr><td data-en="Member education &amp; certification track">آموزش و مسیر گواهینامهٔ اعضا</td><td class="yes">✓</td><td class="no">✗</td><td class="no">✗</td><td class="no">✗</td><td class="no">✗</td></tr>
        <tr><td data-en="Weekly networking-skill education">آموزش هفتگی مهارت شبکه‌سازی</td><td class="yes">✓</td><td class="no">✗</td><td class="no">✗</td><td class="no">✗</td><td class="no">✗</td></tr>
        <tr><td data-en="Monthly events + specialized industry sessions">رویداد ماهانه + نشست تخصصی صنایع</td><td class="yes">✓</td><td class="no">✗</td><td class="no">✗</td><td class="yes">✓</td><td class="no">✗</td></tr>
        <tr><td data-en="Referrals &amp; follow-up recorded in an internal ledger">ثبت ارجاع و پیگیری در دفتر داخلی</td><td class="yes">✓</td><td class="no">✗</td><td class="no">✗</td><td class="no">✗</td><td class="no">✗</td></tr>
        <tr><td data-en="Success fee only after a real outcome">کارمزد موفقیت — فقط پس از نتیجهٔ واقعی</td><td class="yes">✓</td><td class="no">✗</td><td class="no">✗</td><td class="no">✗</td><td class="no">✗</td></tr>
        <tr><td data-en="Periodic opportunity-progress reports">گزارش دوره‌ای پیشرفت فرصت‌ها</td><td class="yes">✓</td><td class="no">✗</td><td class="no">✗</td><td class="no">✗</td><td class="no">✗</td></tr>
        <tr><td data-en="Corporate seats for holdings &amp; distributors">صندلی سازمانی برای هلدینگ‌ها و توزیع‌کنندگان</td><td class="yes">✓</td><td class="no">✗</td><td class="no">✗</td><td class="no">✗</td><td class="yes">✓</td></tr>
        <tr><td data-en="Transparent pricing on the site">قیمت‌گذاری شفاف روی سایت</td><td class="yes">✓</td><td class="yes">✓</td><td class="yes">✓</td><td class="yes">✓</td><td class="no">✗</td></tr>
        <tr><td data-en="Fully bilingual (fa/en)">کاملاً دوزبانه (فا/en)</td><td class="yes">✓</td><td class="yes">✓</td><td class="yes">✓</td><td class="no">✗</td><td class="no">✗</td></tr>
      </table>
    </div>
    <p class="reveal" style="color:var(--dim);font-size:.8rem;margin-top:10px" data-en="Based on publicly available information, December 2026. Matching platforms are not our enemy; luck is.">بر اساس اطلاعات عمومی، دسامبر ۲۰۲۶. پلتفرم تطبیق دشمن ما نیست؛ شانس است.</p>
  </div>
</section>

<section class="alt">
  <div class="container">
    <span class="eyebrow reveal" data-en="ZERO TO HUNDRED">از صفر تا صد</span>
    <h2 class="sec-title reveal" data-en-html="The full <span class='grad-txt'>zero-to-hundred</span> map — benchmarked on BNI, built for Iran">نقشهٔ کامل <span class="grad-txt">صفر تا صد</span> — benchmark روی BNI، ساخته برای ایران</h2>
    <p class="reveal" style="color:var(--muted);text-align:justify" data-en="Seven steps, from the founding core group to traffic-light accountability: chapter birth, the membership funnel, the Member Success Program, the 60-minute weekly meeting, the referral machine with TYFCB, GAINS 1-2-1s, and the Power of One. Every step runs on a live tool of this platform.">هفت گام، از هستهٔ اولیه تا چراغ فعالیت: تولد فصل، قیف عضویت، دورهٔ موفقیت عضو، جلسهٔ هفتگی ۶۰ دقیقه‌ای، ماشین ارجاع با TYFCB، تک‌به‌تک GAINS و قانون یک. هر گام روی یک ابزار زندهٔ همین پلتفرم اجرا می‌شود.</p>
    <div style="display:flex;gap:10px;flex-wrap:wrap;margin-top:18px">
      <a class="btn btn-primary" href="zero-to-hundred.html" data-en="Open the zero-to-hundred map →">بازکردن نقشهٔ صفر تا صد ←</a>
      <a class="btn btn-ghost" href="chapters.html" data-en="Chapter seats">صندلی‌های فصل</a>
    </div>
  </div>
</section>

<section>
  <div class="container">
    <div class="grid g2" style="align-items:center">
      <div>
        <span class="eyebrow reveal" data-en="PLATFORM VS ORGANIZATION">پلتفرم یا سازمان؟</span>
        <h2 class="sec-title reveal" data-en-html="A platform matches you <span class='grad-txt'>once</span>. A chapter <span class='grad-txt'>keeps showing up</span>.">پلتفرم‌ها یک‌بار <span class="grad-txt">تطبیق می‌دهند</span>. فصل هم‌افزا <span class="grad-txt">همیشه حاضر است</span>.</h2>
        <p class="reveal" style="color:var(--muted);text-align:justify" data-en="A platform match is a moment; a HamAfza chapter is a system — weekly ritual, exclusive seat and owned follow-up.">تطبیقِ پلتفرمی یک لحظه است؛ فصل هم‌افزا یک سیستم است — آیین هفتگی، صندلی انحصاری، پیگیری مالکیت‌دار.</p>
        <div style="display:flex;gap:10px;flex-wrap:wrap;margin-top:18px">
          <a class="btn btn-primary" href="chapters.html" data-en="See the chapters →">فصل‌ها را ببینید ←</a>
          <a class="btn btn-ghost" href="guide.html" data-en="Read the full networking guide">راهنمای کامل شبکه‌سازی</a>
        </div>
    </div>
  </div>
</section>

<section class="alt">
  <div class="container center">
    <span class="eyebrow reveal" data-en="HOW YOU JOIN">چطور عضو می‌شوید؟</span>
    <h2 class="sec-title reveal" data-en-html="Four steps — <span class='grad-txt'>no pressure</span>">چهار قدم — <span class="grad-txt">بدون هیچ فشاری</span></h2>
    <p class="sec-sub reveal" data-en="The same low-pressure path the world's largest referral organization uses, localized for Iran: experience first, decide later.">همان مسیر کم‌فشارِ بزرگ‌ترین سازمان ارجاع جهان، بومی‌شده برای ایران: اول تجربه، بعد تصمیم.</p>
    <div class="grid g4" style="text-align:start;margin-top:30px">
      <div class="card reveal"><div class="ic">۱</div><h3 data-en="Visit a chapter for free">بازدید رایگان از یک فصل</h3><p data-en="Join one weekly session as a guest — up to two times — and see the referrals happen live. You decide with your own eyes.">به‌عنوان مهمان در یک جلسهٔ هفتگی حاضر شوید — تا دو بار — و ارجاع‌ها را زنده ببینید. با چشم خودتان تصمیم می‌گیرید.</p></div>
      <div class="card reveal"><div class="ic">۲</div><h3 data-en="Get validated">اعتبارسنجی شوید</h3><p data-en="Identity, license and track record — a short interview with the membership committee keeps the table trustworthy.">هویت، پروانه و سابقه — یک مصاحبهٔ کوتاه با کمیتهٔ عضویت، میز را قابل‌اعتماد نگه می‌دارد.</p></div>
      <div class="card reveal"><div class="ic">۳</div><h3 data-en="Own your industry seat">صندلی صنعت‌تان را بگیرید</h3><p data-en="One member per industry. Once you sit, your competitor waits outside — that seat is your growth engine.">از هر صنعت یک عضو. وقتی نشستید، رقیب‌تان پشت در می‌ماند — آن صندلی موتور رشد شماست.</p></div>
      <div class="card reveal"><div class="ic">۴</div><h3 data-en="Grow with the compounding loop">با حلقهٔ مرکب رشد کنید</h3><p data-en="Weekly need lights, structured 1-2-1s and the 4-touch follow-up turn your seat into a pipeline.">نور نیاز هفتگی، گفتگوهای ساختارمند تک‌به‌تک و چرخهٔ ۴ تماس، صندلی شما را به خط تولید تبدیل می‌کنند.</p></div>
    </div>
    <div class="hero-cta reveal" style="justify-content:center;margin-top:34px">
      <a class="btn btn-primary" href="join.html" data-en="Request your invitation →">درخواست دعوت‌نامهٔ خود را ثبت کنید ←</a>
      <a class="btn btn-ghost" href="contact.html" data-en="Ask a question first">اول سؤال‌هایم را بپرسم</a>
    </div>
  </div>
</section>
      </div>
      <div class="stats" style="grid-template-columns:1fr">
        <div class="stat reveal"><b>۲</b><span data-en="Guest meetings before you decide — no pressure">جلسهٔ مهمان پیش از تصمیم — بدون فشار</span></div>
        <div class="stat reveal"><b>۱</b><span data-en="Industry per chapter — your seat is protected">صنعت در هر فصل — صندلی‌تان محفوظ است</span></div>
        <div class="stat reveal"><b>۴</b><span data-en="Follow-up touches behind every introduction">تماس پیگیری پشت هر معرفی</span></div>
        <div class="stat reveal"><b>۶۰</b><span data-en="Minutes a week — that is the whole ritual">دقیقه در هفته — تمام آیین همین است</span></div>
      </div>
    </div>
  </div>
</section>

<section class="alt">
  <div class="container">
    <div class="cta-box reveal">
      <h2 class="sec-title" data-en="Stop hoping. Start engineering.">از امیدواری دست بکشید. مهندسی کنید.</h2>
      <p class="sec-sub" data-en="You can't control luck. You can control structure, trust and follow-up — that is HamAfza.">شانس را نمی‌شود کنترل کرد؛ ساختار، اعتماد و پیگیری را می‌شود — این هم‌افزاست.</p>
      <div style="display:flex;gap:12px;justify-content:center;flex-wrap:wrap">
        <a class="btn btn-primary" href="join.html" data-en="Apply for founding membership">درخواست عضویت مؤسس</a>
        <a class="btn btn-ghost" href="events.html" data-en="Visit as a guest first">اول به‌عنوان مهمان بیایید</a>
      </div>
    </div>
  </div>
</section>

<script>
function quizScore(){
  var n=document.querySelectorAll('.qk:checked').length, out=document.getElementById('quizOut'), box=document.getElementById('quizBox');
  var en=document.documentElement.lang==='en';
  var msg, col;
  if(en){
    if(n<=1){msg='0 out of 5 — your network is luck, not a system. This is exactly the gap HamAfza was built to close.'; col='#E5626E'}
    else if(n<=2){msg='1 to 2 out of 5 — you are part of the way there; weekly rhythm and owned follow-up are missing.'; col='#F6B352'}
    else if(n<=3){msg='3 out of 5 — your network is semi-active; with the right structure it multiplies.'; col='#4FA8F8'}
    else if(n===4){msg='4 out of 5 — very good! Only one piece of the system is missing.'; col='#85ced1'}
    else {msg='5 out of 5 — your network IS a system! You are a golden candidate for the founding seat.'; col='#2DD4A8'}
    out.innerHTML='<span style="color:'+col+'">'+n+' / 5 — '+msg+'</span>';
    return;
  }
  if(n<=1){msg='۰ از ۵ — شبکه‌تان شانس است، نه سیستم. دقیقاً همین شکاف است که هم‌افزا برای بستنش ساخته شده.'; col='#E5626E'}
  else if(n<=2){msg='۲ از ۵ — شما بخشی از راه را رفته‌اید؛ ریتم هفتگی و پیگیری مالکیت‌دار جا مانده است.'; col='#F6B352'}
  else if(n<=3){msg='۳ از ۵ — شبکهٔ شما نیمه‌فعال است؛ با ساختار درست، همین شبکه چند برابر می‌شود.'; col='#4FA8F8'}
  else if(n===4){msg='۴ از ۵ — بسیار خوب! فقط یک قطعه از سیستم کم است.'; col='#85ced1'}
  else {msg='۵ از ۵ — شبکهٔ شما سیستم است! شما کاندیدای طلایی صندلی مؤسس هم‌افزا هستید.'; col='#2DD4A8'}
  out.innerHTML='<span style="color:'+col+'">'+n+' / ۵ — '+msg+'</span>';
}
</script>
'''
FEATURES_BODY = f'''
<header class="page-head"><div class="container">
<span class="kicker reveal" data-en="FEATURES">امکانات</span>
<h1 class="reveal" data-en-html="Everything a networking organization needs — <span class='grad-txt'>in one place</span>">هرچه یک سازمان شبکه‌سازی لازم دارد — <span class="grad-txt">در یک‌جا</span></h1>
<p class="hero-sub reveal" data-en="Ten working features, chosen from the best networking tools worldwide, adapted for Iranian B2B businesses — all bilingual, all privacy-first.">ده فیچر کاربردی، انتخاب‌شده از بهترین ابزارهای شبکه‌سازی دنیا و بومی‌سازی‌شده برای کسب‌وکارهای B2B ایرانی — همه دوزبانه، همه حریم‌خصوصی‌محور.</p>
</div></header>

<section><div class="container">
<div class="grid g3">
  <div class="card reveal"><div class="ic">🎯</div><h3 data-en="1. Structured Opportunity Hub">۱. مرکز فرصت B2B ساختارمند</h3><p data-en="Members record opportunities with a numeric need, available capacity, cooperation priority and deadline. Matching reads data, not vibes — like Smart Connect — but with a human team behind it.">اعضا فرصت‌ها را با نیاز عددی، ظرفیت موجود، اولویت همکاری و مهلت ثبت می‌کنند. تطبیق روی داده می‌خواند، نه بر حس — مثل Smart Connect اما با تیم انسانی پشتش.</p></div>
  <div class="card reveal"><div class="ic">🛡️</div><h3 data-en="2. Verified Member Directory">۲. دایرکتوری اعضای اعتبارسنجی‌شده</h3><p data-en="The first cohort is invitation-only. From month six: business-license match, owner identity and activity history are verified — the trust layer every Iranian B2B platform lacks.">نسل اول فقط دعوتی است. از ماه ششم: تطابق پروانهٔ کسب، هویت صاحبان و سابقهٔ فعالیت اعتبارسنجی می‌شود — لایهٔ اعتمادی که هیچ پلتفرم B2B ایرانی ندارد.</p></div>
  <div class="card reveal"><div class="ic">🤝</div><h3 data-en="3. Human-Powered Matchmaking">۳. تطبیق هدفمند انسانی</h3><p data-en="A specialist team reviews every recorded need and introduces both sides directly to decision-makers — no middlemen, no blind contact dumps.">تیم متخصص هر نیاز ثبت‌شده را بررسی می‌کند و دو طرف را مستقیم به تصمیم‌گیرندگان معرفی می‌کند — بدون واسطه، بدون لیست‌های کورکورانهٔ مخاطب.</p></div>
  <div class="card reveal"><div class="ic">🔁</div><h3 data-en="4. Weekly Referral Meetings">۴. جلسات هفتگی ارجاع</h3><p data-en="The proven format, localized: education moment, 60-second member introductions, referral exchange and tracked follow-up — every week, per city chapter.">فرمت اثبات‌شدهٔ بومی‌سازی‌شده: لحظهٔ آموزش، معرفی ۶۰ ثانیه‌ای اعضا، تبادل ارجاع و پیگیری ثبت‌شده — هر هفته، در هر فصل شهری.</p></div>
  <div class="card reveal"><div class="ic">🪑</div><h3 data-en="5. Industry-Exclusive Seats">۵. صندلی انحصاری هر صنعت</h3><p data-en="One seat per industry in each chapter. Your direct competitor cannot sit at the table — so members actually share referrals openly. That single rule is what makes it work.">در هر فصل فقط یک صندلی برای هر صنعت. رقیب مستقیم شما سر میز جایی ندارد — پس اعضا واقعاً ارجاع‌هایشان را علنی به اشتراک می‌گذارند. همین یک قاعده راز کارکرد این مدل است.</p></div>
  <div class="card reveal"><div class="ic">📋</div><h3 data-en="6. GAINS Profiles">۶. پروفایل GAINS</h3><p data-en="Goals, Accomplishments, Interests, Network, Skills — the classic profiling method that turns a business card into a referral engine. Members learn each other deeply enough to sell on each other's behalf.">اهداف، دستاوردها، علایق، شبکه، مهارت‌ها — روش کلاسیک پروفایلینگ که یک کارت ویزیت را به موتور ارجاع تبدیل می‌کند. اعضا آن‌قدر یکدیگر را عمیق می‌شناسند که جای هم فروش کنند.</p></div>
  <div class="card reveal"><div class="ic">💬</div><h3 data-en="7. Community Q&amp;A">۷. پرسش‌وپاسخ تخصصی جامعه</h3><p data-en="Ask Iran's operators anything — pricing, distribution, exports, hiring. Answers from verified members, not anonymous commenters. From A proven playbook.">از اپراتورهای ایرانی هر بپرسید — قیمت‌گذاری، توزیع، صادرات، استخدام. پاسخ از اعضای اعتبارسنجی‌شده، نه کامنت‌های ناشناس. برگرفته از یک کتاب بازی اثبات‌شده.</p></div>
  <div class="card reveal"><div class="ic">🧲</div><h3 data-en="8. Smart Connect">۸. تطبیق هوشمند (Smart Connect)</h3><p data-en="The engine continuously surfaces the members most relevant to your goals — between meetings, without you searching.">موتور، مرتبط‌ترین اعضا با اهداف شما را مداوم پیشنهاد می‌دهد — بین جلسات، بدون اینکه خودتان جست‌وجو کنید.</p></div>
  <div class="card reveal"><div class="ic">🎪</div><h3 data-en="9. Events, Sessions &amp; Firesides">۹. رویدادها، نشست‌ها و گفتگوهای تخصصی</h3><p data-en="Monthly networking events, 10-minute member presentations with chapter brainstorming, and unfiltered fireside chats with top Iranian operators.">ایونت شبکه‌سازی ماهانه، ارائه‌های ۱۰ دقیقه‌ای اعضا با بارش ایدهٔ فصل، و گفتگوهای بی‌واسطه با اپراتورهای برتر ایران.</p></div>
  <div class="card reveal"><div class="ic">🎓</div><h3 data-en="10. HamAfza Academy">۱۰. آکادمی هم‌افزا</h3><p data-en="Practical training on structured networking, the 4-touch follow-up, GAINS profiling and referral etiquette — because the system only works when members play it well.">آموزش کاربردی شبکه‌سازی ساختارمند، پیگیری ۴ تماس، پروفایل GAINS و آداب ارجاع — چون سیستم فقط وقتی کار می‌کند که اعضا درست بازی‌اش کنند.</p></div>
</div>
<div class="card reveal" style="margin-top:26px;border-color:rgba(139,124,248,.4)">
  <h3 style="color:var(--acc3)" data-en="🧭 On the roadmap">🧭 در نقشهٔ راه</h3>
  <p data-en="Official verification system (month 6) · Professional subscriptions (month 6) · Mobile app (year 2) · City chapters beyond Tehran/Isfahan/Fars (year 1) · Corporate plans.">سیستم اعتبارسنجی رسمی (ماه ۶) · اشتراک حرفه‌ای (ماه ۶) · اپ موبایل (سال ۲) · فصل‌های شهری فراتر از تهران/اصفهان/فارس (سال ۱) · پلن‌های سازمانی.</p>
</div>
</div></section>

<section class="alt"><div class="container">
  <div class="cta-box reveal">
    <h2 class="sec-title" data-en-html="Features only matter when <span class='grad-txt'>the seats are filled</span>">امکانات فقط وقتی اهمیت دارند که <span class="grad-txt">صندلی‌ها پر باشند</span></h2>
    <a class="btn btn-primary" href="join.html" style="margin-top:18px" data-en="Join the first cohort →">به نسل اول بپیوندید ←</a>
  </div>
</div></section>

<section class="alt"><div class="container center">
<span class="eyebrow reveal" data-en="NEW — ADDED IN 1405">جدید — افزوده‌شده در ۱۴۰۵</span>
<h2 class="sec-title reveal" data-en-html="Eight more tools, <span class='grad-txt'>from the best of global networking practice</span>">هشت ابزار برتر <span class="grad-txt">شبکه‌سازی</span></h2>
<p class="sec-sub reveal" data-en="We studied the best networking tools worldwide, feature by feature. Everything below is localized for Iran — nothing copied blindly.">بهترین ابزارهای شبکه‌سازی دنیا را فیچر به فیچر بررسی کردیم. همهٔ موارد زیر حاصل همان مطالعه است — بومی‌شده برای ایران، هیچ‌چیز کورکورانه کپی نشده.</p>
<div class="grid g4" style="text-align:start;margin-top:34px">
<div class="card reveal"><div class="ic">🗺️</div><h3 data-en="11. Chapter Map &amp; Start-a-Chapter">۱۱. نقشهٔ فصل‌ها و راه‌اندازی فصل</h3><p data-en="Chapter discovery, Iranian edition: find your city's chapter, see open industry seats, or lead one yourself.">نسخهٔ ایرانیِ کشف فصل: فصل شهرتان را پیدا کنید، صندلی‌های آزاد صنعت را ببینید یا خودتان رهبری کنید.</p></div>
<div class="card reveal"><div class="ic">🚦</div><h3 data-en="12. Weekly Need Lights">۱۲. نور نیاز هفتگی</h3><p data-en="Traffic lights: green = searching, yellow = need a resource, red = sensitive, 1-on-1 only. Declared every week.">چراغ‌های ترافیکی: سبز = در جست‌وجو، زرد = منبع لازم دارم، قرمز = حساس، فقط گفتگوی دونفره. هر هفته اعلام می‌شود.</p></div>
<div class="card reveal"><div class="ic">🕺</div><h3 data-en="13. Structured 1-2-1s">۱۳. گفتگوهای ساختارمند ۱-۲-۱</h3><p data-en="The classic dance card: two members, one hour, GAINS questions — scheduled weekly and tracked.">کارت رقص کلاسیک: دو عضو، یک ساعت، سؤال‌های GAINS — هر هفته برنامه‌ریزی و ردیابی می‌شود.</p></div>
<div class="card reveal"><div class="ic">🧑‍🤝‍🧑</div><h3 data-en="14. Peer Advisory Circles">۱۴. گروه‌های هم‌تا</h3><p data-en="Small peer circles of 5-7 non-competing owners: 5-7 non-competing owners solving real business problems together.">گروه‌های کوچک هم‌تا: ۵ تا ۷ صاحب کسب‌وکارِ غیررقبی که مشکلات واقعی را با هم حل می‌کنند.</p></div>
<div class="card reveal"><div class="ic">⭐</div><h3 data-en="15. Member Recommendations">۱۵. توصیه‌های اعضا</h3><p data-en="Verified members endorse each other's work — public, real and tied to a real business record.">اعضای تأییدشده کار همدیگر را توصیه می‌کنند — عمومی، واقعی و متصل به سابقهٔ تجاری واقعی.</p></div>
<div class="card reveal"><div class="ic">🎁</div><h3 data-en="16. Member-to-Member Offers">۱۶. پیشنهادهای عضو به عضو</h3><p data-en="Members offer exclusive discounts and services to fellow members — the network pays you back.">اعضا به هم‌شبکه‌ای‌ها تخفیف و خدمات انحصاری می‌دهند — شبکه خودش به شما برمی‌گردد.</p></div>
<div class="card reveal"><div class="ic">📅</div><h3 data-en="17. RSVP Calendar &amp; Archive">۱۷. تقویم RSVP و آرشیو</h3><p data-en="Full event discovery: full event calendar with attendee counts, online and in-person filters, and a searchable archive.">کشف کامل رویدادها: تقویم رویدادها با شمار شرکت‌کنندگان، فیلتر آنلاین/حضوری و آرشیو قابل‌جست‌وجو.</p></div>
<div class="card reveal"><div class="ic">🏙️</div><h3 data-en="18. City &amp; Industry Directory">۱۸. دایرکتوری شهری و صنعتی</h3><p data-en="Find verified members by city and industry — with full event discovery's city pages, but for B2B trust, not hobbies.">یافتن اعضای تأییدشده بر اساس شهر و صنعت — مثل صفحات شهری برای اعتماد B2B، نه سرگرمی.</p></div>
</div>
<div class="reveal" style="margin-top:26px;display:flex;gap:12px;justify-content:center;flex-wrap:wrap">
<a class="btn btn-primary" href="chapters.html" data-en="Explore the chapters →">فصل‌ها را کشف کنید ←</a>
<a class="btn btn-ghost" href="academy.html" data-en="See the Academy">آکادمی را ببینید</a>
</div>
</div></section>
'''

# =============== EVENTS ===============
EVENTS_BODY = f'''
<header class="page-head"><div class="container">
<span class="kicker reveal" data-en="EVENTS &amp; SESSIONS">رویدادها و نشست‌ها</span>
<h1 class="reveal" data-en-html="Where the network <span class='grad-txt'>meets for real</span>">جایی که شبکه <span class="grad-txt">واقعاً همدیگر را می‌بیند</span></h1>
<p class="hero-sub reveal" data-en="Networking events, industry deep-dive sessions, expert fireside chats and weekly chapter meetings — online and in-person, in Persian and English.">ایونت‌های شبکه‌سازی، نشست‌های تخصصی صنایع، گفتگوهای تخصصی با متخصصان و جلسات هفتگی فصل‌ها — حضوری و آنلاین، به فارسی و انگلیسی.</p>
</div></header>

<section><div class="container center">
<span class="eyebrow reveal" data-en="FOUR FORMATS">چهار قالب</span>
<h2 class="sec-title reveal" data-en-html="Every format has <span class='grad-txt'>one job: real outcomes</span>">هر قالب فقط یک کار دارد: <span class="grad-txt">نتیجهٔ واقعی</span></h2>
<div class="grid g4" style="text-align:start;margin-top:36px">
  <div class="card reveal"><div class="ic">🎪</div><h3 data-en="Monthly Networking Event">ایونت شبکه‌سازی ماهانه</h3><p data-en="«Mix &amp; Match night» — structured matchmaking with verified members: speed-networking rounds, opportunity wall and follow-up commitments.">«شب آمیزی و تطبیق» — شبکه‌سازی ساختارمند با اعضای اعتبارسنجی‌شده: دورهای شبکه‌سازی سریع، دیوار فرصت‌ها و تعهدات پیگیری.</p></div>
  <div class="card reveal"><div class="ic">🧠</div><h3 data-en="Industry Deep-Dive Session">نشست تخصصی صنایع</h3><p data-en="One member presents for 10 minutes; their chapter brainstorms leads, partners and improvements — the classic «education + presentation» format.">یک عضو ۱۰ دقیقه ارائه می‌دهد؛ فصلش برایش سرنخ، شریک و ایدهٔ بهبود تولید می‌کند — فرمت کلاسیک «آموزش + ارائه».</p></div>
  <div class="card reveal"><div class="ic">🔥</div><h3 data-en="Expert Fireside Chat">گفتگوی تخصصی</h3><p data-en="Unfiltered conversations with Iran's top operators about sales, growth, exports and failure — questions from members, answers from the trenches.">گفت‌وگوی بی‌واسطه با اپراتورهای برتر ایران دربارهٔ فروش، رشد، صادرات و شکست — سؤال از اعضا، جواب از میدان عمل.</p></div>
  <div class="card reveal"><div class="ic">🔁</div><h3 data-en="Weekly Chapter Meeting">جلسهٔ هفتگی فصل</h3><p data-en="The engine room: 60 minutes, strict agenda, referral exchange — every week in every city chapter.">اتاق موتور: ۶۰ دقیقه، دستور جلسهٔ سفت، تبادل ارجاع — هر هفته در هر فصل شهری.</p></div>
</div>
</div></section>

<section class="alt"><div class="container center">
<span class="eyebrow reveal" data-en="THE 60-MINUTE AGENDA">دستور جلسهٔ ۶۰ دقیقه‌ای</span>
<h2 class="sec-title reveal" data-en-html="Why our meetings <span class='grad-txt'>produce referrals</span>">چرا جلسات ما <span class="grad-txt">ارجاع تولید می‌کنند</span></h2>
<div class="tbl-wrap reveal" style="margin-top:34px;text-align:start">
<table>
<tr><th data-en="Time">زمان</th><th data-en="Agenda">برنامه</th><th data-en="Purpose">هدف</th></tr>
<tr><td data-en="15 min">۱۵ دقیقه</td><td data-en="Open networking + coffee">شبکه‌سازی آزاد + پذیرایی</td><td data-en="Arrive early, warm up real conversations">زود برسید، گفت‌وگوهای واقعی گرم شود</td></tr>
<tr><td data-en="10 min">۱۰ دقیقه</td><td data-en="Networking education moment">لحظهٔ آموزش شبکه‌سازی</td><td data-en="One practical skill per week (GAINS, follow-up, profiling)">هر هفته یک مهارت کاربردی (GAINS، پیگیری، پروفایلینگ)</td></tr>
<tr><td data-en="15 min">۱۵ دقیقه</td><td data-en="60-second member introductions">معرفی ۶۰ ثانیه‌ای اعضا</td><td data-en="Everyone states their exact need this week">هر کس نیاز دقیق این هفته‌اش را می‌گوید</td></tr>
<tr><td data-en="10 min">۱۰ دقیقه</td><td data-en="Referral &amp; opportunity exchange">تبادل ارجاع و فرصت</td><td data-en="Referral slips recorded in the CRM">برگه‌های ارجاع در CRM ثبت می‌شود</td></tr>
<tr><td data-en="5 min">۵ دقیقه</td><td data-en="Follow-up report">گزارش پیگیری</td><td data-en="Outcomes of last week's introductions">نتیجهٔ معرفی‌های هفتهٔ قبل</td></tr>
<tr><td data-en="5 min">۵ دقیقه</td><td data-en="Guest visitors + closing">مهمانان + جمع‌بندی</td><td data-en="Visitors experience one meeting before applying">مهمان‌ها قبل از درخواست عضویت، یک جلسه را تجربه می‌کنند</td></tr>
</table>
</div>
</div></section>

<section><div class="container center">
<span class="eyebrow reveal" data-en="PILOT PROGRAM">برنامهٔ پایلوت</span>
<h2 class="sec-title reveal" data-en-html="The first 90 days — <span class='grad-txt'>draft calendar</span>">۹۰ روز اول — <span class="grad-txt">تقویم پیش‌نویس</span></h2>
<p class="sec-sub reveal" data-en="The pilot program plan; dates are confirmed with members each month. Format: hybrid (Tehran in-person + online for other cities).">برنامهٔ پایلوت؛ تاریخ‌ها هر ماه با اعضا نهایی می‌شود. قالب: ترکیبی (حضوری تهران + آنلاین برای شهرهای دیگر).</p>
<div class="tbl-wrap reveal">
<table>
<tr><th data-en="Week">هفته</th><th data-en="Event">رویداد</th><th data-en="Format">قالب</th><th data-en="Focus">تمرکز</th></tr>
<tr><td data-en="Week 1">هفتهٔ ۱</td><td data-en="Founding members onboarding — GAINS workshop">کارگاه GAINS و راه‌اندازی اعضای مؤسس</td><td data-en="Online">آنلاین</td><td data-en="Profiles + referrals rules">پروفایل‌ها + قواعد ارجاع</td></tr>
<tr><td data-en="Week 2">هفتهٔ ۲</td><td data-en="First weekly chapter meeting">اولین جلسهٔ هفتگی فصل</td><td data-en="Hybrid">ترکیبی</td><td data-en="60-second intros">معرفی‌های ۶۰ ثانیه‌ای</td></tr>
<tr><td data-en="Week 4">هفتهٔ ۴</td><td data-en="Fireside chat #1 — selling B2B in Iran">گفتگوی تخصصی ۱ — فروش B2B در ایران</td><td data-en="Online">آنلاین</td><td data-en="Sales systems">سیستم‌های فروش</td></tr>
<tr><td data-en="Week 6">هفتهٔ ۶</td><td data-en="Industry session — manufacturing &amp; distribution">نشست صنایع — تولید و توزیع</td><td data-en="Tehran">تهران</td><td data-en="Agent networks">شبکه‌های نمایندگی</td></tr>
<tr><td data-en="Week 8">هفتهٔ ۸</td><td data-en="Monthly networking event #1">اولین ایونت شبکه‌سازی ماهانه</td><td data-en="Tehran">تهران</td><td data-en="Mix &amp; Match night">شب آمیزی و تطبیق</td></tr>
<tr><td data-en="Week 10">هفتهٔ ۱۰</td><td data-en="Fireside chat #2 — exports &amp; partnerships">گفتگوی تخصصی ۲ — صادرات و شراکت</td><td data-en="Online">آنلاین</td><td data-en="Cross-border B2B">B2B فرامرزی</td></tr>
<tr><td data-en="Week 12">هفتهٔ ۱۲</td><td data-en="Pilot review — outcomes, numbers, revisions">بازبینی پایلوت — نتایج، اعداد، بازنگری‌ها</td><td data-en="Hybrid">ترکیبی</td><td data-en="Accountability report">گزارش پاسخگویی</td></tr>
</table>
</div>
<div class="reveal" style="margin-top:26px;display:flex;gap:12px;justify-content:center;flex-wrap:wrap">
<a class="btn btn-primary" href="contact.html" data-en="Reserve a visitor seat →">رزرو صندلی مهمان ←</a>
<a class="btn btn-ghost" href="https://t.me/AmirMotefaker" target="_blank" rel="noopener" data-en="Get calendar updates on Telegram">دریافت تقویم در تلگرام</a>
</div>
</div></section>
'''
