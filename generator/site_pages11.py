"""Pages part 11 (v2.12.0, ROADMAP phase 3): referral.html (موتور ارجاع هم‌افزا لایت) + president.html (داشبورد رئیس فصل).
Same permanently-free stack as phase 2: GitHub Pages + browser localStorage — a referral is trackable
from registration to contract with zero paper and zero Telegram."""

REF_JS = '''
<script>
/* v2.12.0 — referral engine (phase 3, permanently-free stack) */
var RKEY='bl_refs';
var STAGES=['ثبت','تماس','جلسه','پیش‌فاکتور','قرارداد'];
var URG={now:['فوری — امروز','#ff8a80'],week:['این هفته','#ffd54f'],later:['اداره‌دار','#69f0ae']};
function rget(){try{return JSON.parse(localStorage.getItem(RKEY))||[]}catch(e){return []}}
function rset(v){try{localStorage.setItem(RKEY,JSON.stringify(v))}catch(e){}}
function esc(s){return String(s).replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/"/g,'&quot;').replace(/'/g,'&#39;')}
function mget(){try{return JSON.parse(localStorage.getItem('bl_member'))}catch(e){return null}}
function faDate(t){try{return new Date(t).toLocaleDateString('fa-IR')}catch(e){return ''}}
function myDir(r){var me=mget();if(!me)return null;if(r.from===me.name)return 'given';if(r.to===me.name)return 'received';return null}
function filterRefs(){
  var f=document.getElementById('rFilter').value;
  var all=rget();
  if(f==='all') return all;
  return all.filter(function(r){return myDir(r)===f});
}
function addRef(e){
  e.preventDefault();
  var r={id:Date.now(),
    from:document.getElementById('rFrom').value.trim(),
    to:document.getElementById('rTo').value,
    biz:document.getElementById('rBiz').value.trim(),
    need:document.getElementById('rNeed').value.trim(),
    urg:document.querySelector('input[name=rUrg]:checked').value,
    stage:0, owner:'', created:Date.now(),
    history:[{s:0,at:Date.now()}]};
  if(!r.from||!r.biz){alert('نام ارجاع‌دهنده و معرفی‌شده لازم است');return false}
  var a=rget(); a.unshift(r); rset(a);
  document.getElementById('rBiz').value=''; document.getElementById('rNeed').value='';
  paint();
  return false;
}
function advance(id){
  var a=rget();
  a.forEach(function(r){ if(r.id===id && r.stage<4){ r.stage++; r.history.push({s:r.stage,at:Date.now()}); }});
  rset(a); paint();
}
function delRef(id){ if(!confirm('این ارجاع حذف شود؟'))return; rset(rget().filter(function(r){return r.id!==id})); paint(); }
function setOwner(id,v){ var a=rget(); a.forEach(function(r){ if(r.id===id) r.owner=v.trim(); }); rset(a); }
function pipe(r){
  var h='<div class="pipe">';
  STAGES.forEach(function(s,i){
    var cls = i<r.stage? 'done' : (i===r.stage? 'active':'');
    h+='<span class="pd '+cls+'"><i></i>'+s+'</span>';
  });
  return h+'</div>';
}
function paint(){
  var refs=filterRefs(), me=mget();
  document.getElementById('rList').innerHTML = refs.length? refs.map(function(r){
    var u=URG[r.urg]||['',''];
    var done=r.stage===4;
    return '<article class="ch-card ref-card">'
      +'<div class="ch-top"><h3>'+esc(r.biz)+'</h3>'
      +'<span class="ch-chip" style="color:'+u[1]+';border-color:'+u[1]+'">'+u[0]+'</span></div>'
      +'<p class="ch-meta">ارجاع‌دهنده: '+esc(r.from)+' → هدف: '+esc(r.to)+'</p>'
      +'<p class="ch-meta" style="color:var(--accText)">نیاز: '+esc(r.need)+'</p>'
      +'<p class="ch-meta" style="color:var(--dim);font-size:.75rem">ثبت: '+faDate(r.created)+' · بدون کاغذ، بدون تلگرام — قابل ردیابی</p>'
      +pipe(r)
      +(done
        ?'<div class="ch-actions"><span class="ch-chip" style="color:var(--accText);border-color:var(--accText)">✓ قرارداد بسته شد — مسیر کامل شد</span></div>'
        :'<div class="ch-actions"><input class="own-in" type="text" placeholder="مالک این مرحله" value="'+esc(r.owner)+'" onchange="setOwner('+r.id+',this.value)">'
        +'<button class="btn btn-primary btn-sm" onclick="advance('+r.id+')">مرحلهٔ بعد ← '+STAGES[r.stage+1]+'</button></div>')
      +'<div class="ch-actions"><button class="btn btn-ghost btn-sm" onclick="delRef('+r.id+')">حذف</button></div>'
      +'</article>';
  }).join('') : '<div class="card" style="grid-column:1/-1;text-align:center"><div class="ic">🤝</div><h3>هنوز ارجاعی ثبت نشده</h3><p style="color:var(--muted)">اولین ارجاع ۳۰ ثانیه‌ای را با فرم بالا ثبت کنید و مسیر آن را تا قرارداد ردیابی کنید.</p></div>';
  var all=rget(), w=0, c=0;
  all.forEach(function(r){ if(r.stage<4)w++; if(r.stage===4)c++; });
  document.getElementById('stTotal').textContent=all.length;
  document.getElementById('stLive').textContent=w;
  document.getElementById('stDone').textContent=c;
  if(me) document.getElementById('rFrom').value=me.name;
}
window.addEventListener('DOMContentLoaded',paint);
</script>
'''

