"""Pages part 12 (v2.13.0, ROADMAP phase 4): pilot event calendar with real registration
(capacity + waitlist), the structured 4-level academy with short quizzes and badges,
and «داستان‌های هم‌افزا» — appended to the existing events.html and academy.html pages.
Same permanently-free stack: GitHub Pages + browser localStorage."""

EV_JS = '''
<script>
/* v2.13.0 — pilot event calendar with real registration (phase 4) */
var EV=[
 {id:'ev1', t:'جلسهٔ مهمان رایگان — فصل قزوین', d:function(){return nxt(6)}, fmt:'حضوری · قزوین · ۱۰:۰۰', cap:12,
  desc:'ببینید یک جلسهٔ ۶۰ دقیقه‌ای واقعاً چگونه ارجاع می‌سازد — دو جلسهٔ مهمان رایگان، بدون هیچ تعهدی.'},
 {id:'ev2', t:'کارگاه GAINS: پروفایل ارجاع شما در ۲۰ دقیقه', d:function(){return nxt(2)}, fmt:'آنلاین · ۲۱:۰۰', cap:30,
  desc:'در همین کارگاه پروفایل GAINS خود را در پورتال عضو کامل می‌کنید — پیش‌نیاز مصاحبهٔ اعتبارسنجی.'},
 {id:'ev3', t:'کارگاه ثبت ارجاع ۳۰ ثانیه‌ای', d:function(){return nxt(6,2)}, fmt:'آنلاین · ۲۱:۰۰', cap:20,
  desc:'تمرین عملی با موتور ارجاع: از «چه کسی، چه نیاز، چه فوریت» تا قرارداد.'},
 {id:'ev4', t:'نشست رئیسان فصل پایلوت', d:function(){return nxt(5)}, fmt:'آنلاین · ۱۸:۰۰', cap:8,
  desc:'حضور هفتگی، چراغ‌های فرصت و گزارش ماهانه — برای راهبران فصل‌های در حال شکل‌گیری.'}
];
function nxt(wd,weeks){ weeks=weeks||1;
  var d=new Date(), k=(7+wd-d.getDay())%7; if(!k)k=7;
  d.setDate(d.getDate()+k+(weeks-1)*7); return d;
}
function faD(t){try{return t.toLocaleDateString('fa-IR',{month:'long',day:'numeric'})}catch(e){return ''}}
function evR(){try{return JSON.parse(localStorage.getItem('bl_regs'))||{}}catch(e){return {}}}
function evW(v){try{localStorage.setItem('bl_regs',JSON.stringify(v))}catch(e){}}
function esc(s){return String(s).replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/"/g,'&quot;').replace(/'/g,'&#39;')}
function mget(){try{return JSON.parse(localStorage.getItem('bl_member'))}catch(e){return null}}
function toggleReg(id){
  var p=document.getElementById('reg-'+id), all=document.querySelectorAll('.reg-panel');
  all.forEach(function(x){if(x!==p)x.style.display='none'});
  p.style.display=(p.style.display==='block')?'none':'block';
  var me=mget();
  if(me){ document.querySelector('#reg-'+id+' .rg-name').value=me.name;
          document.querySelector('#reg-'+id+' .rg-mob').value=me.mobile||''; }
  return false;
}
function doReg(e,id){
  e.preventDefault();
  var name=document.querySelector('#reg-'+id+' .rg-name').value.trim();
  var mob=document.querySelector('#reg-'+id+' .rg-mob').value.trim();
  if(!name||!/^09\\d{9}$/.test(mob)){alert('نام و شمارهٔ موبایل معتبر لازم است');return false}
  var R=evR(), list=R[id]||[], ev=EV.find(function(x){return x.id===id});
  if(list.some(function(x){return x.mobile===mob})){alert('این شماره قبلاً برای همین رویداد ثبت شده است');return false}
  var wait=list.filter(function(x){return !x.wait}).length>=ev.cap;
  list.push({name:name,mobile:mob,wait:wait,at:Date.now()}); R[id]=list; evW(R);
  paintEv();
  return false;
}
function cancelReg(id,mob){
  var R=evR(); R[id]=(R[id]||[]).filter(function(x){return x.mobile!==mob});
  evW(R); paintEv(); return false;
}
function paintEv(){
  var R=evR(), me=mget();
  document.getElementById('evGrid').innerHTML=EV.map(function(ev){
    var list=R[ev.id]||[], n=list.filter(function(x){return !x.wait}).length;
    var pct=Math.min(100,Math.round(n*100/ev.cap));
    var full=n>=ev.cap;
    return '<article class="ch-card ev-card">'
      +'<div class="ch-top"><h3>'+esc(ev.t)+'</h3>'
      +(full?'<span class="ch-chip" style="color:#ffd54f;border-color:#ffd54f">لیست انتظار</span>'
            :'<span class="ch-chip">'+esc(ev.fmt)+'</span>')+'</div>'
      +'<p class="ch-meta" style="color:var(--accText);font-weight:700">'+faD(ev.d())+'</p>'
      +'<p style="color:var(--muted);font-size:.85rem">'+esc(ev.desc)+'</p>'
      +'<div class="ev-cap"><div class="ev-cap-bar" style="width:'+pct+'%"></div></div>'
      +'<p class="ch-meta">'+n+' از '+ev.cap+' ظرفیت تکمیل شده</p>'
      +'<div class="ch-actions"><button class="btn '+(full?'btn-ghost':'btn-primary')+'" onclick="return toggleReg(\\''+ev.id+'\\')">'
      +(full?'پیوستن به لیست انتظار':'ثبت‌نام رایگان')+'</button></div>'
      +'<form class="reg-panel visit-form" id="reg-'+ev.id+'" style="display:none" onsubmit="return doReg(event,\\''+ev.id+'\\')">'
      +'<label>نام</label><input class="rg-name" type="text" required>'
      +'<label>موبایل</label><input class="rg-mob" type="tel" inputmode="numeric" placeholder="۰۹۱۲۳۴۵۶۷۸۹">'
      +'<button class="btn btn-primary" type="submit">'+(full?'ثبت در لیست انتظار':'ثبت‌نام')+'</button>'
      +'<p style="color:var(--dim);font-size:.72rem;margin:0">ثبت‌نام پایلوت روی همین دستگاه ذخیره و در جلسه تأیید می‌شود.</p></form>'
      +'</article>';
  }).join('');
  var mine=[], all=[];
  EV.forEach(function(ev){ (R[ev.id]||[]).forEach(function(x){ if(me && x.mobile===me.mobile){ mine.push({ev:ev,x:x}); } all.push(1); }); });
  var total=all.length;
  document.getElementById('myRegs').innerHTML = me
    ? (mine.length
        ? mine.map(function(m){ return '<div class="my-reg"><div><b>'+esc(m.ev.t)+'</b><p class="ch-meta">'+faD(m.ev.d())+' · '+(m.x.wait?'لیست انتظار':'تأییدشده')+'</p></div>'
          +'<button class="btn btn-ghost btn-sm" onclick="return cancelReg(\\''+m.ev.id+'\\',\\''+esc(m.x.mobile)+'\\')">لغو</button></div>'; }).join('')
        : '<p style="color:var(--dim)">هنوز در رویدادی ثبت‌نام نکرده‌اید — با همین شمارهٔ پورتال ثبت‌نام کنید تا اینجا ببینید.</p>')
    : '<p style="color:var(--dim)">برای دیدن ثبت‌نام‌های خود، اول از <a href="member.html" style="color:var(--accText)">پورتال عضو</a> وارد شوید.</p>';
  var b=document.getElementById('evCount'); if(b) b.textContent=total;
}
window.addEventListener('DOMContentLoaded',paintEv);
</script>
'''

