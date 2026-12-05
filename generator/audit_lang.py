#!/usr/bin/env python3
"""Audit: find visible Persian text nodes lacking data-en in built pages."""
import re, os, html

D = '/home/z/my-project/download'
FA = re.compile(r'[\u0600-\u06FF]')
problems = {}
for fn in sorted(f for f in os.listdir(D) if f.endswith('.html')):
    src = open(os.path.join(D, fn), encoding='utf-8').read()
    # strip scripts/styles/comments
    body = re.sub(r'<script.*?</script>', '', src, flags=re.S)
    body = re.sub(r'<style.*?</style>', '', body, flags=re.S)
    body = re.sub(r'<!--.*?-->', '', body, flags=re.S)
    hits = []
    # find start tags + following text node
    for m in re.finditer(r'<(a|p|h1|h2|h3|h4|span|td|th|li|button|summary|b|div|label)([^>]*)>(([^<]*))', body, re.S):
        attrs, text = m.group(2), m.group(3).strip()
        if not text or not FA.search(text): continue
        if 'data-en' in attrs or 'data-en-html' in attrs: continue
        if any(k in attrs for k in ['aria-label', 'content=', 'title=']): continue
        # skip pure numbers/brands
        t = re.sub(r'[0-9۰-۹٪+–—\s.,·|✓✗←→←⬇🖨✅🔒🤝🌐✈️📅✍️⏳📌]','', text)
        if not FA.search(t): continue
        tagline = body[max(0, m.start()-80):m.start()].splitlines()[-1][-60:] if '\n' in body[max(0,m.start()-80):m.start()] else ''
        hits.append(text[:70])
    if hits:
        problems[fn] = hits[:12]

for fn, hs in problems.items():
    print(f'== {fn} ==')
    for h in hs: print('   •', h)
print('\ntotal pages with issues:', len(problems))
