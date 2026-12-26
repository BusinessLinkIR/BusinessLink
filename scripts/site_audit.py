#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Site-wide audit: internal links, images, JSON-LD validity, meta, leftover placeholders."""
import os, re, json, glob, html

ROOT = os.path.abspath(os.path.dirname(os.path.abspath(__file__)) + '/../github-repo')
html_files = sorted(glob.glob(ROOT + '/*.html'))
problems, warnings = [], []
all_pages = {os.path.basename(f) for f in html_files}
IMG_DIR = ROOT + '/assets/img'

for f in html_files:
    name = os.path.basename(f)
    src = open(f, encoding='utf-8').read()
    # 1) internal link checker (href to .html / anchors) — skip 301-redirect stub pages
    if re.search(r'<meta http-equiv="refresh" content="0;', src):
        continue  # redirect stub: its whole purpose is pointing elsewhere
    for m in re.finditer(r'href="([^"#]*\.html)(#[^"]*)?"', src):
        target = m.group(1)
        if target.startswith('http') or target.startswith('mailto') or target.startswith('tel'):
            continue
        if target not in all_pages:
            problems.append(f'{name}: broken internal link -> {target}')
    # 2) local image checker
    for m in re.finditer(r'(?:src|href)="(/assets/img/[^"?]+)"', src):
        p = ROOT + m.group(1)
        if not os.path.exists(p):
            problems.append(f'{name}: missing image {m.group(1)}')
        elif os.path.getsize(p) == 0:
            problems.append(f'{name}: empty image {m.group(1)}')
    # 3) JSON-LD validity
    for m in re.finditer(r'<script type="application/ld\+json">\s*(\{.*?\})\s*</script>', src, re.S):
        try:
            d = json.loads(m.group(1))
            if d.get('@type') not in ('Article', 'FAQPage', 'BreadcrumbList', 'Organization', 'WebSite', 'Person', 'Event', 'Product', 'Service', 'WebPage', 'LocalBusiness'):
                warnings.append(f'{name}: unusual JSON-LD type {d.get("@type")}')
        except json.JSONDecodeError as e:
            problems.append(f'{name}: INVALID JSON-LD ({e})')
    # 4) meta description presence
    if '<meta name="description"' not in src and 'og:description' not in src:
        warnings.append(f'{name}: no meta description')
    # 5) leftover placeholders
    body_only = re.sub(r'<script[^>]*>.*?</script>', '', src, flags=re.S)
    for pat in ('TODO', 'XXX', 'undefined', 'NaN', '【', '____'):
        if pat in body_only:
            problems.append(f'{name}: leftover placeholder {pat!r}')
    # 6) title presence
    if not re.search(r'<title>[^<]{5,}</title>', src):
        problems.append(f'{name}: missing/short <title>')
    # 7) viewport (responsive)
    if 'name="viewport"' not in src:
        warnings.append(f'{name}: no viewport meta')

# unused images (info only)
used = set()
for f in html_files:
    used |= set(re.findall(r'/assets/img/([^"?]+)', open(f, encoding='utf-8').read()))
    used |= set(re.findall(r"url\('/assets/img/([^)]+)'\)", open(f, encoding='utf-8').read()))
imgs = {os.path.basename(p) for p in glob.glob(IMG_DIR + '/*')}
unused = imgs - used
# also check css/js references inside <style> blocks of pages? (site is inline) — done above.

print(f'Audited {len(html_files)} pages, {len(imgs)} images.')
print(f'PROBLEMS: {len(problems)}')
for p in problems: print('  ✗', p)
print(f'WARNINGS: {len(warnings)}')
for w in warnings: print('  ⚠', w)
print(f'Unused images ({len(unused)}):', ', '.join(sorted(unused)[:15]), '...' if len(unused) > 15 else '')
