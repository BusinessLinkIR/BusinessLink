#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Pages part 6: professional article template — buffett.html + revamped article-1.html."""

# shared SVG chart helper styles are inline; charts use page fonts (Vazirmatn)

BUFFETT_BODY = '''
<header class="art-hero" style="background-image:url('/assets/img/buffett-hero.jpg')">
  <div class="hs-shade" style="background:linear-gradient(to top,rgba(4,10,18,.95) 0%,rgba(4,10,18,.5) 60%,rgba(7,11,20,.25) 100%)"></div>
  <div class="container">
    <div style="display:flex;gap:10px;flex-wrap:wrap;margin-bottom:16px">
      <span class="art-chip" data-en="Special · Knowledge Base">ویژهٔ پایگاه دانش</span>
      <span class="art-chip art-chip-soft" data-en="📖 12 min read">📖 ۱۲ دقیقه مطالعه</span>
      <span class="art-chip art-chip-soft" data-en="🗓 2 December 2026">🗓 ۲ دسامبر ۲۰۲۶</span>
    </div>
    <h1 data-en-html="Warren Buffett (1930–2026): the man who proved <span class='grad-txt'>trust compounds</span> better than capital">وارن بافیت (۱۹۳۰–۲۰۲۶): مردی که ثابت کرد <span class="grad-txt">اعتماد</span> از سرمایه هم <span class="grad-txt">سودِ مرکب</span> می‌خورد</h1>
    <p class="hero-sub" style="max-width:820px" data-en="The Oracle of Omaha passed away peacefully on December 1, 2026, at 96 — a comprehensive look at his life, numbers and the networking lessons he leaves for Iranian entrepreneurs.">اوراکل اوماها در اول دسامبر ۲۰۲۶ در ۹۶ سالگی آرام از دنیا رفت — مروری جامع بر زندگی، اعداد و درس‌های شبکه‌سازی‌ای که برای کارآفرینان ایرانی به جا می‌گذارد.</p>
  </div>
</header>

<section><div class="container art-wrap">
<div class="art-tldr reveal">
<h3 data-en="⚡ TL;DR — for entrepreneurs and managers">⚡ خلاصهٔ مقاله برای کارآفرینان و مدیران</h3>
<ul>
<li data-en="Buffett died on December 1, 2026, aged 96. Berkshire Hathaway announced his peaceful passing; he had already handed the CEO seat to Greg Abel at the start of 2026 and served as Chairman Emeritus.">بافیت در اول دسامبر ۲۰۲۶ در ۹۶ سالگی درگذشت؛ برکشایر هاتاوی درگذشت «آرام» او را اعلام کرد. او از ابتدای ۲۰۲۶ صندلی مدیریت‌عاملی را به گرگ ایبل سپرده و رئیسِ افتخاری بود.</li>
<li data-en="In ~60 years he turned Berkshire into a ~$1 trillion company with roughly 20% annualized returns — about double the S&amp;P 500.">در حدود ۶۰ سال، برکشایر را به شرکتی نزدیک به ۱ تریلیون دلار با بازده سالانهٔ حدود ۲۰٪ رساند — تقریباً دوبرابر S&amp;P 500.</li>
<li data-en="His real moat was trust: a network of owner-managers who sold him their companies because of his reputation. That is networking turned into an acquisition engine.">خندق واقعی او اعتماد بود: شبکه‌ای از مدیرانِ مالک که به‌خاطر آبروی او شرکت‌شان را فروختند — شبکه‌سازی که به موتور تملک تبدیل شد.</li>
<li data-en="For HamAfza members: reputation compounds like money. Guard it, invest it, and route every referral through people you trust.">برای اعضای هم‌افزا: شهرت مثل پول سود مرکب دارد؛ از آن نگهبانی کنید، در آن سرمایه‌گذاری کنید و هر ارجاع را از مسیر آدم‌های مورد اعتماد عبور دهید.</li>
</ul>
</div>

<h2 class="art-h2" data-en="1 · The news: a quiet end to the loudest career in investing">۱ · خبر: پایانی آرام برای پرسرعاتِ دورهٔ سرمایه‌گذاری</h2>
<p data-en="On Tuesday, December 1, 2026, Berkshire Hathaway announced that Warren Edward Buffett — its Chairman Emeritus and, for six decades, the face of American investing — had passed away peacefully at the age of 96. The company he led since 1965 said tributes were led by family, and messages poured in from heads of state, central bankers and founders across every industry. Greg Abel, who took over as CEO at the start of 2026, called Buffett one of the most important people in his life: a cherished friend, mentor and father figure.">سه‌شنبه اول دسامبر ۲۰۲۶، برکشایر هاتاوی اعلام کرد که وارن ادوارد بافیت — رئیسِ افتخاری و شش دهه چهرهٔ سرمایه‌گذاری آمریکا — در ۹۶ سالگی «آرام» از دنیا رفته است. شرکتی که از ۱۹۶۵ هدایتش کرده بود، گفت تسلیت‌ها را خانواده رهبری می‌کند و پیام‌ها از سران دولت‌ها، رؤسای بانک‌های مرکزی و بنیان‌گذاران همهٔ صنایع سرازیر شد. گرگ ایبل که از ابتدای ۲۰۲۶ مدیرعامل شده بود، بافیت را یکی از مهم‌ترین آدم‌های زندگی‌اش خواند: دوست عزیز، منتور و پدر.</p>
<p data-en="He was born on August 30, 1930, in Omaha, Nebraska — and he almost never left. That fact matters for this article: the most successful investor in history built his empire from a mid-sized, landlocked city, not from Wall Street. His whole life is proof that where you sit matters far less than who trusts you.">او ۳۰ اوت ۱۹۳۰ در اوماهای نبراسکا به دنیا آمد — و تقریباً هرگز آنجا را ترک نکرد. این واقعیت برای این مقاله مهم است: موفق‌ترین سرمایه‌گذار تاریخ، امپراتوری‌اش را از یک شهر میانه‌رویِ دور از وال‌استریت ساخت. تمام زندگی‌اش اثبات این است که «کجا می‌نشینی» بسیار کمتر از «چه کسی به تو اعتماد دارد» اهمیت دارد.</p>

<figure class="art-fig reveal">
<img src="/assets/img/buffett-arena.jpg" alt="سالن اجلاس سالانه سهامداران برکشایر هاتاوی" loading="lazy">
<figcaption data-en="Berkshire's annual meeting — 'Woodstock for capitalists' — drew tens of thousands of shareholders to Omaha every year. اژدهای سرمایه‌گذاری جهان، هر سال به اوماها سفر می‌کردند.">اجلاس سالانهٔ برکشایر — «وودستاک سرمایه‌داران» — هر سال ده‌ها هزار سهامدار را به اوماها می‌کشاند.</figcaption>
</figure>

<h2 class="art-h2" data-en="2 · From a paper route to a $1 trillion company">۲ · از پخش روزنامه تا شرکتِ ۱ تریلیون دلاری</h2>
<p data-en="Buffett's first business was a newspaper delivery round at 13 — and he filed his first tax return that year, deducting his bicycle as a business expense. At 11 he had already bought his first shares. In 1956, back from studying under Benjamin Graham, he founded Buffett Partnership with about $105,000 pooled from family and friends, roughly $100 of it his own. The partnership returned ~30% a year for its investors before he wound it down in 1969 to run a fading textile company called Berkshire Hathaway — the base he turned into a holding empire of insurance (GEICO, Berkshire Hathaway Re), railroads (BNSF), energy, consumer brands (See's Candies, Dairy Queen) and Apple-sized equity stakes.">اولین کسب‌وکار بافیت پخش روزنامه در ۱۳ سالگی بود — همان سال اولین اظهارنامهٔ مالیاتی‌اش را ثبت کرد و دوچرخه‌اش را «هزینهٔ تجاری» منظور کرد. در ۱۱ سالگی اولین سهامش را خریده بود. سال ۱۹۵۶، بعد از شاگردی نزد بنجامین گراهام، شرکا‌شیپ بافیت را با حدود ۱۰۵ هزار دلارِ جمع‌شده از خانواده و دوستان راه انداخت که حدوداً ۱۰۰ دلارش مال خودش بود. این شرکت حدود ۳۰٪ بازده سالانه برای سرمایه‌گذارانش ساخت تا اینکه ۱۹۶۹ آن را بست و سرِ یک شرکت نساجی رو به افول به نام برکشایر هاتاوی رفت — همان پایه‌ای که آن را به امپراتوری هلدینگِ بیمه (GEICO)، راه‌آهن (BNSF)، انرژی، برندهای مصرفی (See's Candies و Dairy Queen) و سهام‌هایی در ابعاد اپل تبدیل کرد.</p>

<div class="art-info-grid reveal">
<div class="art-info"><b>۹۶</b><span data-en="Years — Aug 30, 1930 to Dec 1, 2026">سال — ۳۰ اوت ۱۹۳۰ تا ۱ دسامبر ۲۰۲۶</span></div>
<div class="art-info"><b>~۶۰</b><span data-en="Years leading Berkshire (1965–2025)">سال رهبری برکشایر (۱۹۶۵–۲۰۲۵)</span></div>
<div class="art-info"><b>~۲۰٪</b><span data-en="Annualized return 1965–2024 — about 2× the S&amp;P 500">بازده سالانهٔ ۱۹۶۵–۲۰۲۴ — حدود ۲ برابر S&amp;P 500</span></div>
<div class="art-info"><b>$1T</b><span data-en="Berkshire market cap milestone crossed in 2024">مرزِ ارزش بازار برکشایر — عبور در ۲۰۲۴</span></div>
<div class="art-info"><b>$60B+</b><span data-en="Pledged and donated to philanthropy, mostly via the Giving Pledge era">بخشش و تعهد به امور خیریه</span></div>
<div class="art-info"><b>~۳۹۰K</b><span data-en="Employees across Berkshire subsidiaries worldwide">کارمند در شرکت‌های تابعهٔ برکشایر</span></div>
</div>

<h2 class="art-h2" data-en="3 · The numbers behind the legend">۳ · اعدادِ پشتِ افسانه</h2>
<p data-en="Berkshire's own annual letters put the compound annual gain of its shares at roughly 20% from 1965 to 2024, against about 10% for the S&amp;P 500 with dividends. Two percentage points sound small; over sixty years they are the difference between a modest portfolio and a trillion-dollar company. The chart below shows the annualized comparison; the table then shows what $1,000 becomes under each rate.">نامه‌های سالانهٔ خودِ برکشایر بازده سالانهٔ سهامش را از ۱۹۶۵ تا ۲۰۲۴ حدوداً ۲۰٪ و بازده S&amp;P 500 با سود تقسیم را حدوداً ۱۰٪ گزارش می‌کند. «دو درصد» به‌تنهایی کوچک به نظر می‌رسد؛ اما در شصت سال، همان دو درصد یعنی اختلاف بین یک سبد متوسط و یک شرکت تریلیون‌دلاری. نمودار زیر مقایسهٔ سالانه را نشان می‌دهد و جدول بعدی می‌گوید ۱۰۰۰ دلار در هر نرخ به چه عددی می‌رسد.</p>

<figure class="art-fig reveal">
<svg class="art-chart" viewBox="0 0 640 300" role="img" aria-label="مقایسهٔ بازده سالانهٔ برکشایر و S&P 500">
<line x1="70" y1="240" x2="600" y2="240" stroke="currentColor" stroke-opacity=".25" stroke-width="2"/>
<line x1="70" y1="60" x2="600" y2="60" stroke="currentColor" stroke-opacity=".12" stroke-width="1.5"/>
<line x1="70" y1="150" x2="600" y2="150" stroke="currentColor" stroke-opacity=".12" stroke-width="1.5"/>
<text x="66" y="245" font-size="13" text-anchor="end" opacity=".7">۰٪</text>
<text x="66" y="155" font-size="13" text-anchor="end" opacity=".7">۱۰٪</text>
<text x="66" y="65" font-size="13" text-anchor="end" opacity=".7">۲۰٪</text>
<rect x="150" y="118" width="130" height="122" rx="10" fill="#4FA8F8" opacity=".92"/>
<text x="215" y="106" font-size="17" font-weight="800" text-anchor="middle" fill="#4FA8F8">۱۰٫۴٪</text>
<text x="215" y="266" font-size="14" text-anchor="middle" opacity=".8">S&amp;P 500 (با سود تقسیم)</text>
<rect x="380" y="52" width="130" height="188" rx="10" fill="#85ced1"/>
<text x="445" y="40" font-size="17" font-weight="800" text-anchor="middle" fill="#85ced1">≈۲۰٪</text>
<text x="445" y="266" font-size="14" text-anchor="middle" opacity=".8">برکشایر هاتاوی</text>
<text x="320" y="292" font-size="12.5" text-anchor="middle" opacity=".55">بازده مرکب سالانهٔ ۱۹۶۵–۲۰۲۴ — منبع: نامه‌های سالانهٔ برکشایر</text>
</svg>
</figure>

<div class="art-table reveal" role="table" aria-label="رشد ۱۰۰۰ دلار در ۶۰ سال">
<h3 data-en="What $1,000 becomes — compound growth, per decade">۱۰۰۰ دلار به چه تبدیل می‌شود؟ رشد مرکب، هر دهه</h3>
<div class="table-scroll">
<table>
<thead><tr><th data-en="Year">سال</th><th data-en="S&amp;P 500 (~10%)">S&amp;P 500 (~۱۰٪)</th><th data-en="Berkshire (~20%)">برکشایر (~۲۰٪)</th><th data-en="The gap">اختلاف</th></tr></thead>
<tbody>
<tr><td>۱۹۶۵</td><td>۱٬۰۰۰ $</td><td>۱٬۰۰۰ $</td><td data-en="—">—</td></tr>
<tr><td>۱۹۷۵</td><td>۲٬۶۹۰ $</td><td>۶٬۱۴۰ $</td><td data-en="2.3×">۲٫۳ برابر</td></tr>
<tr><td>۱۹۸۵</td><td>۷٬۲۳۴ $</td><td>۳۷٬۷۰۴ $</td><td data-en="5.2×">۵٫۲ برابر</td></tr>
<tr><td>۱۹۹۵</td><td>۱۹٬۴۵۷ $</td><td>۲۳۱٬۵۱۳ $</td><td data-en="11.9×">۱۱٫۹ برابر</td></tr>
<tr><td>۲۰۰۵</td><td>۵۲٬۳۳۱ $</td><td>۱٬۴۲۱٬۵۶۷ $</td><td data-en="27.2×">۲۷٫۲ برابر</td></tr>
<tr><td>۲۰۱۵</td><td>۱۴۰٬۷۵۲ $</td><td>۸٬۷۲۸٬۸۹۳ $</td><td data-en="62×">۶۲ برابر</td></tr>
<tr><td>۲۰۲۵</td><td>۳۷۸٬۵۶۸ $</td><td>۵۳٬۵۹۸٬۲۹۶ $</td><td data-en="141.6×">۱۴۱٫۶ برابر</td></tr>
</tbody></table>
</div>
<p class="art-note" data-en="Computed in Python from 10.4% and 19.9% compound annual rates (Berkshire's published 1965–2024 figures), rounded for readability. The point is not precision — it is what two percentage points of trust-backed patience do.">محاسبه با پایتون از نرخ‌های مرکب ۱۰٫۴٪ و ۱۹٫۹٪ (ارقام منتشرشدهٔ ۱۹۶۵–۲۰۲۴ برکشایر) با گرد کردن برای خوانایی. نکته دقت نیست؛ نکته این است که «دو درصدِ حاصل از صبرِ پشتوانه‌شده با اعتماد» چه می‌کند.</p>
</div>

<h2 class="art-h2" data-en="4 · His five investment principles — in plain Persian">۴ · پنج اصل سرمایه‌گذاری او — به زبان ساده</h2>
<p data-en="Strip away the folklore and Buffett's method is five rules any Iranian SME owner can apply to their own business decisions:"> اگر افسانه‌ها را کنار بگذاریم، روش بافیت پنج قاعدهٔ ساده است که هر صاحب کسب‌وکار ایرانی می‌تواند در تصمیم‌های خودش به کار بگیرد:</p>
<ol class="art-ol">
<li data-en="Circle of competence: never bet on what you cannot explain to a 12-year-old. Buffett avoided dot-coms and crypto not out of stubbornness but discipline.">دایرهٔ شایستگی: روی چیزی که نمی‌توانی برای یک نوجوان توضیح دهی شرط نبند. بافیت نه از لجبازی، که از نظم، از دات‌کام‌ها و رمزارزها پرهیز کرد.</li>
<li data-en="Margin of safety: pay a price that leaves room for being wrong. In business terms: sign contracts that survive a bad year.">حاشیهٔ امنیت: قیمتی بپرداز که جا برای اشتباه بگذارد. در زبان کسب‌وکار: قراردادی ببند که سال بد را هم زنده بماند.</li>
<li data-en="Buy moats, not products: durable advantages — brand, switching cost, license, network — beat today's hot product every time.">خندق بخر، نه محصول: مزیت پایدار (برند، هزینهٔ مهاجرت، مجوز، شبکه) همیشه از محصول داغِ امروز جلوتر است.</li>
<li data-en="Time is the friend of a good business: he held See's Candies for five decades. Impatience is the most expensive line item in any P&amp;L.">زمان دوستِ کسب‌وکار خوب است: او پنج دهه See's Candies را نگه داشت. بی‌حوصلگی گران‌ترین ردیفِ صورت سود و زیان است.</li>
<li data-en="Reputation is balance sheet: «We can afford to lose money — even a lot of money. We cannot afford to lose reputation.»">شهرت ترازنامه است: «می‌توانیم پول از دست بدهیم — حتی پول زیاد. نمی‌توانیم اعتبارمان را از دست بدهیم.»</li>
</ol>

<figure class="art-fig reveal">
<img src="/assets/img/buffett-bw.jpg" alt="پرترهٔ وارن بافیت" loading="lazy">
<figcaption data-en="The Sage of Omaha — a career built on patience, plain language and an unmatched reputation machine.">سخنور اوماها — کارنامه‌ای بر پایهٔ صبر، زبان ساده و بی‌رقیب‌ترین ماشینِ ساختنِ اعتبار.</figcaption>
</figure>

<h2 class="art-h2" data-en="5 · The networking lesson most obituaries will miss">۵ · درس شبکه‌سازی‌ای که اکثر مرثیه‌ها از آن می‌گذرند</h2>
<p data-en="Read the acquisition history of Berkshire and one pattern repeats: owners of excellent family companies refused higher offers from investment banks and sold to Buffett — often with a one-page or even a handshake agreement — because they trusted him to keep the business, the brand and the people intact. The Mittelstand-style managers of Berkshire's subsidiaries stayed for decades. That is not a financial strategy; that is a networking strategy with a P&amp;L. Buffett spent his whole life converting reputation into deal flow — exactly the mechanism HamAfza is building for Iranian SMEs, one warm introduction at a time.">اگر تاریخچهٔ تملک‌های برکشایر را بخوانید، یک الگوی تکراری می‌بینید: مالکانِ شرکت‌های خانوادگیِ عالی، پیشنهادهای بالاتر بانک‌های سرمایه‌گذاری را رد می‌کردند و به بافیت می‌فروختند — اغلب با یک قرارداد یک‌صفحه‌ای یا حتی یک دست‌دادن — چون به او اعتماد داشتند که کسب‌وکار، برند و آدم‌ها دست‌نخورده می‌ماند. مدیرانِ سبک «میتل‌اشتاند» شرکت‌های تابعه دهه‌ها ماندند. این استراتژی مالی نیست؛ استراتژی شبکه‌سازی است که صورتِ سود و زیان دارد. بافیت تمام عمرش اعتبار را به «جریان فرصت» تبدیل کرد — دقیقاً همان سازوکاری که هم‌افزا برای SMEهای ایرانی می‌سازد؛ قدم‌به‌قدم، با یک معرفی گرم در هر بار.</p>
<div class="art-quote reveal">
<p data-en="«It takes twenty years to build a reputation and five minutes to ruin it. If you think about that, you'll do things differently.»">«بیست سال طول می‌کشد تا یک اعتبار بسازی و پنج دقیقه طول می‌کشد تا نابودش کنی. اگر به این فکر کنی، کارها را متفاوت انجام خواهی داد.»</p>
<span>— Warren Buffett</span>
</div>

<h2 class="art-h2" data-en="6 · Seven lessons for Iranian entrepreneurs and managers">۶ · هفت درس برای کارآفرینان و مدیران ایرانی</h2>
<ol class="art-ol">
<li data-en="Compound your relationships, not just your revenue: the 1-2-1 you skip this week is the $60B donation you never make — small consistent deposits beat occasional grand gestures.">روابطت را مرکب کن، نه فقط درآمدت را: همان ۱-۲-۱ که این هفته رد می‌کنی، همان بخششِ ۶۰ میلیارد دلاری است که هرگز انجام نمی‌شود؛ قسط‌های کوچکِ مداوم از ژست‌های بزرگِ گاه‌به‌گاه جلوتر است.</li>
<li data-en="Be findable and boringly reliable: Buffett answered his own phone for decades. Predictability is a superpower in a low-trust market.">قابل‌یافتن و بی‌حاشیه‌قابل‌اعتماد باش: بافیت دهه‌ها خودش تلفنش را جواب می‌داد. «قابل پیش‌بینی بودن» در بازارِ کم‌اعتماد یک ابرقدرت است.</li>
<li data-en="Say no by default: opportunity light in HamAfza exists because a hundred small «no»s protect the one big «yes».">به‌صورت پیش‌فرض «نه» بگو: چراغِ فرصت در هم‌افزا از آنِ این است که صد «نه» کوچک، از یک «بله» بزرگ محافظت می‌کنند.</li>
<li data-en="Price is what you pay; trust is what you get: never win a negotiation so hard that the other side never refers you.">قیمت را می‌پردازی، اعتماد را می‌گیری: هرگز مذاکره را آن‌قدر سخت نبر که طرف مقابل دیگر تو را به کسی معرفی نکند.</li>
<li data-en="Invest in your city: Buffett never left Omaha and the world came to him. Local chapters are not a consolation prize; they are the strategy.">در شهرت سرمایه‌گذاری کن: بافیت هرگز اوماها را ترک نکرد و دنیا نزد او آمد. فصل‌های محلی جایزهٔ تسلی‌بخش نیستند؛ خودِ استراتژی‌اند.</li>
<li data-en="Succession is love: he spent a decade preparing Greg Abel instead of leaving chaos. Document your business so it survives you.">جانشین‌پروری یک نوع محبت است: او یک دهه آماده‌سازی گرگ ایبل را به جا گذاشتنِ هرج‌ومرج ترجیح داد. کسب‌وکارت را مستند کن تا از تو زنده بماند.</li>
<li data-en="Give publicly and early: the Giving Pledge multiplied his impact — sharing knowledge (as you do in your chapter) compounds your authority too.">آشکارا و زود بخشش کن: Giving Pledge ضریب اثرش را چند برابر کرد — به اشتراک گذاشتن دانش (مثل کاری که در فصلت می‌کنی) اعتبارِ تو را هم مرکب می‌کند.</li>
</ol>

<h2 class="art-h2" data-en="7 · Sources & further reading">۷ · منابع و مطالعهٔ بیشتر</h2>
<ul class="art-src">
<li data-en="Berkshire Hathaway statement on the passing of Warren E. Buffett (Dec 1, 2026), as reported by AP/Reuters and US network affiliates.">بیانیهٔ برکشایر هاتاوی دربارهٔ درگذشت وارن بافیت (۱ دسامبر ۲۰۲۶) به نقل از AP/رویترز و شبکه‌های آمریکایی.</li>
<li data-en="Berkshire Hathaway annual letters (1965–2024) — published compound annual gain vs the S&amp;P 500.">نامه‌های سالانهٔ برکشایر هاتاوی (۱۹۶۵–۲۰۲۴) — بازده مرکب منتشرشده در برابر S&amp;P 500.</li>
<li data-en="Berkshire Hathaway 2024 report — first quarter crossing the $1 trillion market cap.">گزارش ۲۰۲۴ برکشایر — عبور برای نخستین بار از مرز ۱ تریلیون دلار.</li>
<li data-en="The Giving Pledge — public letters of commitment by Warren Buffett and Bill &amp; Melinda Gates (2010).">گروی بخشش (Giving Pledge) — نامه‌های عمومی تعهد بافیت و بیل و ملیندا گیتس (۲۰۱۰).</li>
</ul>

<div class="art-pager">
<a href="article-1.html" class="art-pg reveal"><span data-en="← Previous article">← مقالهٔ قبلی</span><b data-en="Why structured networking beats working alone">چرا شبکه‌سازی ساختارمند از تنها کار کردن قوی‌تر است</b></a>
<a href="knowledge.html" class="art-pg art-pg-home reveal"><span data-en="Knowledge Base">پایگاه دانش</span><b data-en="All articles →">همهٔ مقالات ←</b></a>
</div>
</div></section>
'''

