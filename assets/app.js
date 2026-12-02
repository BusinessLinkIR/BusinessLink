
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
