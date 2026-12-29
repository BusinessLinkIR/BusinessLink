#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Pages part 5: privacy.html + terms.html (bilingual legal pages)."""

PRIVACY_BODY = '''
<header class="page-head"><div class="container">
<span class="kicker reveal" data-en="PRIVACY POLICY">سیاست حفظ حریم خصوصی</span>
<h1 class="reveal" data-en-html="Your data, <span class='grad-txt'>your control</span>">دادهٔ شما، <span class="grad-txt">کنترل شما</span></h1>
<p class="hero-sub reveal" data-en="HamAfza is a trust business — so privacy is not a legal chore for us, it is the product. This page explains, in plain language, what we collect, why, and how you stay in control. Last updated: December 2026.">هم‌افزا کسب‌وکارِ اعتماد است — برای ما حریم خصوصی یک زحمت حقوقی نیست، خودِ محصول است. این صفحه به زبان ساده توضیح می‌دهد چه چیزی جمع می‌کنیم، چرا و چگونه کنترل دست شما می‌ماند. آخرین به‌روزرسانی: دسامبر ۲۰۲۶.</p>
</div></header>

<section><div class="container" style="max-width:880px">
<div class="grid g2" style="text-align:start">
<div class="card reveal"><div class="ic">📋</div><h3 data-en="What we collect">چه چیزهایی جمع می‌کنیم</h3>
<p data-en="Only what matchmaking needs: name, business name, industry, city, contact details, and the business information you put in your GAINS profile (goals, needs, capacities). If you are an event guest, we keep your name and contact for follow-up.">فقط آنچه برای تطبیق لازم است: نام، نام کسب‌وکار، صنعت، شهر، اطلاعات تماس و اطلاعاتی که در پروفایل GAINS وارد می‌کنید (اهداف، نیازها، ظرفیت‌ها). اگر مهمان رویداد باشید، نام و راه تماس شما را برای پیگیری نگه می‌داریم.</p></div>
<div class="card reveal"><div class="ic">🎯</div><h3 data-en="Why we collect it">چرا جمع می‌کنیم</h3>
<p data-en="Three purposes only: verifying members, making targeted introductions, and running events and follow-ups. We never sell data, never build ad audiences from it, and never share it with third parties for marketing.">فقط سه هدف: اعتبارسنجی اعضا، معرفی‌های هدفمند و برگزاری رویدادها و پیگیری‌ها. هرگز داده نمی‌فروشیم، از آن مخاطبِ تبلیغ نمی‌سازیم و برای بازاریابی در اختیار شخص ثالث نمی‌گذاریم.</p></div>
<div class="card reveal"><div class="ic">🤝</div><h3 data-en="Introductions are consent-based">معرفی‌ها با رضایت است</h3>
<p data-en="Your need and capacity are only shared with a specific matched member — after both sides agree. Sensitive items marked «red» in need lights never leave the 1-on-1 conversation.">نیاز و ظرفیت شما فقط با یک عضو مشخصِ تطبیق‌یافته به اشتراک گذاشته می‌شود — پس از موافقت هر دو طرف. موارد حساسِ برچسب «قرمز» هرگز از گفتگوی دونفره خارج نمی‌شوند.</p></div>
<div class="card reveal"><div class="ic">🍪</div><h3 id="cookies" data-en="Cookies &amp; local storage">کوکی‌ها و حافظهٔ محلی</h3>
<p data-en="We use no tracking cookies and no analytics spyware. Your theme and language choice are stored in your browser's local storage. The internal admin panel stores CRM data only on the operator's own device.">هیچ کوکی ردیابی و هیچ ابزار تحلیل جاسوسی نداریم. انتخاب تم و زبان شما در حافظهٔ محلی مرورگرتان ذخیره می‌شود. پنل مدیریت داخلی هم دادهٔ CRM را فقط روی دستگاه خود اپراتور نگه می‌دارد.</p>
<p style="margin-top:6px"><a href="cookies.html" style="color:var(--accText);font-weight:800" data-en="Full cookie policy →">سیاست کامل کوکی‌ها ←</a></p></div>
<div class="card reveal"><div class="ic">🤖</div><h3 data-en="AI crawlers">ربات‌های هوش مصنوعی</h3>
<p data-en="Public pages of this site (articles, guides, plans) are deliberately open to AI assistants so people can discover HamAfza. Member data and the admin panel are not public and are not indexed.">صفحات عمومی سایت (مقالات، راهنماها، پلن‌ها) عمداً برای دستیارهای هوش مصنوعی باز است تا هم‌افزا قابل کشف باشد. دادهٔ اعضا و پنل مدیریت عمومی نیستند و ایندکس نمی‌شوند.</p></div>
<div class="card reveal"><div class="ic">🗑️</div><h3 data-en="Your rights">حقوق شما</h3>
<p data-en="You can ask us to export, correct or delete your data at any time — one message is enough. We respond within 72 hours. Questions about this policy go to hello@businesslink.ir or the Telegram contact.">هر زمان می‌توانید خروجی، اصلاح یا حذف داده‌هایتان را بخواهید — یک پیام کافی است و تا ۷۲ ساعت پاسخ می‌دهیم. پرسش‌ها دربارهٔ این سیاست: hello@businesslink.ir یا تلگرام.</p></div>
</div>
</div></section>
'''

