import site_pages14 as P14
#!/usr/bin/env python3
"""Shared design system + page shell for the HamAfza/BusinessLink site."""

SITE = 'https://businesslink.ir'

CSS = '''
:root{
  --bg:#070B14; --bg2:#0B1220; --surface:#0E1626; --surface2:#131E33;
  --line:rgba(148,163,199,.14); --line2:rgba(148,163,199,.28);
  --txt:#EAF0FA; --muted:#9AA7BF; --dim:#6B7A96;
  --acc:#85ced1; --accText:#85ced1; --acc2:#4FA8F8; --acc3:#8B7CF8; --amber:#F6B352; --red:#E5484D;
  --grad:linear-gradient(90deg,#85ced1,#4FA8F8 55%,#8B7CF8);
  --radius:16px; --maxw:1180px;
}
[data-theme="light"]{
  --bg:#F5F7FB; --bg2:#EDF1F7; --surface:#FFFFFF; --surface2:#E8EDF5;
  --line:rgba(16,32,64,.10); --line2:rgba(16,32,64,.20);
  --txt:#101B2D; --muted:#43536E; --dim:#5E6E88;
  --accText:#23808C;
}
[data-theme="light"] td.yes{color:#0E9F6E}
[data-theme="light"] td.no{color:#C43D42}
[data-theme="light"] .cmp .yes{color:#0E9F6E}
[data-theme="light"] .kb-soon-badge{color:#85ced1}
[data-theme="light"] .quiz label span{color:var(--txt)}
[data-theme="light"] .art-chip-soft{background:var(--surface2);color:var(--txt)}

*{margin:0;padding:0;box-sizing:border-box}
html{scroll-behavior:smooth}
body{font-family:Vazirmatn,system-ui,sans-serif;background:var(--bg);color:var(--txt);line-height:1.85;overflow-x:hidden}
html[dir="ltr"] body{line-height:1.65}
img{max-width:100%;height:auto}
a{color:inherit;text-decoration:none}
.container{max-width:var(--maxw);margin:0 auto;padding:0 clamp(16px,4vw,28px)}
.grad-txt{background:var(--grad);-webkit-background-clip:text;background-clip:text;-webkit-text-fill-color:transparent;color:transparent}
/* ---------- nav ---------- */
nav{position:sticky;top:0;z-index:50;background:rgba(7,11,20,.82);backdrop-filter:blur(14px);border-bottom:1px solid var(--line)}
[data-theme="light"] nav{background:rgba(245,247,251,.85)}
.nav-in{max-width:var(--maxw);margin:0 auto;padding:12px clamp(16px,4vw,28px);display:flex;align-items:center;gap:20px}
.logo{display:flex;align-items:center;gap:10px;font-weight:900;font-size:1.12rem;flex:none}
.logo img{width:38px;height:38px;border-radius:12px;object-fit:contain}
.logo img.logo-c{display:none}
[data-theme="light"] .logo img.logo-c{display:inline-block}
[data-theme="light"] .logo img.logo-w{display:none}
.nav-links{display:flex;gap:1px;flex:1;justify-content:center;flex-wrap:wrap}
.nav-links a{padding:8px 9px;border-radius:10px;font-size:.86rem;font-weight:600;color:var(--muted);transition:.2s}
.nav-links a:hover{color:var(--txt);background:var(--surface2)}
.nav-links a.active{color:var(--txt);background:var(--surface2)}
.nav-cta{display:flex;align-items:center;gap:8px;flex:none}
.theme-btn,.lang-btn{background:var(--surface2);border:1px solid var(--line);border-radius:10px;padding:8px 10px;cursor:pointer;font-family:inherit;font-size:.85rem;color:var(--muted);transition:.2s}
.theme-btn:hover,.lang-btn:hover{color:var(--txt)}
.lang-btn.active{background:var(--grad);color:#04121C;border-color:transparent;font-weight:800}
.btn{display:inline-flex;align-items:center;gap:8px;padding:12px 26px;border-radius:12px;font-weight:800;font-size:.95rem;cursor:pointer;border:1px solid var(--line2);transition:.25s;font-family:inherit}
.btn-primary{background:var(--grad);color:#04121C;border-color:transparent;box-shadow:0 8px 24px rgba(133,206,209,.25)}
.btn-primary:hover{transform:translateY(-2px);box-shadow:0 12px 32px rgba(133,206,209,.4)}
.btn-ghost{background:transparent;color:var(--txt)}
.btn-ghost:hover{background:var(--surface2)}
.burger{display:none;background:none;border:none;color:var(--txt);font-size:1.6rem;cursor:pointer}
/* ---------- hero ---------- */
.hero{position:relative;padding:clamp(64px,10vw,110px) 0 clamp(50px,8vw,80px);overflow:hidden;text-align:center}
.hero::before{content:"";position:absolute;inset:0;background:
  radial-gradient(600px 300px at 15% 0%,rgba(133,206,209,.13),transparent 60%),
  radial-gradient(600px 300px at 85% 10%,rgba(139,124,248,.12),transparent 60%);pointer-events:none}
.kicker{display:inline-flex;align-items:center;gap:8px;font-size:.82rem;font-weight:700;color:var(--accText);background:rgba(133,206,209,.09);border:1px solid rgba(133,206,209,.25);padding:6px 16px;border-radius:100px;margin-bottom:18px}
h1{font-size:clamp(1.7rem,5vw,3rem);font-weight:900;line-height:1.5;margin-bottom:16px}
html[dir="ltr"] h1{line-height:1.2}
.hero-sub{color:var(--muted);font-size:clamp(.95rem,2.2vw,1.1rem);max-width:720px;margin:0 auto 30px}
.hero-cta{display:flex;gap:14px;justify-content:center;flex-wrap:wrap}
/* ---------- sections ---------- */
section{padding:clamp(44px,7vw,84px) 0}
.alt{background:var(--bg2)}
.eyebrow{display:inline-block;font-size:.8rem;font-weight:800;color:var(--accText);letter-spacing:.06em;margin-bottom:12px}
.sec-title{font-size:clamp(1.35rem,3.6vw,2.1rem);font-weight:900;line-height:1.55;margin-bottom:12px}
.sec-sub{color:var(--muted);max-width:760px;margin:0 auto 40px;font-size:1rem}
.center{text-align:center}
.grid{display:grid;gap:20px}
.g2{grid-template-columns:repeat(auto-fit,minmax(300px,1fr))}
.g3{grid-template-columns:repeat(auto-fit,minmax(280px,1fr))}
.g4{grid-template-columns:repeat(auto-fit,minmax(240px,1fr))}
.g4{grid-template-columns:repeat(auto-fit,minmax(230px,1fr))}
.card{background:var(--surface);border:1px solid var(--line);border-radius:var(--radius);padding:26px;transition:.25s}
.card:hover{transform:translateY(-4px);border-color:rgba(133,206,209,.4)}
.card .ic{width:52px;height:52px;border-radius:14px;display:grid;place-items:center;font-size:1.5rem;margin-bottom:16px;background:rgba(133,206,209,.1);border:1px solid rgba(133,206,209,.3)}
.card h3{font-size:1.08rem;font-weight:800;margin-bottom:10px}
.card p{color:var(--muted);font-size:.93rem}
/* ---------- stats ---------- */
.stats{display:grid;grid-template-columns:repeat(auto-fit,minmax(180px,1fr));gap:18px}
.stat{background:var(--surface);border:1px solid var(--line);border-radius:var(--radius);padding:26px 16px;text-align:center}
.stat b{display:block;font-size:clamp(1.5rem,3.5vw,2.2rem);font-weight:900;background:var(--grad);-webkit-background-clip:text;background-clip:text;-webkit-text-fill-color:transparent}
.stat span{color:var(--muted);font-size:.85rem}
/* ---------- steps ---------- */
.steps{counter-reset:st;display:grid;grid-template-columns:repeat(auto-fit,minmax(230px,1fr));gap:20px}
.step{counter-increment:st;position:relative;background:var(--surface);border:1px solid var(--line);border-radius:var(--radius);padding:30px 22px 22px}
.step::before{content:counter(st);position:absolute;top:-16px;inset-inline-start:20px;width:34px;height:34px;border-radius:10px;background:var(--grad);color:#04121C;font-weight:900;display:grid;place-items:center;font-size:1rem}
.step h3{margin:8px 0 8px;font-size:1.02rem}
.step p{color:var(--muted);font-size:.9rem}
/* ---------- table ---------- */
.tbl-wrap{overflow-x:auto;border:1px solid var(--line);border-radius:var(--radius);-webkit-overflow-scrolling:touch}
table{width:100%;border-collapse:collapse;min-width:560px;background:var(--surface);font-size:.92rem}
th,td{padding:13px 16px;text-align:start;border-bottom:1px solid var(--line);color:var(--muted)}
th{background:var(--surface2);color:var(--txt);font-weight:800;white-space:nowrap}
tr:last-child td{border-bottom:none}
td.yes{color:var(--accText);font-weight:800}
td.no{color:#E5626E;font-weight:800}
/* ---------- faq ---------- */
details{background:var(--surface);border:1px solid var(--line);border-radius:14px;margin-bottom:12px;overflow:hidden}
summary{padding:16px 20px;cursor:pointer;font-weight:700;list-style:none;display:flex;justify-content:space-between;gap:12px;align-items:center}
summary::-webkit-details-marker{display:none}
summary .chev{color:var(--accText);font-size:1.1rem;transition:.25s;flex:none}
details[open] .chev{transform:rotate(45deg)}
details .ans{padding:0 20px 18px;color:var(--muted);font-size:.93rem}
/* ---------- cta box ---------- */
.cta-box{background:linear-gradient(160deg,rgba(133,206,209,.14),rgba(139,124,248,.1) 60%),var(--surface);border:1px solid var(--line);border-radius:22px;padding:clamp(30px,5vw,54px);text-align:center}
/* ---------- article ---------- */
.article{background:var(--surface);border:1px solid var(--line);border-radius:var(--radius);padding:clamp(24px,4vw,48px)}
.article h2{font-size:1.3rem;font-weight:900;margin:34px 0 12px;color:var(--accText)}
.article h2:first-of-type{margin-top:10px}
.article h3{font-size:1.05rem;font-weight:800;margin:26px 0 10px;color:var(--acc2)}
.article p{color:var(--muted);font-size:1rem;margin-bottom:16px;text-align:justify}
.article ul,.article ol{margin:0 0 16px;padding-inline-start:24px;color:var(--muted);font-size:.98rem}
.article li{margin-bottom:8px}
.article li b,.article p b{color:var(--txt)}
.article blockquote{border-inline-start:3px solid var(--acc);background:rgba(133,206,209,.06);border-radius:12px;padding:14px 20px;margin:18px 0;color:var(--txt);font-size:.98rem;font-weight:600}
.meta{color:var(--dim);font-size:.85rem;margin-top:16px;display:flex;gap:18px;justify-content:center;flex-wrap:wrap}
.meta b{color:var(--muted)}
.author-link{color:var(--red);text-decoration:none;border-bottom:1.5px solid rgba(229,72,77,.45);font-weight:800;transition:.2s}
.author-link:hover{border-bottom-color:var(--red)}
.author-box{display:flex;gap:16px;align-items:flex-start;border:1px solid var(--line);border-radius:14px;background:rgba(133,206,209,.05);padding:18px 20px;margin-top:30px}
.ab-avatar{width:52px;height:52px;flex:none;border-radius:14px;background:var(--grad);display:grid;place-items:center;font-weight:900;font-size:1.2rem;color:#04121C}
.ab-name{font-weight:800;margin-bottom:6px}
.author-box p{margin:0;font-size:.9rem;color:var(--muted);text-align:justify}
.credit{color:var(--dim);font-size:.8rem}
.credit .heart{color:var(--red)}
/* ---------- footer ---------- */
footer{border-top:1px solid var(--line);padding:clamp(36px,6vw,60px) 0 28px;background:var(--bg2)}
.nav-item{position:relative;display:flex;align-items:center}
.nav-drop{background:none;border:0;cursor:pointer;font-family:inherit;font-size:.86rem;font-weight:600;color:var(--muted);padding:8px 9px;border-radius:10px;display:flex;align-items:center;gap:4px;transition:.2s}
.nav-drop:hover{color:var(--txt);background:var(--surface2)}
.nav-drop i{font-style:normal;font-size:.6rem;opacity:.7}
.nav-item .dropdown{position:absolute;top:100%;inset-inline-start:0;background:var(--surface);border:1px solid var(--line);border-radius:14px;padding:8px;min-width:200px;display:none;box-shadow:0 14px 40px rgba(0,0,0,.25);z-index:60}
.nav-item:hover .dropdown,.nav-item:focus-within .dropdown{display:block}
.nav-item .dropdown a{display:block;padding:9px 12px;border-radius:9px;font-size:.88rem}
.nav-links a.active,.nav-item .dropdown a.active{color:var(--accText)}
@media(max-width:960px){
.nav-item .dropdown{display:block;position:static;min-width:0;background:transparent;border:0;box-shadow:none;padding:0 10px}
.nav-drop{pointer-events:none;color:var(--accText);font-weight:800}
.nav-drop i{display:none}}
.foot-grid{display:grid;grid-template-columns:2.2fr 1fr 1fr 1fr 1.4fr 1.3fr;gap:28px;margin-bottom:30px}
@media(max-width:1060px){.foot-grid{grid-template-columns:1fr 1fr 1fr}}
@media(max-width:640px){.foot-grid{grid-template-columns:1fr}}
.foot-grid h4{font-size:.92rem;font-weight:800;margin-bottom:14px;color:var(--txt)}
.foot-col{display:flex;flex-direction:column;gap:9px}
.foot-col a,.foot-col span{color:var(--muted);font-size:.88rem;transition:.2s}
.foot-col a:hover{color:var(--accText)}
.foot-brand p{color:var(--muted);font-size:.88rem;margin:14px 0;max-width:300px;text-align:justify}
.foot-brand .logo{font-size:1.25rem}
.foot-social{display:flex;gap:10px}
.foot-social a{width:38px;height:38px;border-radius:11px;border:1px solid var(--line);display:grid;place-items:center;color:var(--muted);transition:.2s}
.foot-social a:hover{color:var(--accText);border-color:var(--accText);transform:translateY(-2px)}
.foot-news{display:flex;align-items:center;justify-content:space-between;gap:20px;flex-wrap:wrap;border:1px solid var(--line);border-radius:18px;padding:20px 26px;margin-bottom:26px;background:var(--surface)}
.foot-news h3{font-size:1.05rem;font-weight:900}
.foot-news p{color:var(--muted);font-size:.85rem;max-width:520px}
.news-form{display:flex;gap:10px;flex-wrap:wrap}
.news-form input{background:var(--surface2);border:1px solid var(--line);border-radius:12px;padding:11px 16px;color:var(--txt);font-family:inherit;font-size:.9rem;min-width:220px}
.news-form input:focus{outline:1px solid var(--accText)}
.foot-legal{border-top:1px solid var(--line);padding:16px 0;background:rgba(0,0,0,.25)}
.foot-legal a,.foot-legal span{color:var(--muted);font-size:.8rem}
.foot-legal a:hover{color:var(--accText)}
.hero-slider{position:relative;height:100svh;min-height:620px;overflow:hidden;display:flex;align-items:flex-end}
.hs-slide{position:absolute;top:0;right:0;bottom:0;left:0;background-size:cover;background-position:center;opacity:0;transform:scale(1.12);transition:opacity 1.2s ease}
.hs-slide.active{opacity:1;animation:hszoom 9s ease-out forwards}
@keyframes hszoom{from{transform:scale(1.12)}to{transform:scale(1.02)}}
.hs-shade{position:absolute;top:0;right:0;bottom:0;left:0;background:linear-gradient(to top,rgba(4,10,18,.96) 0%,rgba(4,10,18,.80) 38%,rgba(7,11,20,.62) 68%,rgba(7,11,20,.48) 100%)}
.hs-content{position:relative;z-index:3;width:100%;padding-bottom:9vh}
.hs-content h1{text-shadow:0 2px 24px rgba(0,0,0,.45)}
.hs-content .hero-sub{text-shadow:0 1px 12px rgba(0,0,0,.5)}
.hs-tag{display:inline-flex;gap:6px;align-items:center;background:rgba(10,22,34,.55);backdrop-filter:blur(6px);border:1px solid var(--line);border-radius:999px;padding:7px 14px;font-size:.82rem;font-weight:700;color:var(--txt)}
.hs-dots{position:absolute;bottom:26px;inset-inline-start:50%;transform:translateX(50%);z-index:4;display:flex;gap:10px;transform:translateX(50%)}
[dir="ltr"] .hs-dots{inset-inline-start:50%;transform:translateX(-50%)}
.hs-dot{width:26px;height:5px;border-radius:99px;border:0;background:rgba(255,255,255,.35);cursor:pointer;transition:.3s;padding:0}
/* v2.9.4 — BNI-style video hero */
.hero-video{position:relative;height:100svh;min-height:620px;overflow:hidden;display:flex;align-items:flex-end}
.hero-video video{position:absolute;top:0;left:0;width:100%;height:100%;object-fit:cover;z-index:0}
.hero-video .hv-shade{position:absolute;top:0;right:0;bottom:0;left:0;z-index:1;background:linear-gradient(to top,rgba(4,10,18,.96) 0%,rgba(4,10,18,.78) 38%,rgba(7,11,20,.58) 68%,rgba(7,11,20,.46) 100%)}
.hs-dot.active{background:var(--accText);width:44px}
.hs-arrow{position:absolute;top:50%;transform:translateY(-50%);z-index:4;width:46px;height:46px;border-radius:50%;border:1px solid var(--line);background:rgba(10,22,34,.45);backdrop-filter:blur(6px);color:#fff;font-size:1.15rem;cursor:pointer;display:grid;place-items:center;transition:.2s}
.hs-arrow:hover{background:var(--accText);color:#04121C;border-color:transparent}
.hs-prev{inset-inline-start:18px}.hs-next{inset-inline-end:18px}
@media(max-width:640px){.hs-arrow{display:none}.hero-slider{min-height:540px}}
.photo-strip{display:grid;grid-template-columns:repeat(4,1fr);gap:14px;margin-top:30px}
.photo-strip figure{position:relative;border-radius:18px;overflow:hidden;aspect-ratio:4/3;border:1px solid var(--line)}
.photo-strip img{width:100%;height:100%;object-fit:cover;transition:.5s}
.photo-strip figure:hover img{transform:scale(1.06)}
.photo-strip figcaption{position:absolute;inset-inline:0;bottom:0;padding:26px 14px 12px;font-size:.85rem;font-weight:800;color:#fff;background:linear-gradient(transparent,rgba(4,12,20,.9))}
@media(max-width:820px){.photo-strip{grid-template-columns:1fr 1fr}}
.art-hero{position:relative;height:54vh;min-height:360px;background-size:cover;background-position:center;display:flex;align-items:flex-end}
.art-hero::before{content:"";position:absolute;inset:0;background:linear-gradient(to top,rgba(4,10,18,.94) 0%,rgba(4,10,18,.62) 45%,rgba(7,11,20,.38) 100%);z-index:1}
.art-hero .container{position:relative;z-index:2;padding-bottom:34px}
.art-hero h1{font-size:clamp(1.5rem,4vw,2.6rem);text-shadow:0 2px 20px rgba(0,0,0,.5)}
.art-chip{display:inline-flex;align-items:center;background:var(--grad);color:#04121C;border-radius:999px;padding:6px 14px;font-size:.8rem;font-weight:800}
.art-chip-soft{background:rgba(10,22,34,.55);backdrop-filter:blur(6px);border:1px solid var(--line);color:var(--txt)}
.art-wrap{max-width:860px;margin:0 auto}
.art-wrap p{font-size:1.02rem;line-height:2.05;color:var(--txt);opacity:.92;text-align:justify}
.art-h2{margin:46px 0 18px;padding-inline-start:16px;border-inline-start:4px solid var(--accText);font-size:1.35rem}
.art-tldr{border:1px solid var(--line);border-inline-start:4px solid var(--accText);border-radius:16px;background:var(--surface);padding:22px 26px;margin:28px 0}
.art-tldr h3{font-size:1.05rem;margin-bottom:12px}
.art-tldr li{color:var(--muted);font-size:.95rem;line-height:1.9;margin-bottom:9px}
.art-fig{margin:26px 0}
.art-fig img{width:100%;border-radius:16px;border:1px solid var(--line)}
.art-fig figcaption{color:var(--dim);font-size:.85rem;margin-top:10px;text-align:center}
.art-chart{width:100%;border:1px solid var(--line);border-radius:16px;background:var(--surface);padding:14px}
/* v2.21.0 — chart text is theme-adaptive: any SVG text without an explicit fill follows --txt */
.art-chart text:not([fill]){fill:var(--txt)}
.art-info-grid{display:grid;grid-template-columns:repeat(3,1fr);gap:14px;margin:26px 0}
.art-info{border:1px solid var(--line);border-radius:16px;background:var(--surface);padding:18px 16px;text-align:center}
.art-info b{display:block;font-size:1.9rem;font-weight:900;background:var(--grad);-webkit-background-clip:text;background-clip:text;color:transparent}
.art-info span{color:var(--muted);font-size:.82rem;line-height:1.7;display:block;margin-top:6px}
@media(max-width:680px){.art-info-grid{grid-template-columns:1fr 1fr}}
.art-quote{border:1px solid var(--line);border-radius:16px;background:var(--surface);padding:26px 30px;margin:30px 0;position:relative}
.art-quote p{font-size:1.15rem !important;font-weight:700;text-align:start !important;opacity:1 !important}
.art-quote span{color:var(--accText);font-size:.9rem;font-weight:700}
.art-ol{margin:16px 0 16px 0;padding-inline-start:24px}
.art-ol li{color:var(--txt);opacity:.92;font-size:1rem;line-height:2;margin-bottom:12px}
.art-table{border:1px solid var(--line);border-radius:16px;background:var(--surface);padding:22px 24px;margin:26px 0}
.art-table h3{font-size:1.05rem;margin-bottom:14px}
.table-scroll{overflow-x:auto}
.art-table table{width:100%;border-collapse:collapse;font-size:.92rem}
.art-table th,.art-table td{padding:9px 12px;border-bottom:1px solid var(--line);text-align:center;white-space:nowrap}
.art-table th{color:var(--accText);font-weight:800}
.art-note{color:var(--dim) !important;font-size:.82rem !important;margin-top:12px}
.art-src li{color:var(--muted);font-size:.9rem;line-height:1.9;margin-bottom:8px}
.art-pager{display:grid;grid-template-columns:1fr 1fr;gap:14px;margin:40px 0 10px}
.art-pg{border:1px solid var(--line);border-radius:16px;background:var(--surface);padding:18px 20px;transition:.2s}
.art-pg:hover{border-color:var(--accText);transform:translateY(-2px)}
.art-pg span{color:var(--dim);font-size:.8rem;display:block;margin-bottom:6px}
.art-pg b{color:var(--txt);font-size:.95rem;line-height:1.7}
.art-pg-home{display:grid;place-items:center;text-align:center;border-style:dashed}
@media(max-width:680px){.art-pager{grid-template-columns:1fr}}
/* ---- v2.5: full-screen heroes, TOC, FAQ, tags, rating, author, share, related, KB cards ---- */
html{scroll-behavior:smooth;scroll-padding-top:92px}
#readProgress{position:fixed;top:0;left:0;height:3px;width:0;background:var(--grad);z-index:60;transition:width .1s}
.art-hero-full{height:100svh;min-height:560px}
.art-hero-full h1{font-size:clamp(1.6rem,4.4vw,3rem)}
.art-scroll-hint{position:absolute;bottom:20px;left:26px;width:30px;height:48px;border:2px solid rgba(255,255,255,.5);border-radius:99px;z-index:3;display:flex;justify-content:center;padding-top:8px}
@media(max-width:760px){.art-scroll-hint{display:none}}
.art-scroll-hint span{width:4px;height:10px;border-radius:99px;background:var(--accText);animation:scrollhint 1.8s infinite}
@keyframes scrollhint{0%{transform:translateY(0);opacity:1}70%{transform:translateY(16px);opacity:0}100%{opacity:0}}
.art-toc{border:1px solid var(--line);border-radius:16px;background:var(--surface);padding:22px 26px;margin:30px 0}
.art-toc h3{font-size:1rem;margin-bottom:12px}
.art-toc ol{columns:2;column-gap:26px;font-size:.93rem}
.art-toc li{margin-bottom:8px;list-style:persian}
.art-toc a{color:var(--muted)} .art-toc a:hover{color:var(--accText)}
@media(max-width:640px){.art-toc ol{columns:1}}
.art-faq{border:1px solid var(--line);border-radius:14px;background:var(--surface);margin-bottom:12px;overflow:hidden}
.art-faq summary{cursor:pointer;padding:15px 20px;font-weight:800;font-size:.97rem;list-style:none;position:relative;padding-inline-end:44px}
.art-faq summary::-webkit-details-marker{display:none}
.art-faq summary:after{content:'+';position:absolute;inset-inline-end:18px;top:50%;transform:translateY(-50%);color:var(--accText);font-size:1.4rem;font-weight:900}
.art-faq[open] summary:after{content:'−'}
.art-faq-a{padding:0 20px 16px;color:var(--muted);font-size:.92rem;line-height:1.95}
.art-tags-wrap h3{font-size:.95rem;margin:34px 0 12px}
.art-tags{display:flex;gap:8px;flex-wrap:wrap}
.art-tag{display:inline-block;border:1px solid var(--line);border-radius:999px;padding:5px 14px;font-size:.82rem;font-weight:700;color:var(--muted);background:var(--surface);transition:.2s}
.art-tag:hover{color:var(--accText);border-color:var(--accText)}
.art-rate{border:1px solid var(--line);border-radius:16px;background:var(--surface);padding:22px 26px;margin:34px 0;text-align:center}
.art-rate h3{font-size:1.02rem;margin-bottom:8px}
.rt-editorial{color:var(--muted);font-size:.88rem;margin-bottom:10px}
.rt-editorial b{color:var(--accText);font-size:1.1rem}
.rt-stars{display:flex;justify-content:center;gap:6px;margin-bottom:8px;direction:ltr}
.rt-star{background:none;border:0;font-size:1.9rem;color:var(--line2);cursor:pointer;transition:.15s;padding:0 2px;line-height:1}
.rt-star.lit,.rt-star:hover{color:#F8B84F;transform:scale(1.12)}
.rt-msg{color:var(--dim);font-size:.82rem}
.rt-msg.ok{color:var(--accText);font-weight:700}
.art-author{display:flex;gap:16px;align-items:center;border:1px solid var(--line);border-radius:16px;background:var(--surface);padding:18px 22px;margin:30px 0}
.art-author img{border-radius:14px;flex:0 0 auto}
.art-author h3{font-size:1rem;margin-bottom:6px}
.art-author p{color:var(--muted) !important;font-size:.88rem !important;text-align:start !important;margin:0}
.art-share{display:flex;gap:10px;align-items:center;flex-wrap:wrap;margin:26px 0}
.art-share>span{color:var(--dim);font-size:.88rem;font-weight:700;margin-inline-end:4px}
.sh-btn{width:42px;height:42px;border-radius:50%;border:1px solid var(--line);background:var(--surface);color:var(--txt);display:grid;place-items:center;font-weight:800;text-decoration:none;transition:.2s;font-size:.95rem}
.sh-btn:hover{background:var(--accText);color:#04121C;border-color:transparent;transform:translateY(-2px)}
.rel-grid{display:grid;grid-template-columns:repeat(3,1fr);gap:14px}
.rel-card{border:1px solid var(--line);border-radius:16px;overflow:hidden;background:var(--surface);transition:.2s}
.rel-card:hover{transform:translateY(-3px);border-color:var(--accText)}
.rel-card img{width:100%;height:130px;object-fit:cover;display:block}
.rel-in{padding:14px 16px;display:flex;flex-direction:column;gap:6px}
.rel-in b{font-size:.9rem;line-height:1.7}
.rel-in span{color:var(--dim);font-size:.78rem}
.rel-in i{color:var(--accText);font-style:normal;font-weight:800;font-size:.8rem;margin-top:auto}
@media(max-width:820px){.rel-grid{grid-template-columns:1fr 1fr}}
@media(max-width:560px){.rel-grid{grid-template-columns:1fr}}
/* knowledge hub cards */
.kb-filter{display:flex;gap:8px;flex-wrap:wrap;margin-top:20px}
.kb-tf{border:1px solid var(--line);border-radius:999px;background:var(--surface);color:var(--muted);padding:7px 16px;font-size:.84rem;font-weight:700;cursor:pointer;transition:.2s;font-family:inherit}
.kb-tf:hover{color:var(--accText)} .kb-tf.on{background:var(--accText);color:#04121C;border-color:transparent}
.kb-cadence{color:var(--accText);font-size:.9rem;font-weight:800;margin-top:14px}
.kb-grid{display:grid;grid-template-columns:1fr 1fr;gap:20px;margin-top:8px}
@media(max-width:760px){.kb-grid{grid-template-columns:1fr}}
.kb-card{display:flex;flex-direction:column;border:1px solid var(--line);border-radius:20px;overflow:hidden;background:var(--surface);text-decoration:none;transition:.25s}
.kb-card:hover{transform:translateY(-4px);border-color:var(--accText)}
.kb-card-img{width:100%;aspect-ratio:16/9;overflow:hidden;background:#0A1622}
.kb-card-img img{width:100%;height:100%;object-fit:cover;display:block;transition:.5s}
.kb-card:hover .kb-card-img img{transform:scale(1.05)}
.kb-card-body{padding:18px 20px 20px;display:flex;flex-direction:column;gap:10px}
.kb-card-chips{display:flex;gap:8px;flex-wrap:wrap}
.kb-card h3{font-size:1.08rem;line-height:1.8}
.kb-card p{color:var(--muted) !important;font-size:.9rem !important;line-height:1.9 !important;text-align:start !important;margin:0}
.kb-card-tags{display:flex;gap:6px;flex-wrap:wrap}
.kb-card-meta{display:flex;justify-content:space-between;align-items:center;gap:10px;margin-top:auto;padding-top:8px}
.kb-rate{color:#C98A1B;font-size:.82rem;font-weight:700}
[data-theme="light"] .kb-rate{color:#A97612}
.kb-more{color:var(--accText);font-weight:800;font-size:.85rem}
.kb-card-soon{border-style:dashed;opacity:.96}
.kb-soon-badge{position:absolute;top:14px;inset-inline-start:14px;background:rgba(7,11,20,.85);border:1px solid var(--line);color:var(--accText);font-weight:800;font-size:.82rem;border-radius:999px;padding:6px 14px;backdrop-filter:blur(6px)}
.kb-card-img{position:relative}
.kb-publish-line{display:flex;align-items:center;gap:8px;background:rgba(79,168,248,.09);border:1px solid rgba(79,168,248,.35);color:var(--accText);font-weight:800;font-size:.9rem;border-radius:12px;padding:9px 14px}
.foot-bottom{display:flex;gap:14px;flex-wrap:wrap;justify-content:space-between;border-top:1px solid var(--line);padding-top:22px;color:var(--dim);font-size:.82rem}
.foot-bottom .col{display:flex;flex-direction:column;gap:8px}
/* ---------- misc ---------- */
.reveal{opacity:0;transform:translateY(22px);transition:.7s cubic-bezier(.2,.7,.3,1)}
.reveal.on{opacity:1;transform:none}
.page-head{padding:clamp(48px,8vw,90px) 0 clamp(28px,5vw,50px);text-align:center;position:relative;overflow:hidden}
.page-head::before{content:"";position:absolute;inset:0;background:radial-gradient(500px 240px at 50% 0%,rgba(133,206,209,.1),transparent 65%);pointer-events:none}
/* v2.7: full-screen image hero for every dedicated page */
.page-head.hero-full{height:100svh;min-height:560px;display:flex;align-items:flex-end;justify-content:center;background-size:cover;background-position:center;padding:0}
.page-head.hero-full::before{background:linear-gradient(to top,rgba(7,11,20,.96) 0%,rgba(7,11,20,.78) 40%,rgba(7,11,20,.55) 70%,rgba(7,11,20,.45) 100%)}
.page-head.hero-full::after{content:"";position:absolute;inset:0;background:linear-gradient(to top,rgba(7,11,20,.6),transparent 45%);pointer-events:none}
.page-head.hero-full .container{position:relative;z-index:2;padding-bottom:clamp(40px,7vw,72px)}
.page-head.hero-full h1{font-size:clamp(1.7rem,4.6vw,3rem);text-shadow:0 2px 24px rgba(0,0,0,.6)}
.page-head.hero-full .hero-sub,.page-head.hero-full .kicker{text-shadow:0 1px 14px rgba(0,0,0,.6)}
.tag{display:inline-block;font-size:.78rem;font-weight:700;padding:5px 14px;border-radius:100px;background:var(--surface2);border:1px solid var(--line);color:var(--muted);margin:4px}
.timeline{position:relative;padding-inline-start:26px}
.timeline::before{content:"";position:absolute;inset-inline-start:7px;top:6px;bottom:6px;width:2px;background:var(--grad)}
.tl-item{position:relative;padding:0 0 26px 0}
.tl-item::before{content:"";position:absolute;inset-inline-start:-26px;top:8px;width:16px;height:16px;border-radius:50%;background:var(--bg);border:3px solid var(--acc)}
.tl-item h3{font-size:1.02rem;margin-bottom:6px}
.tl-item p{color:var(--muted);font-size:.92rem}
.price{position:relative;background:var(--surface);border:1px solid var(--line);border-radius:20px;padding:30px 26px;transition:transform .25s,box-shadow .25s,border-color .25s;display:flex;flex-direction:column}
.price:hover{transform:translateY(-6px);border-color:#85ced1;box-shadow:0 18px 44px rgba(0,0,0,.45)}
.price.featured{border:1.5px solid transparent;background:linear-gradient(170deg,rgba(133,206,209,.14),rgba(133,206,209,0) 42%) padding-box,var(--surface) padding-box,linear-gradient(160deg,#4FA8F8,#85ced1) border-box}
.price.featured .per{color:#9FB2CC}
.price.featured li{color:#C7D3E2}
.price .pbadge{position:absolute;top:-13px;inset-inline-start:50%;transform:translateX(50%);background:var(--grad);color:#04121C;font-size:.75rem;font-weight:800;padding:4px 16px;border-radius:100px;white-space:nowrap}
html[dir="ltr"] .price .pbadge{transform:translateX(-50%)}
.price h3{font-size:1.15rem;font-weight:900;margin-bottom:4px;white-space:nowrap}
.price .amount{font-size:1.45rem;font-weight:900;margin:10px 0 2px;white-space:nowrap}
.price .amount small{font-size:.78rem;font-weight:700;color:var(--muted)}
.price .per{color:var(--dim);font-size:.8rem;margin-bottom:16px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.price ul{list-style:none;margin-bottom:20px}
.price li{display:flex;gap:9px;align-items:flex-start;padding:8px 0;color:var(--muted);font-size:.9rem;border-bottom:1px dashed var(--line);line-height:1.8}
.price li::before{content:"\2714";color:#2DD4A8;font-size:.8rem;font-weight:900;flex:none;margin-top:2px}
.price .btn{margin-top:auto}
.price li:last-child{border-bottom:none}
.price li::before{content:"✓ ";color:var(--accText);font-weight:900}
.contact-card{display:flex;gap:16px;align-items:center;background:var(--surface);border:1px solid var(--line);border-radius:16px;padding:20px 24px;transition:.2s}
.contact-card:hover{border-color:rgba(133,206,209,.4);transform:translateY(-3px)}
.contact-card .ic{font-size:1.7rem}
.contact-card b{display:block;margin-bottom:3px}
.contact-card span{color:var(--muted);font-size:.88rem;direction:ltr;unicode-bidi:embed}
@media(max-width:960px){.nav-links{display:none;position:absolute;top:100%;inset-inline:0;background:var(--bg2);border-bottom:1px solid var(--line);flex-direction:column;padding:14px 20px;gap:6px}}
/* ---- why page: synergy formula + quiz + faq ---- */
.syn-grid{display:flex;align-items:center;justify-content:center;gap:14px;flex-wrap:wrap;margin-top:34px}
.syn-node{background:var(--surface);border:1px solid var(--line);border-radius:18px;padding:22px 28px;display:grid;place-items:center;gap:8px;font-size:2rem;min-width:130px}
.syn-node span{font-size:.85rem;color:var(--muted);font-weight:600}
.syn-out{border-color:rgba(133,206,209,.5);box-shadow:0 8px 30px rgba(133,206,209,.15)}
.syn-op{font-size:1.8rem;font-weight:900;color:var(--accText)}
.quiz{background:var(--surface);border:1px solid var(--line);border-radius:18px;max-width:680px;margin:30px auto 0;padding:26px;text-align:start;display:grid;gap:12px}
.syn-line{display:flex;align-items:center;justify-content:center;gap:clamp(10px,2vw,18px);flex-wrap:wrap;margin-top:32px;font-size:clamp(1.15rem,2.6vw,1.7rem);font-weight:900;line-height:1.7}
.syn-line b{color:var(--txt)}
.syn-op{background:var(--grad);-webkit-background-clip:text;background-clip:text;-webkit-text-fill-color:transparent;color:transparent;font-size:1.6em;font-weight:900;line-height:1}
.quiz label{display:flex;align-items:flex-start;gap:12px;color:var(--txt);font-weight:800;font-size:1rem;cursor:pointer;line-height:1.8;background:var(--surface2);border:1px solid var(--line);border-radius:12px;padding:13px 16px;margin-bottom:10px;transition:.2s}
.quiz label:hover{border-color:#85ced1}
.quiz input{appearance:none;-webkit-appearance:none;width:22px;height:22px;border:2px solid var(--line);border-radius:7px;flex:none;margin-top:5px;display:grid;place-items:center;transition:.15s;background:var(--surface);cursor:pointer}.quiz input:checked{background:linear-gradient(135deg,#4FA8F8,#85ced1);border-color:transparent}.quiz input:checked::after{content:"✓ ";color:#fff;font-size:15px;font-weight:900;line-height:1}.quiz label:has(input:checked){border-color:#85ced1;background:color-mix(in srgb,#85ced1 8%,var(--surface2))}.quiz-act{display:flex;flex-direction:column;align-items:center;gap:10px;margin-top:4px}
.quiz-hint{background:color-mix(in srgb,#4FA8F8 10%,var(--surface2));border:1px solid color-mix(in srgb,#4FA8F8 35%,var(--line));border-radius:12px;padding:11px 16px;font-size:.85rem;font-weight:700;color:var(--muted);line-height:1.9;margin-bottom:16px}
.faq details{background:var(--surface);border:1px solid var(--line);border-radius:14px;margin-bottom:10px;overflow:hidden}
.faq summary{padding:14px 18px;cursor:pointer;font-weight:700;font-size:.95rem;list-style:none}
.faq summary::before{content:"▾";color:var(--accText);margin-inline-end:10px}
.faq details[open] summary{color:var(--accText)}
.faq details p{padding:0 18px 16px;color:var(--muted);font-size:.9rem;text-align:justify}
@media(max-width:960px){.syn-grid{gap:8px}.syn-node{min-width:100px;padding:16px 18px}}
@media(max-width:960px){.nav-links.open{display:flex}
.burger{display:block}
.nav-cta .btn{display:none}}
/* ---- v2.14.0: partner program + brand store + media (roadmap phase 5) ---- */
.cart-row{display:flex;align-items:center;justify-content:space-between;gap:12px;padding:11px 0;border-bottom:1px dashed var(--line);flex-wrap:wrap}
.cart-row:last-child{border-bottom:none}
.cart-row p{margin:0}
.qty{display:flex;align-items:center;gap:10px}
.qty b{min-width:28px;text-align:center;color:var(--text)}
/* ---- v2.13.0: pilot event calendar + 4-level academy (roadmap phase 4) ---- */
.ev-cap{height:8px;border-radius:6px;background:var(--bg);border:1px solid var(--line);overflow:hidden;margin:10px 0 4px}
.ev-cap-bar{height:100%;background:var(--grad);transition:width .4s}
.reg-panel{margin-top:12px;border-top:1px dashed var(--line);padding-top:12px}
.my-reg{display:flex;align-items:center;justify-content:space-between;gap:12px;padding:12px 0;border-bottom:1px dashed var(--line);flex-wrap:wrap}
.my-reg:last-child{border-bottom:none}
.my-reg p{margin:0}
.lv-num{font-size:1.6rem}
.lv-card .les{margin:0 0 14px;padding-inline-start:20px;color:var(--muted);font-size:.85rem}
.lv-card .les li{margin:6px 0}
.ac-chips{display:flex;gap:8px;flex-wrap:wrap;margin-top:12px}
.badge-chip{display:inline-flex;align-items:center;gap:4px;border:1px dashed var(--line);border-radius:20px;padding:5px 12px;font-size:.8rem;color:var(--dim)}
.badge-chip.on{border-style:solid;border-color:var(--accText);color:var(--accText);background:var(--accBg);font-weight:700}
.quiz{margin-top:12px;border-top:1px dashed var(--line);padding-top:12px}
.quiz .qq{font-weight:700;margin:12px 0 6px;color:var(--text)}
.qo{display:grid;gap:6px}
.qo label{display:flex;align-items:center;gap:8px;background:var(--bg);border:1px solid var(--line);border-radius:10px;padding:8px 12px;font-size:.85rem;cursor:pointer}
.qo input{accent-color:var(--acc)}
.qres{margin-top:10px;font-size:.85rem;font-weight:700}
/* ---- v2.12.0: referral engine + president dashboard (roadmap phase 3) ---- */
.pipe{display:flex;flex-wrap:wrap;gap:6px;margin:10px 0 4px}
.pd{display:inline-flex;align-items:center;gap:5px;font-size:.72rem;color:var(--dim);background:var(--bg);border:1px solid var(--line);border-radius:20px;padding:3px 10px}
.pd i{width:8px;height:8px;border-radius:50%;background:var(--line);display:inline-block}
.pd.done{color:var(--accText);border-color:var(--accText)}
.pd.done i{background:var(--accText)}
.pd.active{color:var(--text);border-color:var(--acc);background:var(--accBg)}
.pd.active i{background:var(--acc);box-shadow:0 0 8px var(--acc)}
.own-in{background:var(--bg);color:var(--text);border:1px solid var(--line);border-radius:10px;padding:7px 10px;font:inherit;flex:1;min-width:120px}
.btn-sm{padding:8px 14px;font-size:.82rem}
.urg-row{display:flex;gap:10px;flex-wrap:wrap}
.urg{display:inline-flex;align-items:center;gap:6px;border:1px solid var(--line);border-radius:20px;padding:6px 14px;font-size:.85rem;cursor:pointer;background:var(--bg)}
.urg input{accent-color:var(--acc)}
.u-now{border-color:#ff8a80;color:#ff8a80}
.u-week{border-color:#ffd54f;color:#ffd54f}
.u-later{border-color:#69f0ae;color:#69f0ae}
.kpi-row{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:14px}
.kpi{text-align:center;padding:22px 14px}
.kpi .ic{display:block;font-size:1.6rem;margin-bottom:8px}
.kpi-n{display:block;font-size:1.9rem;font-weight:900;color:var(--accText);margin:0 0 6px;line-height:1.35}
.light-item{display:flex;gap:12px;align-items:flex-start;padding:12px 0;border-bottom:1px dashed var(--line)}
.light-item:last-child{border-bottom:none}
.light-item .lg{font-size:1.2rem;line-height:1.2}
.light-item p{margin:0;color:var(--muted);font-size:.9rem}
.att-row{display:flex;align-items:center;gap:10px;padding:10px 0;border-bottom:1px solid var(--line);flex-wrap:wrap}
.att-row b{min-width:140px}
.att-weeks{display:flex;gap:6px;flex:1;flex-wrap:wrap}
.wk-btn{width:34px;height:30px;border-radius:8px;border:1px solid var(--line);background:var(--bg);color:var(--dim);cursor:pointer;font:inherit;font-size:.8rem}
.wk-btn.on{background:var(--acc);border-color:var(--acc);color:#04121C;font-weight:800}
.att-rate{color:var(--accText);font-size:.8rem;font-weight:700}
.report-sheet{background:#fff;color:#111;border-radius:var(--radius);padding:36px}
.report-sheet h2{color:#0a2540;margin:0 0 4px}
.report-sheet h3{color:#0a2540;margin:20px 0 8px;font-size:1rem}
.report-sheet p{color:#333;margin:2px 0}
.report-sheet .rep-meta{font-size:.8rem;color:#666!important}
.rep-table{width:100%;border-collapse:collapse;margin-top:16px;background:var(--surface)!important}
.rep-table td{background:var(--surface)!important;color:var(--txt)!important}
.rep-table th,.rep-table td{border:1px solid var(--line2)!important;padding:8px 10px;font-size:.85rem;color:var(--txt)!important}
.rep-table th{background:var(--surface2);color:var(--txt)!important}
@media print{.rep-table,.rep-table td{background:#fff!important;color:#111!important}.rep-table th{background:#f1f5f9;color:#0a2540!important}.rep-table th,.rep-table td{border:1px solid #cbd5e1!important}}
.report-sheet ul{margin:8px 0 0;padding-inline-start:20px}
.report-sheet li{color:#333;font-size:.85rem;margin:4px 0}
.report-sheet .rep-foot{margin-top:18px;font-size:.75rem;color:#666!important;border-top:1px solid #e2e8f0;padding-top:10px}
@media print{body{background:#fff!important}nav,footer,.page-head,.no-print{display:none!important}main{padding:0!important}.report-sheet{border-radius:0;padding:10px}}
.rep-wrap{overflow-x:auto}
/* ---- v2.11.0: member portal + directory (roadmap phase 2) ---- */
.visit-form textarea{width:100%;background:var(--bg);color:var(--text);border:1px solid var(--line);border-radius:10px;padding:11px 13px;font:inherit;margin:4px 0 12px;resize:vertical;font-family:inherit}
.visit-form label{margin-top:6px}
.finder-bar input{background:var(--bg);color:var(--text);border:1px solid var(--line);border-radius:10px;padding:10px 12px;font:inherit}
.mem-card .ch-top h3{font-size:1.02rem}
/* ---- v2.10.0: chapter finder, Iran map, visit form (roadmap phase 1) ---- */
.finder-bar{display:grid;grid-template-columns:repeat(auto-fit,minmax(170px,1fr));gap:14px;align-items:end;background:var(--card);border:1px solid var(--line);border-radius:16px;padding:18px;margin:18px 0}
.fb-field{display:flex;flex-direction:column;gap:6px}
.fb-field label{font-size:.8rem;color:var(--dim)}
.fb-field select{background:var(--bg);color:var(--text);border:1px solid var(--line);border-radius:10px;padding:10px 12px;font:inherit}
.fb-check{display:flex;gap:8px;align-items:center;font-size:.85rem;color:var(--muted);grid-column:1/-1}
.fb-check input{accent-color:var(--accText);width:16px;height:16px}
.ch-card{background:var(--card);border:1px solid var(--line);border-radius:16px;padding:20px 22px;display:flex;flex-direction:column;gap:8px}
.ch-top{display:flex;justify-content:space-between;align-items:center;gap:10px}
.ch-top h3{margin:0}
.ch-chip{font-size:.72rem;color:var(--accText);border:1px solid var(--accText);border-radius:99px;padding:3px 10px;white-space:nowrap}
.ch-meta{color:var(--muted);font-size:.9rem;margin:0}
.ch-seats{background:var(--bg);border:1px dashed var(--line);border-radius:12px;padding:10px 14px;font-size:.85rem}
.ch-seats b{color:var(--text)}
.ch-forming{font-size:.72rem;color:var(--dim)}
.ch-actions{display:flex;gap:10px;flex-wrap:wrap;margin-top:auto}
.map-wrap{display:grid;grid-template-columns:1fr auto;gap:18px;align-items:center;background:var(--card);border:1px solid var(--line);border-radius:18px;padding:24px}
@media (max-width:760px){.map-wrap{grid-template-columns:1fr}}
.map-legend{display:flex;flex-direction:column;gap:12px;font-size:.85rem;color:var(--muted)}
.map-legend i{display:inline-block;width:14px;height:14px;border-radius:4px;margin-inline-end:8px;vertical-align:-2px}
.map-wrap .pin circle{transition:.25s}
.map-wrap .pin:hover circle,.map-wrap .pin:focus circle{filter:brightness(1.3)}
.map-wrap .pin:hover text{fill:var(--accText)}
.visit-form{background:var(--card);border:1px solid var(--line);border-radius:16px;padding:22px;margin-top:16px}
.visit-form label{display:block;font-size:.8rem;color:var(--dim);margin-bottom:6px}
.visit-form input,.visit-form select{width:100%;background:var(--bg);color:var(--text);border:1px solid var(--line);border-radius:10px;padding:11px 13px;font:inherit}
.vf-row{display:grid;grid-template-columns:1fr 1fr;gap:14px;margin-bottom:12px}
@media (max-width:640px){.vf-row{grid-template-columns:1fr}}
.step-n{font-size:1.3rem;color:var(--accText);font-weight:800}
/* ---- v2.9: Business Model Canvas — classic Osterwalder poster board ---- */
.bmc-poster{background:var(--surface);border:2px solid var(--bmc-edge,var(--line));border-radius:20px;padding:clamp(14px,2.5vw,26px);margin:34px 0 10px;box-shadow:0 24px 70px rgba(0,0,0,.28)}
[data-theme="light"] .bmc-poster{box-shadow:0 24px 70px rgba(30,42,60,.12)}
.bmc-band{display:flex;align-items:center;justify-content:space-between;gap:18px;flex-wrap:wrap;padding:4px 6px 18px}
.bmc-band h2{font-size:clamp(1.3rem,3.2vw,1.9rem);font-weight:900;letter-spacing:-.01em;margin:0}
.bmc-meta{display:flex;gap:10px;flex-wrap:wrap}
.bmc-meta div{background:var(--bg2,#0d1420);border:1px solid var(--line);border-radius:10px;padding:8px 14px;min-width:120px}
.bmc-meta span{display:block;font-size:.68rem;font-weight:700;color:var(--muted);letter-spacing:.04em}
.bmc-meta b{font-size:.82rem}
.bmc-canvas{display:grid;grid-template-columns:repeat(10,1fr);gap:10px}
.bmc-b{background:var(--bmc-bg,var(--bg2,#0d1420));border:1.6px solid var(--line);border-radius:14px;padding:16px 15px;position:relative;overflow:hidden;transition:.25s cubic-bezier(.2,.7,.3,1)}
.bmc-b:hover{transform:translateY(-4px);box-shadow:0 16px 40px rgba(0,0,0,.30);border-color:var(--bc,#85ced1)}
.bmc-b::before{content:"";position:absolute;inset:0 0 auto 0;height:4px;background:var(--bc,#85ced1)}
.bmc-top{display:flex;align-items:center;gap:10px}
.bmc-ic{width:38px;height:38px;border-radius:11px;display:flex;align-items:center;justify-content:center;background:color-mix(in srgb,var(--bc,#85ced1) 16%,transparent);color:var(--bc,#85ced1);flex:none}
.bmc-top b{font-size:.95rem;line-height:1.35}
.bmc-n{margin-inline-start:auto;font-size:1.5rem;font-weight:900;opacity:.14;line-height:1}
.bmc-q{font-size:.74rem;font-weight:600;color:var(--muted);line-height:1.75;margin:10px 0 8px;padding-bottom:8px;border-bottom:1px dashed var(--line)}
.bmc-b ul{list-style:none;padding:0;margin:0}
.bmc-b li{padding:6px 0;font-size:.85rem;color:var(--muted);line-height:1.7;border-bottom:1px dashed var(--line);display:flex;gap:8px}
.bmc-b li:last-child{border-bottom:0}
.bmc-b li::before{content:"";width:7px;height:7px;border-radius:2px;background:var(--bc,#85ced1);flex:none;margin-top:9px;transform:rotate(45deg)}
.bmc-b b,.bmc-vp li{color:var(--txt)}
.bmc-kp{--bc:#85ced1;grid-column:1/3;grid-row:1/3}
.bmc-ka{--bc:#4FA8F8;grid-column:3/5;grid-row:1}
.bmc-kr{--bc:#E58BA6;grid-column:3/5;grid-row:2}
.bmc-vp{--bc:#2DD4A8;grid-column:5/7;grid-row:1/3;background:linear-gradient(160deg,color-mix(in srgb,#2DD4A8 10%,var(--bmc-bg,var(--bg2,#0d1420))),var(--bmc-bg,var(--bg2,#0d1420)))}
.bmc-cr{--bc:#8B7CF8;grid-column:7/9;grid-row:1}
.bmc-ch{--bc:#6FD3E0;grid-column:7/9;grid-row:2}
.bmc-cs{--bc:#F6B352;grid-column:9/11;grid-row:1/3}
.bmc-cost{--bc:#E5626E;grid-column:1/6;grid-row:3}
.bmc-rev{--bc:#43D9A3;grid-column:6/11;grid-row:3;background:linear-gradient(160deg,color-mix(in srgb,#43D9A3 9%,var(--bmc-bg,var(--bg2,#0d1420))),var(--bmc-bg,var(--bg2,#0d1420)))}
.bmc-legend{display:flex;gap:8px 22px;flex-wrap:wrap;margin:16px 2px 8px;font-size:.82rem;color:var(--muted)}
.bmc-legend .lg{display:inline-block;width:12px;height:12px;border-radius:3px;margin-inline-end:6px;vertical-align:-1px}
.lg-l{background:#85ced1}.lg-c{background:#2DD4A8}.lg-r{background:#F6B352}.lg-b{background:linear-gradient(90deg,#E5626E 50%,#43D9A3 50%)}
@media(max-width:960px){
.bmc-canvas{grid-template-columns:1fr 1fr}
.bmc-b{grid-column:auto!important;grid-row:auto!important}
.bmc-ka,.bmc-kr,.bmc-cr,.bmc-ch{grid-column:span 1}
}
@media(max-width:640px){
.bmc-canvas{grid-template-columns:1fr}
.bmc-b{grid-column:1!important}
.bmc-meta div{min-width:calc(50% - 5px)}
}
[data-theme="light"] .hero .btn-ghost,[data-theme="light"] .hs-content .btn-ghost,[data-theme="light"] .page-head.hero-full .btn-ghost{color:#fff;border-color:rgba(255,255,255,.55);background:rgba(7,11,20,.35)}
[data-theme="light"] .hero .hs-tag,[data-theme="light"] .hs-content .hs-tag,[data-theme="light"] .hs-content .hs-badges span,[data-theme="light"] .hs-content .chip{color:rgba(255,255,255,.94);border-color:rgba(255,255,255,.45);background:rgba(7,11,20,.42)}
[data-theme="light"] .hero h1,[data-theme="light"] .hero .hero-sub,[data-theme="light"] .hero .kicker,
[data-theme="light"] .hs-content h1,[data-theme="light"] .hs-content .hero-sub,[data-theme="light"] .hs-content .kicker,
[data-theme="light"] .page-head.hero-full h1,[data-theme="light"] .page-head.hero-full .hero-sub,[data-theme="light"] .page-head.hero-full .kicker,
[data-theme="light"] .art-hero h1,[data-theme="light"] .art-hero .hero-sub,[data-theme="light"] .art-hero .kicker{color:#fff}
[data-theme="light"] .hero .hero-sub,[data-theme="light"] .hs-content .hero-sub,[data-theme="light"] .page-head.hero-full .hero-sub,[data-theme="light"] .art-hero .hero-sub{color:rgba(255,255,255,.85)}
/* ---- v2.9.2: who-is-it-for graphic chips ---- */
.who-list{list-style:none;display:grid;gap:9px;margin-top:12px;padding:0}
.who-item{display:flex;align-items:center;gap:11px;background:var(--surface2);border:1px solid var(--line);border-radius:12px;padding:10px 14px;font-weight:800;font-size:.9rem;color:var(--txt);line-height:1.7;transition:.2s}
.who-item:hover{transform:translateX(-3px)}
.who-ic{flex:none;width:30px;height:30px;border-radius:9px;display:flex;align-items:center;justify-content:center;font-size:.85rem;font-weight:900}
.who-yes{background:rgba(45,212,168,.14);color:#2DD4A8;border:1px solid rgba(45,212,168,.35)}
.who-no{background:rgba(229,72,77,.12);color:#E5626E;border:1px solid rgba(229,72,77,.35)}
/* ---- v2.9.1: SVG infographic watermark — colored text, no box, bottom-right ---- */
.art-fig{position:relative}
.fig-wm::after{content:"BusinessLink.ir";position:absolute;bottom:8px;right:12px;font-size:.68rem;font-weight:800;letter-spacing:.01em;color:#85ced1;opacity:.8;pointer-events:none;text-shadow:0 1px 3px rgba(0,0,0,.35)}
[data-theme="light"] .art-fig::after,[data-theme="light"] .fig-wm::after{opacity:.95}
[data-theme="light"] .fig-wm::after{color:#177E8A;text-shadow:none}
/* v2.21.0 — universal watermark wrapper for content images (dark & light safe) */
.wm{position:relative;display:block;line-height:0}
.wm::after{content:"BusinessLink.ir";position:absolute;bottom:8px;right:12px;font-size:.68rem;font-weight:800;letter-spacing:.01em;color:#85ced1;opacity:.85;pointer-events:none;text-shadow:0 1px 3px rgba(0,0,0,.45)}
[data-theme="light"] .wm::after{color:#177E8A;text-shadow:none;opacity:.95}
/* killer stats band */

.kill-grid{display:grid;grid-template-columns:repeat(4,1fr);gap:14px;margin:26px 0 10px}
@media(max-width:900px){.kill-grid{grid-template-columns:1fr 1fr}}
@media(max-width:540px){.kill-grid{grid-template-columns:1fr}}
.kill{background:var(--surface);border:1px solid var(--line);border-radius:16px;padding:22px 16px;position:relative;overflow:hidden}
.kill::before{content:"";position:absolute;inset:0 0 auto 0;height:4px;background:linear-gradient(90deg,#2DD4A8,#4FA8F8)}
.kill b{display:block;font-size:clamp(1.9rem,4.5vw,2.7rem);font-weight:900;line-height:1.1;background:linear-gradient(120deg,#2DD4A8,#85ced1);-webkit-background-clip:text;background-clip:text;color:transparent}
.kill span{display:block;margin-top:8px;font-size:.8rem;color:var(--muted);line-height:1.8}
.kill-chart{width:100%;max-width:560px;margin:8px auto 4px;color:var(--txt)}
@media(max-width:540px){.kill-chart{display:none}}
/* pitch quote block */
.pitch-quote{background:var(--surface);border:1px solid var(--line);border-inline-start:5px solid #2DD4A8;border-radius:16px;padding:26px 28px;font-size:1.02rem;line-height:2;color:var(--txt)}
/* zero-to-hundred stepper (v2.16) */
.zth-path{position:relative;margin:34px 0 8px;padding-inline-start:clamp(46px,7vw,64px)}
.zth-path::before{content:"";position:absolute;inset-inline-start:24px;top:18px;bottom:18px;width:3px;border-radius:3px;background:linear-gradient(180deg,#2DD4A8,#4FA8F8,#8B7CF8);opacity:.5}
.zth-stage{position:relative;display:flex;gap:18px;background:var(--surface);border:1px solid var(--line);border-radius:18px;padding:20px 22px;margin-bottom:18px;transition:border-color .25s,box-shadow .25s}
.zth-stage:hover{border-color:var(--acc);box-shadow:0 10px 34px rgba(45,212,168,.12)}
.zth-stage.open{border-color:var(--acc)}
.zth-stage::after{content:"";position:absolute;inset-inline-start:-49px;top:30px;width:15px;height:15px;border-radius:50%;background:var(--bg);border:4px solid #2DD4A8;box-shadow:0 0 0 4px rgba(45,212,168,.18)}
@media(max-width:640px){.zth-path{padding-inline-start:40px}.zth-stage::after{inset-inline-start:-36px;width:11px;height:11px;border-width:3px}}
.zth-num{flex:0 0 auto;width:54px;height:54px;border-radius:15px;display:grid;place-items:center;font-size:1.25rem;font-weight:900;color:#031018;background:linear-gradient(135deg,#2DD4A8,#85ced1);box-shadow:0 6px 18px rgba(45,212,168,.25)}
.zth-main{flex:1;min-width:0}
.zth-head{display:flex;flex-wrap:wrap;align-items:center;gap:10px}
.zth-head h3{margin:0;font-size:1.12rem;font-weight:800;color:var(--txt)}
.zth-chip{font-size:.7rem;font-weight:700;color:var(--acc);background:rgba(133,206,209,.12);border:1px solid rgba(133,206,209,.3);border-radius:99px;padding:3px 11px;white-space:nowrap}
.zth-main>p{margin:10px 0 0;color:var(--muted);line-height:2;font-size:.95rem;max-height:0;overflow:hidden;opacity:0;transition:max-height .4s ease,opacity .3s ease;margin-top:10px}
.zth-stage.open .zth-main>p{max-height:420px;opacity:1}
.zth-foot{display:flex;flex-wrap:wrap;gap:10px;margin-top:14px}
.zth-tool{font-size:.83rem;font-weight:700;color:var(--acc2);background:var(--surface2);border:1px solid var(--line);border-radius:10px;padding:7px 14px;text-decoration:none;transition:border-color .2s}
.zth-tool:hover{border-color:var(--acc2)}
.zth-bni{margin-top:12px;font-size:.8rem;color:var(--dim);border-inline-start:3px solid rgba(139,124,248,.5);padding-inline-start:10px;line-height:1.9}
.zth-stage.open .zth-bni{display:block}
.zth-faq{background:var(--surface);border:1px solid var(--line);border-radius:14px;padding:18px 22px;margin-bottom:12px}
.zth-faq h3{margin:0 0 8px;font-size:1rem;color:var(--txt)}
.zth-faq p{margin:0;color:var(--muted);line-height:2;font-size:.92rem}
.zth-src{font-size:.8rem;color:var(--dim);margin-top:14px}
'''

