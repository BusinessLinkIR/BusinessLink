#!/usr/bin/env python3
"""BL monogram logo for BusinessLink (HamAfza) — B linked to L via extended mid-bar (the 'Link')."""
import os
import uharfbuzz as hb
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.misc.transform import Transform
import cairosvg

ASSETS = '/home/z/my-project/scripts/assets'
OUT = '/home/z/my-project/download/logo'
os.makedirs(OUT, exist_ok=True)

TEAL, BLUE, PURPLE, INK, BG = '#2DD4A8', '#4FA8F8', '#8B7CF8', '#04121C', '#070B14'
MUTED, DIM, TXT = '#9AA7BF', '#6B7A96', '#EAF0FA'

# ---------- text shaping (Persian + Latin) ----------
_c = {}
def _font(p):
    if p not in _c:
        blob = hb.Blob.from_file_path(p); face = hb.Face(blob); f = hb.Font(face)
        tt = TTFont(p)
        _c[p] = (f, tt.getGlyphSet(), tt.getGlyphOrder(), tt['head'].unitsPerEm)
    return _c[p]

def shape(text, fp, px):
    f, gs, order, upem = _font(fp)
    buf = hb.Buffer(); buf.add_str(text); buf.guess_segment_properties()
    hb.shape(f, buf)
    s = px / upem; paths = []; x = 0.0
    for info, pos in zip(buf.glyph_infos, buf.glyph_positions):
        pen = SVGPathPen(gs)
        tp = TransformPen(pen, Transform(s, 0, 0, -s, x + pos.x_offset * s, pos.y_offset * s))
        gs[order[info.codepoint]].draw(tp)
        d = pen.getCommands()
        if d: paths.append(d)
        x += pos.x_advance * s
    return ' '.join(paths), x

FA_XB = os.path.join(ASSETS, 'Vazirmatn-ExtraBold.ttf')

# ---------- the BL mark (viewBox 0 0 100 100), stroke-built ----------
def mark(fg, link, sw=11):
    return f'''<g fill="none" stroke-linecap="round" stroke-linejoin="round" stroke-width="{sw}">
<path d="M19 18 V82" stroke="{fg}"/>
<path d="M19 18 H48 A16 16 0 0 1 48 50" stroke="{fg}"/>
<path d="M19 82 H52 A16 16 0 0 0 52 50 H19" stroke="{fg}"/>
<path d="M78 18 V82 H94" stroke="{fg}"/>
<path d="M19 50 H78" stroke="{link}"/>
</g>'''

def mark_svg(fg=INK, link=TEAL, bg=None, rx=16):
    b = f'<rect width="100" height="100" rx="{rx}" fill="{bg}"/>' if bg else ''
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100" role="img" aria-label="BusinessLink monogram">{b}{mark(fg, link)}</svg>'

