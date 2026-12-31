#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Shared professional-article chrome: dates, hero, TOC, FAQ, tags, rating,
author box, share row, related cards, pager. Used by all Knowledge Base articles."""
from datetime import datetime, timedelta, timezone

TEHRAN = timezone(timedelta(hours=3, minutes=30))
FA_MONTHS = ['فروردین','اردیبهشت','خرداد','تیر','مرداد','شهریور','مهر','آبان','آذر','دی','بهمن','اسفند']
FA_WD = ['دوشنبه','سه‌شنبه','چهارشنبه','پنجشنبه','جمعه','شنبه','یکشنبه']  # python weekday(): 0=Mon
EN_WD = ['Monday','Tuesday','Wednesday','Thursday','Friday','Saturday','Sunday']
EN_MONTHS = ['January','February','March','April','May','June','July','August','September','October','November','December']

def _fa_num(s):
    return str(s).translate(str.maketrans('0123456789', '۰۱۲۳۴۵۶۷۸۹'))

def g2j(gy, gm, gd):
    """Canonical jdf.scr.ir algorithm (gregorian_to_jalali)."""
    g_d_m = [0, 31, 59, 90, 120, 151, 181, 212, 243, 273, 304, 334]
    gy2 = gy + 1 if gm > 2 else gy
    days = 355666 + (365 * gy) + ((gy2 + 3) // 4) - ((gy2 + 99) // 100) \
        + ((gy2 + 399) // 400) + gd + g_d_m[gm - 1]
    jy = -1595 + (33 * (days // 12053))
    days %= 12053
    jy += 4 * (days // 1461)
    days %= 1461
    if days > 0:
        jy += (days - 1) // 365
        days = (days - 1) % 365  # zero-based day of year
    if days < 186:
        jm = 1 + days // 31
        jd = 1 + days % 31
    else:
        jm = 7 + (days - 186) // 30
        jd = 1 + (days - 186) % 30
    return jy, jm, jd

def fa_date(dt, show_time=True):
    jy, jm, jd = g2j(dt.year, dt.month, dt.day)
    s = f'{FA_WD[dt.weekday()]}، {_fa_num(jd)} {FA_MONTHS[jm-1]} {_fa_num(jy)}'
    if show_time: s += f' — ساعت {_fa_num(dt.strftime("%H:%M"))}'
    return s

def en_date(dt, show_time=True):
    s = f'{EN_WD[dt.weekday()]}, {EN_MONTHS[dt.month-1]} {dt.day}, {dt.year}'
    if show_time: s += f' — {dt.strftime("%H:%M")} Tehran'
    return s

def lat_num(s):
    """Persian digits → Latin digits (for English-mode attributes)."""
    return str(s).translate(str.maketrans('۰۱۲۳۴۵۶۷۸۹٫٪', '0123456789.%'))

# --- standard professional tag taxonomy (controlled vocabulary, used by all articles) ---
# slug -> (fa, en, slug). Every article tag must come from this set.
TAG_TAX = {s: (fa, en, s) for s, (fa, en) in {
    'structured-networking': ('شبکه‌سازی ساختارمند', 'Structured Networking'),
    'referral-economics': ('اقتصاد ارجاع', 'Referral Economics'),
    'b2b-sales': ('فروش B2B', 'B2B Sales'),
    'referral-marketing': ('بازاریابی ارجاعی', 'Referral Marketing'),
    'customer-lifetime-value': ('ارزش طول عمر مشتری', 'Customer Lifetime Value'),
    'business-trust': ('اعتماد تجاری', 'Business Trust'),
    'gains-profiling': ('پروفایل GAINS', 'GAINS Profiling'),
    'one-on-one': ('گفتگوی تک‌به‌تک', 'One-to-One Meetings'),
    'personal-branding': ('برند شخصی', 'Personal Branding'),
    'word-of-mouth': ('دهان‌به‌دهان', 'Word of Mouth'),
    'follow-up': ('پیگیری حرفه‌ای', 'Professional Follow-up'),
    'warren-buffett': ('وارن بافیت', 'Warren Buffett'),
    'investing': ('سرمایه‌گذاری', 'Investing'),
    'leadership': ('رهبری', 'Leadership'),
    'thought-leadership': ('مرجعیت صنعتی', 'Thought Leadership'),
    'gallup-research': ('پژوهش گالوپ', 'Gallup Research'),
    'social-capital': ('سرمایهٔ اجتماعی', 'Social Capital'),
}.items()}

def meta_chips(dt, read_min, special=None):
    chips = []
    if special: chips.append(f'<span class="art-chip" data-en="{special[1]}">{special[0]}</span>')
    chips.append(f'<span class="art-chip art-chip-soft" data-en="🗓 {en_date(dt)}">🗓 {fa_date(dt)}</span>')
    chips.append(f'<span class="art-chip art-chip-soft" data-en="📖 {read_min} min read">📖 {_fa_num(read_min)} دقیقه مطالعه</span>')
    return f'<div style="display:flex;gap:10px;flex-wrap:wrap;margin-bottom:16px">{"".join(chips)}</div>'

def art_hero(img, title_fa, title_en, sub_fa, sub_en, chips_html, alt_fa):
    # cache-bust raster hero images (SVG-safe)
    img_v = f'{img}?v=2.22.0' if img.lower().endswith(('.jpg', '.jpeg', '.png', '.webp')) else img
    return f'''<header class="art-hero art-hero-full" style="background-image:url('{img_v}')">
  <div class="hs-shade" style="background:linear-gradient(to top,rgba(4,10,18,.96) 0%,rgba(4,10,18,.62) 46%,rgba(7,11,20,.18) 100%)"></div>
  <div class="container">
    {chips_html}
    <h1 data-en-html="{title_en}">{title_fa}</h1>
    <p class="hero-sub" style="max-width:840px" data-en="{sub_en}">{sub_fa}</p>
  </div>
  <a class="art-scroll-hint" href="#art-body" aria-label="ادامهٔ مقاله"><span></span></a>
</header>'''

def toc(items):
    lis = ''.join(f'<li><a href="#{i}" data-en="{en}">{fa}</a></li>' for i, fa, en in items)
    return f'''<nav class="art-toc reveal" aria-label="فهرست مطالب">
<h3 data-en="📑 Table of contents">📑 فهرست مطالب</h3>
<ol>{lis}</ol></nav>'''

def faq_block(items):
    rows = ''.join(
        f'<details class="art-faq"><summary data-en="{q_en}">{q_fa}</summary><div class="art-faq-a" data-en="{a_en}">{a_fa}</div></details>'
        for q_fa, q_en, a_fa, a_en in items)
    return f'''<section class="art-sec"><h2 class="art-h2" id="faq" data-en="FAQ — Frequently asked questions">سؤالات متداول</h2>{rows}</section>'''

def tags_block(tags):
    chips = ''.join(f'<a class="art-tag" href="knowledge.html?tag={t[2]}" data-en="#{t[1]}">#{t[0]}</a>' for t in tags)
    return f'''<div class="art-tags-wrap"><h3 data-en="🏷 Tags">🏷 برچسب‌ها</h3><div class="art-tags">{chips}</div></div>'''

def rating_widget(slug, editorial):
    editorial_lat = lat_num(editorial)
    stars = ''.join(f'<button class="rt-star" data-v="{i}" aria-label="امتیاز {i} از ۵">★</button>' for i in range(1, 6))
    return f'''<div class="art-rate reveal" data-article="{slug}">
<h3 data-en="⭐ Rate this article">⭐ به این مقاله امتیاز بدهید</h3>
<div class="rt-editorial" data-en="Editorial score: {editorial_lat} / 5">امتیاز تحریریه: <b>{editorial}</b> / ۵</div>
<div class="rt-stars">{stars}</div>
<div class="rt-msg" data-en="Click the stars to rate — stored on your device.">روی ستاره‌ها بزنید؛ امتیاز شما در همین دستگاه ذخیره می‌شود.</div>
</div>'''

def author_box():
    return '''<div class="art-author reveal">
<img src="/assets/img/amir-320.png" alt="امیر متفکر، بنیان‌گذار هم‌افزا" width="64" height="64" loading="lazy" style="border-radius:50%;object-fit:cover;aspect-ratio:1">
<div>
<h3><span data-en="Written by">نویسنده:</span> <a class="author-link" href="https://amirmotefaker.ir" target="_blank" rel="noopener">امیر متفکر</a></h3>
<p data-en="Founder of HamAfza (BusinessLink.ir) — building Iran's professional networking organization, one trusted introduction at a time. All articles of the Knowledge Base are written by him.">بنیان‌گذار هم‌افزا (BusinessLink.ir) — سازندهٔ سازمان شبکه‌سازی حرفه‌ای ایران، قدم‌به‌قدم با یک معرفی مورد اعتماد. تمام مقالات پایگاه دانش به قلم اوست.</p>
</div></div>'''

def share_row(title_fa, title_en, slug):
    u = 'https://businesslink.ir'
    icons = {
        'Telegram': '<svg viewBox="0 0 24 24" width="20" height="20" fill="currentColor"><path d="M21.9 4.6 19 19.3c-.2 1-.8 1.2-1.6.8l-4.5-3.3-2.2 2.1c-.2.2-.4.4-.9.4l.3-4.6 8.4-7.6c.4-.3-.1-.5-.5-.2L7.7 13.2l-4.4-1.4c-1-.3-1-1 .2-1.4l17.2-6.6c.8-.3 1.5.2 1.2 1.8z"/></svg>',
        'LinkedIn': '<svg viewBox="0 0 24 24" width="20" height="20" fill="currentColor"><path d="M4.98 3.5C4.98 4.88 3.87 6 2.5 6S0 4.88 0 3.5 1.12 1 2.5 1s2.48 1.12 2.48 2.5zM.24 8.31h4.52V23H.24V8.31zM8.34 8.31h4.33v2h.06c.6-1.14 2.08-2.34 4.28-2.34 4.58 0 5.42 3.01 5.42 6.92V23h-4.5v-7.1c0-1.7-.03-3.88-2.37-3.88-2.37 0-2.73 1.85-2.73 3.76V23h-4.5V8.31z"/></svg>',
        'X': '<svg viewBox="0 0 24 24" width="18" height="18" fill="currentColor"><path d="M18.9 2H22l-6.8 7.8L23.2 22h-6.3l-4.9-6.4L6.4 22H3.2l7.3-8.3L1.1 2h6.4l4.4 5.9L18.9 2zm-1.1 18h1.7L7.1 3.9H5.3L17.8 20z"/></svg>',
        'WhatsApp': '<svg viewBox="0 0 24 24" width="20" height="20" fill="currentColor"><path d="M12 2a10 10 0 0 0-8.6 15L2 22l5.2-1.4A10 10 0 1 0 12 2zm0 18.2c-1.6 0-3.1-.4-4.4-1.2l-.3-.2-3 .8.8-3-.2-.3A8.2 8.2 0 1 1 12 20.2zm4.6-6.1c-.3-.1-1.5-.7-1.7-.8-.2-.1-.4-.1-.6.1-.2.3-.7.8-.8 1-.2.2-.3.2-.6.1a6.7 6.7 0 0 1-3.3-2.9c-.2-.4 0-.5.1-.7l.4-.5c.1-.2.1-.3.2-.5s0-.4 0-.5l-.8-1.9c-.2-.5-.4-.4-.6-.4h-.5c-.2 0-.5.1-.7.3-.9.9-1.1 2.2-.2 3.9a11 11 0 0 0 4.9 4.6c1.9.8 2.7.9 3.7.7.6-.1 1.5-.6 1.7-1.2.2-.6.2-1.1.1-1.2z"/></svg>',
    }
    links = [
        ('تلگرام', 'Telegram', f'https://t.me/share/url?url={u}/{slug}&text={title_fa} '),
        ('لینکدین', 'LinkedIn', f'https://www.linkedin.com/sharing/share-offsite/?url={u}/{slug}'),
        ('ایکس', 'X', f'https://twitter.com/intent/tweet?url={u}/{slug}&text={title_fa}'),
        ('واتساپ', 'WhatsApp', f'https://api.whatsapp.com/send?text={title_fa}%20{u}/{slug}'),
    ]
    btns = ''.join(f'<a class="sh-btn" href="{href}" target="_blank" rel="noopener" aria-label="{fa_name}" data-net="{net}">{icons[net]}</a>'
                   for fa_name, net, href in links)
    btns += '<button class="sh-btn sh-copy" type="button" aria-label="کپی لینک" data-en-title="Copy article link">🔗</button>'
    return f'''<div class="art-share reveal"><span data-en="{title_en}">{title_fa}</span>{btns}</div>'''

def figure(img, alt_fa, cap_fa, cap_en, eager=False):
    load = 'eager' if eager else 'lazy'
    return f'''<figure class="art-fig reveal"><img src="{img}" alt="{alt_fa}" loading="{load}">
<figcaption data-en="{cap_en}">{cap_fa}</figcaption></figure>'''

def quote(fa, en, by_fa, by_en):
    return f'''<div class="art-quote reveal"><p data-en="{en}">{fa}</p><span data-en="{by_en}">{by_fa}</span></div>'''

def info_grid(items):
    cells = ''.join(f'<div class="art-info"><b data-en="{en}">{fa}</b><span data-en="{en_cap}">{fa_cap}</span></div>'
                    for fa, en, fa_cap, en_cap in items)
    return f'<div class="art-info-grid reveal">{cells}</div>'

def related_cards(cards):
    """cards: list of (href, img, fa_title, en_title, meta_fa, meta_en)"""
    out = []
    for href, img, t_fa, t_en, m_fa, m_en in cards:
        out.append(f'''<a class="rel-card reveal" href="{href}">
<img src="{img}" alt="{t_fa}" loading="lazy">
<div class="rel-in"><b data-en="{t_en}">{t_fa}</b><span data-en="{m_en}">{m_fa}</span><i data-en="Read →">خواندن ←</i></div>
</a>''')
    return f'''<section class="art-sec"><h2 class="art-h2" data-en="Related articles — internal links">مقالات مرتبط</h2><div class="rel-grid">{"".join(out)}</div></section>'''

def pager_two(left, right=None):
    """left/right: (href, fa, en) or None. RTL: left card = previous (on the right visually)."""
    def home():
        return '<a class="art-pg art-pg-home reveal" href="knowledge.html"><span data-en="Knowledge Base">پایگاه دانش</span><b data-en="All articles →">همهٔ مقالات ←</b></a>'
    def c(d, lfa, len_):
        if d is None: return home()
        return f'<a class="art-pg reveal" href="{d[0]}"><span data-en="{len_}">{lfa}</span><b data-en="{d[2]}">{d[1]}</b></a>'
    return f'<div class="art-pager">{c(left, "← مقالهٔ قبلی", "← Previous article")}{c(right, "مقالهٔ بعدی ←", "Next article →")}</div>'