JS = '''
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
    var DM={'\u06F0':'0','\u06F1':'1','\u06F2':'2','\u06F3':'3','\u06F4':'4','\u06F5':'5','\u06F6':'6','\u06F7':'7','\u06F8':'8','\u06F9':'9','\u066B':'.','\u066C':',','\u066A':'%'};
    var w=document.createTreeWalker(document.body,NodeFilter.SHOW_TEXT,null),tn;
    while((tn=w.nextNode())){
      var pp=tn.parentElement;
      if(pp&&pp.closest&&pp.closest('script,style'))continue;
      if(tn.__orig===undefined){tn.__orig=tn.data}
      tn.data=(l==='en')?tn.__orig.replace(/[\u06F0-\u06F9\u066B\u066C\u066A]/g,function(c){return DM[c]||c}):tn.__orig;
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
    var m=location.search.match(/tag=([\\w-]+)/);if(m)filterKB(m[1]);}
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
'''

SITE_VER = "2.22.0"  # bump on every release — asset cache-busting

def head(title_fa, desc_fa, path, ogtype='website', extra_jsonld=''):
    return f'''<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title_fa}</title>
<meta name="description" content="{desc_fa}">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="icon" href="/favicon-32.png" sizes="32x32" type="image/png">
<link rel="icon" href="/favicon-16.png" sizes="16x16" type="image/png">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<meta name="theme-color" content="#070B14">
<meta name="robots" content="index, follow, max-image-preview:large, max-snippet:-1">
<meta name="author" content="امیر متفکر">
<meta name="geo.region" content="IR">
<link rel="canonical" href="{SITE}/{path if path != 'index.html' else ''}">
<link rel="alternate" hreflang="fa" href="{SITE}/{path}">
<link rel="alternate" hreflang="en" href="{SITE}/{path}">
<link rel="alternate" hreflang="x-default" href="{SITE}/{path}">
<meta name="ai-content-declaration" content="human-authored, fact-checked">
<link rel="alternate" type="application/rss+xml" title="پایگاه دانش هم‌افزا" href="/rss.xml">
<link rel="manifest" href="/manifest.json">
<meta property="og:site_name" content="هم‌افزا | HamAfza">
<meta property="og:title" content="{title_fa}">
<meta property="og:description" content="{desc_fa}">
<meta property="og:url" content="{SITE}/{path}">
<meta property="og:image" content="{SITE}/og-image.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:locale" content="fa_IR">
<meta property="og:locale:alternate" content="en_US">
<meta property="og:type" content="{ogtype}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{title_fa}">
<meta name="twitter:description" content="{desc_fa}">
<meta name="twitter:image" content="{SITE}/og-image.png">
<link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/rastikerdar/vazirmatn@v33.003/Vazirmatn-font-face.css">
<link rel="stylesheet" href="/assets/style.css?v={SITE_VER}">
{extra_jsonld}'''

