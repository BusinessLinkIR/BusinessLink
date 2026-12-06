"""Pages part 13 (v2.14.0, ROADMAP phase 5): partner.html («ارجاع در مقیاس» partner program),
store.html (brand store with cart + printable order slip), media.html (press, real project news, podcast).
Same permanently-free stack: GitHub Pages + browser localStorage. No fake sponsors, no fake payment."""

PARTNER_BODY = f'''
<header class="page-head"><div class="container">
<span class="kicker reveal" data-en="PARTNER PROGRAM">برنامهٔ پارتنر</span>
<h1 class="reveal" data-en-html="<span class='grad-txt'>Referrals at scale</span> for your brand"><span class="grad-txt">ارجاع در مقیاس</span> برای برند شما</h1>
<p class="hero-sub reveal" data-en="The brands that sponsor a HamAfza chapter do not buy an ad — they buy a steady flow of pre-qualified referrals from a verified business network. Four steps, one-page agreement, monthly referral-balance report.">برندهایی که یک فصل هم‌افزا را اسپانسری می‌کنند آگهی نمی‌خرند — جریان پیوستهٔ ارجاعِ از پیش تأییدشده از یک شبکهٔ کسب‌وکارهای اعتبارسنجی‌شده می‌خرند. چهار گام، توافق یک‌صفحه‌ای، گزارش ماهانهٔ تراز ارجاع.</p>
<div class="hero-cta reveal" style="display:flex;gap:12px;flex-wrap:wrap;margin-top:22px">
<a class="btn btn-primary" href="#packages" data-keep="1">دیدن پکیج‌های اسپانسری</a>
<a class="btn btn-ghost" href="contact.html" data-en="Talk to the founder →">گفت‌وگو با بنیان‌گذار ←</a>
</div>
</div></header>

<section><div class="container">
<span class="eyebrow reveal" data-en="WHY PARTNERS PAY">چرا برندها پول می‌دهند</span>
<h2 class="sec-title reveal" data-en-html="What a chapter gives a <span class='grad-txt'>brand</span>">فصل هم‌افزا چه چیزی به یک <span class="grad-txt">برند</span> می‌دهد</h2>
<div class="grid g3" style="margin-top:18px">
<div class="card reveal"><div class="ic">🎯</div><h3>دسترسی انحصاری به یک صنعت</h3><p style="color:var(--muted)">در هر فصل از هر صنعت فقط یک صندلی وجود دارد؛ برند اسپانسر در صنعت خودش اولین و تنها انتخاب شبکه است.</p></div>
<div class="card reveal"><div class="ic">🤝</div><h3>ارجاع از پیش تأییدشده</h3><p style="color:var(--muted)">هر ارجاع در موتور «هم‌افزا لایت» ثبت و تا قرارداد ردیابی می‌شود — نه لید سرد، نه دیتای بی‌کیفیت.</p></div>
<div class="card reveal"><div class="ic">📊</div><h3>گزارش ماهانهٔ تراز ارجاع</h3><p style="color:var(--muted)">هر ماه می‌بینید برند شما چند ارجاع داده، چند گرفته و چند قرارداد بسته — شفاف و قابل حسابرسی.</p></div>
</div>
</div></section>

<section class="alt"><div class="container">
<span class="eyebrow reveal" data-en="4 STEPS">۴ گام</span>
<h2 class="sec-title reveal" data-en-html="Becoming a <span class='grad-txt'>partner</span>">مسیر <span class="grad-txt">پارتنر</span> شدن</h2>
<div class="steps" style="margin-top:30px">
<div class="step reveal"><h3>گام ۱ — مذاکرهٔ ارزش، ۲۰ دقیقه</h3><p>یک تماس تصویری با بنیان‌گذار: برند شما به کدام صنعت و کدام فصل می‌خورد و انتظار ارجاع چقدر واقع‌بینانه است.</p></div>
<div class="step reveal"><h3>گام ۲ — انتخاب پکیج اسپانسری</h3><p>برنزی، نقره‌ای یا طلایی — متناسب با اندازهٔ شبکه و سطح حضور در رویدادهای فصل.</p></div>
<div class="step reveal"><h3>گام ۳ — امضای توافق یک‌صفحه‌ای</h3><p>مدت اسپانسری، صنعت انحصاری، مسئولیت‌ها و شفافیت گزارش — همه در یک صفحه، بدون پیچیدگی حقوقی.</p></div>
<div class="step reveal"><h3>گام ۴ — ارجاع در مقیاس</h3><p>انتقال زنجیره‌ای ارجاع از شبکهٔ فصل‌ها به تیم فروش شما + گزارش ماهانهٔ تراز ارجاع از داشبورد رئیس فصل.</p></div>
</div>
</div></section>

<section id="packages"><div class="container">
<span class="eyebrow reveal" data-en="SPONSOR PACKAGES">پکیج‌های اسپانسری</span>
<h2 class="sec-title reveal" data-en-html="Annual <span class='grad-txt'>sponsorship</span> packages">پکیج‌های <span class="grad-txt">اسپانسری</span> سالانه</h2>
<div class="grid g3" style="margin-top:18px">
<article class="ch-card reveal"><div class="ch-top"><h3>برنزی</h3><span class="ch-chip">یک فصل</span></div><p class="kpi-n" style="font-size:1.5rem">۱۲٬۰۰۰٬۰۰۰ <span style="font-size:.8rem">تومان/سال</span></p><ul class="les" style="list-style:disc;padding-inline-start:20px;color:var(--muted);font-size:.85rem"><li>انحصار صنعت در یک فصل</li><li>لوگو در صفحهٔ فصل</li><li>حضور در یک رویداد فصل به ازای هر فصل</li><li>گزارش ماهانهٔ تراز ارجاع</li></ul></article>
<article class="ch-card reveal" style="border-color:var(--acc)"><div class="ch-top"><h3>نقره‌ای</h3><span class="ch-chip" style="color:var(--accText);border-color:var(--accText)">پیشنهاد پایلوت</span></div><p class="kpi-n" style="font-size:1.5rem">۲۸٬۰۰۰٬۰۰۰ <span style="font-size:.8rem">تومان/سال</span></p><ul class="les" style="list-style:disc;padding-inline-start:20px;color:var(--muted);font-size:.85rem"><li>انحصار صنعت در سه فصل</li><li>لوگو در رویدادها و سایت</li><li>اسپانسری کارگاه آموزشی ماهانه</li><li>معرفی ماهانه در جلسات فصل</li><li>گزارش ماهانهٔ تراز ارجاع</li></ul></article>
<article class="ch-card reveal"><div class="ch-top"><h3>طلایی</h3><span class="ch-chip">شبکهٔ ملی</span></div><p class="kpi-n" style="font-size:1.5rem">۶۰٬۰۰۰٬۰۰۰ <span style="font-size:.8rem">تومان/سال</span></p><ul class="les" style="list-style:disc;padding-inline-start:20px;color:var(--muted);font-size:.85rem"><li>انحصار صنعت در ۱۲ شهر</li><li>اسپانسری گردهمایی فصل‌ها</li><li>دسترسی به پادکست و رسانهٔ هم‌افزا</li><li>عضویت پارتنر در شورای راهبری پایلوت</li><li>گزارش ماهانهٔ تراز ارجاع</li></ul></article>
</div>
</div></section>

<section class="alt"><div class="container">
<span class="eyebrow reveal" data-en="PILOT SPONSORS">اسپانسرهای فصل پایلوت</span>
<h2 class="sec-title reveal" data-en-html="Sponsor <span class='grad-txt'>seats</span> of the pilot chapter">صندلی‌های <span class="grad-txt">اسپانسری</span> فصل پایلوت</h2>
<div class="grid g3" style="margin-top:18px">
<div class="card reveal" style="border-style:dashed;text-align:center"><div class="ic">🥉</div><h3>صندلی برنزی ۱</h3><p style="color:var(--muted)">باز — پس از امضای توافق، لوگو و لینک برند همین‌جا منتشر می‌شود.</p></div>
<div class="card reveal" style="border-style:dashed;text-align:center"><div class="ic">🥈</div><h3>صندلی نقره‌ای ۱</h3><p style="color:var(--muted)">باز — اولویت با برندهای صنعت بیمه و حقوقی (صندلی‌های باز فصل قزوین).</p></div>
<div class="card reveal" style="border-style:dashed;text-align:center"><div class="ic">🥇</div><h3>صندلی طلایی ۱</h3><p style="color:var(--muted)">باز — برای برندی که می‌خواهد از ابتدای شبکه با ۱۲ شهر همراه باشد.</p></div>
</div>
<p class="reveal" style="color:var(--dim);font-size:.8rem;margin-top:14px" data-en="Honesty rule: no sponsor logo appears here before the one-page agreement is signed.">قانون صداقت هم‌افزا: تا وقتی توافق یک‌صفحه‌ای امضا نشود، هیچ لوگوی اسپانسری این‌جا منتشر نمی‌شود.</p>
</div></section>'''

