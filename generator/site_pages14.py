"""Pages part 14 (v2.15.0, ROADMAP phase 6): PWA wiring (service-worker registration + install chip),
meeting/referral reminders in the member portal (local notification + .ics calendar — no paid push
server), and regional.html — the Arabic/Turkish National Director landing for regional growth.
Same permanently-free stack: GitHub Pages + browser localStorage."""

PWA_REG_JS = '''
<script>
/* v2.15.0 — PWA: service worker + install chip (phase 6) */
if('serviceWorker' in navigator && (location.protocol==='https:' || ['localhost','127.0.0.1'].indexOf(location.hostname)>-1)){
  window.addEventListener('load',function(){
    navigator.serviceWorker.register('/sw.js').catch(function(){});
  });
}
var dAc=null;
window.addEventListener('beforeinstallprompt',function(e){
  e.preventDefault(); dAc=e;
  var b=document.getElementById('installBtn'); if(b) b.style.display='inline-flex';
});
window.addEventListener('appinstalled',function(){
  var b=document.getElementById('installBtn'); if(b) b.style.display='none';
});
function doInstall(){
  if(dAc){ dAc.prompt(); dAc.userChoice.then(function(){ var b=document.getElementById('installBtn'); if(b) b.style.display='none'; }); }
  return false;
}
</script>
'''

REMIND_JS = '''
<script>
/* v2.15.0 — chapter & referral reminders: local notification + .ics (no paid push server) */
var RK='bl_reminder';
function remOn(){try{return localStorage.getItem(RK)==='1'}catch(e){return false}}
function pad(n){return (n<10?'0':'')+n}
function nextSat(){var d=new Date();var k=(6-d.getDay()+7)%7;if(!k)k=7;d.setDate(d.getDate()+k);return d}
function paintRem(){
  var s=document.getElementById('remState'); if(!s)return;
  s.textContent=remOn()?'روشن ✓':'خاموش';
  s.style.color=remOn()?'var(--accText)':'var(--dim)';
}
function toggleRem(){
  if(remOn()){ try{localStorage.setItem(RK,'0')}catch(e){} paintRem(); return false; }
  if(!('Notification' in window)){ alert('مرورگر شما نوتیفیکیشن پشتیبانی نمی‌کند — از «افزودن به تقویم» استفاده کنید'); return false; }
  Notification.requestPermission().then(function(p){
    if(p==='granted'){ try{localStorage.setItem(RK,'1')}catch(e){} paintRem();
      try{ new Notification('یادآوری هم‌اففا فعال شد ✓',{body:'شنبه‌ها پیش از جلسهٔ ۱۰:۰۰ خبر می‌دهیم — همین وقتی اپ باز است.',icon:'/logo/logo-mark-192.png'}); }catch(e){}
    } else { alert('اجازهٔ نوتیفیکیشن داده نشد — «افزودن به تقویم (.ics)» همان کار را مستقیم روی گوشی انجام می‌دهد'); }
  });
  return false;
}
function satCheck(){
  if(!remOn()||!('Notification' in window)||Notification.permission!=='granted') return;
  var d=new Date();
  var key='bl_rem_sent_'+d.getFullYear()+pad(d.getMonth()+1)+pad(d.getDate());
  if(d.getDay()===6 && d.getHours()<14 && !localStorage.getItem(key)){
    try{ new Notification('هم‌افزا — جلسهٔ فصل امروز',{body:'جلسهٔ ۶۰ دقیقه‌ای فصل قزوین، امروز ۱۰:۰۰ — ارجاع‌های این هفته را بیاورید.',icon:'/logo/logo-mark-192.png'}); }catch(e){}
    try{localStorage.setItem(key,'1')}catch(e){}
  }
}
function ics(){
  var d=nextSat();
  var ds=d.getFullYear()+pad(d.getMonth()+1)+pad(d.getDate());
  var l=['BEGIN:VCALENDAR','VERSION:2.0','PRODID:-//HamAfza//FA','CALSCALE:GREGORIAN',
    'BEGIN:VEVENT','UID:chapter-qazvin@businesslink.ir','DTSTAMP:'+ds+'T000000',
    'DTSTART:'+ds+'T100000','DTEND:'+ds+'T110000','RRULE:FREQ=WEEKLY;BYDAY=SA',
    'SUMMARY:جلسهٔ هم‌افزا — فصل قزوین','DESCRIPTION:جلسهٔ ۶۰ دقیقه‌ای ارجاع — از هر صنعت یک نفر',
    'LOCATION:قزوین','END:VEVENT','END:VCALENDAR'].join('\\r\\n');
  var blob=new Blob([l],{type:'text/calendar'});
  var a=document.createElement('a'); a.href=URL.createObjectURL(blob);
  a.download='hamafza-chapter-qazvin.ics'; a.click();
  return false;
}
window.addEventListener('DOMContentLoaded',function(){paintRem();satCheck()});
</script>
'''