EVENTS_CAL = f'''
<section class="alt"><div class="container">
<span class="eyebrow reveal" data-en="PILOT CALENDAR">تقویم پایلوت</span>
<h2 class="sec-title reveal" data-en-html="Real registration, <span class='grad-txt'>real capacity</span>">ثبت‌نام واقعی، <span class="grad-txt">ظرفیت واقعی</span></h2>
<p class="reveal" style="color:var(--muted);text-align:justify" data-en="Pilot events of the founding Qazvin chapter — dates are computed live so the calendar never goes stale. Register with your name and mobile; when a session fills up, the waitlist starts automatically. On this permanently-free infrastructure, registrations live in your browser until the pilot's shared free database.">رویدادهای پایلوت فصل بنیان‌گذار قزوین — تاریخ‌ها همان لحظه از «شنبهٔ آینده» محاسبه می‌شوند تا تقویم هرگز کهنه نشود. با نام و موبایل ثبت‌نام کنید؛ اگر ظرفیت پر شد، لیست انتظار به‌صورت خودکار فعال می‌شود. روی زیرساخت دائمی رایگان، ثبت‌نام‌ها تا پایگاه اشتراکی رایگانِ پایلوت در مرورگر شما می‌مانند.</p>
<div class="kpi-row reveal" style="max-width:420px;margin:16px 0 0">
<div class="card kpi"><div class="ic">📅</div><p class="kpi-n" id="evCount">۰</p><p style="color:var(--muted)" data-en="Registrations on this device">ثبت‌نام روی این دستگاه</p></div>
</div>
<div class="grid g2" id="evGrid" style="margin-top:18px"></div>
<div class="card reveal" id="myRegs" style="max-width:820px;margin-top:20px"></div>
</div></section>

<section><div class="container">
<span class="eyebrow reveal" data-en="HAM-AFZA STORIES">داستان‌های هم‌افزا</span>
<h2 class="sec-title reveal" data-en-html="Real stories from the <span class='grad-txt'>pilot chapters</span>">داستان‌های واقعی از <span class="grad-txt">فصل‌های پایلوت</span></h2>
<div class="grid g2" style="margin-top:18px">
<article class="ch-card story-card reveal">
<div class="ch-top"><h3>امیر متفکر — قزوین، شهر بنیان‌گذار</h3><span class="ch-chip" style="color:var(--accText);border-color:var(--accText)">بنیان‌گذار</span></div>
<p style="color:var(--muted);text-align:justify;font-size:.9rem">سال‌ها شبکه‌سازی کردم و همیشه یک درد تکرار می‌شد: معرفی‌ها اتفاقی بودند، پیگیریشان به فردا نمی‌رسید و از هر صنعت چند نفر با هم رقابت می‌کردند نه با هم هم‌افزا. هم‌افزا را ساختم تا همین سه مشکل در ایران جواب قطعی داشته باشد: ارجاع ثبت‌شده و قابل ردیابی تا قرارداد، اعتبارسنجی انسانیِ هر عضو، و اصل «از هر صنعت یک نفر». فصل قزوین شنبه‌ها حضوری، آن‌جا شروع می‌شود — بعد تهران ×۲، اصفهان، شیراز، مشهد، تبریز و البرز.</p>
<div class="ch-actions"><a class="btn btn-ghost" href="about.html" data-keep="1">قصهٔ کامل هم‌افزا</a></div>
</article>
<article class="ch-card story-card reveal" style="border-style:dashed">
<div class="ch-top"><h3>جای داستان شما</h3><span class="ch-chip">پس از پایلوت</span></div>
<p style="color:var(--muted);text-align:justify;font-size:.9rem">پس از اعتبارسنجی و اولین قرارداد از مسیر ارجاع، ویدئوی ۶۰ ثانیه‌ای شما («من کی‌ام، چه می‌خواهم، چه می‌دهم») همین‌جا منتشر می‌شود — مثل My BNI Story خودشان. دستور ساخت ویدئو و تمرینش در آکادمی، سطح ۲ آموزش داده می‌شود.</p>
<div class="ch-actions"><a class="btn btn-primary" href="academy.html" data-keep="1">آکادمی — سطح ۲</a></div>
</article>
</div>
</div></section>
{EV_JS}'''