ORG_JSONLD = '''<script type="application/ld+json">
{"@context":"https://schema.org","@graph":[
{"@type":"Organization","@id":"https://businesslink.ir/#org","name":"هم‌افزا (HAMAFZA)","alternateName":["HamAfza","BusinessLink.ir"],"url":"https://businesslink.ir/","logo":"https://businesslink.ir/logo/logo-mark-512.png","image":"https://businesslink.ir/og-image.png","description":"بزرگ‌ترین سازمان شبکه‌سازی کسب‌وکار ایران — جامعهٔ حرفه‌ای اعتبارسنجی‌شده، مرکز فرصت‌های B2B، تطبیق هدفمند انسانی و رویدادهای شبکه‌سازی.","founder":{"@id":"https://amirmotefaker.ir/#person"},"contactPoint":{"@type":"ContactPoint","telephone":"+98-912-789-3644","contactType":"customer service","availableLanguage":["fa","en"]},"sameAs":["https://t.me/AmirMotefaker","https://amirmotefaker.ir"]},
{"@type":"WebSite","@id":"https://businesslink.ir/#website","url":"https://businesslink.ir/","name":"هم‌افزا | HamAfza — BusinessLink.ir","inLanguage":["fa-IR","en"],"publisher":{"@id":"https://businesslink.ir/#org"}},
{"@type":"Person","@id":"https://amirmotefaker.ir/#person","name":"امیر متفکر","url":"https://amirmotefaker.ir","sameAs":["https://t.me/AmirMotefaker"],"jobTitle":"بنیان‌گذار هم‌افزا (BusinessLink.ir)"}]}
</script>'''