REFERRAL_BODY = f'''
<header class="page-head"><div class="container">
<span class="kicker reveal" data-en="REFERRAL ENGINE">موتور ارجاع</span>
<h1 class="reveal" data-en-html="A referral in <span class='grad-txt'>30 seconds</span>, tracked to the contract">ارجاع در <span class="grad-txt">۳۰ ثانیه</span>، قابل ردیابی تا قرارداد</h1>
<p class="hero-sub reveal" data-en="Who, what need, how urgent — that's the whole form. Then a four-step pipeline (Call → Meeting → Invoice → Contract) with a named owner on every step. No paper, no Telegram, no cost.">چه کسی، چه نیاز، چه فوریت — کل فرم همین است. بعد یک مسیر چهار مرحله‌ای با مالک مشخص: تماس ← جلسه ← پیش‌فاکتور ← قرارداد. بدون کاغذ، بدون تلگرام، بدون هزینه.</p>
</div></header>

<section><div class="container" style="max-width:820px">
<span class="eyebrow reveal" data-en="30-SECOND FORM">فرم ۳۰ ثانیه‌ای</span>
<h2 class="sec-title reveal" data-en-html="Register the <span class='grad-txt'>referral</span>">ثبت <span class="grad-txt">ارجاع</span></h2>
<form class="visit-form reveal" onsubmit="return addRef(event)">
<label for="rFrom" data-en="Referrer — who gives this referral">ارجاع‌دهنده — چه کسی ارجاع می‌دهد</label>
<input id="rFrom" type="text" required placeholder="نام شما" data-en-ph="Your name" style="margin:6px 0 12px">
<label for="rTo" data-en="Target member — who receives it">عضو هدف — ارجاع به کدام صاحب صنعت</label>
<select id="rTo" style="margin:6px 0 12px">
<option>امیر متفکر — توسعهٔ کسب‌وکار و شبکه‌سازی (قزوین)</option>
{''.join('<option>صاحب صنعت '+i+' — فصل قزوین</option>' for i in ['مارکتینگ و رشد','ساختمان و املاک','بیمه','حقوقی','غذایی و رستوران','فناوری اطلاعات','مالی و سرمایه‌گذاری','لجستیک و حمل‌ونقل','تولید و صنعت','توزیع و پخش'])}
</select>
<label for="rBiz" data-en="Who do you introduce?">چه کسی را معرفی می‌کنید؟</label>
<input id="rBiz" type="text" required placeholder="نام و کسب‌وکار معرفی‌شده" data-en-ph="Name and business of the intro" style="margin:6px 0 12px">
<label for="rNeed" data-en="What do they need — one clear sentence">چه نیازی دارند — یک جملهٔ شفاف</label>
<textarea id="rNeed" rows="2" required placeholder="مثلاً: برای ۲ شعبهٔ جدید در البرز بیمهٔ آتش‌سوزی می‌خواهد" data-en-ph="e.g. needs fire insurance for 2 new branches"></textarea>
<p style="margin:10px 0 6px;font-weight:700" data-en="Urgency">فوریت</p>
<div class="urg-row no-print">
<label class="urg u-now"><input type="radio" name="rUrg" value="now" checked> فوری — امروز</label>
<label class="urg u-week"><input type="radio" name="rUrg" value="week"> این هفته</label>
<label class="urg u-later"><input type="radio" name="rUrg" value="later"> ادامه‌دار</label>
</div>
<button class="btn btn-primary" type="submit" style="margin-top:14px" data-en="Register referral — 30 seconds">ثبت ارجاع — ۳۰ ثانیه</button>
</form>
</div></section>

<section class="alt"><div class="container">
<div class="kpi-row no-print reveal">
<div class="card kpi"><div class="ic">🤝</div><p class="kpi-n" id="stTotal">۰</p><p style="color:var(--muted)" data-en="Referrals">ارجاع</p></div>
<div class="card kpi"><div class="ic">⏳</div><p class="kpi-n" id="stLive">۰</p><p style="color:var(--muted)" data-en="In the pipeline">در جریان</p></div>
<div class="card kpi"><div class="ic">📜</div><p class="kpi-n" id="stDone">۰</p><p style="color:var(--muted)" data-en="Contracts">قرارداد</p></div>
</div>
<div class="finder-bar no-print reveal" style="margin-top:16px">
<div class="fb-field"><label for="rFilter" data-en="Filter">فیلتر</label>
<select id="rFilter" onchange="paint()"><option value="all">همهٔ ارجاع‌ها</option><option value="given">دادهٔ من</option><option value="received">گرفتهٔ من</option></select></div>
</div>
<span class="eyebrow reveal no-print" data-en="4-STEP PIPELINE">مسیر پیگیری ۴ مرحله‌ای</span>
<h2 class="sec-title reveal no-print" data-en-html="From registration to <span class='grad-txt'>contract</span>">از ثبت تا <span class="grad-txt">قرارداد</span></h2>
<div class="grid g2" id="rList" style="margin-top:18px"></div>
</div></section>

<section><div class="container" style="max-width:820px">
<span class="eyebrow reveal" data-en="CHAPTER OPS">مدیریت فصل</span>
<h2 class="sec-title reveal" data-en-html="The president's <span class='grad-txt'>dashboard</span>">داشبورد <span class="grad-txt">رئیس فصل</span></h2>
<p class="reveal" style="color:var(--muted);text-align:justify" data-en="Weekly attendance, referral balance per member, opportunity lights and a monthly PDF report — all on the same permanently-free infrastructure.">حضور هفتگی، تراز ارجاع هر عضو، چراغ‌های فرصت و گزارش ماهانهٔ PDF — همه روی همان زیرساخت دائمی رایگان.</p>
<div class="hero-cta reveal" style="display:flex;gap:12px;flex-wrap:wrap;margin-top:18px">
<a class="btn btn-primary" href="president.html" data-en="Open the president dashboard →">داشبورد رئیس فصل ←</a>
<a class="btn btn-ghost" href="member.html" data-en="Member portal">پورتال عضو</a>
</div>
</div></section>
{REF_JS}'''

