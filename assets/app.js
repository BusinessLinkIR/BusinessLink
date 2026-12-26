
/* ============ HamAfza app.js — theme, language, nav, reveal ============ */
(function(){
  var root=document.documentElement;
  /* theme */
  var saved=null;try{saved=localStorage.getItem('bl-theme')}catch(e){}
  if(saved==='light'){root.setAttribute('data-theme','light')}
  var tb=document.getElementById('themeBtn');
  if(tb){tb.textContent=root.getAttribute('data-theme')==='light'?'☀️':'🌙';
  tb.addEventListener('click',function(){
    var light=root.getAttribute('data-theme')==='light';
    if(light){root.removeAttribute('data-theme')}else{root.setAttribute('data-theme','light')}
    try{localStorage.setItem('bl-theme',light?'dark':'light')}catch(e){}
    tb.textContent=light?'🌙':'☀️';}) }
  /* language */
  var lang='fa';try{lang=localStorage.getItem('bl-lang')||'fa'}catch(e){}
  function apply(l){
    lang=l;try{localStorage.setItem('bl-lang',l)}catch(e){}
    root.setAttribute('lang',l==='fa'?'fa':'en');
    root.setAttribute('dir',l==='fa'?'rtl':'ltr');
    document.querySelectorAll('[data-en],[data-en-html]').forEach(function(el){
      var isHtml=el.hasAttribute('data-en-html');
      if(!el.dataset.faSaved){el.dataset.faSaved='1';
        if(isHtml){el.dataset.fa=el.innerHTML}else{el.dataset.fa=el.textContent}}
      var t=l==='fa'?el.dataset.fa:el.getAttribute(isHtml?'data-en-html':'data-en');
      if(isHtml){el.innerHTML=t}else{el.textContent=t}
    });
    document.querySelectorAll('[data-en-ph]').forEach(function(el){
      if(!el.dataset.faph){el.dataset.faph=el.getAttribute('placeholder')}
      el.setAttribute('placeholder',l==='fa'?el.dataset.faph:el.getAttribute('data-en-ph'));
    });
    // v2.9.3: lang-neutral digits — static Persian digits become Latin in EN mode,
    // original text restored in FA mode (works site-wide, listeners untouched)
    var DM={'۰':'0','۱':'1','۲':'2','۳':'3','۴':'4','۵':'5','۶':'6','۷':'7','۸':'8','۹':'9','٫':'.','٬':',','٪':'%'};
    var w=document.createTreeWalker(document.body,NodeFilter.SHOW_TEXT,null),tn;
    while((tn=w.nextNode())){
      var pp=tn.parentElement;
      if(pp&&pp.closest&&pp.closest('script,style'))continue;
      if(tn.__orig===undefined){tn.__orig=tn.data}
      tn.data=(l==='en')?tn.__orig.replace(/[۰-۹٫٬٪]/g,function(c){return DM[c]||c}):tn.__orig;
    }
    var lb=document.getElementById('langBtn');
    if(lb) lb.textContent = l==='fa' ? 'فا' : 'EN';
  }
  var lbBtn=document.getElementById('langBtn');
  if(lbBtn) lbBtn.addEventListener('click',function(){apply(lang==='fa'?'en':'fa')});
  apply(lang);
  /* burger */
  var bg=document.getElementById('burger'),nl=document.getElementById('navLinks');
  if(bg&&nl){bg.addEventListener('click',function(){nl.classList.toggle('open')})}
  /* active nav */
  var path=location.pathname.split('/').pop()||'index.html';
  document.querySelectorAll('.nav-links a').forEach(function(a){
    var h=a.getAttribute('href');if(h===path||(h==='index.html'&&(path===''||path==='/')))a.classList.add('active')});
  /* read progress */
  var rp=document.createElement('div');rp.id='readProgress';document.body.appendChild(rp);
  window.addEventListener('scroll',function(){
    var h=document.documentElement,p=h.scrollTop/(h.scrollHeight-h.clientHeight);
    rp.style.width=(p*100)+'%';},{passive:true});
  /* article rating (localStorage) */
  document.querySelectorAll('.art-rate').forEach(function(w){
    var slug=w.getAttribute('data-article'),key='bl_rate_'+slug;
    var stars=w.querySelectorAll('.rt-star'),msg=w.querySelector('.rt-msg');
    function paint(v){stars.forEach(function(st,k){st.classList.toggle('lit',k<v)})}
    var saved=parseInt(localStorage.getItem(key)||'0',10);
    function showSaved(){
      paint(saved);
      if(saved){msg.textContent='امتیاز ثبت‌شدهٔ شما: '+saved+' از ۵ ✓ — سپاس!';msg.classList.add('ok')}
      else{msg.textContent='روی ستاره‌ها بزنید؛ امتیاز شما در همین دستگاه ذخیره می‌شود.';msg.classList.remove('ok')}}
    showSaved();
    stars.forEach(function(st){
      var v=+st.getAttribute('data-v');
      st.addEventListener('mouseenter',function(){      /* hover preview: light every star up to this one */
        paint(v);
        msg.textContent=(saved===v?'انتخاب شما: ':'پیش‌نمایش: ')+v+' از ۵ — برای ثبت کلیک کنید';
        msg.classList.remove('ok');});
      st.addEventListener('click',function(){
        saved=v;localStorage.setItem(key,v);paint(v);
        msg.textContent='ثبت شد ✓ — امتیاز شما: '+v+' از ۵. سپاس!';msg.classList.add('ok');});});
    w.addEventListener('mouseleave',showSaved);
  });
  /* copy link */
  var cp=document.querySelector('.sh-copy');
  if(cp)cp.addEventListener('click',function(){
    var u=location.href.split('?')[0];
    (navigator.clipboard?navigator.clipboard.writeText(u):Promise.reject()).then(function(){
      cp.textContent='✓';setTimeout(function(){cp.textContent='🔗'},1600);},
      function(){window.prompt('لینک مقاله:',u)});});
  /* knowledge tag filter — NOTE: local name must NOT be `apply`; the language
     switcher in this same IIFE owns that name (last function declaration wins). */
  var chips=document.querySelectorAll('.kb-tf');
  if(chips.length){
    function filterKB(tag){
      chips.forEach(function(c){c.classList.toggle('on',c.getAttribute('data-tag')===tag)});
      document.querySelectorAll('.kb-card').forEach(function(card){
        var tags=(card.getAttribute('data-tags')||'');
        card.style.display=(tag==='all'||tags.indexOf(tag)>-1)?'':'none';});}
    chips.forEach(function(c){c.addEventListener('click',function(){filterKB(c.getAttribute('data-tag'));
      history.replaceState(null,'',c.getAttribute('data-tag')==='all'?'knowledge.html':'knowledge.html?tag='+c.getAttribute('data-tag'))})});
    var m=location.search.match(/tag=([\w-]+)/);if(m)filterKB(m[1]);}
  /* hero slider */
  var sl=document.getElementById('heroSlider');
  if(sl){
    var slides=sl.querySelectorAll('.hs-slide'),dots=sl.querySelectorAll('.hs-dot'),cur=0,timer=null;
    function go(i){cur=(i+slides.length)%slides.length;
      slides.forEach(function(el,k){el.classList.toggle('active',k===cur)});
      dots.forEach(function(d,k){d.classList.toggle('active',k===cur)});}
    function play(){timer=setInterval(function(){go(cur+1)},6000)}
    function stop(){clearInterval(timer)}
    dots.forEach(function(d,k){d.addEventListener('click',function(){stop();go(k);play()})});
    var pv=sl.querySelector('.hs-prev'),nx=sl.querySelector('.hs-next');
    if(pv)pv.addEventListener('click',function(){stop();go(cur-1);play()});
    if(nx)nx.addEventListener('click',function(){stop();go(cur+1);play()});
    var tx=null;
    sl.addEventListener('touchstart',function(e){tx=e.touches[0].clientX},{passive:true});
    sl.addEventListener('touchend',function(e){if(tx===null)return;
      var dx=e.changedTouches[0].clientX-tx;
      if(Math.abs(dx)>48){stop();go(dx>0?cur-1:cur+1);play()}tx=null},{passive:true});
    sl.addEventListener('mouseenter',stop);sl.addEventListener('mouseleave',play);
    document.addEventListener('visibilitychange',function(){document.hidden?stop():play()});
    go(0);play();}
  /* reveal */
  var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('on');io.unobserve(e.target)}})},{threshold:.12});
  document.querySelectorAll('.reveal').forEach(function(el){io.observe(el)});
})();