AC_JS = '''
<script>
/* v2.13.0 — structured 4-level academy with quizzes and badges (phase 4) */
var LV=[
 {id:'lv1', t:'سطح ۱ — شروع', badge:'🌱', en:'Start',
  les:['دستور جلسهٔ ۶۰ دقیقه‌ای و چراییِ ساختار','اصل «از هر صنعت یک نفر» و صندلی انحصاری صنعت','دو جلسهٔ مهمان رایگان و مسیر عضویت'],
  qs:[{q:'هر جلسهٔ هم‌افزا چقدر طول می‌کشد؟',o:['۶۰ دقیقه','۹۰ دقیقه','۲ ساعت'],a:0},
      {q:'اصل «از هر صنعت یک نفر» یعنی چه؟',o:['اعضای هر صنعت با هم رقابت می‌کنند','از هر صنعت فقط یک صندلی وجود دارد','عضویت بدون محدودیت است'],a:1},
      {q:'قبل از عضویت چه فرصتی دارید؟',o:['یک تماس تلفنی','تخفیف عضویت','دو جلسهٔ مهمان رایگان'],a:2}]},
 {id:'lv2', t:'سطح ۲ — ارجاع‌دهنده', badge:'🤝', en:'Referrer',
  les:['پروفایل GAINS: پنج کلید ارجاع‌پذیری','فرم ۳۰ ثانیه‌ای: چه کسی، چه نیاز، چه فوریت','مسیر پیگیری ۴ مرحله‌ای: تماس ← جلسه ← پیش‌فاکتور ← قرارداد'],
  qs:[{q:'فرم ثبت ارجاع ۳۰ ثانیه‌ای از کدام فیلدها تشکیل شده است؟',o:['چه کسی، چه نیاز، چه فوریت','نام شرکت و سمت','شمارهٔ قرارداد و مبلغ'],a:0},
      {q:'اولین مرحلهٔ مسیر پیگیری ارجاع چیست؟',o:['پیش‌فاکتور','تماس','امضای قرارداد'],a:1},
      {q:'پنج کلید پروفایل GAINS کدام‌اند؟',o:['اهداف، دستاوردها، علایق، شبکه‌ها، مهارت‌ها','قیمت، محصول، بازار، رقیب، برند','حضور، ارجاع، قرارداد، پیگیری، گزارش'],a:0}]},
 {id:'lv3', t:'سطح ۳ — رئیس فصل', badge:'📊', en:'Chapter President',
  les:['حضور هفتگی و چراغ‌های فرصت داشبورد','تراز ارجاع: داده در برابر گرفته','گزارش ماهانهٔ فصل و ذخیرهٔ PDF'],
  qs:[{q:'چراغ قرمز فرصت در داشبورد رئیس فصل یعنی چه؟',o:['ارجاعی بیش از ۷ روز در مرحلهٔ «تماس» متوقف مانده','ظرفیت رویداد پر شده','حضور ۱۰۰٪ است'],a:0},
      {q:'ابزار ثبت حضور هفتگی کجاست؟',o:['دایرکتوری اعضا','داشبورد رئیس فصل','پورتال عضو'],a:1},
      {q:'گزارش ماهانهٔ فصل چگونه به PDF تبدیل می‌شود؟',o:['با دکمهٔ «چاپ / ذخیره به PDF»','با ارسال ایمیل','با تلگرام'],a:0}]},
 {id:'lv4', t:'سطح ۴ — مربی', badge:'🎓', en:'Mentor',
  les:['اعتبارسنجی انسانی: مصاحبهٔ ۲۰ دقیقه‌ای GAINS','آموزش اعضا و ساخت ویدئوی ۶۰ ثانیه‌ای داستان','انتقال فصل به راهبر مؤسس بعدی'],
  qs:[{q:'اعتبارسنجی اعضای پایلوت چگونه انجام می‌شود؟',o:['با فرم خودکار','با مصاحبهٔ انسانی ۲۰ دقیقه‌ای','با پیامک'],a:1},
      {q:'ویدئوی ۶۰ ثانیه‌ای داستان هر عضو چه ساختاری دارد؟',o:['من کی‌ام، چه می‌خواهم، چه می‌دهم','رزومهٔ کامل','معرفی شرکت'],a:0},
      {q:'وقتی صندلی یک صنعت پر می‌شود، متقاضی بعدی چه می‌شود؟',o:['رد می‌شود','در همان فصل عضو می‌شود','به لیست انتظار می‌رود'],a:2}]}
];
function jg(k,d){try{return JSON.parse(localStorage.getItem(k))||d}catch(e){return d}}
function jw(k,v){try{localStorage.setItem(k,JSON.stringify(v))}catch(e){}}
function badges(){return jg('bl_badges',[])}
function startQuiz(id){
  document.getElementById('quiz-'+id).style.display='block';
  document.getElementById('start-'+id).style.display='none';
  return false;
}
function gradeQuiz(e,id){
  e.preventDefault();
  var lv=LV.find(function(x){return x.id===id});
  var ok=0;
  lv.qs.forEach(function(q,i){
    var c=document.querySelector('input[name=q-'+id+'-'+i+']:checked');
    if(c && +c.value===q.a) ok++;
  });
  var B=badges();
  var msg, good;
  if(ok===lv.qs.length){
    if(B.indexOf(id)<0){B.push(id);jw('bl_badges',B)}
    good=true;
    msg='✓ '+ok+' از '+lv.qs.length+' — نشان «'+lv.t+'» صادر شد و در پورتال عضو نمایش داده می‌شود';
  }else{
    good=false;
    msg='✗ '+ok+' از '+lv.qs.length+' — درس‌ها را بخوانید و دوباره تلاش کنید (قبولی: هر سه پاسخ درست)';
  }
  paintAc();
  var box=document.getElementById('acResult');
  box.style.color=good?'var(--accText)':'#ff8a80';
  box.textContent=msg;
  box.style.display='block';
  box.scrollIntoView({block:'nearest'});
  return false;
}
function resetAc(){
  if(!confirm('همهٔ نشان‌ها پاک شوند؟'))return;
  jw('bl_badges',[]); paintAc();
}
function paintAc(){
  var B=badges();
  document.getElementById('acProg').textContent=B.length+' از ۴';
  document.getElementById('acChips').innerHTML=LV.map(function(l){
    var on=B.indexOf(l.id)>-1;
    return '<span class="badge-chip'+(on?' on':'')+'">'+l.badge+' '+l.t+(on?' ✓':'')+'</span>';
  }).join('');
  document.getElementById('lvGrid').innerHTML=LV.map(function(l){
    var passed=B.indexOf(l.id)>-1;
    return '<article class="ch-card lv-card">'
      +'<div class="ch-top"><h3>'+l.t+'</h3><span class="lv-num">'+l.badge+'</span></div>'
      +'<ul class="les">'+l.les.map(function(x){return '<li>'+x+'</li>'}).join('')+'</ul>'
      +(passed
        ?'<p style="color:var(--accText);font-weight:700">✓ نشان این سطح را دارید</p>'
        :'<button class="btn btn-primary" id="start-'+l.id+'" onclick="return startQuiz(\\''+l.id+'\\')">آزمون کوتاه این سطح (۳ سؤال)</button>')
      +(passed?'':'<form class="visit-form quiz" id="quiz-'+l.id+'" style="display:none" onsubmit="return gradeQuiz(event,\\''+l.id+'\\')">'
        +l.qs.map(function(q,i){
          return '<p class="qq">'+(i+1)+'. '+q.q+'</p>'
            +'<div class="qo">'+q.o.map(function(o,j){
              return '<label><input type="radio" name="q-'+l.id+'-'+i+'" value="'+j+'"> '+o+'</label>';
            }).join('')+'</div>';
        }).join('')
        +'<button class="btn btn-primary" type="submit">پایان آزمون</button>'
        +'<p class="qres" id="res-'+l.id+'" style="display:none"></p></form>')
      +'</article>';
  }).join('');
}
window.addEventListener('DOMContentLoaded',paintAc);
</script>
'''