REMIND_CARD = '''
<section class="alt"><div class="container" style="max-width:820px">
<span class="eyebrow reveal" data-en="REMINDERS">یادآوری‌ها</span>
<h2 class="sec-title reveal" data-en-html="Never miss a <span class='grad-txt'>Saturday</span>">هیچ شنبه‌ای را از دست <span class="grad-txt">ندهید</span></h2>
<div class="card reveal" style="text-align:center">
<div class="ic">🔔</div>
<h3 data-en="Meeting reminder">یادآوری جلسهٔ فصل</h3>
<p style="color:var(--muted)" data-en="Local notification before the 10:00 Saturday meeting — works while the app is installed and open. No paid push server, by design.">نوتیفیکیشن محلی پیش از جلسهٔ شنبه ساعت ۱۰:۰۰ — وقتی اپ روی گوشی نصب و باز است کار می‌کند. عمداً بدون سرور پوشِ پولی.</p>
<p style="font-weight:800">وضعیت: <span id="remState">خاموش</span></p>
<div class="hero-cta" style="display:flex;gap:12px;flex-wrap:wrap;justify-content:center;margin-top:16px">
<button class="btn btn-primary" onclick="return toggleRem()" data-en="Turn reminder on/off">روشن/خاموش یادآوری</button>
<button class="btn btn-ghost" onclick="return ics()" data-en="Add to phone calendar (.ics)">افزودن به تقویم گوشی (.ics)</button>
</div>
</div>
</div></section>
'''