PRES_JS = '''
<script>
/* v2.12.0 — chapter president dashboard (phase 3) */
var RKEY='bl_refs', MKEY='bl_members', AKEY='bl_att';
var WEEKS=['شنبهٔ ۱','شنبهٔ ۲','شنبهٔ ۳','شنبهٔ ۴','شنبهٔ ۵','شنبهٔ ۶','شنبهٔ ۷','شنبهٔ ۸'];
var SEATS_OPEN=4; /* Qazvin founding chapter open seats */
function jget(k,d){try{return JSON.parse(localStorage.getItem(k))||d}catch(e){return d}}
function jset(k,v){try{localStorage.setItem(k,JSON.stringify(v))}catch(e){}}
function esc(s){return String(s).replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/"/g,'&quot;').replace(/'/g,'&#39;')}
function faDate(t){try{return new Date(t).toLocaleDateString('fa-IR')}catch(e){return ''}}
function faMonth(){try{return new Date().toLocaleDateString('fa-IR',{month:'long',year:'numeric'})}catch(e){return ''}}
function refs(){return jget(RKEY,[])}
function members(){var m=jget(MKEY,[]);return m.length?m:['بنیان‌گذار — امیر متفکر']}
function att(){return jget(AKEY,{})}
function addMember(e){
  e.preventDefault();
  var v=document.getElementById('mName').value.trim(); if(!v)return false;
  var m=jget(MKEY,[]); if(m.indexOf(v)<0){m.push(v);jset(MKEY,m)}
  document.getElementById('mName').value='';
  paint(); return false;
}
function delMember(name){
  if(!confirm('این عضو از لیست حضور حذف شود؟'))return;
  jset(MKEY, members().filter(function(x){return x!==name}));
  paint();
}
function toggleAtt(name,w){
  var a=att(); if(!a[w])a[w]={};
  a[w][name]=a[w][name]?0:1; jset(AKEY,a); paint();
}
function attRate(name){var a=att(),c=0;WEEKS.forEach(function(w){if(a[w]&&a[w][name])c++});return c}
function lights(){
  var L=[], r=refs(), now=Date.now();
  var stalled=r.filter(function(x){return x.stage===1 && now-x.created>604800000});
  var urgent=r.filter(function(x){return x.urg==='now' && x.stage<4});
  var contracts=r.filter(function(x){return x.stage===4});
  var a=att(), thisWeek=a['شنبهٔ ۱']||{};
  if(stalled.length) L.push(['🔴','ارجاع متوقف در مرحلهٔ «تماس» بیش از ۷ روز: '+stalled.length+' مورد — مالک تعیین کنید']);
  else L.push(['🟢','هیچ ارجاعی بیش از ۷ روز در مرحلهٔ تماس گیر نکرده']);
  if(urgent.length) L.push(['🟡','ارجاع «فوری» هنوز به قرارداد نرسیده: '+urgent.length+' مورد']);
  else L.push(['🟢','ارجاع فوری باز نداریم']);
  var wk=att().hasOwnProperty('شنبهٔ ۱');
  if(!wk) L.push(['🟡','حضور جلسهٔ شنبهٔ ۱ هنوز ثبت نشده است']);
  else L.push(['🟢','حضور هفتهٔ اول ثبت شده']);
  L.push(['🟡',SEATS_OPEN+' صندلی باز در فصل قزوین — حقوقی، بیمه، ساختمان و املاک، غذایی: هر صندلی یک معرف بالقوه']);
  if(contracts.length) L.push(['🟢',contracts.length+' قرارداد از ارجاع بسته شده — الگوی موفق فصل برای گزارش ماهانه']);
  else L.push(['🟡','هنوز قراردادی از مسیر ارجاع بسته نشده — هدف این ماه']);
  return L;
}
function paint(){
  var r=refs(), m=members();
  var live=r.filter(function(x){return x.stage<4}).length;
  var done=r.filter(function(x){return x.stage===4}).length;
  var rate=r.length? Math.round(done*100/r.length):0;
  document.getElementById('kTotal').textContent=r.length;
  document.getElementById('kLive').textContent=live;
  document.getElementById('kDone').textContent=done;
  document.getElementById('kRate').textContent=rate+'٪';
  document.getElementById('lightList').innerHTML=lights().map(function(l){
    return '<div class="light-item"><span class="lg">'+l[0]+'</span><p>'+esc(l[1])+'</p></div>';
  }).join('');
  document.getElementById('attRows').innerHTML=m.map(function(n){
    var a=att();
    return '<div class="att-row"><b>'+esc(n)+'</b><span class="att-weeks">'
      +WEEKS.map(function(w){var on=a[w]&&a[w][n];
        return '<button class="wk-btn'+(on?' on':'')+'" onclick="toggleAtt(\\''+esc(n)+'\\',\\''+w+'\\')">'+(on?'✓':'—')+'</button>';
      }).join('')
      +'</span><span class="att-rate">'+attRate(n)+'/۸</span><button class="btn btn-ghost btn-sm" onclick="delMember(\\''+esc(n)+'\\')">✕</button></div>';
  }).join('');
  buildReport(r,m);
}
function memberStats(r,name){
  var g=0,t=0,c=0;
  r.forEach(function(x){ if(x.from===name)g++; if(x.to.indexOf(name)>-1||x.to===name)t++; if((x.from===name||x.to===name)&&x.stage===4)c++; });
  return [g,t,c];
}
function buildReport(r,m){
  document.getElementById('repMonth').textContent=faMonth();
  document.getElementById('repDate').textContent=faDate(Date.now());
  document.getElementById('repRows').innerHTML=m.map(function(n){
    var s=memberStats(r,n);
    return '<tr><td>'+esc(n)+'</td><td>'+s[0]+'</td><td>'+s[1]+'</td><td>'+s[2]+'</td><td>'+attRate(n)+'/۸</td></tr>';
  }).join('');
  document.getElementById('repLights').innerHTML=lights().map(function(l){
    return '<li>'+l[0]+' '+esc(l[1])+'</li>';
  }).join('');
}
function printReport(){ window.print(); }
function exportAll(){
  var blob=new Blob([JSON.stringify({members:members(),attendance:att(),referrals:refs()},null,2)],{type:'application/json'});
  var a=document.createElement('a'); a.href=URL.createObjectURL(blob);
  a.download='hamafza-chapter-qazvin.json'; a.click();
}
window.addEventListener('DOMContentLoaded',paint);
</script>
'''