NAV_LINKS = [  # kept for footer
    ('index.html', 'خانه', 'Home'),
    ('why.html', 'چرا هم‌افزا', 'Why HamAfza'),
    ('features.html', 'امکانات', 'Features'),
    ('chapters.html', 'فصل‌ها', 'Chapters'),
    ('find-a-chapter.html', 'فصل خود را پیدا کنید', 'Find a Chapter'),
    ('experience.html', 'تجربهٔ هم‌افزا', 'Experience'),
    ('start-a-chapter.html', 'تأسیس فصل', 'Start a Chapter'),
    ('events.html', 'رویدادها', 'Events'),
    ('academy.html', 'آکادمی', 'Academy'),
    ('knowledge.html', 'پایگاه دانش', 'Knowledge'),
    ('business.html', 'بیزینس پلن', 'Business Plan'),
    ('join.html', 'عضویت', 'Join'),
    ('member.html', 'پورتال عضو', 'Member Portal'),
    ('members.html', 'دایرکتوری اعضا', 'Member Directory'),
    ('referral.html', 'موتور ارجاع', 'Referral Engine'),
    ('president.html', 'داشبورد رئیس فصل', 'President Dashboard'),
    ('partner.html', 'برنامهٔ پارتنر', 'Partner Program'),
    ('regional.html', 'رشد منطقه‌ای', 'Regional Growth'),
    ('store.html', 'فروشگاه برندینگ', 'Brand Store'),
    ('media.html', 'رسانه و خبر', 'Media & Press'),
    ('about.html', 'دربارهٔ ما', 'About'),
    ('contact.html', 'تماس', 'Contact'),
    ('privacy.html', 'حریم خصوصی', 'Privacy'),
    ('terms.html', 'قوانین', 'Terms'),
]

