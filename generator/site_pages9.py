"""Pages part 9 (v2.10.0, ROADMAP phase 1): find-a-chapter.html, experience.html, start-a-chapter.html.
BNI-equivalents: Find a Chapter (lead machine) + The BNI Experience + Start a Chapter."""
import json as _json

INDUSTRIES = ['مارکتینگ و رشد','فناوری اطلاعات','حقوقی','مالی و سرمایه‌گذاری','ساختمان و املاک','غذایی و رستوران','لجستیک و حمل‌ونقل','بیمه','گردشگری','تولید و صنعت','انرژی','خدمات فنی','توزیع و پخش','کشاورزی و باغداری','مصالح ساختمانی']
CHAPTERS = [
  dict(id='qazvin', fa='فصل قزوین — شهر بنیان‌گذار', en='Qazvin Chapter — Founding City', cityFa='قزوین', cityEn='Qazvin',
       dayFa='شنبه‌ها', dayEn='Saturdays', timeFa='۶۰ دقیقه · صبح', timeEn='60 min · morning', type='inperson',
       seats=dict(open=['ساختمان و املاک','بیمه','حقوقی','غذایی و رستوران'], taken=['مارکتینگ و رشد (بنیان‌گذار)']),
       fmt='حضوری', fmtEn='In person', forming=True, map=[289,169]),
  dict(id='sabet', fa='فصل ثابت‌قدم', en='Sabet-Ghadam Chapter', cityFa='تهران', cityEn='Tehran',
       dayFa='سه‌شنبه‌ها', dayEn='Tuesdays', timeFa='۶۰ دقیقه · صبح', timeEn='60 min · morning', type='inperson',
       seats=dict(open=['حقوقی','مالی و سرمایه‌گذاری','ساختمان و املاک','غذایی و رستوران'], taken=['مارکتینگ و رشد']),
       fmt='حضوری', fmtEn='In person', forming=True, map=[304,200]),
  dict(id='hammasir', fa='فصل هم‌مسیر', en='Ham-Masir Chapter', cityFa='تهران', cityEn='Tehran',
       dayFa='پنج‌شنبه‌ها', dayEn='Thursdays', timeFa='۶۰ دقیقه · صبح', timeEn='60 min · morning', type='online',
       seats=dict(open=['لجستیک و حمل‌ونقل','بیمه','گردشگری'], taken=['فناوری اطلاعات']),
       fmt='آنلاین', fmtEn='Online', forming=True, map=[304,200]),
  dict(id='behsaz', fa='فصل به‌ساز', en='Beh-Saz Chapter', cityFa='اصفهان', cityEn='Isfahan',
       dayFa='چهارشنبه‌ها', dayEn='Wednesdays', timeFa='۶۰ دقیقه · آنلاین', timeEn='60 min · online', type='online',
       seats=dict(open=['تولید و صنعت','انرژی','خدمات فنی'], taken=[]),
       fmt='آنلاین', fmtEn='Online', forming=True, map=[315,359]),
  dict(id='pars', fa='فصل پارس‌تجارت', en='Pars-Tejarat Chapter', cityFa='شیراز', cityEn='Shiraz',
       dayFa='پنج‌شنبه‌ها', dayEn='Thursdays', timeFa='۶۰ دقیقه · آنلاین', timeEn='60 min · online', type='online',
       seats=dict(open=['توزیع و پخش','کشاورزی و باغداری','مصالح ساختمانی'], taken=[]),
       fmt='آنلاین', fmtEn='Online', forming=True, map=[352,519]),
  dict(id='toos', fa='فصل توس', en='Toos Chapter', cityFa='مشهد', cityEn='Mashhad',
       dayFa='دوشنبه‌ها', dayEn='Mondays', timeFa='۶۰ دقیقه · آنلاین', timeEn='60 min · online', type='online',
       seats=dict(open=['زعفران و صادرات','گردشگری مذهبی','تولید و صنعت'], taken=[]),
       fmt='آنلاین', fmtEn='Online', forming=True, map=[640,169]),
  dict(id='ark', fa='فصل ارک', en='Ark Chapter', cityFa='تبریز', cityEn='Tabriz',
       dayFa='دوشنبه‌ها', dayEn='Mondays', timeFa='۶۰ دقیقه · آنلاین', timeEn='60 min · online', type='online',
       seats=dict(open=['صنایع ماشینی','فرش و صادرات','لجستیک و حمل‌ونقل'], taken=[]),
       fmt='آنلاین', fmtEn='Online', forming=True, map=[94,75]),
  dict(id='alborz', fa='فصل البرز', en='Alborz Chapter', cityFa='البرز', cityEn='Alborz',
       dayFa='سه‌شنبه‌ها', dayEn='Tuesdays', timeFa='۶۰ دقیقه · آنلاین', timeEn='60 min · online', type='online',
       seats=dict(open=['لجستیک و حمل‌ونقل','ساختمان و املاک','خدمات فنی'], taken=[]),
       fmt='آنلاین', fmtEn='Online', forming=True, map=[290,193]),
]
_CH_JSON = _json.dumps(CHAPTERS, ensure_ascii=False)
_IND_JSON = _json.dumps(INDUSTRIES, ensure_ascii=False)

