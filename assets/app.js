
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
    document.querySelectorAll('.lang-btn').forEach(function(b){b.classList.toggle('active',b.dataset.lang===l)});
  }
  document.querySelectorAll('.lang-btn').forEach(function(b){b.addEventListener('click',function(){apply(b.dataset.lang)})});
  apply(lang);
  /* burger */
  var bg=document.getElementById('burger'),nl=document.getElementById('navLinks');
  if(bg&&nl){bg.addEventListener('click',function(){nl.classList.toggle('open')})}
  /* active nav */
  var path=location.pathname.split('/').pop()||'index.html';
  document.querySelectorAll('.nav-links a').forEach(function(a){
    var h=a.getAttribute('href');if(h===path||(h==='index.html'&&(path===''||path==='/')))a.classList.add('active')});
  /* reveal */
  var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('on');io.unobserve(e.target)}})},{threshold:.12});
  document.querySelectorAll('.reveal').forEach(function(el){io.observe(el)});
})();