PRESIDENT_BODY = f'''
<header class="page-head"><div class="container">
<span class="kicker reveal" data-en="CHAPTER PRESIDENT DASHBOARD">داشبورد رئیس فصل</span>
<h1 class="reveal" data-en-html="The pilot chapter <span class='grad-txt'>control room</span>">اتاق فرمان <span class="grad-txt">فصل پایلوت</span></h1>
<p class="hero-sub reveal" data-en="Weekly attendance, referral balance, opportunity lights and a monthly PDF report for the founding chapter of Qazvin — permanently-free infrastructure only.">حضور هفتگی، تراز ارجاع، چراغ‌های فرصت و گزارش ماهانهٔ PDF برای فصل بنیان‌گذار قزوین — فقط با زیرساخت دائمی رایگان.</p>
</div></header>

<section><div class="container">
<div class="kpi-row no-print reveal">
<div class="card kpi"><div class="ic">🤝</div><p class="kpi-n" id="kTotal">۰</p><p style="color:var(--muted)" data-en="Total referrals">کل ارجاع‌ها</p></div>
<div class="card kpi"><div class="ic">⏳</div><p class="kpi-n" id="kLive">۰</p><p style="color:var(--muted)" data-en="In pipeline">در جریان</p></div>
<div class="card kpi"><div class="ic">📜</div><p class="kpi-n" id="kDone">۰</p><p style="color:var(--muted)" data-en="Contracts">قرارداد</p></div>
<div class="card kpi"><div class="ic">📈</div><p class="kpi-n" id="kRate">۰٪</p><p style="color:var(--muted)" data-en="Conversion rate">نرخ تبدیل</p></div>
</div>
</div></section>

<section class="alt"><div class="container">
<span class="eyebrow reveal no-print" data-en="OPPORTUNITY LIGHTS">چراغ‌های فرصت</span>
<h2 class="sec-title reveal no-print" data-en-html="What the chapter must <span class='grad-txt'>act on now</span>">فصل باید همین حالا روی چه چیزی <span class="grad-txt">عمل کند؟</span></h2>
<div class="card reveal" id="lightList" style="max-width:820px"></div>
</div></section>

<section><div class="container" style="max-width:820px">
<span class="eyebrow reveal no-print" data-en="WEEKLY ATTENDANCE">حضور هفتگی</span>
<h2 class="sec-title reveal no-print" data-en-html="Saturdays, <span class='grad-txt'>marked in 10 seconds</span>">شنبه‌ها، ثبت در <span class="grad-txt">۱۰ ثانیه</span></h2>
<form class="visit-form reveal no-print" onsubmit="return addMember(event)" style="display:flex;gap:10px;align-items:center">
<input id="mName" type="text" placeholder="نام عضو یا مهمان" data-en-ph="Member or guest name" required>
<button class="btn btn-primary" type="submit" data-en="Add">افزودن</button>
</form>
<div id="attRows" class="reveal no-print"></div>
<p class="reveal no-print" style="color:var(--dim);font-size:.8rem;margin-top:10px" data-en="Tap a cell to mark attendance. Everything is stored in this browser until the pilot's shared free database (phase 4).">هر خانه را لمس کنید تا حضور ثبت شود. همه‌چیز تا پایگاه اشتراکی رایگان فاز ۴ در همین مرورگر ذخیره می‌شود.</p>
</div></section>

<section class="alt"><div class="container" style="max-width:820px">
<span class="eyebrow reveal no-print" data-en="MONTHLY REPORT">گزارش ماهانه</span>
<h2 class="sec-title reveal no-print" data-en-html="One page, <span class='grad-txt'>printable as PDF</span>">یک صفحه، <span class="grad-txt">قابل ذخیره به PDF</span></h2>
<div class="hero-cta reveal no-print" style="display:flex;gap:12px;flex-wrap:wrap;margin-bottom:20px">
<button class="btn btn-primary" onclick="printReport()" data-en="Print / Save as PDF">چاپ / ذخیره به PDF</button>
<button class="btn btn-ghost" onclick="exportAll()" data-en="Export chapter JSON">خروجی JSON فصل</button>
</div>
<div id="report" class="report-sheet">
<div class="rep-head">
<h2>فصل قزوین — شهر بنیان‌گذار · گزارش ماهانه</h2>
<p id="repMonth">—</p>
<p class="rep-meta">هم‌افزا · موتور ارجاع «هم‌افزا لایت» · تاریخ گزارش: <span id="repDate"></span></p>
</div>
<div class="rep-wrap"><table class="rep-table">
<thead><tr><th>عضو</th><th>ارجاع داده</th><th>ارجاع گرفته</th><th>قرارداد</th><th>حضور</th></tr></thead>
<tbody id="repRows"></tbody>
</table></div>
<h3>چراغ‌های فرصت این ماه</h3>
<ul id="repLights"></ul>
<p class="rep-foot">این گزارش از ثبت ارجاع تا قرارداد بدون کاغذ و بدون تلگرام تولید شده است — زیرساخت دائمی رایگان هم‌افزا.</p>
</div>
</div></section>
{PRES_JS}'''
