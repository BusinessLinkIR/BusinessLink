#!/usr/bin/env python3
"""Find visible English sentences in built HTML pages (html.parser-based).
Uses html.parser so quoted attribute values (data-en / data-en-html) are parsed
correctly; only text that actually RENDERS on the page is examined.
Whitelists legit English: source citations, resource titles, brand terms.
"""
import sys, re, glob
from html.parser import HTMLParser
import html as H

SITE = sys.argv[1] if len(sys.argv) > 1 else '/home/z/my-project/github-repo'

ALLOW = re.compile(
    r'^(BNI|GAINS|CLV|SEO|GEO|B2B|B2C|FAQ|CTA|KPI|SOP|LLM|LLMs|AI|RSS|URL|JSON|LD|HTML|CSS|'
    r'BusinessLink|HamAfza|Nielsen|Wharton|Gallup|Harvard|Bacon|Dunbar|Schmitt|Skiera|Van|den|Bulte|'
    r'Journal|Marketing|Sales|Management|Academy|Frontiers|Psychology|Pew|Research|LinkedIn|Google|'
    r'ChatGPT|Gemini|Perplexity|Amir|Motefaker|amirmotefaker|Iran|Business|Review|Study|Trust|'
    r'Advertising|Programs?|Customer|Value|Engagement|Competitive|Edge|Advancing|Workplace|'
    r'Loneliness|Member|Success|Traffic|Lights|Closed|Thank|You|For|Power|One|The|and|of|in|to|'
    r'a|an|A|An|The|Group|Center|Report|Global|Consumer|Online|Social|Mobile|Wave|i[a-z]*)$', re.I)

class V(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.chunks = []
        self.skip = 0
    def handle_starttag(self, tag, attrs):
        if tag in ('script', 'style'): self.skip += 1
        self.current = dict(attrs) if tag in ('p','h1','h2','h3','h4','span','div','td','th','a','li','button','footer','figcaption') else getattr(self,'current',{})
    def handle_endtag(self, tag):
        if tag in ('script', 'style'): self.skip = max(0, self.skip-1)
    def handle_data(self, d):
        if self.skip: return
        self.chunks.append(d)

def runs_of(text):
    out = []
    for m in re.finditer(r"[A-Za-z][A-Za-z'’%$&@.,;:%()\[\]/+±–-]*(?:\s+[A-Za-z0-9][A-Za-z'’%$&@.,;:%()\[\]/+±–-]*){3,}", text):
        s = ' '.join(m.group(0).split())
        words = re.findall(r"[A-Za-z]+", s)
        if len(words) >= 4:
            noname = [w for w in words if not ALLOW.match(w)]
            if len(noname) >= 2:
                out.append(s)
    return out

probs = 0
for f in sorted(glob.glob(f'{SITE}/*.html')):
    src = open(f, encoding='utf-8').read()
    p = V(); p.feed(src)
    text = re.sub(r'\s+', ' ', ' '.join(p.chunks))
    rr = runs_of(text)
    if rr:
        probs += 1
        print(f'--- {f.split("/")[-1]}: {len(rr)} run(s)')
        for r in rr[:6]: print('    >', r[:120])
print(f'\nPAGES WITH VISIBLE LATIN: {probs}')
