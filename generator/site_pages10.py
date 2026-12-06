import site_pages14 as P14
import site_pages12 as P12
"""Pages part 10 (v2.11.0, ROADMAP phase 2): member.html (پورتال عضو) + members.html (دایرکتوری اعضا).
Zero-cost permanent infrastructure: GitHub Pages (static) + browser localStorage + Telegram (free).
Designed so the OTP channel can later switch to a free-tier worker/Telegram bot without page changes."""

# ---------- shared member JS ----------
PORTAL_JS = '''
<script>
/* v2.11.0 — member portal (phase 2, permanently-free stack) */
var MSKEY='bl_member', MGKEY='bl_gains';
function esc(s){return String(s).replace(/</g,'&lt;')}
function mget(){try{return JSON.parse(localStorage.getItem(MSKEY))}catch(e){return null}}
function mset(v){try{localStorage.setItem(MSKEY,JSON.stringify(v))}catch(e){}}
function mdel(){try{localStorage.removeItem(MSKEY);localStorage.removeItem(MGKEY)}catch(e){}}
function mask(m){return m&&m.length>=11? m.slice(0,4)+'···'+m.slice(7):m}
function gget(){try{return JSON.parse(localStorage.getItem(MGKEY))||{}}catch(e){return {}}}
var OTPCODE=null;
function sendOTP(e){
  e.preventDefault();
  var m=document.getElementById('mMobile').value.trim();
  if(!/^09\\d{9}$/.test(m)){alert('شمارهٔ موبایل باید ۱۱ رقم و با ۰۹ شروع شود');return false}
  OTPCODE=String(Math.floor(100000+Math.random()*900000));
  document.getElementById('demoCode').textContent=OTPCODE;
  document.getElementById('step1').style.display='none';
  document.getElementById('step2').style.display='block';
  document.getElementById('oCode').focus();
  return false;
}
function verifyOTP(e){
  e.preventDefault();
  if(document.getElementById('oCode').value.trim()!==OTPCODE){alert('کد درست نیست — دوباره ببینید');return false}
  var me=mget()||{};
  me.mobile=document.getElementById('mMobile').value.trim();
  mset(me);
  if(me.name){showDash()}else{
    document.getElementById('step2').style.display='none';
    document.getElementById('step3').style.display='block';
    document.getElementById('oName').focus();
  }
  return false;
}
function saveName(e){
  e.preventDefault();
  var me=mget()||{};
  me.name=document.getElementById('oName').value.trim()||'عضو پایلوت';
  mset(me);
  showDash();
  return false;
}
function showDash(){
  var me=mget(); if(!me) return;
  document.getElementById('login').style.display='none';
  document.getElementById('dash').style.display='block';
  document.getElementById('cardName').textContent=me.name;
  document.getElementById('cardMobile').textContent=mask(me.mobile);
  document.getElementById('cardAvatar').textContent=(me.name||'؟').trim().charAt(0);
  var g=gget();
  ['gAims','gWins','gInts','gNet','gSkills'].forEach(function(id,i){
    document.getElementById(id).value=g[['goals','wins','interests','network','skills'][i]]||'';
  });
}
function saveGains(e){
  e.preventDefault();
  var g={goals:document.getElementById('gAims').value,
         wins:document.getElementById('gWins').value,
         interests:document.getElementById('gInts').value,
         network:document.getElementById('gNet').value,
         skills:document.getElementById('gSkills').value};
  try{localStorage.setItem(MGKEY,JSON.stringify(g))}catch(err){}
  var m=document.getElementById('gainsMsg');
  m.textContent='✓ پروفایل GAINS شما ذخیره شد — برای مصاحبهٔ اعتبارسنجی آماده است';
  m.setAttribute('data-en','\\u2713 GAINS profile saved — ready for the verification interview');
  m.style.display='block';
  return false;
}
function exportGains(){
  var me=mget()||{}, g=gget();
  var blob=new Blob([JSON.stringify({member:{name:me.name,mobile:mask(me.mobile)},gains:g},null,2)],{type:'application/json'});
  var a=document.createElement('a');
  a.href=URL.createObjectURL(blob);
  a.download='hamafza-gains-'+(me.name||'member')+'.json';
  a.click();
}
function logout(){
  mdel();
  document.getElementById('dash').style.display='none';
  document.getElementById('login').style.display='block';
  document.getElementById('step1').style.display='block';
  document.getElementById('step2').style.display='none';
  document.getElementById('step3').style.display='none';
}
window.addEventListener('DOMContentLoaded',function(){
  if(mget()) showDash();
});
</script>
'''