NAV_GROUPS = [
    ('سازمان', 'Organization', [('why.html', 'چرا هم‌افزا', 'Why HamAfza'),
                                 ('zero-to-hundred.html', 'صفر تا صد', 'Zero to Hundred'),
                                 ('validation.html', 'اعتبارسنجی', 'Validation'),
                                 ('regional.html', 'رشد منطقه‌ای', 'Regional Growth')]),
    ('خدمات', 'Services', [('features.html', 'امکانات', 'Features'),
                            ('chapters.html', 'فصل‌ها', 'Chapters'),
                            ('find-a-chapter.html', 'فصل خود را پیدا کنید', 'Find a Chapter'),
                            ('experience.html', 'تجربهٔ هم‌افزا', 'Experience'),
                            ('start-a-chapter.html', 'تأسیس فصل', 'Start a Chapter'),
                            ('events.html', 'رویدادها', 'Events'),
                            ('academy.html', 'آکادمی', 'Academy')]),
    ('منابع', 'Resources', [('knowledge.html', 'پایگاه دانش', 'Knowledge'),
                             ('guide.html', 'راهنمای شبکه‌سازی', 'Networking Guide'),
                             ('canvas.html', 'بوم مدل کسب‌وکار', 'Business Model Canvas'),
                             ('business.html', 'بیزینس پلن', 'Business Plan'),
                             ('marketing.html', 'مارکتینگ پلن', 'Marketing Plan')]),
    ('اعضا', 'Members', [('member.html', 'پورتال عضو', 'Member Portal'),
                          ('members.html', 'دایرکتوری اعضا', 'Member Directory')]),
    ('مدیریت فصل', 'Chapter Ops', [('referral.html', 'موتور ارجاع', 'Referral Engine'),
                          ('president.html', 'داشبورد رئیس فصل', 'President Dashboard')]),
    ('برند', 'Brand', [('partner.html', 'برنامهٔ پارتنر', 'Partner Program'),
                          ('store.html', 'فروشگاه برندینگ', 'Brand Store'),
                          ('media.html', 'رسانه و خبر', 'Media & Press')]),
    ('ارتباط با ما', 'Contact Us', [('about.html', 'دربارهٔ ما', 'About'),
                          ('contact.html', 'تماس با ما', 'Contact'),
                          ('updates.html', 'به‌روزرسانی', 'Updates')]),
    (None, 'join.html', 'عضویت', 'Join'),
]