# ---------- finder JS (shared by find-a-chapter page) ----------
FINDER_JS = '''
<script>
/* v2.10.0 — chapter finder (phase 1 of the roadmap) */
var CHAPTERS = __CH_JSON__;
var INDUSTRIES = __IND_JSON__;
var citySel, indSel, daySel, typeSel, formingChk, gridEl, countEl;
function esc(s){return String(s).replace(/</g,'&lt;')}
function chCard(c){
  var open=c.seats.open.map(function(x){return '• '+x}).join('  ');
  var taken=c.seats.taken.map(function(x){return '✓ '+x+' (پر)'}).join('  ');
  return '<article class="ch-card reveal" data-id="'+c.id+'">'
   +'<div class="ch-top"><h3 data-en="'+esc(c.en)+'">'+esc(c.fa)+'</h3>'
   +'<span class="ch-chip" data-en="'+esc(c.fmtEn)+'">'+esc(c.fmt)+'</span></div>'
   +'<p class="ch-meta"><span data-en="'+esc(c.cityEn)+'">'+esc(c.cityFa)+'</span> · <span data-en="'+esc(c.dayEn)+'">'+esc(c.dayFa)+'</span> · <span data-en="'+esc(c.timeEn)+'">'+esc(c.timeFa)+'</span></p>'
   +'<div class="ch-seats"><b data-en="Sample seats (illustrative)">صندلی‌های نمونه (تصویری)</b>'
   +'<p style="color:var(--accText);margin:4px 0">'+esc(open)+'</p>'
   +(taken?'<p style="color:var(--dim);margin:0">'+esc(taken)+'</p>':'')
   +'</div>'
   +'<span class="ch-forming" data-en="Forming — pilot">در حال شکل‌گیری — پایلوت</span>'
   +'<div class="ch-actions"><button class="btn btn-primary" data-visit="'+c.id+'" data-en="Request a free visit">درخواست مهمانی — رایگان</button>'
   +'<a class="btn btn-ghost" href="#visit" data-en="Check my industry seat">صندلی صنعت من؟</a></div></article>';
}
function render(){
  var city=citySel.value, ind=indSel.value, day=daySel.value, type=typeSel.value, forming=formingChk.checked;
  var out=CHAPTERS.filter(function(c){
    if(city&&c.cityFa!==city)return false;
    if(type&&c.type!==type)return false;
    if(day&&c.dayFa!==day)return false;
    if(!forming)return false;
    if(ind&&(c.seats.open.indexOf(ind)===-1&&c.seats.taken.indexOf(ind)===-1))return false;
    return true;});
  gridEl.innerHTML = out.length?out.map(chCard).join('')
    :'<div class="card reveal" style="grid-column:1/-1;text-align:center"><div class="ic">🧭</div>'
    +'<h3 data-en="No chapter matches yet — that is your opportunity">هنوز فصل هم‌خوانی پیدا نشد — این فرصت شماست</h3>'
    +'<p data-en="Check \\'شامل فصل‌های در حال شکل‌گیری\\' above, or apply to found the chapter of your city.">'
    +'تیک «شامل فصل‌های در حال شکل‌گیری» را روشن کنید، یا درخواست راه‌اندازی فصل شهر خود را ثبت کنید.</p>'
    +'<a class="btn btn-primary" href="start-a-chapter.html" data-en="Start a chapter in my city">فصل شهر من</a></div>';
  countEl.textContent = out.length? '✓ '+out.length+' فصل با فیلترهای شما هم‌خوانی دارد' : '۰ فصل — گزینه‌های بالا را تغییر دهید';
  countEl.setAttribute('data-en', out.length? '\\u2713 '+out.length+' chapters match your filters' : '0 chapters — adjust the filters above');
  initReveal();
}
function askVisit(id){
  var c=CHAPTERS.filter(function(x){return x.id===id})[0];
  var sel=document.getElementById('vChapter');
  for(var i=0;i<sel.options.length;i++) if(sel.options[i].value===c.fa) sel.selectedIndex=i;
  document.getElementById('visit').scrollIntoView({behavior:'smooth'});
  setTimeout(function(){document.getElementById('vName').focus()},600);
}
function visitOK(e){
  e.preventDefault();
  var f=e.target;
  var name=f.querySelector('#vName').value.trim()||'دوست عزیز';
  var ch=f.querySelector('#vChapter').value;
  var m=document.createElement('div');
  m.style.cssText='background:var(--accBg,rgba(56,132,255,.08));border:1px solid var(--line);border-radius:14px;padding:18px 20px;margin:10px 0';
  m.innerHTML='<b style="color:var(--accText)">تبریک، '+esc(name)+'! 🎉</b>'
   +'<p style="margin:8px 0 4px">درخواست مهمانی شما برای <b>'+esc(ch)+'</b> ثبت شد — دو جلسهٔ اول مهمانی رایگان است. تیم هم‌افزا حداکثر تا ۴۸ ساعت آینده از طریق واتساپ/تلگرام برای هماهنگی جلسه با شما تماس می‌گیرد.</p>'
   +'<small style="color:var(--dim)">Prefer now? WhatsApp: +98 912 789 3644 · Telegram: @AmirMotefaker</small>';
  f.replaceWith(m);
}
function mapPin(el){
  var city=el.getAttribute('data-city');
  for(var i=0;i<citySel.options.length;i++) if(citySel.options[i].value===city) citySel.selectedIndex=i;
  render();
  document.getElementById('finder').scrollIntoView({behavior:'smooth'});
}
var rio=null;
function initReveal(){
  if(!rio) rio=new IntersectionObserver(function(es){es.forEach(function(e){
    if(e.isIntersecting){e.target.classList.add('on');rio.unobserve(e.target)}})},{threshold:.12});
  document.querySelectorAll('.ch-card:not(.on)').forEach(function(el){rio.observe(el)});
}
window.addEventListener('DOMContentLoaded',function(){
  citySel=document.getElementById('fCity'); indSel=document.getElementById('fInd');
  daySel=document.getElementById('fDay'); typeSel=document.getElementById('fType');
  formingChk=document.getElementById('fForming'); gridEl=document.getElementById('chGrid');
  countEl=document.getElementById('chCount');
  [citySel,indSel,daySel,typeSel].forEach(function(s){s.addEventListener('change',render)});
  formingChk.addEventListener('change',render);
  gridEl.addEventListener('click',function(e){
    var b=e.target.closest('[data-visit]'); if(b) askVisit(b.getAttribute('data-visit'));
  });
  render();
});
</script>
'''