MEMBER_BODY = f'''
<header class="page-head"><div class="container">
<span class="kicker reveal" data-en="MEMBER PORTAL">پورتال عضو</span>
<h1 class="reveal" data-en-html="Your <span class='grad-txt'>pilot member portal</span>">پورتال <span class="grad-txt">عضو پایلوت</span> شما</h1>
<p class="hero-sub reveal" data-en="Log in with your mobile number, complete your GAINS profile and get ready for the verification interview — built only on permanently-free infrastructure: GitHub Pages, your browser's local storage and Telegram.">با شمارهٔ موبایل وارد شوید، پروفایل GAINS را کامل کنید و برای مصاحبهٔ اعتبارسنجی آماده شوید — ساخته‌شده فقط روی زیرساخت دائمی رایگان: GitHub Pages، حافظهٔ محلی مرورگر و تلگرام.</p>
</div></header>

<section><div class="container" style="max-width:820px">
<div class="ch-card reveal" style="border-style:dashed">
<b style="color:var(--accText)" data-en="Pilot privacy — honest by design">حریم خصوصی پایلوت — صادقانه</b>
<p style="margin:6px 0 0;color:var(--muted);font-size:.9rem" data-en="In pilot mode the OTP is shown on screen instead of SMS. Your profile is stored only in your own browser until a human verification interview — nothing is sent to any server, and nothing costs money.">در حالت پایلوت، کد تأیید به‌جای پیامک روی صفحه نمایش داده می‌شود. پروفایل شما فقط در مرورگر خودتان ذخیره می‌شود تا مصاحبهٔ اعتبارسنجی انسانی — هیچ داده‌ای به سروری فرستاده نمی‌شود و هیچ هزینه‌ای ندارد.</p>
</div>
</div></section>

<section id="login" class="alt"><div class="container" style="max-width:820px">
<span class="eyebrow reveal" data-en="LOGIN">ورود</span>
<h2 class="sec-title reveal" data-en-html="Enter with your <span class='grad-txt'>mobile number</span>">ورود با <span class="grad-txt">شمارهٔ موبایل</span></h2>
<div class="visit-form reveal">
<form id="step1" onsubmit="return sendOTP(event)">
<label for="mMobile" data-en="Mobile number">شمارهٔ موبایل</label>
<input id="mMobile" type="tel" inputmode="numeric" required placeholder="۰۹۱۲۳۴۵۶۷۸۹" data-en-ph="09123456789" style="margin:6px 0 14px">
<button class="btn btn-primary" type="submit" data-en="Get my code">دریافت کد</button>
</form>
<form id="step2" style="display:none" onsubmit="return verifyOTP(event)">
<p style="color:var(--dim);font-size:.85rem" data-en="Demo code — in the real pilot it is sent via Telegram:">کد نمایشی — در پایلوت واقعی از طریق تلگرام ارسال می‌شود:</p>
<p style="font-size:2rem;letter-spacing:.4rem;color:var(--accText);font-weight:800" id="demoCode">······</p>
<p style="color:var(--dim);font-size:.8rem;margin-bottom:12px">Telegram: <a href="https://t.me/AmirMotefaker" target="_blank" rel="noopener" style="color:var(--accText)">@AmirMotefaker</a></p>
<label for="oCode" data-en="6-digit code">کد ۶ رقمی</label>
<input id="oCode" type="text" inputmode="numeric" maxlength="6" required placeholder="······" style="margin:6px 0 14px;letter-spacing:.3rem;text-align:center;font-size:1.2rem">
<button class="btn btn-primary" type="submit" data-en="Verify & enter">تأیید و ورود</button>
</form>
<form id="step3" style="display:none" onsubmit="return saveName(event)">
<label for="oName" data-en="Your name (as members will see it)">نام شما (همان‌طور که اعضا می‌بینند)</label>
<input id="oName" type="text" required placeholder="نام کوچک و نام خانوادگی" data-en-ph="First and last name" style="margin:6px 0 14px">
<button class="btn btn-primary" type="submit" data-en="Open my dashboard">باز کردن داشبورد من</button>
</form>
</div>
</div></section>

<section id="dash" style="display:none"><div class="container">
<span class="eyebrow reveal" data-en="MY MEMBERSHIP">عضویت من</span>
<h2 class="sec-title reveal" data-en-html="Your <span class='grad-txt'>GAINS profile</span>">پروفایل <span class="grad-txt">GAINS</span> شما</h2>
<div class="grid g2" style="align-items:start;margin-top:18px">
<div class="ch-card reveal" style="text-align:center">
<div id="cardAvatar" style="width:72px;height:72px;line-height:72px;border-radius:50%;background:linear-gradient(135deg,var(--acc),var(--acc2));color:#fff;font-size:2rem;font-weight:800;margin:0 auto 12px">؟</div>
<h3 id="cardName" style="margin:0 0 4px">—</h3>
<p style="color:var(--dim);margin:0" id="cardMobile">—</p>
<span class="ch-chip" style="margin:10px auto 0;display:inline-block" data-en="Awaiting human verification">در انتظار اعتبارسنجی انسانی</span>
<div id="cardBadges" style="display:contents"></div>
<p style="color:var(--muted);font-size:.85rem;margin-top:12px" data-en="Book your 20-minute verification interview to lock your exclusive industry seat.">مصاحبهٔ اعتبارسنجی ۲۰ دقیقه‌ای خود را رزرو کنید تا صندلی انحصاری صنعت‌تان نهایی شود.</p>
<a class="btn btn-ghost" href="find-a-chapter.html" data-en="Pick my chapter">انتخاب فصل من</a>
<a class="btn btn-ghost" href="referral.html" data-en="Register a referral">ثبت ارجاع</a>
<a class="btn btn-ghost" href="store.html" data-en="Brand store">فروشگاه برندینگ</a>
</div>
<form class="visit-form reveal" onsubmit="return saveGains(event)">
<p style="margin:0 0 12px;font-weight:700;color:var(--accText)" data-en="GAINS — the five keys of a powerful referral profile">GAINS — پنج کلید پروفایل ارجاع قدرتمند</p>
<label data-en="Goals — numeric for this year">اهداف — عددی برای امسال</label>
<textarea id="gAims" rows="2" placeholder="مثلاً: ۲ توزیع‌کنندهٔ جدید در اصفهان تا مهر" data-en-ph="e.g. 2 new distributors in Isfahan by Mehr"></textarea>
<label data-en="Accomplishments — proof you can point to">دستاوردها — مدرکی که نشان دهید</label>
<textarea id="gWins" rows="2" placeholder="مثلاً: رشد ۳۰٪ فروش سال گذشته با شبکهٔ ارجاع" data-en-ph="e.g. 30% sales growth last year via referrals"></textarea>
<label data-en="Interests — outside work too">علایق — حتی خارج از کار</label>
<textarea id="gInts" rows="2" placeholder="مثلاً: کوه‌نوردی، شطرنج، کتاب‌های تاریخ" data-en-ph="e.g. hiking, chess, history books"></textarea>
<label data-en="Networks — groups you already belong to">شبکه‌ها — گروه‌هایی که همین حالا در آن‌ها هستید</label>
<textarea id="gNet" rows="2" placeholder="مثلاً: انجمن مدیریت ایران، شبکهٔ کارآفرینان البرز" data-en-ph="e.g. IMI, Alborz entrepreneurs network"></textarea>
<label data-en="Skills — what you can teach the chapter">مهارت‌ها — چه چیزی می‌توانید به فصل آموزش دهید</label>
<textarea id="gSkills" rows="2" placeholder="مثلاً: قیمت‌گذاری B2B، مذاکرهٔ صادرات" data-en-ph="e.g. B2B pricing, export negotiation"></textarea>
<button class="btn btn-primary" type="submit" style="margin-top:12px" data-en="Save my profile">ذخیرهٔ پروفایل من</button>
<p id="gainsMsg" style="display:none;color:var(--accText);font-size:.85rem;margin-top:10px"></p>
<div style="display:flex;gap:10px;flex-wrap:wrap;margin-top:14px">
<button class="btn btn-ghost" type="button" onclick="exportGains()" data-en="Export JSON for the interview">خروجی JSON برای مصاحبه</button>
<button class="btn btn-ghost" type="button" onclick="logout()" data-en="Log out">خروج</button>
</div>
</form>
</div>
</div></section>

<section class="alt"><div class="container" style="max-width:820px">
<span class="eyebrow reveal" data-en="MEMBER DIRECTORY">دایرکتوری اعضا</span>
<h2 class="sec-title reveal" data-en-html="See yourself in the <span class='grad-txt'>verified directory</span>">خودتان را در <span class="grad-txt">دایرکتوری تأییدشده</span> ببینید</h2>
<p class="reveal" style="color:var(--muted);text-align:justify" data-en="After your verification interview, your pilot profile (small name, industry, chapter) appears in the member directory — searchable by every verified member. Phone numbers are never published.">پس از مصاحبهٔ اعتبارسنجی، پروفایل پایلوت شما (نام کوچک، صنعت، فصل) در دایرکتوری اعضا با جست‌وجوی داخلی منتشر می‌شود — فقط برای اعضای تأییدشده. شمارهٔ تماس هرگز منتشر نمی‌شود.</p>
<div class="center" style="margin-top:20px"><a class="btn btn-primary" href="members.html" data-en="Open the directory →">دایرکتوری اعضا ←</a></div>
</div></section>
{PORTAL_JS}{P12.PORTAL_BADGE_JS}{P14.REMIND_CARD}{P14.REMIND_JS}'''