TERMS_BODY = '''
<header class="page-head"><div class="container">
<span class="kicker reveal" data-en="TERMS &amp; CONDITIONS">قوانین و شرایط استفاده</span>
<h1 class="reveal" data-en-html="The rules that keep the network <span class='grad-txt'>worth joining</span>">قواعدی که شبکه را <span class="grad-txt">شایستهٔ عضویت</span> نگه می‌دارد</h1>
<p class="hero-sub reveal" data-en="Short, human-readable rules for using businesslink.ir and for HamAfza membership. By using the site or joining a chapter you accept them. Last updated: December 2026.">قواعد کوتاه و قابل‌فهم برای استفاده از businesslink.ir و عضویت در هم‌افزا. با استفاده از سایت یا پیوستن به یک فصل، این قواعد را می‌پذیرید. آخرین به‌روزرسانی: دسامبر ۲۰۲۶.</p>
</div></header>

<section><div class="container" style="max-width:880px">
<div class="grid g2" style="text-align:start">
<div class="card reveal"><div class="ic">🪑</div><h3 data-en="1 · Exclusive seats">۱ · صندلی انحصاری</h3>
<p data-en="Each chapter admits one member per industry category. If your seat is taken, you may join another chapter or the waitlist. The seat belongs to the member as long as membership terms are respected.">در هر فصل، از هر دستهٔ صنایع فقط یک عضو پذیرفته می‌شود. اگر صندلی شما پر باشد، می‌توانید به فصل دیگر یا لیست انتظار بروید. مالکیت صندلی تا زمان رعایت شرایط عضویت برقرار است.</p></div>
<div class="card reveal"><div class="ic">🚫</div><h3 data-en="2 · No spam, no mass advertising">۲ · بدون اسپم و تبلیغ انبوه</h3>
<p data-en="Members may not mass-message other members, buy or sell member lists, or use the network for unsolicited advertising. First offense: formal warning. Second: permanent removal.">اعضا حق ارسال پیام انبوه به اعضا، خرید و فروش لیست اعضا یا استفاده از شبکه برای تبلیغ ناخواسته را ندارند. تخلف اول: تذکر رسمی. تخلف دوم: حذف دائمی.</p></div>
<div class="card reveal"><div class="ic">🔒</div><h3 data-en="3 · Confidentiality">۳ · محرمانگی</h3>
<p data-en="Opportunities, member details and discussions inside chapters are confidential. What is shared in the room stays in the room — quoting a member's need outside the network requires their explicit consent.">فرصت‌ها، اطلاعات اعضا و گفتگوهای داخل فصل محرمانه است. آنچه در اتاق گفته می‌شود در اتاق می‌ماند — نقل نیاز یک عضو بیرون از شبکه نیازمند رضایت صریح اوست.</p></div>
<div class="card reveal"><div class="ic">✅</div><h3 data-en="4 · Real identity &amp; honesty">۴ · هویت واقعی و صداقت</h3>
<p data-en="Members join with their real identity and real business records. Misrepresentation of identity, licenses, or referrals leads to immediate removal. From month six, verification is official.">اعضا با هویت واقعی و سابقهٔ تجاری واقعی وارد می‌شوند. جعل هویت، پروانه یا ارجاع، منجر به حذف فوری می‌شود. از ماه ششم، اعتبارسنجی رسمی است.</p></div>
<div class="card reveal"><div class="ic">⚖️</div><h3 data-en="5 · No guaranteed outcomes">۵ · بدون تضمین نتیجه</h3>
<p data-en="HamAfza guarantees structure, matchmaking and follow-up — not specific contracts. Reported business outcomes of members are self-reported, like the industry benchmarks we cite.">هم‌افزا ساختار، تطبیق و پیگیری را تضمین می‌کند — نه قرارداد مشخص را. نتایج اعلامی اعضا خوداظهاری است، مثل بنچمارک‌های صنعتی‌ای که ارجاع می‌دهیم.</p></div>
<div class="card reveal"><div class="ic">📜</div><h3 data-en="6 · Content &amp; IP">۶ · محتوا و مالکیت فکری</h3>
<p data-en="Site articles, guides and plans are written by the HamAfza team and may be quoted with attribution to businesslink.ir. Member stories are published only with the member's written approval.">مقالات، راهنماها و پلن‌های سایت به قلم تیم هم‌افزاست و با ذکر منبع businesslink.ir قابل استناد است. داستان اعضا فقط با تأیید کتبی خودشان منتشر می‌شود.</p></div>
<div class="card reveal"><div class="ic">🌐</div><h3 data-en="7 · Language">۷ · زبان</h3>
<p data-en="The site is bilingual (Persian/English). For membership agreements, the Persian text is the authoritative version; the English text is provided for international professionals.">سایت دوزبانه است (فارسی/انگلیسی). برای توافق‌های عضویت، متن فارسی ملاک است؛ متن انگلیسی برای متخصصان بین‌المللی ارائه شده است.</p></div>
<div class="card reveal"><div class="ic">🔄</div><h3 data-en="8 · Changes">۸ · تغییرات</h3>
<p data-en="These terms may be updated as the organization grows. Members are notified of material changes before they take effect, and the update date at the top of this page always reflects the current version.">این قوانین با رشد سازمان ممکن است به‌روز شوند. تغییرات مهم قبل از اجرا به اعضا اطلاع داده می‌شود و تاریخ به‌روزرسانی بالای همین صفحه همیشه نسخهٔ جاری را نشان می‌دهد.</p></div>
</div>
<div class="cta-box reveal" style="margin-top:40px">
<h2 class="sec-title" data-en="Questions about membership terms?">پرسشی دربارهٔ قوانین عضویت دارید؟</h2>
<a class="btn btn-primary" href="contact.html" data-en="Ask us directly →">مستقیم بپرسید ←</a>
</div>
</div></section>
'''