def nav(path):
    parts = []
    for grp in NAV_GROUPS:
        if len(grp) == 4 and grp[0] is None:
            _, href, fa, en = grp
            parts.append(f'<a href="{href}" data-en="{en}">{fa}</a>')
        else:
            title, en, links = grp
            items = ''.join(f'<a href="{h}" data-en="{e}">{f}</a>' for h, f, e in links)
            parts.append(f'<div class="nav-item"><button class="nav-drop" type="button"><span data-en="{en}">{title}</span> <i class="dd-ic" aria-hidden="true">▾</i></button><div class="dropdown">{items}</div></div>')
    links = ''.join(parts)
    return f'''<nav><div class="nav-in">
<a class="logo" href="index.html" aria-label="هم‌افزا — صفحهٔ اصلی"><img class="logo-w" src="/logo/logo-mark-white-192.png?v={SITE_VER}" alt="لوگوی هم‌افزا" width="38" height="38"><img class="logo-c" src="/logo/logo-mark-192.png?v={SITE_VER}" alt="لوگوی هم‌افزا" width="38" height="38"><span data-en="HamAfza">هم‌افزا</span></a>
<div class="nav-links" id="navLinks">{links}</div>
<div class="nav-cta">
<button class="theme-btn" id="themeBtn" aria-label="تغییر تم">🌙</button>
<button class="lang-btn" id="langBtn" aria-label="تغییر زبان">فا</button>
<a href="join.html" class="btn btn-primary" style="padding:9px 20px;font-size:.88rem" data-en="Join HamAfza">درخواست عضویت</a>
<button class="burger" id="burger" aria-label="منو">☰</button>
</div></div></nav>'''