MSP2_JS = '''
<script>
/* v2.16.0 — MSP 7-step path + 60-second builder (BNI-style onboarding) */
var MK='bl_msp7', S60='bl_60s';
var MSP=[
 'پیام چشم‌انداز بنیان‌گذار را دیدید و اصل «از هر صنعت یک نفر» را می‌دانید',
 'پروفایل کامل + GAINS در پورتال عضو تکمیل شد',
 'سطح ۱ آکادمی (شروع) با آزمون گذرانده شد',
 'الگوی ۶۰ ثانیه را ساختید و یک بار بلند تمرین کردید',
 'اولین تک‌به‌تک ثبت‌شده با کاربرگ GAINS داشتید',
 'سه کاربرگ تک‌به‌تک (بیو، حلقهٔ تماس، ده مشتری برتر) پر شد',
 'اولین بازدیدکننده را به جلسه آوردید'];
function jg17(k,d){try{return JSON.parse(localStorage.getItem(k))||d}catch(e){return d}}
function jw17(k,v){try{localStorage.setItem(k,JSON.stringify(v))}catch(e){}}
function paintMSP(){
  var st=jg17(MK,[]), n=st.length;
  document.getElementById('mspProg').textContent=n.toLocaleString('fa-IR')+' از ۷';
  document.getElementById('mspBox').innerHTML=MSP.map(function(t,i){
    return '<label style="display:flex;gap:10px;align-items:flex-start;padding:9px 0;border-top:'+(i?'1px solid var(--line)':'none')+';cursor:pointer">'
      +'<input type="checkbox" '+(st.indexOf(i)>-1?'checked':'')+' onchange="tgMSP('+i+')" style="margin-top:4px">'
      +'<span style="color:'+(st.indexOf(i)>-1?'var(--accText)':'var(--txt)')+'">'+(i+1).toLocaleString('fa-IR')+'. '+t+'</span></label>';
  }).join('')
  +(n===7?'<p style="color:var(--accText);font-weight:800;margin-top:12px">🎉 MSP کامل شد — آمادهٔ نوبت ارائهٔ شاخص فصل هستید (قاعدهٔ BNI: بدون MSP، ارائهٔ شاخص ممنوع)</p>':'');
}
function tgMSP(i){var st=jg17(MK,[]);var p=st.indexOf(i);p>-1?st.splice(p,1):st.push(i);jw17(MK,st);paintMSP()}
function save60(e){
  e.preventDefault();
  var d={a:document.getElementById('s60a').value,b:document.getElementById('s60b').value,c:document.getElementById('s60c').value};
  jw17(S60,d); prev60();
  return false;
}
function prev60(){
  var d=jg17(S60,null); if(!d)return;
  var el=document.getElementById('s60prev');
  if(el) el.textContent='من '+d.a+' هستم. این هفته دنبال این ارجاع هستم: '+d.b+' و در عوض، '+d.c;
}
function copy60(){
  var t=document.getElementById('s60prev').textContent;
  if(navigator.clipboard) navigator.clipboard.writeText(t);
  alert('متن ارائه کپی شد — به جلسه بیاورید و ۶۰ ثانیه اجرا کنید');
}
window.addEventListener('DOMContentLoaded',function(){paintMSP();prev60()});
</script>
'''