DIRECTORY_JS = '''
<script>
/* v2.11.0 — directory (static + your local pilot card) */
var FOUNDER = {name:'امیر متفکر', en:'Amir Motefaker', role:'بنیان‌گذار هم‌افزا', roleEn:'Founder, HamAfza',
  industry:'توسعهٔ کسب‌وکار و شبکه‌سازی B2B', industryEn:'B2B growth & networking', chapter:'فصل قزوین — شهر بنیان‌گذار',
  chapterEn:'Qazvin Chapter — Founding City', verified:true, tg:'https://t.me/AmirMotefaker',
  gains:'اهداف: ۱٬۰۰۰ عضو تأییدشده در ۱۲ شهر تا پایان سال اول · شبکه‌ها: کارآفرینان، مدیران صنایع البرز و قزوین · مهارت‌ها: شبکه‌سازی ساختارمند، پروفایل GAINS، ارجاع B2B'};
function mget(){try{return JSON.parse(localStorage.getItem('bl_member'))}catch(e){return null}}
function gget(){try{return JSON.parse(localStorage.getItem('bl_gains'))||{}}catch(e){return {}}}
function esc(s){return String(s).replace(/</g,'&lt;')}
function memCard(m){
  return '<article class="ch-card mem-card" data-search="'+esc((m.name+' '+m.industry+' '+m.chapter).toLowerCase())+'">'
   +'<div class="ch-top"><h3>'+esc(m.name)+'</h3>'
   +'<span class="ch-chip">'+(m.verified?'✓ تأییدشده':'در انتظار اعتبارسنجی')+'</span></div>'
   +'<p class="ch-meta">'+esc(m.role)+' · '+esc(m.industry)+'</p>'
   +'<p class="ch-meta" style="color:var(--accText)">'+esc(m.chapter)+'</p>'
   +'<div class="ch-seats"><b>GAINS</b><p style="margin:4px 0 0;color:var(--muted);font-size:.8rem">'+esc(m.gains)+'</p></div>'
   +(m.tg?'<a class="btn btn-ghost" href="'+m.tg+'" target="_blank" rel="noopener">تلگرام</a>':'<span class="ch-forming">تماس فقط از طریق تطبیق‌گر انسانی</span>')
   +'</article>';
}
function youCard(me){
  return '<article class="ch-card mem-card" data-search="'+esc((me.name+' شما من member').toLowerCase())+'">'
   +'<div class="ch-top"><h3>'+esc(me.name)+' (شما)</h3>'
   +'<span class="ch-chip" style="color:var(--dim);border-color:var(--dim)">در انتظار اعتبارسنجی</span></div>'
   +'<p class="ch-meta">عضو پایلوت · صنعت شما پس از مصاحبه ثبت می‌شود</p>'
   +'<p class="ch-meta" style="color:var(--accText)">پروفایل شما فقط روی دستگاه خودتان ذخیره است</p>'
   +'<div class="ch-actions"><a class="btn btn-primary" href="member.html" data-keep="1">تکمیل پروفایل GAINS</a></div>'
   +'</article>';
}
function paint(q){
  q=(q||'').trim().toLowerCase();
  var html=[];
  if(!q || FOUNDER.name.toLowerCase().indexOf(q)>-1 || FOUNDER.industry.indexOf(q)>-1 || FOUNDER.chapter.indexOf(q)>-1)
    html.push(memCard(FOUNDER));
  var me=mget();
  if(me && (!q || (me.name||'').toLowerCase().indexOf(q)>-1)) html.push(youCard(me));
  var grid=document.getElementById('dirGrid');
  var base=document.getElementById('dirBase').innerHTML;
  grid.innerHTML = html.length? html.join('')+base
    : '<div class="card" style="grid-column:1/-1;text-align:center"><div class="ic">🔍</div>'
    +'<h3>چیزی پیدا نشد</h3><p style="color:var(--muted)">با این عبارت عضوی نیست — نام، صنعت یا فصل دیگری را امتحان کنید.</p></div>';
}
window.addEventListener('DOMContentLoaded',function(){
  paint('');
  var i=document.getElementById('dirSearch');
  i.addEventListener('input',function(){paint(i.value)});
});
</script>
'''