FIND_BODY = f'''<header class="page-head" style="background-image:url('/assets/img/hero-chapters.jpg')">
  <div class="container">
    <span class="kicker reveal" data-en="FIND YOUR CHAPTER">فصل خود را پیدا کنید</span>
    <h1 class="reveal" data-en-html="Find the <span class='grad-txt'>nearest HamAfza chapter</span> to you">نزدیک‌ترین <span class="grad-txt">فصل هم‌افزا</span> به شما</h1>
    <p class="hero-sub reveal" data-en="Two guest visits are free and without commitment — your exclusive industry seat is waiting in the chapter. Filter by city, industry, day and meeting type.">دو جلسهٔ مهمانی رایگان و بدون تعهد است — صندلی انحصاری صنعت شما در فصل منتظر است. بر اساس شهر، صنعت، روز و نوع جلسه فیلتر کنید.</p>
    <div class="hero-cta reveal">
      <a class="btn btn-primary" href="#finder" data-en="Search chapters">جست‌وجوی فصل‌ها</a>
      <a class="btn btn-ghost" href="#map" data-en="Iran map">نقشهٔ ایران</a>
    </div>
  </div>
</header>

<section id="finder">
  <div class="container">
    <span class="eyebrow reveal" data-en="CHAPTER FINDER">یابندهٔ فصل</span>
    <h2 class="sec-title reveal" data-en-html="Filters — <span class='grad-txt'>find your seat</span> in 3 clicks">فیلترها — صندلی خود را در ۳ کلیک پیدا کنید</h2>
    <div class="finder-bar reveal">
      <div class="fb-field"><label for="fCity" data-en="City">شهر</label>
        <select id="fCity"><option value="" data-en="All cities">همهٔ شهرها</option><option>قزوین</option><option>تهران</option><option>اصفهان</option><option>شیراز</option><option>مشهد</option><option>تبریز</option><option>البرز</option></select></div>
      <div class="fb-field"><label for="fInd" data-en="Your industry">صنعت شما</label>
        <select id="fInd"><option value="" data-en="All industries">همهٔ صنایع</option>{''.join('<option>'+i+'</option>' for i in INDUSTRIES)}</select></div>
      <div class="fb-field"><label for="fDay" data-en="Meeting day">روز جلسه</label>
        <select id="fDay"><option value="" data-en="Any day">همهٔ روزها</option><option>شنبه‌ها</option><option>دوشنبه‌ها</option><option>سه‌شنبه‌ها</option><option>چهارشنبه‌ها</option><option>پنج‌شنبه‌ها</option></select></div>
      <div class="fb-field"><label for="fType" data-en="Meeting type">نوع جلسه</label>
        <select id="fType"><option value="" data-en="All types">همهٔ انواع</option><option value="inperson" data-en="In person">حضوری</option><option value="online" data-en="Online">آنلاین</option></select></div>
      <label class="fb-check"><input type="checkbox" id="fForming" checked> <span data-en="Include forming chapters">شامل فصل‌های در حال شکل‌گیری</span></label>
    </div>
    <p id="chCount" class="reveal" style="color:var(--accText);font-weight:700;margin:14px 0"></p>
    <div class="grid g2" id="chGrid"></div>
    <p class="reveal" style="color:var(--dim);font-size:.8rem;margin-top:12px" data-en="Pilot chapters are forming now — guest visits are arranged after identity verification. Seat status is updated weekly.">فصل‌های پایلوت در حال شکل‌گیری‌اند — مهمانی پس از تأیید هویت هماهنگ می‌شود. وضعیت صندلی‌ها هر هفته به‌روز می‌شود.</p>
  </div>
</section>

<section id="map" class="alt">
  <div class="container">
    <span class="eyebrow reveal" data-en="PILOT MAP OF IRAN">نقشهٔ پایلوت ایران</span>
    <h2 class="sec-title reveal" data-en-html="Where we start — <span class='grad-txt'>click a city pin</span>">از کجا شروع می‌کنیم — <span class="grad-txt">روی پین شهر کلیک کنید</span></h2>
    <div class="map-wrap reveal">
      <svg viewBox="0 0 800 760" role="img" aria-label="نقشهٔ فصل‌های ایران" style="max-width:560px;width:100%;height:auto;display:block;margin:0 auto">
        <path d="M 8,6 Q 90,18 165,31 Q 190,44 202,58 Q 214,86 252,141 Q 310,160 369,146 Q 388,128 407,112 Q 430,96 455,84 Q 500,78 546,74 Q 570,86 594,94 Q 628,120 656,152 Q 682,150 706,152 Q 722,186 734,220 Q 712,250 683,282 Q 676,300 667,317 Q 700,345 734,372 Q 734,400 734,426 Q 754,466 771,506 Q 746,550 715,590 Q 717,612 719,634 Q 698,680 674,723 Q 652,720 630,713 Q 584,710 540,711 Q 514,678 493,646 Q 470,660 444,669 Q 404,655 369,638 Q 322,602 278,569 Q 240,526 205,482 Q 184,492 165,497 Q 156,458 149,420 Q 118,404 87,388 Q 84,376 82,363 Q 70,332 61,303 Q 72,268 87,237 Q 60,220 33,205 Q 18,166 8,126 Q 6,66 8,6 Z"
          fill="rgba(56,132,255,.06)" stroke="var(--accText)" stroke-width="2.5" opacity=".9"/>
        <g font-size="26" text-anchor="middle" style="cursor:pointer">
          <g class="pin" data-city="قزوین" onclick="mapPin(this)"><circle cx="289" cy="169" r="16" fill="var(--accText)"/><circle cx="289" cy="169" r="7" fill="#fff"/><circle cx="289" cy="169" r="22" fill="none" stroke="var(--accText)" stroke-width="1.5" opacity=".5"/><text x="245" y="140" fill="var(--accText)" font-weight="700">قزوین ★</text></g>
          <g class="pin" data-city="البرز" onclick="mapPin(this)"><circle cx="290" cy="193" r="11" fill="var(--accText)"/><circle cx="290" cy="193" r="5" fill="#fff"/><text x="238" y="215" fill="currentColor" opacity=".85">البرز</text></g>
          <g class="pin" data-city="تهران" onclick="mapPin(this)"><circle cx="308" cy="208" r="12" fill="var(--accText)"/><circle cx="308" cy="208" r="5" fill="#fff"/><text x="308" y="246" fill="currentColor" opacity=".85">تهران ×۲</text></g>
          <g class="pin" data-city="تبریز" onclick="mapPin(this)"><circle cx="94" cy="75" r="11" fill="var(--accText)"/><circle cx="94" cy="75" r="5" fill="#fff"/><text x="110" y="60" fill="currentColor" opacity=".85">تبریز</text></g>
          <g class="pin" data-city="مشهد" onclick="mapPin(this)"><circle cx="640" cy="169" r="11" fill="var(--accText)"/><circle cx="640" cy="169" r="5" fill="#fff"/><text x="640" y="207" fill="currentColor" opacity=".85">مشهد</text></g>
          <g class="pin" data-city="اصفهان" onclick="mapPin(this)"><circle cx="315" cy="359" r="11" fill="var(--accText)"/><circle cx="315" cy="359" r="5" fill="#fff"/><text x="315" y="396" fill="currentColor" opacity=".85">اصفهان</text></g>
          <g class="pin" data-city="شیراز" onclick="mapPin(this)"><circle cx="352" cy="519" r="11" fill="var(--accText)"/><circle cx="352" cy="519" r="5" fill="#fff"/><text x="352" y="556" fill="currentColor" opacity=".85">شیراز</text></g>
        </g>
        <text x="400" y="720" text-anchor="middle" font-size="20" fill="var(--dim)" data-keep>۸ فصل پایلوت در ۷ شهر — قزوین، شهر بنیان‌گذار ★</text>
      </svg>
      <div class="map-legend">
        <span><i style="background:var(--accText)"></i> <span data-en="Forming pilot chapter">فصل پایلوت در حال شکل‌گیری</span></span>
        <span><i style="background:var(--dim)"></i> <span data-en="City in the year-1 expansion plan">شهر در برنامهٔ توسعهٔ سال اول</span></span>
      </div>
    </div>
  </div>
</section>

<section id="visit">
  <div class="container" style="max-width:780px">
    <span class="eyebrow reveal" data-en="REQUEST A FREE VISIT">درخواست مهمانی رایگان</span>
    <h2 class="sec-title reveal" data-en-html="Visit <span class='grad-txt'>twice for free</span> — decide after you see it">دو جلسه <span class="grad-txt">رایگان مهمان شوید</span> — بعد از دیدن تصمیم بگیرید</h2>
    <form class="visit-form reveal" onsubmit="visitOK(event)">
      <div class="vf-row">
        <div><label for="vName" data-en="Full name">نام کامل</label><input id="vName" type="text" required placeholder="نام و نام خانوادگی" data-en-ph="Full name"></div>
        <div><label for="vMobile" data-en="Mobile number">شمارهٔ موبایل</label><input id="vMobile" type="tel" required placeholder="۰۹۱۲ ··· ····" data-en-ph="0912 ··· ····"></div>
      </div>
      <div class="vf-row">
        <div><label for="vIndustry" data-en="Your industry">صنعت شما</label><input id="vIndustry" type="text" required placeholder="مثلاً توزیع و پخش" data-en-ph="e.g. distribution" list="indList"><datalist id="indList">{''.join('<option value="'+i+'">' for i in INDUSTRIES)}</datalist></div>
        <div><label for="vChapter" data-en="Chapter to visit">فصل مورد مهمانی</label>
          <select id="vChapter">{''.join('<option>'+c['fa']+'</option>' for c in CHAPTERS)}</select></div>
      </div>
      <label class="fb-check" style="margin:6px 0 12px"><input type="checkbox" required checked> <span data-en="I agree to be contacted by the HamAfza team about my visit">با تماس تیم هم‌افزا دربارهٔ جلسهٔ مهمانی موافقم</span></label>
      <button class="btn btn-primary" type="submit" data-en="Request my free visit">درخواست مهمانی رایگان من</button>
      <p style="color:var(--dim);font-size:.8rem;margin-top:10px" data-en="No spam, no commitment — your data stays private (see our privacy policy).">بدون اسپم و بدون تعهد — دادهٔ شما محفوظ می‌ماند (سیاست حریم خصوصی).</p>
    </form>
  </div>
</section>

<section class="alt">
  <div class="container" style="max-width:780px">
    <span class="eyebrow reveal" data-en="VISITOR FAQ">پرسش‌های مهمان‌ها</span>
    <h2 class="sec-title reveal" data-en="Before your first visit">قبل از اولین مهمانی</h2>
    <details class="reveal"><summary data-en="Is visiting really free?">مهمانی واقعاً رایگان است؟</summary><p data-en="Yes — up to two meetings per chapter, no payment and no commitment.">بله — تا دو جلسه در هر فصل، بدون پرداخت و بدون تعهد.</p></details>
    <details class="reveal"><summary data-en="What happens in the 60-minute meeting?">در جلسهٔ ۶۰ دقیقه‌ای چه می‌گذرد؟</summary><p data-en="A timed agenda: introduction round, opportunity lights, referrals passed, and structured 1-2-1 scheduling — you observe everything.">دستور جلسهٔ زمان‌بندی‌شده: معرفی، چراغ‌های فرصت، ارجاع‌ها و زمان‌بندی ۱-۲-۱ — شما همه را از نزدیک می‌بینید.</p></details>
    <details class="reveal"><summary data-en="What if my industry seat is taken?">اگر صندلی صنعت من پر باشد؟</summary><p data-en="You go to the waitlist or another chapter — and we notify you the day your seat opens.">به لیست انتظار یا فصل دیگری می‌روید — و روزی که صندلی باز شود خبرتان می‌کنیم.</p></details>
    <div class="center" style="margin-top:26px"><a class="btn btn-primary" href="experience.html" data-en="What is the HamAfza experience? →">تجربهٔ هم‌افزا چیست؟ ←</a></div>
  </div>
</section>
{FINDER_JS.replace("__CH_JSON__",_CH_JSON).replace("__IND_JSON__",_IND_JSON)}'''