REGIONAL_BODY = '''
<header class="page-head"><div class="container">
<span class="kicker reveal" data-en="REGIONAL GROWTH">رشد منطقه‌ای</span>
<h1 class="reveal">منطقة الشرق الأدنى و تركيا — <span class="grad-txt">مدير وطني</span></h1>
<p class="hero-sub reveal" data-en="The regional partnership door opens in two languages: Arabic and Turkish — the National Director model is step one of growth beyond Iran.">دربِ همکاری منطقه‌ای به دو زبان باز شده: عربی و ترکی — مدل «National Director» گام اول رشد فراوطنی است.</p>
</div></header>

<section dir="rtl" lang="ar"><div class="container">
<span class="eyebrow reveal" data-en="ARABIC VERSION">النسخة العربية</span>
<h2 class="sec-title reveal">هم‌افزا — «من كل مهنة، شخص واحد»</h2>
<p class="reveal" style="color:var(--muted);text-align:justify" dir="rtl">هم‌افزا شبكة أعمال إيرانية تُبنى على قاعدة واحدة بسيطة: في كل فصل، مقعد واحد فقط لكل مهنة. يجتمع الأعضاء المُعتمَدون أسبوعياً في جلسات مدتها ستون دقيقة، ويُسجَّل كل إحالة في بوابة الأعضاء ويُتتبَّع حتى العقد، ويقدّم كل فصل تقريراً شهرياً. بدأت الرحلة من مدينة قزوين وخطة الطريق تمتد إلى اثنتي عشرة مدينة. الآن نفتح باب الشراكة الإقليمية بنموذج «المدير الوطني»: الحق الحصري لتأسيس وتشغيل هم‌افزا في بلدك أو منطقتك، مع التدريب الكامل، ولوحة قيادة الرئيس، ومحرك الإحالات، والدعم التقني على بنية تحتية مجانية دائمة.</p>
<ul class="reveal" dir="rtl" style="color:var(--muted);list-style:disc;padding-inline-start:20px;font-size:.9rem">
<li>شراكة حصرية: مدير وطني واحد لكل بلد — على غرار النموذج العالمي المُجرَّب</li>
<li>تدريب متكامل: من جلسة الضيوف إلى أكاديمية المستويات الأربعة</li>
<li>التقنية جاهزة اليوم: بوابة الأعضاء، محرك الإحالات، لوحة الرئيس، والأكاديمية — متعددة اللغات</li>
<li>الحقوق والالتزامات في اتفاق من صفحة واحدة — بدون تعقيد قانوني</li>
</ul>
</div></section>

<section dir="ltr" lang="tr" class="alt"><div class="container">
<span class="eyebrow reveal" data-en="TURKISH VERSION">Türkçe Versiyon</span>
<h2 class="sec-title reveal">HamAfza — «Her meslekten bir kişi»</h2>
<p class="reveal" style="color:var(--muted);text-align:justify" dir="ltr">HamAfza, tek bir basit kural üzerine kurulu İranlı bir iş ağıdır: her şubede her meslekten yalnızca bir kişi bulunur. Onaylanmış üyeler her hafta altmış dakikalık toplantılarda bir araya gelir; her yönlendirme üye portaline kaydedilir ve sözleşmeye kadar takip edilir; her şube aylık rapor verir. Yolculuk Kazvin şehrinden başladı ve yol haritası on iki şehre uzanıyor. Şimdi bölgesel ortaklık kapımızı «Ulusal Direktör» modeliyle açıyoruz: ülkenizde veya bölgenizde HamAfza'yı kurma ve işletme münhasır hakkı — eksiksiz eğitim, şube başkanının kontrol paneli, yönlendirme motoru ve kalıcı, ücretsiz altyapı üzerinde teknik destek dahil.</p>
<ul class="reveal" dir="ltr" style="color:var(--muted);list-style:disc;padding-inline-start:20px;font-size:.9rem">
<li>Münhasır ortaklık: her ülke için tek bir Ulusal Direktör — dünya çapında denenmiş franchise modeli</li>
<li>Uçtan uca eğitim: misafir toplantısından dört seviyeli akademiye</li>
<li>Teknoloji bugün hazır: üye portalı, yönlendirme motoru, başkan paneli ve akademi — çok dilli</li>
<li>Haklar ve yükümlülükler tek sayfalık sözleşmede — hukuki karmaşıklık yok</li>
</ul>
</div></section>

<section><div class="container" style="max-width:820px">
<span class="eyebrow reveal" data-en="NEXT STEP">گام بعدی</span>
<h2 class="sec-title reveal" data-en-html="Talk to the <span class='grad-txt'>founder</span>">گفت‌وگو با <span class="grad-txt">بنیان‌گذار</span></h2>
<p class="reveal" style="color:var(--muted);text-align:justify" data-en="The National Director conversation starts with a 20-minute call: your market, your network and the first city you would open. Everything else — training, technology, roadmap — is already built and running.">گفت‌وگوی National Director با یک تماس ۲۰ دقیقه‌ای شروع می‌شود: بازار شما، شبکهٔ شما و اولین شهری که باز می‌کنید. بقیه — آموزش، فناوری، نقشهٔ راه — از قبل ساخته شده و دارد کار می‌کند.</p>
<div class="hero-cta reveal" style="display:flex;gap:12px;flex-wrap:wrap;margin-top:18px">
<a class="btn btn-primary" href="contact.html" data-en="Contact — subject: National Director">تماس — موضوع: National Director</a>
<a class="btn btn-ghost" href="start-a-chapter.html" data-en="Read the chapter playbook">دستور تأسیس فصل</a>
</div>
</div></section>
'''