ARTICLE1_BODY = '''
<header class="art-hero" style="background-image:url('/assets/img/net-connect.jpg')">
  <div class="hs-shade" style="background:linear-gradient(to top,rgba(4,10,18,.95) 0%,rgba(4,10,18,.5) 60%,rgba(7,11,20,.25) 100%)"></div>
  <div class="container">
    <div style="display:flex;gap:10px;flex-wrap:wrap;margin-bottom:16px">
      <span class="art-chip" data-en="Knowledge Base · Article 01">پایگاه دانش · مقالهٔ ۰۱</span>
      <span class="art-chip art-chip-soft" data-en="📖 10 min read">📖 ۱۰ دقیقه مطالعه</span>
      <span class="art-chip art-chip-soft" data-en="✍ Amir Motefaker">✍ امیر متفکر</span>
    </div>
    <h1 data-en-html="Why <span class='grad-txt'>structured networking</span> beats working alone">چرا <span class="grad-txt">شبکه‌سازی ساختارمند</span> از تنها کار کردن قوی‌تر است</h1>
    <p class="hero-sub" style="max-width:820px" data-en="The first article of HamAfza's Knowledge Base — updated December 2026 with charts, an infographic and a manager's summary. Why a referral chapter converts opportunities better than any ad budget.">اولین مقالهٔ پایگاه دانش هم‌افزا — به‌روزرسانی دسامبر ۲۰۲۶ همراه با نمودار، اینفوگرافی و خلاصهٔ مدیریتی. چرا فصلِ ارجاع، فرصت‌ها را بهتر از هر بودجهٔ تبلیغاتی تبدیل می‌کند.</p>
  </div>
</header>

<section><div class="container art-wrap">
<div class="art-tldr reveal">
<h3 data-en="⚡ TL;DR — for entrepreneurs and managers">⚡ خلاصهٔ مقاله برای کارآفرینان و مدیران</h3>
<ul>
<li data-en="Cold ads rent attention; referrals borrow trust. A warm introduction converts because the seller arrives pre-validated.">تبلیغ سرد، توجه را اجاره می‌کند؛ ارجاع، اعتماد را قرض می‌گیرد. معرفی گرم تبدیل می‌شود، چون فروشنده از قبل «اعتبارسنجی‌شده» می‌رسد.</li>
<li data-en="Structure is the multiplier: weekly rhythm, exclusive industry seats, the GAINS profile and follow-up turn occasional luck into a repeatable pipeline.">ساختار ضریب است: ریتم هفتگی، صندلی انحصاری صنعت، پروفایل GAINS و پیگیری، شانسِ گاه‌به‌گاه را به خط تولیدِ تکرارپذیر تبدیل می‌کند.</li>
<li data-en="60 focused minutes a week — one meeting, a structured 1-2-1, and referral lights (red/yellow/green) — outperforms scattered «coffee and hope».">۶۰ دقیقهٔ متمرکز در هفته — یک جلسه، یک ۱-۲-۱ ساختارمند و چراغ‌های فرصت (قرمز/زرد/سبز) — از «قهوه و امید» پراکنده مؤثرتر است.</li>
<li data-en="Give first, track everything: givers gain authority, and a visible referral ledger keeps the chapter honest.">اول بده، همه‌چیز را ثبت کن: بخشندگان اقتدار می‌سازند و دفتر ارجاعِ شفاف، فصل را صادق نگه می‌دارد.</li>
</ul>
</div>

<h2 class="art-h2" data-en="1 · The problem: being excellent is not enough">۱ · مسئله: «عالی بودن» کافی نیست</h2>
<p data-en="Most Iranian SMEs are technically excellent and commercially invisible. The owner is the best engineer in the field, the product is genuinely better — and yet sales depend on whoever happens to remember the company name at the right moment. That is not a sales strategy; it is a lottery ticket. Traditional answers — cold calling, online ads, social posting — all rent someone else's attention at rising prices, with no trust attached. The result: high acquisition cost, low conversion, and an owner exhausted by marketing chores that have nothing to do with their craft.">اکثر SMEهای ایرانی از نظر فنی عالی و از نظر تجاری نامرئی‌اند. صاحب کار بهترین مهندس حوزه است، محصول واقعاً بهتر است — با این حال فروش به این بستگی دارد که «چه کسی» در لحظهٔ درست، اسم شرکت را به یادش بیاید. این استراتژی فروش نیست؛ بلیت بونساک است. جواب‌های سنتی — تماس سرد، تبلیغ آنلاین، پست‌های اجتماعی — همه توجه دیگران را با قیمت‌های بالا اجاره می‌کنند، بدون هیچ اعتمادی. نتیجه: هزینهٔ جذب بالا، نرخ تبدیل پایین و مدیری خسته از بازاریابی‌ای که هیچ ربطی به تخصصش ندارد.</p>

<h2 class="art-h2" data-en="2 · Why referrals convert: borrowed trust">۲ · چرا ارجاع تبدیل می‌شود: اعتمادِ قرضی</h2>
<p data-en="When a trusted friend says «work with Ahmad for the HVAC project», three expensive steps of the sale are already done: awareness, credibility and the first meeting. The buyer is not evaluating a stranger; they are evaluating a recommendation. In B2B — where tickets are large and failure is personal — borrowed trust is usually the difference between a bid that is opened and a bid that wins. This is why chapters like BNI around the world are built on referrals instead of advertising: members essentially pool their reputations and lend slices of it to each other, week after week.">وقتی یک دوست مورد اعتماد می‌گوید «برای پروژهٔ سرمایشی با احمد کار کن»، سه گامِ گرانِ فروش از قبل انجام شده: آگاهی، اعتبار و جلسهٔ اول. خریدار یک غریبه را ارزیابی نمی‌کند؛ یک توصیه را ارزیابی می‌کند. در B2B — جایی که مبالغ بزرگ‌اند و شکست شخصی‌ است — اعتمادِ قرضی معمولاً مرزِ بین «پروپوزالی که باز می‌شود» و «پروپوزالی که برنده می‌شود» است. برای همین فصل‌های ارجاع مثل BNI در سراسر دنیا به‌جای تبلیغات روی ارجاع بنا شده‌اند: اعضا عملاً اعتبارشان را با هم تجمیع می‌کنند و هفته‌به‌هفته سهمی از آن را به هم قرض می‌دهند.</p>

<figure class="art-fig reveal">
<img src="/assets/img/net-chapter.jpg" alt="نشست ساختارمند یک فصل شبکه‌سازی" loading="lazy">
<figcaption data-en="A weekly chapter is a pipeline review, not a coffee hangout — every seat is a market, every member a channel.">نشست هفتگیِ فصل، بررسی خط تولید است نه قهوهٔ معارفه — هر صندلی یک بازار است، هر عضو یک کانال فروش.</figcaption>
</figure>

<h2 class="art-h2" data-en="3 · The machine: structure turns luck into pipeline">۳ · ماشین: ساختاری که شانس را به خط تولید تبدیل می‌کند</h2>
<p data-en="Networking fails when it is left to mood and memory. Structured networking replaces both with a rhythm and a ledger. In a HamAfza chapter:">شبکه‌سازی وقتی به «حال و حوصله» و «حافظه» واگذار شود می‌میرد. شبکه‌سازی ساختارمند هر دو را با یک ریتم و یک دفترِ ثبت جایگزین می‌کند. در یک فصل هم‌افزا:</p>
<ol class="art-ol">
<li data-en="Exclusive seats: one member per industry — competitors become collaborators, referral flow has no channel conflict.">صندلی انحصاری: از هر صنعت یک عضو — رقیب تبدیل به همکار می‌شود و جریان ارجاع، تعارض کانال ندارد.</li>
<li data-en="The GAINS profile: Goals, Achievements, Interests, Networks, Skills — each member is a documented market, not a business card.">پروفایل GAINS: اهداف، دستاوردها، علایق، شبکه‌ها، مهارت‌ها — هر عضو یک بازار مستند است، نه یک کارت ویزیت.</li>
<li data-en="Referral lights: red (stay away), yellow (approach carefully), green (open to be contacted) — members declare their market temperature weekly.">چراغ فرصت: قرمز (فعلاً نه)، زرد (با احتیاط)، سبز (آمادهٔ تماس) — دمای بازار هر عضو هفتگی اعلام می‌شود.</li>
<li data-en="A public referral ledger: who gave, who converted, who followed up — the chapter's honesty is visible, not promised.">دفتر ارجاعِ عمومی: چه کسی داد، چه کسی تبدیل کرد، چه کسی پیگیری کرد — صداقت فصل دیده می‌شود، نه فقط ادعا.</li>
<li data-en="Structured 1-2-1s: two members, sixty minutes, GAINS exchange — one deep connection beats ten shallow contacts.">گفتگوهای ۱-۲-۱ ساختارمند: دو عضو، شصت دقیقه، تبادل GAINS — یک پیوند عمیق از ده آشنایی سطحی قوی‌تر است.</li>
</ol>

<div class="art-info-grid reveal">
<div class="art-info"><b>۶۰</b><span data-en="Minutes a week — the full chapter discipline">دقیقه در هفته — کل نظمِ فصل</span></div>
<div class="art-info"><b>۱۲</b><span data-en="Structured 1-2-1s a year with fellow members">گفتگوی ساختارمند ۱-۲-۱ در سال</span></div>
<div class="art-info"><b>۱</b><span data-en="Exclusive seat per industry — zero channel conflict">صندلی انحصاری برای هر صنعت</span></div>
<div class="art-info"><b>۳</b><span data-en="Referral lights — red, yellow, green">چراغ فرصت — قرمز، زرد، سبز</span></div>
</div>

<h2 class="art-h2" data-en="4 · Where the weekly hour actually goes">۴ · ساعتِ هفتگی کجا می‌رود؟</h2>
<p data-en="The model below is HamAfza's recommended time split for members — not survey data. The point: most of the hour is spent on live referrals and follow-ups, not on logistics. That is what «structured» means in practice.">الگوی زیر تقسیم زمانِ پیشنهادی هم‌افزا برای اعضاست — دادهٔ پیمایشی نیست. نکته: بخش عمدهٔ ساعت صرف «ارجاع زنده و پیگیری» می‌شود، نه لجستیک. این یعنی «ساختارمند» در عمل.</p>
<figure class="art-fig reveal">
<svg class="art-chart" viewBox="0 0 640 300" role="img" aria-label="تقسیم پیشنهادی ۶۰ دقیقهٔ هفتگی عضو هم‌افزا">
<text x="320" y="30" font-size="15" font-weight="800" text-anchor="middle" opacity=".9">۶۰ دقیقهٔ هفتگی عضو هم‌افزا — الگوی پیشنهادی</text>
<rect x="80" y="60" width="220" height="52" rx="12" fill="#85ced1"/>
<text x="190" y="91" font-size="14.5" font-weight="700" text-anchor="middle" fill="#062530">۳۰ دقیقه · ارجاع زنده و فرصت‌ها</text>
<rect x="80" y="124" width="180" height="52" rx="12" fill="#4FA8F8" opacity=".92"/>
<text x="170" y="155" font-size="14.5" font-weight="700" text-anchor="middle" fill="#04121C">۲۵ دقیقه · ۱-۲-۱ و معرفی‌ها</text>
<rect x="80" y="188" width="60" height="52" rx="12" fill="#8B7CF8" opacity=".92"/>
<text x="110" y="219" font-size="13.5" font-weight="700" text-anchor="middle" fill="#0A0A1F">۵ دقیقه</text>
<text x="148" y="219" font-size="13" opacity=".8">· اعلان چراغ‌های فرصت</text>
<text x="80" y="268" font-size="12.5" opacity=".55">پیگیری ارجاع‌ها خارج از جلسه ثبت و گزارش می‌شود (دفتر ارجاع).</text>
</svg>
</figure>

<h2 class="art-h2" data-en="5 · The compounding effect">۵ · اثر مرکب</h2>
<p data-en="Each warm introduction doubles as an advertisement inside the other member's network. Do the math with a modest chapter of 25 members: if every member holds one meaningful 1-2-1 per month, the chapter produces roughly 25×12 = 300 documented trust exchanges a year — every one of them a door into a new customer base. Unlike ad campaigns, none of that trust expires when the budget stops. This is precisely the compounding Warren Buffett understood about reputation, and it is the engine HamAfza members operate weekly.">هر معرفی گرم، همزمان یک تبلیغ داخل شبکهٔ عضو دیگر است. حسابش را با یک فصل متواضعِ ۲۵ نفره بکنید: اگر هر عضو ماهی یک ۱-۲-۱ معنادار داشته باشد، فصل در سال حدود ۳۰۰ تبادلِ مستندِ اعتماد تولید می‌کند — هر کدام دری به یک پایگاه مشتری جدید. برخلاف کمپین تبلیغاتی، هیچ‌کدام از این اعتمادها با تمام شدن بودجه منقضی نمی‌شوند. این دقیقاً همان اثر مرکبی است که وارن بافیت دربارهٔ اعتبار می‌فهمید و همان موتوری است که اعضای هم‌افزا هفتگی راه می‌اندازند.</p>
<div class="art-quote reveal">
<p data-en="«Networking is not collecting contacts. Networking is planting trust where your next opportunity will grow.»">«شبکه‌سازی یعنی جمع کردن آدرس و شماره، نه. شبکه‌سازی یعنی کاشتنِ اعتماد در زمینی که فرصت بعدی‌ات در آن رویش می‌کند.»</p>
<span data-en="— Amir Motefaker, founder of HamAfza">— امیر متفکر، بنیان‌گذار هم‌افزا</span>
</div>

<h2 class="art-h2" data-en="6 · What to do next">۶ · از این‌جا چه کنید؟</h2>
<p data-en="If you run an SME: audit your last ten customers. Count how many arrived through a person versus through a channel. If «person» wins — and in B2B it almost always does — your next marketing dollar belongs in a referral chapter, not another ad slot. Bring your GAINS profile, keep your referral light honest, and give before you ask. The structure will do the rest.">اگر یک SME را اداره می‌کنید: ده مشتری آخرتان را ممیزی کنید. بشمارید چند نفر «از طریق یک آدم» آمده‌اند و چند نفر «از طریق یک کانال». اگر پاسخ «آدم» بود — و در B2B تقریباً همیشه همین است — دلار بعدیِ بازاریابی‌تان تعلق به یک فصل ارجاع دارد، نه یک اسلات تبلیغاتی دیگر. پروفایل GAINS‌تان را بیاورید، چراغ فرصت‌تان را صادق نگه دارید و قبل از درخواست، بدهید. بقیه‌اش با ساختار.</p>

<div class="art-pager">
<a href="buffett.html" class="art-pg reveal"><span data-en="Next article →">مقالهٔ بعدی ←</span><b data-en="Warren Buffett (1930–2026): trust compounds better than capital">وارن بافیت (۱۹۳۰–۲۰۲۶): اعتماد از سرمایه هم سود مرکب می‌خورد</b></a>
<a href="knowledge.html" class="art-pg art-pg-home reveal"><span data-en="Knowledge Base">پایگاه دانش</span><b data-en="All articles →">همهٔ مقالات ←</b></a>
</div>
</div></section>
'''