EXPERIENCE_BODY = f'''
<header class="page-head"><div class="container">
<span class="kicker reveal" data-en="THE HAMAFZA EXPERIENCE">تجربهٔ هم‌افزا</span>
<h1 class="reveal" data-en-html="Three ways to <span class='grad-txt'>experience HamAfza</span> before you join">سه راه برای <span class="grad-txt">تجربهٔ هم‌افزا</span> قبل از عضویت</h1>
<p class="hero-sub reveal" data-en="Inspired by the world's proven chapter model — built for Iran. You do not sign anything until you have seen the room, met the people and felt the referrals.">الهام‌گرفته از مدل اثبات‌شدهٔ جهانی فصل‌ها — ساخته‌شده برای ایران. تا اتاق را نبینید، آدم‌ها را نشناسید و جریان ارجاع را حس نکنید، چیزی امضا نمی‌کنید.</p>
<div class="hero-cta reveal">
<a class="btn btn-primary" href="find-a-chapter.html" data-en="Find your chapter →">فصل خود را پیدا کنید ←</a>
</div>
</div></header>

<section><div class="container">
<span class="eyebrow reveal" data-en="THREE WAYS IN">سه مسیر ورود</span>
<h2 class="sec-title reveal" data-en-html="Try it <span class='grad-txt'>the safe way</span>">به <span class="grad-txt">روش امن</span> امتحانش کنید</h2>
<div class="grid g3">
<div class="card reveal"><div class="ic">🚪</div><h3 data-en="1 · Guest visit — twice, free">۱ · مهمانی جلسه — دو بار، رایگان</h3><p data-en="Sit in a real 60-minute chapter meeting as an observer. No payment, no commitment — watch referrals move and decide for yourself.">در یک جلسهٔ واقعی ۶۰ دقیقه‌ای به‌عنوان ناظر بنشینید. بدون پرداخت و بدون تعهد — جریان ارجاع را از نزدیک ببینید و خودتان تصمیم بگیرید.</p></div>
<div class="card reveal"><div class="ic">🛡️</div><h3 data-en="2 · Verification interview">۲ · مصاحبهٔ اعتبارسنجی</h3><p data-en="A 20-minute conversation that locks your exclusive industry seat and maps your GAINS profile — your goals, network and what you can give.">یک گفت‌وگوی ۲۰ دقیقه‌ای که صندلی انحصاری صنعت شما را نهایی می‌کند و پروفایل GAINS شما را ترسیم می‌کند — اهداف، شبکه و آنچه می‌توانید ببخشید.</p></div>
<div class="card reveal"><div class="ic">💡</div><h3 data-en="3 · Opportunity light simulation">۳ · شبیه‌سازی نور نیاز</h3><p data-en="Announce your real business need in the chapter's opportunity round and watch 20+ verified professionals respond with introductions.">نیاز واقعی کسب‌وکارتان را در دور چراغ‌های فرصت اعلام کنید و ببینید بیش از ۲۰ حرفه‌ایِ تأییدشده با معرفی پاسخ می‌دهند.</p></div>
</div>
</div></section>

<section class="alt"><div class="container">
<span class="eyebrow reveal" data-en="THE 60-MINUTE MEETING">جلسهٔ ۶۰ دقیقه‌ای</span>
<h2 class="sec-title reveal" data-en-html="What a <span class='grad-txt'>chapter meeting</span> looks like">یک جلسهٔ فصل <span class="grad-txt">چه شکلی است</span></h2>
<div class="grid g4">
<div class="card reveal"><b class="step-n">۱۰′</b><h3 data-en="Open & intros">شروع و معرفی</h3><p data-en="Timed 45-second member intros — what you do, what you need this week.">معرفی ۴۵ ثانیه‌ایِ زمان‌بندی‌شدهٔ اعضا — چه می‌کنید، این هفته چه می‌خواهید.</p></div>
<div class="card reveal"><b class="step-n">۱۵′</b><h3 data-en="Opportunity lights">چراغ‌های فرصت</h3><p data-en="Members light their current needs; the room thinks as one network.">اعضا نیازهای جاری‌شان را روشن می‌کنند؛ اتاق به‌عنوان یک شبکه فکر می‌کند.</p></div>
<div class="card reveal"><b class="step-n">۲۰′</b><h3 data-en="Referrals passed">ارجاع‌ها</h3><p data-en="Written referral slips — verified introductions with context, not cold contacts.">برگه‌های ارجاع کاغذی — معرفی‌های تأییدشدهٔ همراه با زمینه، نه شمارهٔ سرد.</p></div>
<div class="card reveal"><b class="step-n">۱۵′</b><h3 data-en="1-2-1 scheduling">زمان‌بندی ۱-۲-۱</h3><p data-en="Two members pair up each week outside the meeting with a GAINS dance card.">هر هفته دو عضو بیرون از جلسه با کارت GAINS همدیگر را عمیق می‌شناسند.</p></div>
</div>
</div></section>

<section><div class="container">
<span class="eyebrow reveal" data-en="HEAR FROM MEMBERS">از زبان اعضا</span>
<h2 class="sec-title reveal" data-en-html="The <span class='grad-txt'>teaser</span> — and member stories coming from the pilot">تیزر هم‌افزا — و داستان اعضای پایلوت</h2>
<div class="grid g2" style="align-items:start">
<div class="reveal">
<video controls preload="metadata" playsinline poster="/assets/img/hamafza-hero-poster.jpg" style="width:100%;aspect-ratio:16/9;border-radius:20px;border:1px solid var(--line);display:block;background:#0A1622">
  <source src="/assets/video/hamafza-hero.mp4" type="video/mp4">
</video>
<p style="color:var(--dim);font-size:.8rem;margin-top:8px" data-en="The HamAfza teaser — 16 seconds.">تیزر هم‌افزا — ۱۶ ثانیه.</p>
</div>
<div class="card reveal" style="display:flex;flex-direction:column;justify-content:center;text-align:center;min-height:300px">
<div class="ic" style="font-size:2.6rem">🎬</div>
<h3 data-en="Member stories — soon">داستان اعضا — به‌زودی</h3>
<p data-en="After the pilot chapters launch, this slot belongs to the members: real weekly referral stories from real Iranian businesses — video, first names and numbers included.">پس از راه‌اندازی فصل‌های پایلوت، این جایگاه مال اعضاست: داستان‌های واقعی ارجاع هفتگی از کسب‌وکارهای واقعی ایرانی — با ویدئو، نام کوچک و عدد.</p>
<span class="chip" data-en="Coming with the pilot — phase 4 of the roadmap">همراه پایلوت — فاز ۴ رودمپ</span>
</div>
</div>
</div></section>

<section class="alt"><div class="container" style="max-width:780px">
<span class="eyebrow reveal" data-en="EXPERIENCE FAQ">پرسش‌های تجربه</span>
<h2 class="sec-title reveal" data-en="Common questions before you visit">سؤال‌های رایج قبل از مهمانی</h2>
<details class="reveal"><summary data-en="Am I expected to bring referrals as a visitor?">مهمان هستم؛ باید ارجاع بیاورم؟</summary><p data-en="No. Guests observe the referral round — giving starts when you become a member.">نه. مهمان‌ها دور ارجاع را تماشا می‌کنند — دادن ارجاع بعد از عضویت شروع می‌شود.</p></details>
<details class="reveal"><summary data-en="Is one visit enough to judge?">یک جلسه برای قضاوت کافی است؟</summary><p data-en="Come twice. Trust builds in repetition — the first visit you watch, the second you participate.">دو جلسه بیایید. اعتماد با تکرار ساخته می‌شود — جلسهٔ اول تماشا می‌کنید، دوم شرکت می‌کنید.</p></details>
<details class="reveal"><summary data-en="Who else will be in the room?">چه کسانی در جلسه هستند؟</summary><p data-en="Verified professionals, one per industry — entrepreneurs, freelancers and SMB owners.">حرفه‌ای‌های تأییدشده، از هر صنعت یک نفر — کارآفرینان، فریلنسرها و صاحبان کسب‌وکار.</p></details>
<div class="center" style="margin-top:26px"><a class="btn btn-primary" href="find-a-chapter.html" data-en="Pick a chapter and visit →">یک فصل انتخاب و مهمان شوید ←</a></div>
</div></section>'''

