#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Knowledge Base registry: 23 articles, publish calendar, post-processing
(TOC/FAQ/tags/rating/author/share/related/pager), knowledge hub body, JSON-LD."""
import re, sys, os
sys.path.insert(0, os.path.dirname(__file__))
from datetime import datetime
from article_lib import TEHRAN
import article_lib as AL
import site_pages6 as P6
import site_pages7 as P7
import site_pages16 as P16
import site_pages17 as P17
import site_pages22 as P22
import site_pages23 as P23

SITE_URL = 'https://businesslink.ir'
TAG_TAX = AL.TAG_TAX  # standard taxonomy lives in article_lib

ARTICLES = [
    dict(
        slug='structured-networking', old='article-1', pub=datetime(2026, 11, 22, 8, 0, tzinfo=TEHRAN),
        read=10, editorial='۴٫۷', img='/assets/img/net-connect.jpg',
        special=None,
        title_fa='چرا شبکه‌سازی ساختارمند از تنها کار کردن قوی‌تر است',
        title_en="Why structured networking beats working alone",
        desc_fa='اعتماد قرضی، ماشین GAINS، چراغ‌های فرصت و اثر مرکب — راهنمای کاربردی شبکه‌سازی ساختارمند برای SMEهای ایرانی، همراه با نمودار و خلاصهٔ مدیریتی.',
        desc_en="Borrowed trust, the GAINS machine, referral lights and the compounding effect — a practical structured-networking guide for Iranian SMEs, with charts and a manager's TL;DR.",
        tags=[TAG_TAX['structured-networking'], TAG_TAX['referral-economics'], TAG_TAX['b2b-sales'], TAG_TAX['business-trust'], TAG_TAX['word-of-mouth']],
        faq=[
            ('چرا شبکه‌سازی ساختارمند بهتر از تبلیغات است؟','Why is structured networking better than ads?',
             'ارجاع، اعتماد را از یک طرف به طرف دیگر منتقل می‌کند و ۹۲٪ مردم به توصیهٔ آدم‌ها بیشتر از تبلیغ اعتماد دارند؛ ساختار (ریتم هفتگی، صندلی انحصاری، دفتر ارجاع) این جریان را تکرارپذیر می‌کند.','A referral transfers trust, and 92% of people trust word-of-mouth over ads; structure (weekly rhythm, exclusive seats, a referral ledger) makes that flow repeatable.'),
            ('چراغ‌های فرصت چیست؟','What are referral lights?',
             'قرمز (فعلاً نه)، زرد (با احتیاط) و سبز (آمادهٔ تماس) — هر عضو دمای بازار خودش را هفتگی اعلام می‌کند تا ارجاع‌ها دقیق و بی‌سرگردانی برسند.','Red (not now), yellow (carefully), green (open to contact) — each member declares their market temperature weekly so referrals land precisely.'),
            ('GAINS چیست و کجا استفاده می‌شود؟','What is GAINS and where is it used?',
             'اهداف، دستاوردها، علایق، شبکه‌ها و مهارت‌ها؛ در گفتگوهای ۱-۲-۱ برای تبدیل هر عضو به «بازار مستند» — تفصیل کامل آن در مقالهٔ پروفایل GAINS.','Goals, Achievements, Interests, Networks, Skills — used in 1-2-1 meetings to turn each member into a documented market; see the GAINS article for the full method.'),
            ('اثر مرکب در فصل یعنی چه؟','What is the compounding effect in a chapter?',
             'هر معرفی گرم یک تبلیغ داخل شبکهٔ عضو دیگر است؛ فصل ۲۵ نفره با یک ۱-۲-۱ ماهانهٔ هر عضو، حدود ۳۰۰ تبادل مستند اعتماد در سال می‌سازد و اعتماد منقضی نمی‌شود.','Each warm introduction is an ad inside another member\'s network; a 25-member chapter with one monthly 1-2-1 each documents ~300 trust exchanges a year — and trust does not expire.'),
        ],
        hero_sub_fa='اولین مقالهٔ پایگاه دانش هم‌افزا — همراه با خلاصهٔ مدیریتی، نمودار و اینفوگرافی. چرا فصلِ ارجاع، فرصت‌ها را بهتر از هر بودجهٔ تبلیغاتی تبدیل می‌کند.',
        hero_sub_en="The first HamAfza Knowledge Base article — with a manager's TL;DR, charts and an infographic. Why a referral chapter converts opportunities better than any ad budget.",
        body=lambda: P6.ARTICLE1_BODY),
    dict(
        slug='warren-buffett-trust', old='buffett', pub=datetime(2026, 12, 2, 9, 0, tzinfo=TEHRAN),
        read=12, editorial='۴٫۹', img='/assets/img/buffett-hero.jpg',
        special=('ویژهٔ پایگاه دانش', 'Special · Knowledge Base'),
        title_fa='وارن بافیت (۱۹۳۰–۲۰۲۶): مردی که ثابت کرد اعتماد از سرمایه هم سود مرکب می‌خورد',
        title_en="Warren Buffett (1930–2026): the man who proved trust compounds better than capital",
        desc_fa='درگذشت اوراکل اوماها در ۱ دسامبر ۲۰۲۶ در ۹۶ سالگی — مروری جامع بر زندگی، اعداد برکشایر هاتاوی (بازده ~۲۰٪ سالانه، ۱ تریلیون دلار)، پنج اصل سرمایه‌گذاری و هفت درس شبکه‌سازی برای کارآفرینان ایرانی.',
        desc_en="The Oracle of Omaha passed away on December 1, 2026, aged 96 — a comprehensive look at his life, Berkshire's numbers (~20% annualized, $1T), five investment principles and seven networking lessons for Iranian entrepreneurs.",
        tags=[TAG_TAX['warren-buffett'], TAG_TAX['investing'], TAG_TAX['business-trust'], TAG_TAX['leadership'], TAG_TAX['referral-economics']],
        faq=[
            ('وارن بافیت چه زمانی و چگونه درگذشت؟','When and how did Warren Buffett die?',
             'برکشایر هاتاوی سه‌شنبه ۱ دسامبر ۲۰۲۶ اعلام کرد که بافیت، رئیس افتخاری شرکت، در ۹۶ سالگی «آرام و در صلح» درگذشته است.','Berkshire Hathaway announced on Tuesday, December 1, 2026, that Buffett — its Chairman Emeritus — had passed away peacefully at the age of 96.'),
            ('جانشین او کیست؟','Who succeeded him?',
             'گرگ ایبل از ابتدای ۲۰۲۶ مدیریت‌عاملی برکشایر را بر عهده دارد؛ بافیت در دورهٔ انتقال چندساله او را آماده کرد و به‌عنوان رئیس افتخاری ادامه داد.','Greg Abel took over as Berkshire CEO at the start of 2026; Buffett spent years preparing the transition and served as Chairman Emeritus.'),
            ('بازده برکشایر دقیقاً چقدر بود؟','What exactly was Berkshire\'s return?',
             'طبق نامه‌های سالانهٔ برکشایر، بازده مرکب سالانهٔ سهام از ۱۹۶۵ تا ۲۰۲۴ حدود ۲۰٪ بود در برابر حدود ۱۰٪ برای S&P 500 با سود تقسیم.','Per Berkshire\'s annual letters, the compound annual gain from 1965 to 2024 was roughly 20%, versus about 10% for the S&P 500 with dividends.'),
            ('درس شبکه‌سازی بافیت چیست؟','What is Buffett\'s networking lesson?',
             'اعتبارِ او موتور تملک‌ها بود: مالکان شرکت‌های خانوادگی به آبرویش فروش می‌کردند، حتی با یک دست‌دادن. شهرت مثل پول سود مرکب دارد.','His reputation was the acquisition engine: family owners sold to him on trust alone, sometimes on a handshake. Reputation compounds like money.'),
        ],
        hero_sub_fa='اوراکل اوماها در اول دسامبر ۲۰۲۶ در ۹۶ سالگی آرام از دنیا رفت — مروری جامع بر زندگی، اعداد و درس‌های شبکه‌سازی‌ای که برای کارآفرینان ایرانی به جا می‌گذارد.',
        hero_sub_en="The Oracle of Omaha passed away peacefully on December 1, 2026, at 96 — a comprehensive look at his life, numbers and the networking lessons he leaves for Iranian entrepreneurs.",
        body=lambda: P6.BUFFETT_BODY),
    P7.body_02(), P7.body_03(), P7.body_04(), P7.body_05(), P7.body_06(),
    P16.body_08(), P16.body_09(), P16.body_10(), P16.body_11(),
    P17.body_12(), P17.body_13(), P17.body_14(), P17.body_15(),
    P22.body_16(), P22.body_17(), P22.body_18(), P22.body_19(),
    P23.body_20(), P23.body_21(), P23.body_22(), P23.body_23(),
]

def _split_header(body):
    m = re.match(r'\s*(<header class="art-hero[^"]*".*?</header>)', body, re.S)
    if not m:
        return None, body
    return m.group(1), body[m.end():]

_H2_RE = re.compile(r'<h2 class="art-h2" data-en="([^"]*)">([^<]*)</h2>')

def _inject_toc(body):
    items, pos = [], 0
    def repl(m):
        nonlocal pos
        pos += 1
        i = f'sec-{pos}'
        items.append((i, m.group(2), m.group(1)))
        return f'<h2 class="art-h2" id="{i}" data-en="{m.group(1)}">{m.group(2)}</h2>'
    body = _H2_RE.sub(repl, body)
    toc = AL.toc(items)
    idx = body.index('<h2 class="art-h2"')
    return body[:idx] + toc + body[idx:], items

def process_article(a, published):
    """Returns final body html (without header) + hero html + toc items."""
    b = a['body']
    _, raw = _split_header(b() if callable(b) else b)
    body, items = _inject_toc(raw)
    # appendix: FAQ + tags + rating + author + share + related + pager
    idx = published.index(a)
    prev = published[idx-1] if idx > 0 else None
    nxt = published[idx+1] if idx < len(published)-1 else None
    pg = lambda x: (x['slug']+'.html', x['title_fa'], x['title_en']) if x else None
    related = AL.related_cards(related_cards(a, published))
    faq_html = AL.faq_block(a['faq'])
    appendix = (faq_html + AL.tags_block(a['tags']) + AL.rating_widget(a['slug'], a['editorial'])
                + AL.author_box() + AL.share_row('اشتراک‌گذاری مقاله', 'Share this article', a['slug'])
                + related + AL.pager_two(pg(prev), pg(nxt)))
    if '<div class="art-pager">' in body:
        body = re.sub(r'<div class="art-pager">.*?\n</div></section>', appendix + '</div></section>', body, flags=re.S)
    else:
        body = body.replace('</div></section>', appendix + '</div></section>')
    chips = AL.meta_chips(a['pub'], a['read'], a.get('special'))
    hero = AL.art_hero(a['img'], a['title_fa'], a['title_en'],
                       a.get('hero_sub_fa', a['desc_fa']), a.get('hero_sub_en', a['desc_en']), chips, a['title_fa'])
    return hero, body, items

def related_cards(a, pool, n=3):
    scored = []
    for o in pool:
        if o['slug'] == a['slug']: continue
        st = len({t[2] for t in a['tags']} & {t[2] for t in o['tags']})
        scored.append((st, o))
    scored.sort(key=lambda x: -x[0])
    cards = []
    for st, o in scored[:n]:
        d = o['pub']
        cards.append((o['slug']+'.html', o['img'], o['title_fa'], o['title_en'],
                      f"🗓 {AL.fa_date(d, show_time=False)}", f"🗓 {AL.en_date(d, show_time=False)}"))
    return cards

def faq_jsonld(a):
    import json as _json
    qa = [(q_en, re.sub('<[^>]+>', '', a_en)) for q_fa, q_en, a_fa, a_en in a['faq']]
    obj = {'@context': 'https://schema.org', '@type': 'FAQPage', 'inLanguage': 'fa',
           'mainEntity': [{'@type': 'Question', 'name': q,
                           'acceptedAnswer': {'@type': 'Answer', 'text': t}} for q, t in qa]}
    return '<script type="application/ld+json">\n' + _json.dumps(obj, ensure_ascii=False) + '\n</script>'

def article_jsonld(a):
    kw = ', '.join(t[1] for t in a['tags'])
    d = a['pub'].isoformat()
    return ('<script type="application/ld+json">\n{\"@context\":\"https://schema.org\",\"@type\":\"Article\",'
            '\"headline\":\"%s\",\"description\":\"%s\",\"image\":[\"%s%s\"],'
            '\"datePublished\":\"%s\",\"dateModified\":\"%s\",\"inLanguage\":\"fa\",'
            '\"isAccessibleForFree\":true,\"timeRequired\":\"PT%dM\",'
            '\"keywords\":\"%s\",\"articleSection\":\"Networking\",'
            '\"author\":{\"@type\":\"Person\",\"name\":\"امیر متفکر\",\"alternateName\":\"Amir Motefaker\",\"url\":\"https://amirmotefaker.ir\"},'
            '\"publisher\":{\"@type\":\"Organization\",\"name\":\"هم‌افزا | HamAfza\",\"logo\":{\"@type\":\"ImageObject\",\"url\":\"%s/logo/logo-tile.svg\"}},'
            '\"mainEntityOfPage\":{\"@type\":\"WebPage\",\"@id\":\"%s/%s\"}}\n</script>'
            % (a['title_fa'].replace('"',''), a['desc_fa'].replace('"',''), SITE_URL, a['img'], d, d, a['read'], kw, SITE_URL, SITE_URL, a['slug']))

def breadcrumb_jsonld(a):
    return ('<script type="application/ld+json">\n{\"@context\":\"https://schema.org\",\"@type\":\"BreadcrumbList\",'
            '\"itemListElement\":[{\"@type\":\"ListItem\",\"position\":1,\"name\":\"خانه\",\"item\":\"%s\"},'
            '{\"@type\":\"ListItem\",\"position\":2,\"name\":\"پایگاه دانش\",\"item\":\"%s/knowledge\"},'
            '{\"@type\":\"ListItem\",\"position\":3,\"name\":\"%s\",\"item\":\"%s/%s\"}]}\n</script>'
            % (SITE_URL, SITE_URL, a['title_fa'].replace('"',''), SITE_URL, a['slug']))

def stars(editorial):
    v = float(editorial.replace('٫', '.'))
    full = int(v); half = v - full >= 0.5
    s = '★' * full + ('½' if half else '') + ('☆' * (5 - full - (1 if half else 0)))
    return s

def knowledge_body(now):
    """Dynamic Knowledge Hub: full-image cards (image visible, text BELOW), tag filter, teasers."""
    published = [a for a in ARTICLES if a['pub'] <= now]
    upcoming = sorted([a for a in ARTICLES if a['pub'] > now], key=lambda x: x['pub'])
    published.sort(key=lambda x: -x['pub'].timestamp())
    all_tags = {}
    for a in ARTICLES:
        for t in a['tags']: all_tags[t[2]] = t
    chips = ''.join(f'<button class="kb-tf" type="button" data-tag="{slug}" data-en="#{en}">#{fa}</button>'
                    for slug, (fa, en, _) in all_tags.items())
    cards = []
    for i, a in enumerate(published):
        jy = AL.fa_date(a['pub'], False); en_d = AL.en_date(a['pub'], False)
        hh = a['pub'].strftime('%H:%M'); hh_fa = AL._fa_num(hh)
        chips_meta = (f'<span class="art-chip art-chip-soft" data-en="🗓 {en_d} — {hh}">🗓 {jy} — ساعت {hh_fa}</span>'
                      f'<span class="art-chip art-chip-soft" data-en="📖 {a["read"]} min">📖 {AL._fa_num(a["read"])} دقیقه</span>'
                      f'<span class="art-chip art-chip-soft" data-en="✍ Amir Motefaker">✍ امیر متفکر</span>')
        tagchips = ''.join(f'<span class="art-tag" data-tag="{t[2]}" data-en="#{t[1]}">#{t[0]}</span>' for t in a['tags'])
        feat = ' kb-feat-big' if i == 0 else ''
        cards.append(f'''<a class="kb-card reveal{feat}" href="{a['slug']}.html" data-tags="{' '.join(t[2] for t in a['tags'])}">
<div class="kb-card-img"><img src="{a['img']}" alt="{a['title_fa']}" loading="{'eager' if i==0 else 'lazy'}"></div>
<div class="kb-card-body">
<div class="kb-card-chips">{chips_meta}</div>
<h3 data-en="{a['title_en']}">{a['title_fa']}</h3>
<p data-en="{a['desc_en']}">{a['desc_fa']}</p>
<div class="kb-card-tags">{tagchips}</div>
<div class="kb-card-meta"><span class="kb-rate" data-en="⭐ Editorial {AL.lat_num(a['editorial'])}/5">⭐ امتیاز تحریریه {a['editorial']}/۵</span><span class="kb-more" data-en="Read the full article →">خواندن مقالهٔ کامل ←</span></div>
</div></a>''')
    teasers = []
    for a in upcoming:
        teasers.append(f'''<div class="kb-card kb-card-soon reveal">
<div class="kb-card-img"><img src="{a['img']}" alt="{a['title_fa']}" loading="lazy"><span class="kb-soon-badge" data-en="⏳ Publishing soon">⏳ به‌زودی</span></div>
<div class="kb-card-body">
<div class="kb-publish-line" data-en="⏰ Auto-publishing: {AL.en_date(a['pub'])}">⏰ انتشار خودکار: {AL.fa_date(a['pub'])}</div>
<h3 data-en="{a['title_en']}">{a['title_fa']}</h3>
<p data-en="{a['desc_en']}">{a['desc_fa']}</p>
<div class="kb-card-meta"><span class="kb-rate" data-en="✍ Amir Motefaker · Sat/Mon/Wed 08:00">✍ امیر متفکر · شنبه/دوشنبه/چهارشنبه ۸ صبح</span></div>
</div></div>''')
    next_pub = min([a['pub'] for a in upcoming], default=None)
    cadence = ('<p class="kb-cadence reveal" data-en="📅 A new in-depth article every Saturday, Monday &amp; Wednesday at 08:00 Tehran — publishing is fully automated.">📅 هر شنبه، دوشنبه و چهارشنبه ساعت ۰۸:۰۰ صبح یک مقالهٔ جامع، کامل و مرتبط با هم‌افزا — انتشار کاملاً خودکار.</p>'
               if next_pub else '')
    return f'''<header class="page-head"><div class="container">
<span class="kicker reveal" data-en="KNOWLEDGE BASE">پایگاه دانش</span>
<h1 class="reveal" data-en-html="Practical articles for <span class='grad-txt'>entrepreneurs</span> and managers">مقالات کاربردی برای <span class="grad-txt">کارآفرینان</span> و مدیران کسب‌وکار</h1>
<p class="hero-sub reveal" data-en="Every article comes with a manager's summary, charts and infographics — bilingual, written by Amir Motefaker, founder of HamAfza. Persian text is authoritative.">هر مقاله با خلاصهٔ مدیریتی، نمودار و اینفوگرافی همراه است — دوزبانه، به قلم امیر متفکر، بنیان‌گذار هم‌افزا. متن فارسی ملاک است.</p>
<div class="kb-filter reveal"><button class="kb-tf on" type="button" data-tag="all" data-en="All">همه</button>{chips}</div>
{cadence}
</div></header>
<section><div class="container" style="max-width:1020px">
<div class="kb-grid">{"".join(cards)}</div>
{"".join(teasers)}
</div></section>'''

def rss(now):
    published = sorted([a for a in ARTICLES if a['pub'] <= now], key=lambda x: -x['pub'].timestamp())
    items = []
    for a in published:
        items.append(f'''<item><title>{a['title_fa']}</title>
<link>{SITE_URL}/{a['slug']}</link>
<guid isPermaLink="true">{SITE_URL}/{a['slug']}</guid>
<pubDate>{a['pub'].strftime('%a, %d %b %Y %H:%M:%S %z')}</pubDate>
<description>{a['desc_fa']}</description>
<author>امیر متفکر (amirmotefaker.ir)</author>
<category>{', '.join(t[1] for t in a['tags'])}</category></item>''')
    return f'''<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0" xmlns:atom="http://www.w3.org/2005/Atom"><channel>
<title>پایگاه دانش هم‌افزا | HamAfza Knowledge Base</title>
<link>{SITE_URL}/knowledge</link>
<atom:link href="{SITE_URL}/rss.xml" rel="self" type="application/rss+xml"/>
<description>هر شنبه، دوشنبه و چهارشنبه ساعت ۸ صبح یک مقالهٔ جامع شبکه‌سازی و توسعهٔ B2B به قلم امیر متفکر</description>
<language>fa</language><lastBuildDate>{now.strftime('%a, %d %b %Y %H:%M:%S %z')}</lastBuildDate>
{''.join(items)}
</channel></rss>'''