def _grp_links(grp):
    g = [x for x in NAV_GROUPS if x[0] == grp][0]
    return g[2]

def footer():
    col_org = ''.join(f'<a href="why.html" data-en="Why HamAfza">چرا هم‌افزا</a><a href="zero-to-hundred.html" data-en="Zero to Hundred">صفر تا صد</a><a href="validation.html" data-en="Validation">اعتبارسنجی</a><a href="about.html" data-en="About Us">دربارهٔ ما</a><a href="contact.html" data-en="Contact">تماس با ما</a>')
    col_svc = ''.join(f'<a href="features.html" data-en="Features">امکانات</a><a href="chapters.html" data-en="Chapters">فصل‌ها</a><a href="events.html" data-en="Events">رویدادها</a><a href="academy.html" data-en="Academy">آکادمی</a>')
    col_res = ''.join(f'<a href="knowledge.html" data-en="Knowledge Base">پایگاه دانش</a><a href="guide.html" data-en="Networking Guide">راهنمای شبکه‌سازی</a><a href="business.html" data-en="Business Plan">بیزینس پلن</a><a href="marketing.html" data-en="Marketing Plan">مارکتینگ پلن</a>')
    col_join = ''.join(f'<a href="join.html" data-en="Membership">عضویت</a><a href="join.html#tiers" data-en="Membership Tiers">سطوح عضویت</a><a href="join.html#process" data-en="Review Process">روال بررسی</a><a href="contact.html" data-en="Request an Invitation">درخواست دعوت‌نامه</a>')
    return f'''<footer>
<div class="container">
<div class="foot-grid">
<div class="foot-brand">
<a class="logo" href="index.html" aria-label="هم‌افزا — صفحهٔ اصلی"><img class="logo-w" src="/logo/logo-mark-white-192.png?v={SITE_VER}" alt="لوگوی هم‌افزا" width="40" height="40"><img class="logo-c" src="/logo/logo-mark-192.png?v={SITE_VER}" alt="لوگوی هم‌افزا" width="40" height="40"><span data-en="HamAfza">هم‌افزا</span></a>
<p data-en="Iran\'s largest networking organization in the making — weekly referral chapters, structured opportunities and follow-up until a real outcome.">بزرگ‌ترین سازمان شبکه‌سازی در حال ساختِ ایران — فصل‌های هفتگی ارجاع، فرصت‌های ساختارمند و پیگیری تا نتیجهٔ واقعی.</p>
<div class="foot-social">
<a href="https://t.me/AmirMotefaker" aria-label="Telegram" title="Telegram"><svg viewBox="0 0 24 24" width="20" height="20"><path fill="currentColor" d="M21.9 4.6 19 19.3c-.2 1-.8 1.2-1.6.8l-4.5-3.3-2.2 2.1c-.2.2-.5.4-.9.4l.3-4.6 8.4-7.6c.4-.3-.1-.5-.6-.2L7.5 13.2l-4.4-1.4c-1-.3-1-1 .2-1.4L20.4 3.1c.8-.3 1.7.2 1.5 1.5z"/></svg></a>
<a href="https://wa.me/989127893644" aria-label="WhatsApp" title="WhatsApp"><svg viewBox="0 0 24 24" width="20" height="20"><path fill="currentColor" d="M12 2a10 10 0 0 0-8.6 15L2 22l5.2-1.4A10 10 0 1 0 12 2zm5.3 14.1c-.2.6-1.2 1.2-1.7 1.2-.4.1-1 .1-1.6-.1a14 14 0 0 1-6.2-5.4c-.5-.8-.9-1.7-.9-2.5 0-.9.5-1.4.7-1.6.2-.2.4-.3.6-.3h.5c.2 0 .4 0 .5.4l.8 2c.1.2.1.3 0 .5l-.4.6c-.2.2-.3.3-.1.6a10 10 0 0 0 4.5 3.9c.3.1.5.1.7-.1l.9-1c.2-.3.4-.3.7-.2l2 1c.3.1.5.2.5.4v.6z"/></svg></a>
<a href="https://www.linkedin.com/company/businesslinkir" aria-label="LinkedIn" title="LinkedIn"><svg viewBox="0 0 24 24" width="20" height="20"><path fill="currentColor" d="M4.98 3.5C4.98 4.88 3.87 6 2.5 6S0 4.88 0 3.5 1.12 1 2.5 1s2.48 1.12 2.48 2.5zM.2 8h4.6v14.8H.2V8zm7.6 0h4.4v2h.1c.6-1.1 2.1-2.3 4.3-2.3 4.6 0 5.4 3 5.4 6.9v8.2h-4.6v-7.3c0-1.7 0-4-2.4-4s-2.8 1.9-2.8 3.9v7.4H7.8V8z"/></svg></a>
<a href="https://instagram.com/businesslink.ir" aria-label="Instagram" title="Instagram"><svg viewBox="0 0 24 24" width="20" height="20"><path fill="currentColor" d="M12 2.2c3.2 0 3.6 0 4.9.1 3.3.1 4.8 1.7 4.9 4.9.1 1.3.1 1.6.1 4.8s0 3.6-.1 4.8c-.1 3.2-1.7 4.8-4.9 4.9-1.3.1-1.6.1-4.9.1s-3.6 0-4.8-.1c-3.3-.1-4.8-1.7-4.9-4.9-.1-1.3-.1-1.6-.1-4.8s0-3.6.1-4.8C2.4 4 4 2.4 7.2 2.3 8.4 2.2 8.8 2.2 12 2.2zm0 3.6a6.2 6.2 0 1 0 0 12.4 6.2 6.2 0 0 0 0-12.4zm0 10.2a4 4 0 1 1 0-8 4 4 0 0 1 0 8zm6.4-10.5a1.4 1.4 0 1 0 0 2.9 1.4 1.4 0 0 0 0-2.9z"/></svg></a>
</div>
</div>
<div class="foot-col"><h4 data-en="Organization">سازمان</h4>{col_org}</div>
<div class="foot-col"><h4 data-en="Services">خدمات</h4>{col_svc}</div>
<div class="foot-col"><h4 data-en="Resources">منابع</h4>{col_res}</div>
<div class="foot-col"><h4 data-en="Membership">عضویت</h4>{col_join}</div>
<div class="foot-col foot-contact">
<h4 data-en="Contact">تماس</h4>
<a href="tel:+989127893644" dir="ltr" style="font-family:var(--mono,monospace)">+۹۸ ۹۱۲ ۷۸۹ ۳۶۴۴</a>
<a href="mailto:hello@businesslink.ir" data-en="hello@businesslink.ir">hello@businesslink.ir</a>
<span data-en="Tehran · Isfahan · Shiraz — and online chapters everywhere.">تهران · اصفهان · شیراز — و فصل‌های آنلاین در همه‌جا.</span>
</div>
</div>

<div class="foot-news">
<div>
<h3 data-en="HamAfza Newsletter">خبرنامهٔ هم‌افزا</h3>
<p data-en="Every Saturday, Monday &amp; Wednesday at 08:00 — one in-depth professional bilingual networking article.">هر شنبه، دوشنبه و چهارشنبه ساعت ۰۸:۰۰ ، یک مقالهٔ جامع حرفه‌ای دوزبانهٔ شبکه‌سازی.</p>
</div>
<form class="news-form" onsubmit="newsOK(event)">
<input type="email" required data-en-ph="Your email address" placeholder="ایمیل شما">
<button class="btn btn-primary" type="submit" data-en="Subscribe">عضویت در خبرنامه</button>
</form>
</div>
</div>
<div class="foot-legal"><div class="container" style="display:flex;gap:18px;flex-wrap:wrap;align-items:center;justify-content:center">
<button id="installBtn" class="btn btn-ghost btn-sm" style="display:none" onclick="return doInstall()" data-en="📱 Install the app on your phone">📱 نصب اپ روی گوشی</button>
<a href="privacy.html" data-en="Privacy Policy">سیاست حفظ حریم خصوصی</a>
<a href="terms.html" data-en="Terms &amp; Conditions">قوانین و شرایط استفاده</a>
<a href="cookies.html" data-en="Cookie Policy">سیاست کوکی</a>
<span style="opacity:.7" data-en="© 2026 HamAfza — BusinessLink.ir">© ۱۴۰۵ هم‌افزا — BusinessLink.ir</span>
<span data-en-html="Built with <span style='color:#E5626E'>♥</span> for Iran's business networking by <a href='https://amirmotefaker.ir' target='_blank' rel='noopener' style='color:#E5626E;font-weight:800'>Amir Motefaker</a>">ساخته شده با <span style="color:#E5626E">❤️</span> برای شبکه‌سازی ایران توسط <a href="https://amirmotefaker.ir" target="_blank" rel="noopener" style="color:#E5626E;font-weight:800;text-decoration:underline;text-underline-offset:3px">امیر متفکر</a></span>
</div></div>
<script>
function newsOK(e){{e.preventDefault();
  var f=e.target, m=document.createElement(\'span\');
  m.setAttribute(\'data-en\',\'✓ Done — the first issue is on its way.\'); m.textContent=\'✓ ثبت شد — شمارهٔ اول به‌زودی می‌رسد.\';
  m.style.color=\'var(--accText)\'; m.style.fontSize=\'.85rem\';
  f.replaceWith(m);}}
</script>
</footer>{P14.PWA_REG_JS}'''