STORE_JS = '''
<script>
/* v2.14.0 — brand store cart + printable order slip (phase 5) */
var PR=[
 {id:'tshirt', cat:'پوشاک', t:'ت‌شرت هم‌افزا', p:480000, desc:'پنبهٔ گرژ ۲۲۰ گرم، لوگوی سرمه‌ای — رنگ‌بندی مشکی/سرمه‌ای'},
 {id:'polo', cat:'پوشاک', t:'پولوشرت جلسه با لوگو', p:690000, desc:'رسمیِ جلسات صبح شنبه — با نشان هم‌افزا'},
 {id:'hoodie', cat:'پوشاک', t:'هودی شب‌کارج', p:980000, desc:'برای شب‌های بیلد محصول — سطر «شبکه‌سازی مهارت یادگرفتنی است»'},
 {id:'stand', cat:'استند فصل', t:'استند پارچه‌ای فصل', p:2200000, desc:'۱۲۰×۱۸۰ سانتی‌متر — لوکو فصل + نقشهٔ صندلی‌های صنعت'},
 {id:'seatpin', cat:'استند فصل', t:'نشان صندلی صنعت', p:350000, desc:'برجستهٔ روی میز برای هر عضو — «از هر صنعت یک نفر»'},
 {id:'trophy', cat:'هدایای ارجاع', t:'جام «ارجاع‌دهندهٔ ماه»', p:1500000, desc:'آیین ماهانهٔ فصل — اسم گیرنده حک می‌شود'},
 {id:'guestpack', cat:'هدایای ارجاع', t:'پک هدیهٔ مهمان', p:290000, desc:'کارت خوش‌آمد + نشان مهمان برای جلسهٔ اول'},
 {id:'refcards', cat:'هدایای ارجاع', t:'کارت ارجاع چاپی (۱۰۰ عدد)', p:450000, desc:'فرم ۳۰ ثانیه‌ای روی کاغذ — برای جلسهٔ بدون موبایل'}
];
function catGet(k,d){try{return JSON.parse(localStorage.getItem(k))||d}catch(e){return d}}
function catSet(k,v){try{localStorage.setItem(k,JSON.stringify(v))}catch(e){}}
function esc(s){return String(s).replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/"/g,'&quot;').replace(/'/g,'&#39;')}
function mget(){try{return JSON.parse(localStorage.getItem('bl_member'))}catch(e){return null}}
function money(n){return n.toLocaleString('fa-IR')}
function addToCart(id){
  var c=catGet('bl_cart',{}); c[id]=(c[id]||0)+1; catSet('bl_cart',c);
  paintStore(); return false;
}
function setQty(id,q){
  var c=catGet('bl_cart',{});
  if(q<=0) delete c[id]; else c[id]=q;
  catSet('bl_cart',c); paintStore(); return false;
}
function submitOrder(e){
  e.preventDefault();
  var name=document.getElementById('oName').value.trim();
  var mob=document.getElementById('oMob').value.trim();
  if(!name||!/^09\\d{9}$/.test(mob)){alert('نام و موبایل معتبر لازم است');return false}
  var c=catGet('bl_cart',{});
  var items=Object.keys(c).map(function(id){var it=PR.find(function(x){return x.id===id});return {t:it.t,p:it.p,q:c[id]}});
  if(!items.length){alert('سبد خرید خالی است');return false}
  var orders=catGet('bl_orders',[]);
  var o={id:'HA-'+Date.now().toString(36).toUpperCase(), name:name, mobile:mob,
    items:items, total:items.reduce(function(s,x){return s+x.p*x.q},0), at:Date.now()};
  orders.unshift(o); catSet('bl_orders',orders); catSet('bl_cart',{});
  document.getElementById('lastOrder').textContent=o.id;
  document.getElementById('slipRows').innerHTML=o.items.map(function(x){
    return '<div class="cart-row"><b>'+esc(x.t)+' × '+money(x.q)+'</b><b style="color:var(--accText)">'+money(x.p*x.q)+' تومان</b></div>';
  }).join('')+'<p style="text-align:start;font-weight:800;margin-top:8px">جمع: '+money(o.total)+' تومان</p>';
  paintStore();
  var el=document.getElementById('orderSlip'); el.style.display='block';
  el.scrollIntoView({block:'nearest'});
  return false;
}
function paintStore(){
  var c=catGet('bl_cart',{}), n=0, sum=0;
  Object.keys(c).forEach(function(id){var it=PR.find(function(x){return x.id===id}); n+=c[id]; sum+=c[id]*it.p});
  document.getElementById('cartBar').textContent=n+' کالا — '+money(sum)+' تومان';
  document.getElementById('cartRows').innerHTML = n
    ? Object.keys(c).map(function(id){var it=PR.find(function(x){return x.id===id});
      return '<div class="cart-row"><div><b>'+esc(it.t)+'</b><p class="ch-meta">'+money(it.p)+' تومان</p></div>'
        +'<div class="qty"><button class="btn btn-ghost btn-sm" onclick="return setQty(\\''+id+'\\','+(c[id]-1)+')">−</button>'
        +'<b>'+money(c[id])+'</b>'
        +'<button class="btn btn-ghost btn-sm" onclick="return setQty(\\''+id+'\\','+(c[id]+1)+')">+</button></div>'
        +'<b style="color:var(--accText)">'+money(c[id]*it.p)+' تومان</b></div>';
    }).join('') + '<p style="text-align:start;font-weight:800;margin-top:8px">جمع: '+money(sum)+' تومان</p>'
    : '<p style="color:var(--dim)">سبد خرید خالی است.</p>';
  document.getElementById('prodGrid').innerHTML=PR.map(function(it){
    return '<article class="ch-card"><div class="ch-top"><h3>'+esc(it.t)+'</h3><span class="ch-chip">'+esc(it.cat)+'</span></div>'
      +'<p style="color:var(--muted);font-size:.85rem">'+esc(it.desc)+'</p>'
      +'<p class="kpi-n" style="font-size:1.2rem">'+money(it.p)+' تومان</p>'
      +'<div class="ch-actions"><button class="btn btn-primary btn-sm" onclick="return addToCart(\\''+it.id+'\\')">افزودن به سبد</button></div></article>';
  }).join('');
  var me=mget();
  if(me){document.getElementById('oName').value=me.name;document.getElementById('oMob').value=me.mobile||''}
  var orders=catGet('bl_orders',[]);
  document.getElementById('myOrders').innerHTML = orders.length
    ? orders.map(function(o){return '<div class="my-reg"><div><b>'+o.id+'</b><p class="ch-meta">'+money(o.total)+' تومان · '+o.items.length+' قلم · تحویل حضوری در جلسهٔ فصل</p></div></div>'}).join('')
    : '<p style="color:var(--dim)">سفارشی ثبت نشده است.</p>';
  var lo=document.getElementById('lastOrder');
  if(lo && orders[0] && lo.textContent==='—') lo.textContent=orders[0].id;
}
window.addEventListener('DOMContentLoaded',paintStore);
</script>
'''