ACADEMY_PATH = f'''
<section class="alt"><div class="container">
<span class="eyebrow reveal" data-en="THE 4-LEVEL PATH">مسیر ۴ سطحی</span>
<h2 class="sec-title reveal" data-en-html="From guest to <span class='grad-txt'>mentor — inside this site</span>">از مهمان تا <span class="grad-txt">مربی — در همین سایت</span></h2>
<p class="reveal" style="color:var(--muted);text-align:justify" data-en="Four levels, a 3-question quiz per level, and a badge that appears in your member portal. Every new member completes the whole training path right here — no external platform, no cost.">چهار سطح، سه سؤال کوتاه برای هر سطح، و نسلی که در پورتال عضو نمایش داده می‌شود. هر عضو جدید مسیر آموزش را کامل در همین سایت طی می‌کند — بدون پلتفرم جانبی، بدون هزینه.</p>
<div class="kpi-row reveal" style="max-width:420px;margin:16px 0 0">
<div class="card kpi"><div class="ic">🎖</div><p class="kpi-n" id="acProg">۰ از ۴</p><p style="color:var(--muted)" data-en="Badges earned">نشان‌های گرفته‌شده</p></div>
</div>
<div class="ac-chips reveal" id="acChips"></div>
<div class="grid g2" id="lvGrid" style="margin-top:18px"></div>
<p class="qres no-print" id="acResult" style="display:none;text-align:center"></p>
<div class="center no-print" style="margin-top:14px"><button class="btn btn-ghost btn-sm" onclick="resetAc()" data-en="Reset my badges">پاک‌کردن نشان‌ها</button></div>
</div></section>
<section><div class="container" style="max-width:880px">
<span class="eyebrow reveal" data-en="MEMBER SUCCESS PROGRAM — MSP">دورهٔ موفقیت عضو — MSP هم‌افزا</span>
<h2 class="sec-title reveal" data-en-html="The <span class='grad-txt'>7-step new-member path</span>">مسیر <span class="grad-txt">۷ گام عضو جدید</span></h2>
<p class="reveal" style="color:var(--muted);text-align:justify" data-en="BNI's rule, adapted for HamAfza: only members who complete the Member Success Program get their turn for the chapter's featured presentation. Finish the 7 steps here — each check is stored in your browser and shown in the portal.">قاعدهٔ BNI، ایرانی‌شده برای هم‌افزا: فقط اعضایی که دورهٔ موفقیت عضو را کامل کرده‌اند نوبت ارائهٔ شاخص فصل می‌گیرند. هفت گام را همین‌جا کامل کنید — هر تیک در مرورگر شما ذخیره می‌شود و در پورتال نمایش داده می‌شود.</p>
<div class="kpi-row reveal" style="max-width:420px;margin:16px 0 0">
<div class="card kpi"><div class="ic">🧭</div><p class="kpi-n" id="mspProg">۰ از ۷</p><p style="color:var(--muted)" data-en="Steps done">گام کامل‌شده</p></div>
</div>
<div class="ch-card reveal" id="mspBox" style="margin-top:16px"></div>
</div></section>

<section class="alt"><div class="container" style="max-width:880px">
<span class="eyebrow reveal" data-en="60-SECOND BUILDER">سازندهٔ ارائهٔ ۶۰ ثانیه‌ای</span>
<h2 class="sec-title reveal" data-en-html="Your weekly <span class='grad-txt'>60 seconds</span>, built here">ارائهٔ <span class="grad-txt">۶۰ ثانیه‌ای</span> هفتگی‌تان را همین‌جا بسازید</h2>
<p class="reveal" style="color:var(--muted);text-align:justify" data-en="Who I am · what referral I want this week · what I give. Write it, read it aloud twice, and bring the text to the meeting — the best 60-seconds ask for a SPECIFIC referral.">من کی‌ام · این هفته چه ارجاعی می‌خواهم · چه می‌دهم. بنویسید، دو بار بلند بخوانید و متن را به جلسه بیاورید — بهترین ارائهٔ ۶۰ ثانیه، یک ارجاع «مشخص» درخواست می‌کند.</p>
<div class="grid g2" style="align-items:start;margin-top:16px">
<form class="visit-form reveal" onsubmit="return save60(event)">
<label data-en="Who I am — one line">من کی‌ام — یک خط</label>
<textarea id="s60a" rows="2" placeholder="مثلاً: بیمه‌گر متخصص صنعت غذایی در قزوین"></textarea>
<label data-en="The referral I want this week — be specific">ارجاعی که این هفته می‌خواهم — مشخص بگویید</label>
<textarea id="s60b" rows="2" placeholder="مثلاً: مدیر رستوران‌های ۳ شعبه‌ای که بیمهٔ مسئولیت تمدید می‌کند"></textarea>
<label data-en="What I give — your give-first line">چه می‌دهم — جملهٔ «اول بدهم»</label>
<textarea id="s60c" rows="2" placeholder="مثلاً: امسال برای هر معرفیِ موفق، چک‌لیست ارزیابی ریسک آشپزخانه می‌دهم"></textarea>
<button class="btn btn-primary" type="submit" style="margin-top:12px" data-en="Save & build preview">ذخیره و ساخت پیش‌نمایش</button>
</form>
<div class="ch-card reveal">
<div class="ic">⏱</div><h3 data-en="Preview">پیش‌نمایش</h3>
<div id="s60prev" style="color:var(--muted);line-height:2;font-size:.92rem;margin:10px 0;white-space:pre-wrap">پس از ذخیره، متن ارائه‌تان اینجا ساخته می‌شود.</div>
<button class="btn btn-ghost btn-sm" onclick="copy60()" data-en="Copy text">کپی متن</button>
</div>
</div>
</div></section>

<section><div class="container" style="max-width:880px">
<span class="eyebrow reveal" data-en="EDUCATION MOMENT LIBRARY">کتابخانهٔ لحظهٔ آموزشی</span>
<h2 class="sec-title reveal" data-en-html="Six ready <span class='grad-txt'>5-minute lessons</span> for your chapter">شش درس آمادهٔ <span class="grad-txt">۵ دقیقه‌ای</span> برای فصل شما</h2>
<p class="reveal" style="color:var(--muted);text-align:justify" data-en="Rotate the education moment between members every week — pick one of these six, read it aloud in 5 minutes, and ask one question to the room.">لحظهٔ آموزشی را هر هفته بین اعضا بچرخانید — یکی از این شش را بردارید، ۵ دقیقه بلند بخوانید و یک پرسش از جمع بپرسید.</p>
<div class="grid g2" style="margin-top:16px">
<div class="ch-card reveal"><div class="ic">✅</div><h3>ارجاع واجد شرایط چیست؟</h3><p style="color:var(--muted);font-size:.9rem">فردی که مالکش منتظر تماس است، نه «آشنایی مبهم». تمرین: هر عضو یک ارجاع واقعی این هفته را تعریف کند؛ جمع با سه پرسش (کی، چه نیاز، چرا الان؟) کیفیت‌سنجی می‌کند.</p></div>
<div class="ch-card reveal"><div class="ic">🚦</div><h3>چراغ‌های نیاز هفتگی</h3><p style="color:var(--muted);font-size:.9rem">هر عضو در ارائهٔ ۶۰ ثانیه، رنگ هفته‌اش را اعلام می‌کند: سبز (پذیرای تماس)، زرد (با برنامه‌ریزی)، قرمز (فعلاً نه) — ارجاع دقیق‌تر می‌شود و بی‌سرگردانی حذف.</p></div>
<div class="ch-card reveal"><div class="ic">📞</div><h3>فن پیگیری ۴ تماس</h3><p style="color:var(--muted);font-size:.9rem">تماس ۱: سلام و هم‌صحبتی. تماس ۲: نیاز را دقیق کنید. تماس ۳: جلسه را ببندید. تماس ۴: بعد از قرارداد، بازخورد به معرف بدهید — بستهٔ اعتماد کامل می‌شود.</p></div>
<div class="ch-card reveal"><div class="ic">🧩</div><h3>ساخت حلقهٔ تماس</h3><p style="color:var(--muted);font-size:.9rem">۳ تا ۵ صنعت مکمل بنویسید که مشتری‌هایشان طبیعتاً به شما نیاز دارند و برعکس — در پورتال عضو کاربرگش آماده است؛ در تک‌به‌تک بعدی، حلقهٔ هم‌صنفی‌تان را کامل کنید.</p></div>
<div class="ch-card reveal"><div class="ic">🧠</div><h3>GAINS در عمل</h3><p style="color:var(--muted);font-size:.9rem">در تک‌به‌تک، پنج کلید طرف مقابل را پر کنید: اهداف، دستاوردها، علایق، شبکه‌ها، مهارت‌ها — بعد بپرسید: «امسال مهم‌ترین عدد تو چیست؟» همان‌جا ارجاع مشخص زاده می‌شود.</p></div>
<div class="ch-card reveal"><div class="ic">🚪</div><h3>دعوت بازدیدکننده در ۳ قدم</h3><p style="color:var(--muted);font-size:.9rem">۱) یکی از مشتری‌های سابقِ راضی را فهرست کنید. ۲) پیام شخصی: «جلسهٔ ما X است، یک بار رایگان ببین». ۳) او را همان صبح به رئیس معرفی کنید — بازدیدکنندهٔ امروز، عضو صندلی خالی فردا.</p></div>
</div>
</div></section>

{AC_JS}{MSP2_JS}'''

PORTAL_BADGE_JS = '''
<script>
/* v2.13.0 — academy badges in the member portal */
window.addEventListener('DOMContentLoaded',function(){
  function jg(k,d){try{return JSON.parse(localStorage.getItem(k))||d}catch(e){return d}}
  var B=jg('bl_badges',[]), box=document.getElementById('cardBadges');
  if(!box) return;
  var L={lv1:'🌱 شروع',lv2:'🤝 ارجاع‌دهنده',lv3:'📊 رئیس فصل',lv4:'🎓 مربی'};
  box.innerHTML = B.length
    ? '<div style="margin-top:10px">'+B.map(function(b){return '<span class="badge-chip on">'+(L[b]||b)+' ✓</span>'}).join('')+'</div>'
    : '<p style="color:var(--dim);font-size:.8rem;margin-top:10px">هنوز نسلی ندارید — <a href="academy.html" style="color:var(--accText)">مسیر ۴ سطحی آکادمی</a> از سطح «شروع» باز است.</p>';
});
</script>
'''