# full-screen hero image per dedicated page (v2.7 — all images our own, watermarked)
PAGE_HERO = {
    'about.html': 'hero-about.jpg',
    'join.html': 'hero-join.jpg',
    'contact.html': 'hero-contact.jpg',
    'features.html': 'hero-features.jpg',
    'events.html': 'hero-events.jpg',
    'business.html': 'hero-business.jpg',
    'marketing.html': 'hero-marketing.jpg',
    'chapters.html': 'hero-chapters.jpg',
    'academy.html': 'hero-academy.jpg',
    'guide.html': 'hero-guide.jpg',
    'privacy.html': 'hero-privacy.jpg',
    'terms.html': 'hero-terms.jpg',
    'knowledge.html': 'hero-knowledge.jpg',
    'zero-to-hundred.html': 'hero-guide.jpg',
}

import re as _re

# v2.21.0 — universal BusinessLink.ir watermark for content images
_WM_SKIP = ('/logo/', 'favicon', 'og-image', 'amir', 'data:image', '.svg', 'gravatar', 'qrcode')

def wm_images(html):
    """Watermark every content image site-wide, once, in one place:
    • <figure class="art-fig"> blocks that contain an <img> get fig-wm (CSS overlay watermark)
    • every other content <img> is wrapped in <span class="wm"> (CSS overlay watermark)
    Logos, favicons, OG images, author portraits (amir) and SVG icons are skipped.
    The overlay is theme-adaptive (dark & light) and renders exactly one watermark."""
    def fix_fig(mm):
        block = mm.group(0)
        if 'fig-wm' in block or '<img' not in block:
            return block
        return block.replace('<figure class="art-fig', '<figure class="art-fig fig-wm', 1)
    html = _re.sub(r'<figure class="art-fig[^>]*>.*?</figure>', fix_fig, html, flags=_re.S)
    parts = []
    last = 0
    for m in _re.finditer(r'<img\b[^>]*>', html):
        tag = m.group(0)
        src = _re.search(r'src="([^"]*)"', tag)
        sv = src.group(1) if src else ''
        if any(k in sv for k in _WM_SKIP):
            continue
        fstart = html.rfind('<figure', 0, m.start())
        if fstart != -1 and 'fig-wm' in html[fstart:html.find('>', fstart) + 1] and html.find('</figure>', fstart) > m.start():
            continue
        if html[max(0, m.start() - 21):m.start()].endswith('<span class="wm">'):
            continue
        parts.append(html[last:m.start()])
        parts.append('<span class="wm">' + tag + '</span>')
        last = m.end()
    if not parts:
        return html
    parts.append(html[last:])
    return ''.join(parts)

def page(title_fa, desc_fa, path, body, ogtype='website', extra_jsonld=''):
    hero = PAGE_HERO.get(path)
    if hero and body.lstrip().startswith('<header class="page-head">'):
        body = body.replace('<header class="page-head">',
            f'<header class="page-head hero-full" style="background-image:url(\'/assets/img/{hero}?v={SITE_VER}\')">', 1)
    body = wm_images(body)
    return f'''<!DOCTYPE html>
<html lang="fa" dir="rtl">
<head>
{head(title_fa, desc_fa, path, ogtype, extra_jsonld)}
</head>
<body>
{nav(path)}
<main>
{body}
</main>
{footer()}
<script src="/assets/app.js?v={SITE_VER}" defer></script>
<noscript><style>.reveal{{opacity:1;transform:none}}</style></noscript>
</body>
</html>'''