STORE_BODY = f'''
<header class="page-head"><div class="container">
<span class="kicker reveal" data-en="BRAND STORE">فروشگاه برندینگ</span>
<h1 class="reveal" data-en-html="Wear the <span class='grad-txt'>network</span> you are building">آب‌وهوای شبکه‌ای که می‌سازید را <span class="grad-txt">بپوشید</span></h1>
<p class="hero-sub reveal" data-en="Apparel, chapter stands and referral gifts for the pilot chapters. Order here, pay and pick up in person at the chapter meeting — the pilot runs on trust, not payment gateways.">پوشاک، استند فصل و هدایای ارجاع برای فصل‌های پایلوت. این‌جا سفارش بدهید، پرداخت و تحویل حضوری در جلسهٔ فصل — پایلوت روی اعتماد می‌چرخد، نه درگاه پرداخت.</p>
<div class="hero-cta reveal" style="margin-top:22px"><span class="btn btn-ghost" id="cartBar">۰ کالا — ۰ تومان</span></div>
</div></header>

<section><div class="container">
<span class="eyebrow reveal" data-en="CATALOG">کاتالوگ</span>
<h2 class="sec-title reveal" data-en-html="Pilot <span class='grad-txt'>catalog</span>">کاتالوگ <span class="grad-txt">پایلوت</span></h2>
<div class="grid g3" id="prodGrid" style="margin-top:18px"></div>
</div></section>

<section class="alt"><div class="container" style="max-width:820px">
<span class="eyebrow reveal" data-en="YOUR CART">سبد شما</span>
<h2 class="sec-title reveal" data-en-html="Review and <span class='grad-txt'>order</span>">بازبینی و <span class="grad-txt">سفارش</span></h2>
<div class="card reveal" id="cartRows" style="margin-top:16px"></div>
<form class="visit-form reveal" onsubmit="return submitOrder(event)" style="margin-top:18px">
<label for="oName" data-en="Full name">نام و نام خانوادگی</label>
<input id="oName" type="text" required style="margin:6px 0 12px">
<label for="oMob" data-en="Mobile">موبایل</label>
<input id="oMob" type="tel" inputmode="numeric" placeholder="۰۹۱۲۳۴۵۶۷۸۹" required style="margin:6px 0 12px">
<button class="btn btn-primary" type="submit" data-en="Place order — pay at the chapter meeting">ثبت سفارش — پرداخت حضوری در جلسهٔ فصل</button>
</form>
<div class="report-sheet reveal" id="orderSlip" style="display:none;margin-top:18px">
<h2 style="font-size:1.1rem">برگ سفارش هم‌افزا</h2>
<p class="rep-meta">شمارهٔ سفارش: <b id="lastOrder">—</b></p>
<div id="slipRows"></div>
<p class="rep-foot">پرداخت و تحویل حضوری در جلسهٔ فصل قزوین — این برگ را چاپ کنید یا شمارهٔ سفارش را نزد خود داشته باشید.</p>
<div class="no-print" style="margin-top:12px"><button class="btn btn-ghost btn-sm" onclick="window.print()">چاپ برگ سفارش</button></div>
</div>
<div class="card reveal" id="myOrders" style="margin-top:18px"></div>
<p class="reveal no-print" style="color:var(--dim);font-size:.8rem;margin-top:10px" data-en="Pilot honesty: prices are final, payment happens in person, and no payment gateway is involved.">صداقت پایلوت: قیمت‌ها نهایی است، پرداخت حضوری انجام می‌شود و هیچ درگاه پرداختی در کار نیست.</p>
</div></section>
{STORE_JS}'''