# files
open(f'{OUT}/logo-mark.svg', 'w').write(mark_svg(INK, TEAL))                      # light surfaces
open(f'{OUT}/logo-mark-white.svg', 'w').write(mark_svg(TXT, TEAL))                # dark surfaces
open(f'{OUT}/logo-mark-color.svg', 'w').write(
    f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100"><g fill="none" stroke-linecap="round" stroke-linejoin="round" stroke-width="11"><path d="M19 18 V82" stroke="{BLUE}"/><path d="M19 18 H48 A16 16 0 0 1 48 50" stroke="{BLUE}"/><path d="M19 82 H52 A16 16 0 0 0 52 50" stroke="{BLUE}"/><path d="M78 18 V82 H94" stroke="{PURPLE}"/><path d="M19 50 H78" stroke="{TEAL}"/></g></svg>')
favicon = mark_svg(TXT, TEAL, bg=BG)
open('/home/z/my-project/download/favicon.svg', 'w').write(favicon)

# lockup: mark + هم‌افزا + caption
def lockup(fg_text, sub_color, fname):
    word_d, word_w = shape('هم‌افزا', FA_XB, 52)
    cap_d, cap_w = shape('BUSINESSLINK.IR', FA_XB, 13)
    text_w = max(word_w, cap_w)
    W = int(24 + 100 + 30 + text_w + 24)
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} 108">
<g transform="translate(24,4)" fill="none" stroke-linecap="round" stroke-linejoin="round" stroke-width="11"><path d="M19 18 V82" stroke="{fg_text}"/><path d="M19 18 H48 A16 16 0 0 1 48 50" stroke="{fg_text}"/><path d="M19 82 H52 A16 16 0 0 0 52 50" stroke="{fg_text}"/><path d="M78 18 V82 H94" stroke="{fg_text}"/><path d="M19 50 H78" stroke="{TEAL}"/></g>
<g transform="translate(154,58)"><path d="{word_d}" fill="{fg_text}" fill-rule="nonzero"/></g>
<g transform="translate(156,92)"><path d="{cap_d}" fill="{sub_color}" fill-rule="nonzero"/></g>
</svg>'''

open(f'{OUT}/logo-lockup-dark.svg', 'w').write(lockup(TXT, DIM, 'dark'))
open(f'{OUT}/logo-lockup-light.svg', 'w').write(lockup(INK, '#5E6E88', 'light'))

# PNG exports
import cairosvg
def render(svg, path, w, h=None, bg=None):
    cairosvg.svg2png(bytestring=svg.encode(), write_to=path, output_width=w,
                     output_height=h, background_color=bg)
render(mark_svg(INK, TEAL), f'{OUT}/logo-mark-512.png', 512, 512)
render(mark_svg(INK, TEAL), f'{OUT}/logo-mark-192.png', 192, 192)
render(favicon, '/home/z/my-project/download/favicon-32.png', 32, 32)
render(favicon, '/home/z/my-project/download/favicon-16.png', 16, 16)
render(favicon, '/home/z/my-project/download/favicon-192.png', 192, 192)
render(favicon, '/home/z/my-project/download/apple-touch-icon.png', 180, 180)

# og-image 1200x630
def og():
    word_d, word_w = shape('هم‌افزا', FA_XB, 92)
    tag_d, tag_w = shape('بزرگ‌ترین سازمان شبکه‌سازی ایران', FA_XB, 32)
    sub_d, sub_w = shape('BUSINESSLINK.IR — IRAN\'S NETWORKING ORGANIZATION', FA_XB, 20)
    W, H = 1200, 630
    mx, my, ms = (W-176)/2, 70, 1.76
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}">
<rect width="{W}" height="{H}" fill="{BG}"/>
<rect x="0" y="0" width="{W}" height="8" fill="{TEAL}"/>
<rect x="{W*0.33:.0f}" y="0" width="{W*0.34:.0f}" height="8" fill="{BLUE}"/>
<rect x="{W*0.66:.0f}" y="0" width="{W*0.34:.0f}" height="8" fill="{PURPLE}"/>
<g transform="translate({mx:.0f},{my}) scale({ms})">{mark(TXT, TEAL)}</g>
<g transform="translate({(W-word_w)/2:.0f},372)"><path d="{word_d}" fill="{TXT}" fill-rule="nonzero"/></g>
<rect x="{(W-3*26-2*10)/2:.0f}" y="418" width="26" height="6" rx="3" fill="{TEAL}"/>
<rect x="{(W-3*26-2*10)/2+36:.0f}" y="418" width="26" height="6" rx="3" fill="{BLUE}"/>
<rect x="{(W-3*26-2*10)/2+72:.0f}" y="418" width="26" height="6" rx="3" fill="{PURPLE}"/>
<g transform="translate({(W-tag_w)/2:.0f},492)"><path d="{tag_d}" fill="{MUTED}" fill-rule="nonzero"/></g>
<g transform="translate({(W-sub_w)/2:.0f},560)"><path d="{sub_d}" fill="{DIM}" fill-rule="nonzero"/></g>
</svg>'''
og_svg = og()
open(f'{OUT}/og-image.svg', 'w').write(og_svg)
render(og_svg, '/home/z/my-project/download/og-image.png', 1200, 630)

# preview sheet
from PIL import Image
cairosvg.svg2png(bytestring=lockup(TXT, DIM, 'd').encode(), write_to='/tmp/lk-dark.png', output_width=560)
cairosvg.svg2png(bytestring=lockup(INK, '#5E6E88', 'l').encode(), write_to='/tmp/lk-light.png', output_width=560)
cairosvg.svg2png(bytestring=og_svg.encode(), write_to='/tmp/og-s.png', output_width=520)
sheet = Image.new('RGB', (1140, 700), (245, 247, 251))
m = Image.open(f'{OUT}/logo-mark-192.png').convert('RGBA')
sheet.paste(m, (20, 20), m)
d = Image.new('RGBA', (192, 192), (7, 11, 20, 255)); d.alpha_composite(Image.open(f'{OUT}/logo-mark-192.png').convert('RGBA'))
sheet.paste(d.convert('RGB'), (20, 230))
sheet.paste(Image.open('/home/z/my-project/download/favicon-192.png').convert('RGB'), (20, 440))
y = 20
for p in ['/tmp/lk-dark.png', '/tmp/lk-light.png']:
    im = Image.open(p).convert('RGBA')
    bgc = Image.new('RGBA', im.size, (7, 11, 20, 255) if 'dark' in p else (255, 255, 255, 255))
    bgc.alpha_composite(im)
    sheet.paste(bgc.convert('RGB'), (240, y)); y += 150
sheet.paste(Image.open('/tmp/og-s.png').convert('RGB'), (240, 330))
sheet.save('/tmp/bl-sheet.jpg', quality=82)
print('BL logo generated OK')
