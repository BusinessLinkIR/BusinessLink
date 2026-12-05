from playwright.sync_api import sync_playwright
import os, json
os.makedirs('/tmp/render', exist_ok=True)
BASE = 'file:///home/z/my-project/download/'

def scroll_all(pg, step=500, delay=200):
    pg.evaluate('''async (cfg) => {
      const h = document.body.scrollHeight;
      for (let y = 0; y < h; y += cfg.step) { window.scrollTo(0, y); await new Promise(r => setTimeout(r, cfg.delay)); }
      await new Promise(r => setTimeout(r, 800));
      window.scrollTo(0, 0);
    }''', {'step': step, 'delay': delay})
    pg.wait_for_timeout(900)

with sync_playwright() as p:
    b = p.chromium.launch()

    # ---------- index ----------
    pg = b.new_page(viewport={'width': 1440, 'height': 900})
    pg.goto(BASE + 'index.html', wait_until='networkidle')
    scroll_all(pg)
    print('index overflow:', pg.evaluate('document.documentElement.scrollWidth > document.documentElement.clientWidth'))
    pg.screenshot(path='/tmp/render/idx-dark.png', full_page=True)
    # light theme + english
    pg.click('#themeBtn')
    pg.evaluate("setLang('en')")
    pg.wait_for_timeout(1500)
    print('EN dir:', pg.evaluate('document.documentElement.dir'))
    scroll_all(pg)
    pg.screenshot(path='/tmp/render/idx-en-light.png', full_page=True)

    # mobile
    pm = b.new_page(viewport={'width': 375, 'height': 700})
    pm.goto(BASE + 'index.html', wait_until='networkidle')
    scroll_all(pm, step=400, delay=150)
    print('mobile overflow:', pm.evaluate('document.documentElement.scrollWidth > document.documentElement.clientWidth'))
    pm.screenshot(path='/tmp/render/idx-mob.png', full_page=True)

    # ---------- knowledge ----------
    pk = b.new_page(viewport={'width': 1440, 'height': 900})
    errs = []
    pk.on('pageerror', lambda e: errs.append('KB: ' + str(e)))
    pk.goto(BASE + 'knowledge.html', wait_until='networkidle')
    scroll_all(pk)
    print('kb overflow:', pk.evaluate('document.documentElement.scrollWidth > document.documentElement.clientWidth'))
    pk.screenshot(path='/tmp/render/kb.png', full_page=True)

    # ---------- admin: full functional test ----------
    pa = b.new_page(viewport={'width': 1440, 'height': 900})
    aerrs = []
    pa.on('pageerror', lambda e: aerrs.append('ADMIN: ' + str(e)))
    pa.goto(BASE + 'admin.html', wait_until='networkidle')
    pa.screenshot(path='/tmp/render/adm-gate.png')
    pa.fill('#pw', 'HamAfza@2026')
    pa.click('text=ورود به پنل')
    pa.wait_for_timeout(600)
    print('admin logged in:', pa.evaluate("document.getElementById('app').style.display") != 'none')
    # switch to businesses pane, then add a business
    pa.click('.tab >> nth=1')
    pa.wait_for_timeout(400)
    pa.click('text=افزودن کسب‌وکار')
    pa.wait_for_timeout(400)
    pa.fill('#mf0', 'نوان هولدینگ نرم‌افزاری')
    pa.fill('#mf1', 'امیر م.'
    )
    pa.fill('#mf2', '09127893644')
    pa.fill('#mf8', 'مشتریان سازمانی برای پروژه‌های نرم‌افزاری سفارشی')
    pa.select_option('#mf7', 'عضو پولی')
    pa.click('#modalBack button.btn-primary')
    pa.wait_for_timeout(500)
    # add second business
    pa.click('text=افزودن کسب‌وکار')
    pa.wait_for_timeout(400)
    pa.fill('#mf0', 'صنا صنعتی')
    pa.fill('#mf8', 'نماینده فروش در تهران و خراسان')
    pa.click('#modalBack button.btn-primary')
    pa.wait_for_timeout(500)
    # add opportunity linked to first business
    pa.click('.tab >> nth=2')
    pa.wait_for_timeout(300)
    pa.click('text=افزودن فرصت')
    pa.wait_for_timeout(400)
    pa.fill('#mf0', 'جست‌وجوی مشتری سازمانی در صنعت فولاد')
    pa.fill('#mf5', '500000000')
    pa.click('#modalBack button.btn-primary')
    pa.wait_for_timeout(500)
    # dashboard screenshot
    pa.click('.tab >> nth=0')
    pa.wait_for_timeout(400)
    saved = pa.evaluate("JSON.parse(localStorage.getItem('hamafza_crm_v1'))")
    print('crm saved businesses:', len(saved['businesses']), 'opps:', len(saved['opportunities']))
    pa.screenshot(path='/tmp/render/adm-dash.png')
    # businesses pane
    pa.click('.tab >> nth=1')
    pa.wait_for_timeout(400)
    pa.screenshot(path='/tmp/render/adm-biz.png')
    # wrong password check
    pa.click('text=خروج')
    pa.wait_for_timeout(600)
    pa.fill('#pw', 'wrongpass')
    pa.click('text=ورود به پنل')
    pa.wait_for_timeout(500)
    print('wrong pw rejected:', pa.evaluate("document.getElementById('gateErr').style.display") == 'block')
    print('admin page errors:', aerrs if aerrs else 'none')
    print('kb page errors:', errs if errs else 'none')
    b.close()
print('all done')