MEDIA_BODY = f'''
<header class="page-head"><div class="container">
<span class="kicker reveal" data-en="MEDIA & PRESS">رسانه و خبر</span>
<h1 class="reveal" data-en-html="The <span class='grad-txt'>HamAfza</span> newsroom">اتاق خبر <span class="grad-txt">هم‌افزا</span></h1>
<p class="hero-sub reveal" data-en="Real project milestones, the HamAfza podcast and a press kit with the official logos. No press releases about things that have not happened.">سرگذشت واقعی پروژه، پادکست هم‌افزا و کیت رسانه‌ای با لوگوهای رسمی. بیانیهٔ مطبوعاتی دربارهٔ چیزهایی که اتفاق نیفتاده منتشر نمی‌کنیم.</p>
</div></header>

<section><div class="container" style="max-width:820px">
<span class="eyebrow reveal" data-en="PROJECT NEWS">خبرهای پروژه</span>
<h2 class="sec-title reveal" data-en-html="Milestones, <span class='grad-txt'>as they happened</span>">نقاط عطف، <span class="grad-txt">همان‌طور که اتفاق افتاد</span></h2>
<div class="card reveal" style="margin-top:18px">
<div class="my-reg"><div><b>آذر ۱۴۰۵ — پورتال عضو و دایرکتوری (فاز ۲)</b><p class="ch-meta">ورود شماره‌محلی با کد تأیید، پروفایل GAINS، دایرکتوری اعضای اعتبارسنجی‌شده — v2.9.3 تا v2.11.0</p></div></div>
<div class="my-reg"><div><b>آذر ۱۴۰۵ — موتور ارجاع «هم‌افزا لایت» (فاز ۳)</b><p class="ch-meta">فرم ثبت ارجاع ۳۰ ثانیه‌ای، مسیر پیگیری تا قرارداد، داشبورد رئیس فصل — v2.12.0</p></div></div>
<div class="my-reg"><div><b>آذر ۱۴۰۵ — تقویم رویداد و آکادمی ۴ سطحی (فاز ۴)</b><p class="ch-meta">ثبت‌نام واقعی با ظرفیت و لیست انتظار، آزمون و نشان، داستان‌های هم‌افزا — v2.13.0</p></div></div>
<div class="my-reg"><div><b>آذر ۱۴۰۵ — برنامهٔ پارتنر و فروشگاه برندینگ (فاز ۵)</b><p class="ch-meta">همین نسخه — v2.14.0</p></div></div>
<div class="my-reg"><div><b>پایه — منتشر شد، سال ۱۴۰۵</b><p class="ch-meta">وب‌سایت رسمی هم‌افزا روی زیرساخت دائمی رایگان؛ هر فصل: از هر صنعت یک نفر، اعتبارسنجی انسانی، ارجاع قابل ردیابی</p></div></div>
</div>
</div></section>

<section class="alt"><div class="container" style="max-width:820px">
<span class="eyebrow reveal" data-en="PODCAST">پادکست</span>
<h2 class="sec-title reveal" data-en-html="The HamAfza <span class='grad-txt'>podcast</span>">پادکست <span class="grad-txt">هم‌افزا</span></h2>
<p class="reveal" style="color:var(--muted);text-align:justify" data-en="One season of ten episodes about building Iran's business network: guests, methods, and the honest numbers behind the pilot. Recording of episode 1 starts with the Qazvin pilot's first full month.">یک فصل، ده اپیزود دربارهٔ ساختن شبکهٔ کسب‌وکار ایران: مهمان‌ها، روش‌ها و اعداد صادقانهٔ پایلوت. ضبط اپیزود ۱ با گذشت کامل اولین ماه فصل قزوین شروع می‌شود.</p>
<div class="grid g2" style="margin-top:18px">
<div class="card reveal"><div class="ic">🎙</div><h3>اپیزود ۱ — چرا شبکه‌سازی سنتی در ایران جواب نمی‌دهد؟</h3><p style="color:var(--muted)">در حال ضبط — تجربهٔ سه سال شبکه‌سازی و سه دردی که هم‌افزا را ساختم.</p></div>
<div class="card reveal" style="border-style:dashed"><div class="ic">📼</div><h3>اپیزود ۲ تا ۱۰ — در برنامه</h3><p style="color:var(--muted)">اعتبارسنجی انسانی، اصل «از هر صنعت یک نفر»، اقتصاد ارجاع، تراز ارجاع، بنیان‌گذاری فصل، گزارش ماهانه، پارتنرها، فروشگاه برند، گزارش سال اول.</p></div>
</div>
</div></section>

<section><div class="container" style="max-width:820px">
<span class="eyebrow reveal" data-en="PRESS KIT">کیت رسانه‌ای</span>
<h2 class="sec-title reveal" data-en-html="Logos, boilerplate and <span class='grad-txt'>contact</span>">لوگو، مشخصات رسمی و <span class="grad-txt">تماس</span></h2>
<div class="card reveal" style="margin-top:18px">
<p style="color:var(--muted);font-size:.9rem;text-align:justify"><b style="color:var(--text)">متن رسمی معرفی:</b> هم‌افزا شبکهٔ کسب‌وکار ایرانی است با یک قانون ساده: از هر صنعت، یک نفر. اعضا پس از اعتبارسنجی انسانی در فصل‌های ۶۰ دقیقه‌ای حضوری گرد می‌آیند، ارجاع‌ها در پورتال ثبت و تا قرارداد ردیابی می‌شود، و هر فصل ماهانه گزارش می‌دهد. پایلوت از فصل قزوین شروع شده و نقشهٔ راه به ۱۲ شهر می‌رسد. کل پلتفرم روی زیرساخت دائمی رایگان اجرا می‌شود.</p>
<div class="ch-actions" style="margin-top:14px">
<a class="btn btn-ghost btn-sm" href="logo/logo-mark-color.svg" download data-keep="1">دانلود نشان رنگی (SVG)</a>
<a class="btn btn-ghost btn-sm" href="logo/logo-lockup-dark.svg" download data-keep="1">لوکو تیره (SVG)</a>
<a class="btn btn-ghost btn-sm" href="logo/logo-mark-512.png" download data-keep="1">نشان PNG (۵۱۲px)</a>
</div>
<p class="ch-meta" style="margin-top:12px">تماس رسانه‌ای: از طریق <a href="contact.html" style="color:var(--accText)">صفحهٔ تماس</a> — موضوع را «رسانه» بنویسید.</p>
</div>
</div></section>'''