DIRECTORY_BODY = f'''
<header class="page-head"><div class="container">
<span class="kicker reveal" data-en="MEMBER DIRECTORY">دایرکتوری اعضا</span>
<h1 class="reveal" data-en-html="Verified professionals, <span class='grad-txt'>one seat per industry</span>">حرفه‌ای‌های تأییدشده، <span class="grad-txt">از هر صنعت یک نفر</span></h1>
<p class="hero-sub reveal" data-en="Only verified pilot members appear here — first name, industry and chapter. Phone numbers are never published; contact runs through the human matchmaking team or Telegram links members choose to share.">فقط اعضای پایلوتِ تأییدشده اینجا منتشر می‌شوند — نام کوچک، صنعت و فصل. شمارهٔ تماس هرگز منتشر نمی‌شود؛ تماس از طریق تیم تطبیق انسانی یا لینک تلگرامی که خود عضو انتخاب کرده.</p>
</div></header>

<section><div class="container" style="max-width:820px">
<div class="finder-bar reveal" style="margin-top:0">
<div class="fb-field" style="grid-column:1/-1"><label for="dirSearch" data-en="Search members — name, industry, chapter">جست‌وجوی اعضا — نام، صنعت، فصل</label>
<input id="dirSearch" type="search" placeholder="مثلاً قزوین، مارکتینگ، امیر" data-en-ph="e.g. Qazvin, marketing"></div>
</div>
<div class="grid g2" id="dirGrid" style="margin-top:18px"></div>
<p id="dirBase" style="display:none"></p>
<p class="reveal" style="color:var(--dim);font-size:.8rem;margin-top:14px" data-en="Pilot status: the directory opens with the founding chapter of Qazvin. New members are added by a human verifier after the 20-minute GAINS interview — never automatically.">وضعیت پایلوت: دایرکتوری با فصل بنیان‌گذار قزوین باز می‌شود. اعضای جدید فقط پس از مصاحبهٔ ۲۰ دقیقه‌ای GAINS توسط اعتبارسنج انسانی اضافه می‌شوند — هرگز به‌صورت خودکار.</p>
</div></section>

<section class="alt"><div class="container" style="max-width:820px">
<span class="eyebrow reveal" data-en="JOIN THE LIST">به لیست بپیوندید</span>
<h2 class="sec-title reveal" data-en-html="Your seat is <span class='grad-txt'>still open</span>">صندلی شما <span class="grad-txt">هنوز باز است</span></h2>
<p class="reveal" style="color:var(--muted);text-align:justify" data-en="Complete your GAINS profile in the member portal, request a free visit, and pass the verification interview — then your card appears exactly here.">پروفایل GAINS خود را در پورتال عضو کامل کنید، درخواست مهمانی رایگان بدهید و مصاحبهٔ اعتبارسنجی را بگذرانید — بعد کارت شما دقیقاً همین‌جا ظاهر می‌شود.</p>
<div class="hero-cta reveal" style="display:flex;gap:12px;flex-wrap:wrap;margin-top:18px">
<a class="btn btn-primary" href="member.html" data-en="Member portal →">پورتال عضو ←</a>
<a class="btn btn-ghost" href="find-a-chapter.html" data-en="Find a chapter first">اول فصل خود را پیدا کنید</a>
</div>
</div></section>
{DIRECTORY_JS}'''
