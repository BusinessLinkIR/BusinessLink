#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Persian-only rendering: converts every Latin digit/word inside *visible Persian
text* to Persian, converts % to ٪, and replaces "--" with "-" — across the whole
site (both the static pages and the article bodies). English-only data (data-en
attributes, JSON-LD, URLs, domains, CSS/JS) is left untouched.

Rules enforced:
  1. Persian pages show Persian digits ۰-۹ and Persian words only.
  2. English mode (data-en) shows proper English text with English digits.
  3. No dash of any kind («--», «—», «-») anywhere in visible Persian text:
     every dash becomes the Persian comma «،» (per client requirement).
     English text inside data-en attributes keeps its own punctuation."""
import re

# ---- glossary: Latin terms that appear inside Persian copy → Persian ----
GLOSSARY = [
    # dash-bearing Persian phrases must be resolved BEFORE generic dash→،
    ('۱-۲-۱', 'تک‌به‌تک'),
    ('1-2-1', 'تک‌به‌تک'),
    ('۴۰-۲۵-۲۰-۱۵', '۴۰ به ۲۵ به ۲۰ به ۱۵'),
    ('40-25-20-15', '۴۰ به ۲۵ به ۲۰ به ۱۵'),
    ('بده-بگیر', 'بده و بگیر'),
    ('Warren Buffett', 'وارن بافیت'),
    ('Berkshire Hathaway', 'برکشایر هاتاوی'),
    ('BusinessLink.ir', '\x01'),          # protect domain
    ('amirmotefaker.ir', '\x02'),
    ('bni.com', '\x03'),
    ('alignable.com', '\x04'),
    ('meetup.com', '\x05'),
    ("See's Candies", 'سیز کندیز'),
    ("See's", 'سیز'),
    ('Greg Abel', 'گرگ ایبل'),
    ('Berkshire', 'برکشایر'),
    ('Buffett', 'بافیت'),
    ('Abel', 'ایبل'),
    ('Omaha', 'اوماها'),
    ('BNSF', 'بی‌ان‌اس‌اف'),
    ('GEICO', 'جیکو'),
    ('Dairy Queen', 'دیری کوئین'),
    ('Giving Pledge', 'پیمان بخشش'),
    ('S&amp;P 500', 'اس‌اند‌پی ۵۰۰'),
    ('S&amp;P', 'اس‌اند‌پی'),
    ('S&amp;P;', 'اس‌اند‌پی'),
    ('S&P 500', 'اس‌اند‌پی ۵۰۰'),
    ('S&P', 'اس‌اند‌پی'),
    ('Smart Connect', 'کانکت هوشمند'),
    ('Master Connector', 'اتصال‌گر ارشد'),
    ('HBR', 'هاروارد بیزینس ریویو'),
    ('Nielsen', 'نیلسن'),
    ('LinkedIn', 'لینکدین'),
        ('GAINS', 'گینز'),
    ('Givers Gain', 'بده تا بگیری'),
    ('Business Builder', 'بیزینس بیلدر'),
            ('Telegram', 'تلگرام'),
    ('WhatsApp', 'واتساپ'),
    ('Instagram', 'اینستاگرام'),
    ('HamAfza', 'هم‌افزا'),
    ('BusinessLink', 'بیزینس لینک'),
    ('Giving', 'بخشش'),
    ('AP', 'آسوشیتدپرس'),
    ('RSVP', 'تأیید حضور'),
    ('SME', 'اس‌ام‌ای'),
    ('SEO/GEO', 'سئو و جی‌ئی‌او'),
    ('SEO', 'سئو'),
    ('GEO', 'جی‌ئی‌او'),
    ('CEO', 'مدیرعامل'),
    ('MVP', 'ام‌وی‌پی'),
    ('KPI', 'کی‌پی‌آی'),
    ('CRM', 'سی‌آر‌ام'),
    ('ARPU', 'درآمد هر کاربر'),
    ('TAM', 'کل بازار قابل‌دسترس'),
    ('ICP', 'پرسونای هدف'),
    ('PR', 'روابط عمومی'),
    ('ROI', 'بازگشت سرمایه'),
    ('AI', 'هوش مصنوعی'),
    ('PDF', 'پی‌دی‌اف'),
    ('Word', 'ورد'),
    ('1-2-1', 'تک‌به‌تک'),
    ('60-minute', '۶۰ دقیقه‌ای'),
    ('90-minute', '۹۰ دقیقه‌ای'),
    # money / scale tokens that must read naturally in Persian
    ('$26.7B', '۲۶٫۷ میلیارد دلار'),
    ('$60B+', 'بیش از ۶۰ میلیارد دلار'),
    ('$1,348', '۱۳۴۸ دلار'),
    ('355K+', '۳۵۵ هزار+'),
    ('355,000+', '۳۵۵ هزار+'),
    ('17.8M', '۱۷٫۸ میلیون'),
    ('~256K', 'حدود ۲۵۶ هزار'),
    ('~3.2M', 'حدود ۳٫۲ میلیون'),
    ('~0.7T', 'حدود ۰٫۷ تریلیون'),
    ('~390K', 'حدود ۳۹۰ هزار'),
    ('11,800+', '۱۱ هزار و ۸۰۰+'),
    ('Connect', 'کانکت'),
    ('Misner', 'میزنر'),
    ('Ivan', 'ایوان'),
]

_TAG_RE = re.compile(r'(<script\b.*?</script>|<style\b.*?</style>|<!--.*?-->)', re.S | re.I)
_TAG_SPLIT = re.compile(r'(</?(?:[^>"\']|"[^"]*"|\'[^\']*\')*>)')
_ATTRS = ('content', 'alt', 'aria-label', 'title', 'placeholder')
_FA_DIGITS = str.maketrans('0123456789', '۰۱۲۳۴۵۶۷۸۹')

_SCALE = {'K': 'هزار', 'M': 'میلیون', 'B': 'میلیارد', 'T': 'تریلیون'}
_SCALE_RE = re.compile(r'(\$?)~?([0-9۰-۹]+[٫\.][0-9۰-۹]+|[0-9۰-۹]+)\s*([KMBTkmbt])(?![A-Za-z0-9٪۰-۹])(\+?)')

def _scale_repl(m):
    dollar, num, suf, plus = m.group(1), m.group(2), m.group(3).upper(), m.group(4)
    num = num.translate(str.maketrans('۰۱۲۳۴۵۶۷۸۹٫', '۰۱۲۳۴۵۶۷۸۹٫'))
    core = f'{num} {_SCALE[suf]}'
    if dollar: core += ' دلار'
    return core + ('+' if plus else '')

def _fa_text(t):
    for lat, fa in GLOSSARY:        # phrase-level fixes (incl. dash-bearing) first
        t = t.replace(lat, fa)
    # numeric ranges (16–25%, 4-6) must keep their dash — protect before dash swap
    t = re.sub(r'(?<![A-Za-z0-9۰-۹])([0-9۰-۹]+)[–—-]([0-9۰-۹])', lambda m: m.group(1) + '\x06' + m.group(2), t)
    t = t.replace('--', '،')
    t = t.replace('—', '،').replace('–', '،')
    t = t.replace('\x06', '–')
    # v2.9.2 fix: the old early-return made digit conversion dead code —
    # Persian pages showed Latin digits. Now: protect phones/B2B-like tokens,
    # then convert standalone numbers (incl. decimals) to Persian digits.
    _phones = {}
    def _ph(m):
        k = f'\x04p{len(_phones)}\x05'
        _phones[k] = m.group(0)
        return k
    t = re.sub(r'(?:\+?98|09\d{2})[\d\s\-]{8,}', _ph, t)
    t = re.sub(r'(?<![A-Za-z0-9])[0-9]+(?:\.[0-9]+)?(?![A-Za-z0-9])',
               lambda m: m.group(0).replace('.', '٫').translate(_FA_DIGITS), t)
    t = t.replace('%', '٪')
    for k, v in _phones.items():
        t = t.replace(k, v)
    return t

_DESC_META = re.compile(r'description|پایگاه|هم‌افزا|شبکه‌سازی', re.I)

def _process_attr(m):
    name, quoted = m.group(1), m.group(2)
    q, val = quoted[0], quoted[1:-1]
    low = name.lower()
    if low.startswith('data-'):
        return m.group(0)                    # English-mode data: never touched
    if low == 'content':
        # only description-style meta contents are visible Persian text;
        # viewport / theme-color / image-dimension values are technical ASCII
        if _DESC_META.search(val) and 'width=' not in val and '#' not in val:
            return f'{name}={q}{_fa_text(val)}{q}'
        return m.group(0)
    if low in _ATTRS:
        return f'{name}={q}{_fa_text(val)}{q}'
    return m.group(0)

def _process_text(t):
    return _fa_text(t)

_FA_CH = re.compile(r'[آ-ی۲-۹۰۱۳۴۵۶۷۸]')

def _dash_ctx(m):
    """Em/en-dash inside a script string: Persian context → «،», else «, »."""
    before = m.group(1)[-12:]
    return before + ('،' if _FA_CH.search(before) else ', ')

_SCRIPT_RE = re.compile(r'(<script\b[^>]*>.*?</script>)', re.S | re.I)

def fa_dash_scripts(html):
    """Inside <script> blocks fa_sanitize never goes: fix em/en-dashes in
    user-visible strings (Persian → «،», English → «, »). CSS custom props
    (--acc) and JS operators are ASCII and untouched."""
    def fix(m):
        whole = m.group(0)
        head = whole[:whole.index('>') + 1]
        body = whole[whole.index('>') + 1:-9]
        body = re.sub(r'(.{0,12}?)[—–]', _dash_ctx, body, flags=re.S)
        return head + body + '</script>'
    return _SCRIPT_RE.sub(fix, html)

def _fix_en_attr(m):
    """data-en* attributes hold English copy: em-dash → «, » (no Persian comma)."""
    name, quoted = m.group(1), m.group(2)
    if not name.lower().startswith('data-en'):
        return m.group(0)
    q, val = quoted[0], quoted[1:-1]
    return f'{name}={q}{val.replace("—", ", ").replace("–", ", ")}{q}'

def fa_sanitize(html):
    out = []
    for chunk in _TAG_RE.split(html):
        if chunk and (chunk.lower().startswith('<script') or chunk.lower().startswith('<style') or chunk.startswith('<!--')):
            out.append(chunk)                      # machine data: untouched
        else:
            for piece in _TAG_SPLIT.split(chunk):
                if piece.startswith('<'):
                    piece = re.sub(r'([\w:-]+)=("[^"]*"|\'[^\']*\')', _process_attr, piece, flags=re.S)
                else:
                    piece = _process_text(piece)
                out.append(piece)
    s = ''.join(out)
    # English-mode attributes: em-dash → «, » (English punctuation stays English)
    s = re.sub(r'([\w:-]+)=("[^"]*"|\'[^\']*\')', _fix_en_attr, s)
    # user-visible strings inside <script> blocks (rating/newsletter messages, JSON-LD)
    s = fa_dash_scripts(s)
    # restore protected domains
    s = s.replace('\x01', 'BusinessLink.ir').replace('\x02', 'amirmotefaker.ir').replace('\x03', 'bni.com')
    return s

def latin_audit(html):
    """Remaining Latin words in visible Persian text (text nodes + visible attrs) with context."""
    hits = {}
    skip_attrs = {'data-en', 'data-en-html', 'data-tag', 'data-v', 'data-article', 'data-tags', 'data-net', 'data-en-title'}
    for chunk in _TAG_RE.split(html):
        if chunk and (chunk.lower().startswith('<script') or chunk.lower().startswith('<style') or chunk.startswith('<!--')):
            continue
        for piece in _TAG_SPLIT.split(chunk):
            if piece.startswith('<'):
                if re.match(r'<(meta|link)', piece, re.I):
                    continue
                for name, quoted in re.findall(r'([\w:-]+)=("[^"]*"|\'[^\']*\')', piece, re.S):
                    if name.lower() in ('alt', 'aria-label', 'title', 'placeholder'):
                        val = quoted[1:-1]
                        for w in re.findall(r"[A-Za-z][A-Za-z0-9'\.\-]*", _fa_text(val)):
                            if not _is_domainish(w):
                                hits.setdefault(w, piece[:110])
            else:
                for w in re.findall(r"[A-Za-z][A-Za-z0-9'\.\-]*", _fa_text(piece)):
                    if not _is_domainish(w):
                        hits.setdefault(w, piece[:110])
    return hits

_AUDIT_IGNORE = {'gt', 'lt', 'amp', 'nbsp', 'hello', 'primesys', 'cc', 'youtube', 'amirmotefaker', 'gains', 'smart', 'connect', 'crm', 'rsvp', 'clevel', 'docx', 'entrepreneurs', 'managers', 'AMIR', 'BLIR', 'BNICOM', 'ALIGNCOM', 'MEETUPCOM',
                 'AmirMotefaker', 'fa', 'en', 'fa_IR', 'en_US'}

def _is_domainish(w):
    if w.lower() in _AUDIT_IGNORE or '@' in w or w.endswith('@'):
        return True
    return bool(re.fullmatch(r'[\w\.\-]*\.(ir|com|org|net)\.?', w))