START_BODY = f'''
<header class="page-head"><div class="container">
<span class="kicker reveal" data-en="START A CHAPTER">تأسیس فصل</span>
<h1 class="reveal" data-en-html="Build the <span class='grad-txt'>chapter of your city</span> with us">فصل <span class="grad-txt">شهر خودتان</span> را با ما بسازید</h1>
<p class="hero-sub reveal" data-en="Founding Chapter Directors get the founder's playbook, matchmaking-team support and city-level brand ownership. If there is no HamAfza chapter in your city yet, that is not a gap — it is your opportunity.">راهبران مؤسس فصل، پلی‌بوک بنیان‌گذار، پشتیبانی تیم تطبیق و مالکیت برند در سطح شهر می‌گیرند. اگر هنوز فصل هم‌افزا در شهر شما نیست، این یک شکاف نیست — فرصت شماست.</p>
<div class="hero-cta reveal"><a class="btn btn-primary" href="#found" data-en="Apply to lead a chapter">درخواست راهبری فصل</a></div>
</div></header>

<section><div class="container">
<span class="eyebrow reveal" data-en="HOW IT WORKS">چطور پیش می‌رود</span>
<h2 class="sec-title reveal" data-en-html="From <span class='grad-txt'>interest meeting</span> to launch — 4 steps">از <span class="grad-txt">جلسهٔ علاقه‌مندان</span> تا لانچ — ۴ گام</h2>
<div class="grid g4">
<div class="card reveal"><div class="ic">📞</div><h3 data-en="1 · Talk to the founding team">۱ · گفت‌وگو با تیم بنیان‌گذار</h3><p data-en="A 30-minute call: your city's market, your goals and whether a founding-director seat fits you.">یک تماس ۳۰ دقیقه‌ای: بازار شهر شما، اهدافتان و اینکه صندلی راهبر مؤسس به شما می‌خورد یا نه.</p></div>
<div class="card reveal"><div class="ic">🤝</div><h3 data-en="2 · Interest meeting">۲ · جلسهٔ علاقه‌مندان</h3><p data-en="We invite 15–20 professionals of your city to a live info session — you see the model, they meet you as the local leader.">۱۵ تا ۲۰ حرفه‌ای شهر شما را به یک نشست معرفی دعوت می‌کنیم — مدل را می‌بینند و شما را به‌عنوان راهبر محلی می‌شناسند.</p></div>
<div class="card reveal"><div class="ic">🌱</div><h3 data-en="3 · Core group (6 weeks)">۳ · هستهٔ راه‌اندازی — ۶ هفته</h3><p data-en="8–12 founders rehearse the 60-minute agenda, verify each other and exchange the first test referrals.">۸ تا ۱۲ بنیان‌گذار دستور جلسهٔ ۶۰ دقیقه‌ای را تمرین می‌کنند، همدیگر را اعتبارسنجی می‌کنند و اولین ارجاع‌های آزمایشی را ردوبدل می‌کنند.</p></div>
<div class="card reveal"><div class="ic">🚀</div><h3 data-en="4 · Official launch">۴ · لانچ رسمی فصل</h3><p data-en="20 founding seats open, the chapter gets its page and pins on the Iran map — and the weekly rhythm starts.">۲۰ صندلی مؤسس باز می‌شود، فصل صفحه و پین نقشهٔ ایران را می‌گیرد — و ریتم هفتگی شروع می‌شود.</p></div>
</div>
</div></section>

<section class="alt"><div class="container">
<span class="eyebrow reveal" data-en="WHAT A FOUNDING DIRECTOR GETS">دستاوردهای راهبر مؤسس</span>
<h2 class="sec-title reveal" data-en-html="Own the <span class='grad-txt'>networking brand</span> of your city">مالک <span class="grad-txt">برند شبکه‌سازی</span> شهر خود شوید</h2>
<div class="grid g2">
<ul class="card reveal" style="list-style:none;padding:26px 28px;margin:0">
<li data-en="✓ The founder's playbook — agenda, scripts, seat plan, KPIs">✓ پلی‌بوک بنیان‌گذار — دستور جلسه، متن‌ها، نقشهٔ صندلی‌ها، شاخص‌ها</li>
<li data-en="✓ Matchmaking-team support for filling the 20 seats">✓ پشتیبانی تیم تطبیق برای پر کردن ۲۰ صندلی</li>
<li data-en="✓ City-level brand ownership within the HamAfza network">✓ مالکیت برند شهر در شبکهٔ هم‌افزا</li>
<li data-en="✓ Master-Connector track priority in the academy">✓ اولویت مسیر اتصال‌گر ارشد در آکادمی</li>
<li data-en="✓ Revenue share on professional subscriptions of your chapter">✓ سهم درآمد از اشتراک‌های حرفه‌ای فصل شما</li>
</ul>
<div class="card reveal"><div class="ic">📈</div><h3 data-en="Expansion plan (roadmap)">برنامهٔ توسعهٔ شهرها — رودمپ</h3><p data-en="Phase 1 pilots: Tehran (×2), Isfahan, Shiraz. Year-1 target: 1,000 members across 12 cities — Mashhad, Tabriz, Karaj, Qom, Ahvaz, Rasht, Kerman, Yazd are on the year-1 line. Every city opens with a founding director, not an office.">پایلوت: قزوین (شهر بنیان‌گذار)، تهران ×۲، اصفهان، شیراز، مشهد، تبریز و البرز. هدف سال اول: ۱٬۰۰۰ عضو در ۱۲ شهر — قم، اهواز، رشت، کرمان و یزد روی خط سال اول‌اند. هر شهر با یک راهبر مؤسس باز می‌شود، نه با یک دفتر.</p>
<a class="btn btn-ghost" href="find-a-chapter.html" data-en="See the pilot map →">نقشهٔ پایلوت ←</a></div>
</div>
</div></section>

<section id="found"><div class="container" style="max-width:780px">
<span class="eyebrow reveal" data-en="APPLY">درخواست</span>
<h2 class="sec-title reveal" data-en-html="Apply to <span class='grad-txt'>lead your city</span>">درخواست <span class="grad-txt">راهبری شهر خود</span></h2>
<form class="visit-form reveal" onsubmit="startOK(event)">
<div class="vf-row">
<div><label for="sName" data-en="Full name">نام کامل</label><input id="sName" type="text" required placeholder="نام و نام خانوادگی" data-en-ph="Full name"></div>
<div><label for="sMobile" data-en="Mobile number">شمارهٔ موبایل</label><input id="sMobile" type="tel" required placeholder="۰۹۱۲ ··· ····" data-en-ph="0912 ··· ····"></div>
</div>
<div class="vf-row">
<div><label for="sCity" data-en="Your city">شهر شما</label><input id="sCity" type="text" required placeholder="مثلاً مشهد" data-en-ph="e.g. Mashhad"></div>
<div><label for="sNet" data-en="Professional contacts you could invite">آشنایان حرفه‌ای قابل دعوت</label>
<select id="sNet"><option>کمتر از ۵ نفر</option><option>۵ تا ۱۵ نفر</option><option>۱۵ تا ۳۰ نفر</option><option>بیش از ۳۰ نفر</option></select></div>
</div>
<label class="fb-check" style="margin:6px 0 12px"><input type="checkbox" required checked> <span data-en="I agree to be contacted about founding a chapter">با تماس دربارهٔ تأسیس فصل موافقم</span></label>
<button class="btn btn-primary" type="submit" data-en="Submit my application">ثبت درخواست راهبری</button>
<p style="color:var(--dim);font-size:.8rem;margin-top:10px" data-en="Applications are reviewed weekly — you will get a personal answer within 7 days.">درخواست‌ها هر هفته بررسی می‌شوند — ظرف ۷ روز پاسخ شخصی می‌گیرید.</p>
</form>
</div></section>
<script>
function startOK(e){{
  e.preventDefault();
  var esc=function(s){{return String(s).replace(/</g,'&lt;')}};
  var f=e.target;
  var name=f.querySelector('#sName').value.trim()||'دوست عزیز';
  var city=f.querySelector('#sCity').value.trim()||'شهر شما';
  var m=document.createElement('div');
  m.style.cssText='background:rgba(56,132,255,.08);border:1px solid var(--line);border-radius:14px;padding:18px 20px;margin:10px 0';
  m.innerHTML='<b style="color:var(--accText)">تبریک، '+esc(name)+'! 🎉</b>'
   +'<p style="margin:8px 0 4px">درخواست راهبری فصل در <b>'+esc(city)+'</b> ثبت شد. تیم بنیان‌گذار حداکثر تا ۷ روز آینده برای هماهنگی تماس ۳۰ دقیقه‌ای با شما تماس می‌گیرد.</p>'
   +'<small style="color:var(--dim)">Faster? WhatsApp: +98 912 789 3644 · Telegram: @AmirMotefaker</small>';
  f.replaceWith(m);
}}
</script>'''
