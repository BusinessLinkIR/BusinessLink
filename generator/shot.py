from playwright.sync_api import sync_playwright
import os
os.makedirs('/tmp/render', exist_ok=True)
URL = 'file:///home/z/my-project/download/index.html'

def scroll_all(pg):
    pg.evaluate('''async () => {
      const h = document.body.scrollHeight;
      for (let y = 0; y < h; y += 500) { window.scrollTo(0, y); await new Promise(r => setTimeout(r, 220)); }
      await new Promise(r => setTimeout(r, 800));
      window.scrollTo(0, 0);
    }''')
    pg.wait_for_timeout(1200)

with sync_playwright() as p:
    b = p.chromium.launch()
    pg = b.new_page(viewport={'width': 1440, 'height': 900})
    pg.goto(URL, wait_until='networkidle')
    scroll_all(pg)
    pg.screenshot(path='/tmp/render/desk-full.png', full_page=True)

    pm = b.new_page(viewport={'width': 375, 'height': 700})
    pm.goto(URL, wait_until='networkidle')
    scroll_all(pm)
    pm.screenshot(path='/tmp/render/mob-full.png', full_page=True)
    b.close()
print('done')
