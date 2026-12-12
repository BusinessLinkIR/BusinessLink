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

MEMBER2_JS = '''
<script>
/* v2.16.0 — BNI modules: membership funnel + 1-2-1 scheduler + worksheets (per-member, local-only) */
var FK='bl_121s', DK='bl_121docs';
var FUNNEL=['بازدیدکننده','درخواست','مصاحبهٔ اعتبارسنجی','تأیید در جلسه','عضو تأییدشده'];
function jg16(k,d){try{return JSON.parse(localStorage.getItem(k))||d}catch(e){return d}}
function js16(k,v){try{localStorage.setItem(k,JSON.stringify(v))}catch(e){}}
function esc16(s){return String(s||'').replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/"/g,'&quot;')}
function myStage(){
  var me=jg16('bl_member',null); if(!me) return 0;
  if(me.verified) return 4;
  var g=jg16('bl_gains',{}), B=jg16('bl_badges',[]);
  if(B.indexOf('lv1')>-1) return 3;
  if(g.goals&&g.network) return 2;
  return 1;
}
function pipe16(stage){
  var h='<div class="pipe">';
  FUNNEL.forEach(function(s,i){ h+='<span class="pd '+(i<stage?'done':(i===stage?'active':''))+'"><i></i>'+s+'</span>'; });
  return h+'</div>';
}
function paintFunnel(){
  var st=myStage(), box=document.getElementById('funnelBox');
  if(box) box.innerHTML=pipe16(st)+'<p style="color:var(--dim);font-size:.82rem;margin:12px 0 0">گام جاری: <b style="color:var(--accText)">'+FUNNEL[st]+'</b> — تکمیل پروفایل GAINS و گذراندن سطح ۱ آکادمی، وضعیت شما را در پایلوت جلو می‌برد؛ تأیید نهایی با کمیتهٔ عضویت است.</p>';
  var chip=document.getElementById('cardStatusChip');
  if(chip){ chip.style.display='inline-block'; chip.textContent='وضعیت: '+FUNNEL[st]; chip.setAttribute('data-en','Status: '+FUNNEL[st]); }
}
function last7_16(d){ try{ return (Date.now()-new Date(d).getTime())<=7*24*3600*1000 }catch(e){ return false } }
function add121(e){
  e.preventDefault();
  var who=document.getElementById('dWho').value.trim();
  if(!who){alert('نام عضو لازم است');return false}
  var a=jg16(FK,[]);
  a.unshift({who:who, when:document.getElementById('dWhen').value, note:document.getElementById('dNote').value.trim(), at:Date.now()});
  js16(FK,a); document.getElementById('dWho').value=''; document.getElementById('dNote').value='';
  paint121(); return false;
}
function del121(at){ js16(FK,jg16(FK,[]).filter(function(x){return x.at!==at})); paint121(); }
function paint121(){
  var a=jg16(FK,[]);
  var wk=a.filter(function(x){return x.when&&last7_16(x.when)}).length;
  var kw=document.getElementById('k121Week'), kt=document.getElementById('k121Total');
  if(kw) kw.textContent=wk.toLocaleString('fa-IR');
  if(kt) kt.textContent=a.length.toLocaleString('fa-IR');
  var box=document.getElementById('d121List'); if(!box) return;
  box.innerHTML = a.length? a.map(function(x){
    var d=''; try{ d=new Date(x.when).toLocaleDateString('fa-IR') }catch(e){}
    return '<div style="border-bottom:1px solid var(--line);padding:10px 0">'
      +'<b>'+esc16(x.who)+'</b> <span style="color:var(--dim);font-size:.78rem">— '+d+'</span>'
      +'<p style="margin:6px 0 0;color:var(--muted);font-size:.85rem">'+esc16(x.note||'')+'</p>'
      +'<button class="btn btn-ghost btn-sm" style="margin-top:8px" onclick="del121('+x.at+')">حذف</button></div>';
  }).join('') : '<p style="color:var(--dim);font-size:.85rem;margin:0">هنوز تک‌به‌تکی ثبت نشده — هفته‌ای یکی شروع کنید؛ هدف «قانون یک»: ۱ تک‌به‌تک در هفته.</p>';
}
var DOCS16=jg16(DK,{bio:'',sphere:[],top10:''});
function paintSphere(){
  var el=document.getElementById('sphereList'); if(!el) return;
  el.innerHTML = (DOCS16.sphere||[]).length? DOCS16.sphere.map(function(s,i){
    return '<span class="ch-chip" style="cursor:pointer" title="حذف" onclick="delSphere('+i+')">'+esc16(s)+' ×</span>';
  }).join('') : '<span style="color:var(--dim);font-size:.8rem">حلقهٔ تماس خالی است — ۳ تا ۵ صنعت مکمل اضافه کنید.</span>';
}
function addSphere(){
  var v=document.getElementById('wSphere').value.trim(); if(!v)return;
  DOCS16.sphere=DOCS16.sphere||[]; DOCS16.sphere.push(v); document.getElementById('wSphere').value='';
  js16(DK,DOCS16); paintSphere();
}
function delSphere(i){ DOCS16.sphere.splice(i,1); js16(DK,DOCS16); paintSphere(); }
function saveDoc(kind){
  if(kind==='bio') DOCS16.bio=document.getElementById('wBio').value;
  if(kind==='top10') DOCS16.top10=document.getElementById('wTop10').value;
  js16(DK,DOCS16);
  var m=document.getElementById('docMsg');
  m.textContent='✓ ذخیره شد — کاربرگ‌ها در مصاحبهٔ اعتبارسنجی و تک‌به‌تک‌ها استفاده می‌شوند';
  m.setAttribute('data-en','✓ Saved — used in the validation interview and your 1-2-1s');
  m.style.display='block';
}
window.addEventListener('DOMContentLoaded',function(){
  paintFunnel(); paint121();
  var b=document.getElementById('wBio'), t=document.getElementById('wTop10');
  if(b) b.value=DOCS16.bio||'';
  if(t) t.value=DOCS16.top10||'';
  paintSphere();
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
<span class="ch-chip" style="margin:10px auto 0;display:inline-block;display:none" id="cardStatusChip">در انتظار اعتبارسنجی انسانی</span>
<div id="cardFunnel" style="margin:12px 0 0"></div>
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
<section class="alt"><div class="container" style="max-width:920px">
<span class="eyebrow reveal" data-en="MEMBERSHIP FUNNEL">قیف عضویت</span>
<h2 class="sec-title reveal" data-en-html="Your <span class='grad-txt'>membership status</span> — visitor to verified member">وضعیت <span class="grad-txt">عضویت شما</span> — از بازدیدکننده تا عضو تأییدشده</h2>
<p class="reveal" style="color:var(--muted);text-align:justify" data-en="The BNI-style funnel runs in five stages: Visitor → Application → 20-minute validation interview → Approval in the meeting → Verified member with an exclusive seat. Your stage advances when each step is done — in the pilot, the president and membership committee confirm every transition.">قیف به سبک BNI پنج مرحله دارد: بازدیدکننده ← درخواست ← مصاحبهٔ اعتبارسنجی ۲۰ دقیقه‌ای ← تأیید در جلسه ← عضو تأییدشده با صندلی انحصاری. وضعیت شما با انجام هر گام جلو می‌رود — در پایلوت، رئیس و کمیتهٔ عضویت هر گذار را تأیید می‌کنند.</p>
<div class="ch-card reveal" id="funnelBox" style="margin-top:18px"></div>
<div class="hero-cta reveal" style="display:flex;gap:12px;flex-wrap:wrap;margin-top:16px">
<a class="btn btn-primary" href="join.html" data-en="Submit application →">ثبت درخواست عضویت ←</a>
<a class="btn btn-ghost" href="contact.html" data-en="Book the 20-min interview">رزرو مصاحبهٔ ۲۰ دقیقه‌ای</a>
</div>
</div></section>

<section><div class="container" style="max-width:920px">
<span class="eyebrow reveal" data-en="1-2-1 SCHEDULER">تک‌به‌تک</span>
<h2 class="sec-title reveal" data-en-html="The weekly <span class='grad-txt'>1-2-1</span> — the GAINS referral strategy session">تک‌به‌تک <span class="grad-txt">هفتگی</span> — جلسهٔ راهبردی ارجاع</h2>
<p class="reveal" style="color:var(--muted);text-align:justify" data-en="BNI's engine: one 1-2-1 per week, built on the GAINS exchange and four worksheets. Plan it, log it and count it — the Power of One bar tracks your last 7 days.">موتور BNI: هر هفته یک تک‌به‌تک بر پایهٔ تبادل GAINS و چهار کاربرگ. برنامه‌ریزی کنید، ثبت کنید و بشمارید — نوار «قانون یک» هفت روز گذشته شما را ردیابی می‌کند.</p>
<div class="kpi-row reveal" style="margin-top:14px">
<div class="card kpi"><div class="ic">🎯</div><p class="kpi-n" id="k121Week">۰</p><p style="color:var(--muted)" data-en="This week (goal: 1)">این هفته (هدف: ۱)</p></div>
<div class="card kpi"><div class="ic">📅</div><p class="kpi-n" id="k121Total">۰</p><p style="color:var(--muted)" data-en="Total logged">مجموع ثبت‌شده</p></div>
</div>
<div class="grid g2" style="align-items:start;margin-top:16px">
<form class="visit-form reveal" onsubmit="return add121(event)">
<label for="dWho" data-en="With which member?">با کدام عضو؟</label>
<input id="dWho" type="text" required placeholder="نام عضو" data-en-ph="Member name" style="margin:6px 0 10px">
<label for="dWhen" data-en="Date">تاریخ</label>
<input id="dWhen" type="date" required style="margin:6px 0 10px">
<label for="dNote" data-en="Agenda — what did you exchange?">دستور جلسه — چه تبادلی داشتید؟</label>
<textarea id="dNote" rows="2" placeholder="مثلاً: تبادل GAINS و کاربرگ ده مشتری برتر" data-en-ph="e.g. GAINS exchange + top-10 customers"></textarea>
<button class="btn btn-primary" type="submit" style="margin-top:12px" data-en="Log the 1-2-1">ثبت تک‌به‌تک</button>
</form>
<div class="ch-card reveal" id="d121List" style="max-height:340px;overflow:auto"></div>
</div>
</div></section>

<section class="alt"><div class="container" style="max-width:920px">
<span class="eyebrow reveal" data-en="1-2-1 WORKSHEETS">کاربرگ‌های تک‌به‌تک</span>
<h2 class="sec-title reveal" data-en-html="Bio, <span class='grad-txt'>contact sphere</span> &amp; top-10 customers">بیو، <span class="grad-txt">حلقهٔ تماس</span> و ده مشتری برتر</h2>
<p class="reveal" style="color:var(--muted);text-align:justify" data-en="The three BNI worksheets that make introductions precise: your one-paragraph bio, your contact sphere (industries whose customers naturally need you), and your best-10 customers — the profile of the referral you actually want.">سه کاربرگ BNI که معرفی‌ها را دقیق می‌کند: بیوی یک‌پاراگرافی، حلقهٔ تماس (صنایعی که مشتری‌شان طبیعتاً به شما نیاز دارد) و ده مشتری برتر — پروفایلِ ارجاعی که واقعاً می‌خواهید.</p>
<div class="grid g3" style="align-items:start;margin-top:16px">
<div class="ch-card reveal">
<div class="ic">📖</div><h3 data-en="Bio">بیو</h3>
<textarea id="wBio" rows="5" placeholder="یک پاراگراف: چه می‌کنید، برای چه کسی، تفاوت شما" data-en-ph="One paragraph: what you do, for whom, your edge" style="margin:10px 0"></textarea>
<button class="btn btn-ghost btn-sm" onclick="saveDoc('bio')" data-en="Save">ذخیره</button>
</div>
<div class="ch-card reveal">
<div class="ic">🔗</div><h3 data-en="Contact sphere">حلقهٔ تماس</h3>
<div id="sphereList" style="display:flex;flex-wrap:wrap;gap:8px;margin:10px 0"></div>
<input id="wSphere" type="text" placeholder="صنعت + اینتر (مثلاً: تأسیسات ساختمان)" data-en-ph="Industry + Enter" style="margin-bottom:10px" onkeydown="if(event.key==='Enter'){{event.preventDefault();addSphere()}}">
<button class="btn btn-ghost btn-sm" onclick="saveDoc('sphere')" data-en="Save">ذخیره</button>
</div>
<div class="ch-card reveal">
<div class="ic">⭐</div><h3 data-en="Top-10 customers">ده مشتری برتر</h3>
<textarea id="wTop10" rows="5" placeholder="۱۰ خط: بهترین مشتری‌های تاریخ شما (حجم، صنعت، چرا عالی بودند)" data-en-ph="10 lines: your best-ever customers" style="margin:10px 0"></textarea>
<button class="btn btn-ghost btn-sm" onclick="saveDoc('top10')" data-en="Save">ذخیره</button>
</div>
</div>
<p id="docMsg" style="display:none;color:var(--accText);font-size:.85rem;margin-top:12px"></p>
</div></section>

{PORTAL_JS}{P12.PORTAL_BADGE_JS}{P14.REMIND_CARD}{P14.REMIND_JS}{MEMBER2_JS}'''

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
