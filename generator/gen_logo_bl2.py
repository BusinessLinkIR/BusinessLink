#!/usr/bin/env python3
"""BL logo v2 — very simple, professional, filled geometric BL in brand teal #85ced1."""
import os
import uharfbuzz as hb
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.misc.transform import Transform
import cairosvg
from PIL import Image

ASSETS = '/home/z/my-project/scripts/assets'
OUT = '/home/z/my-project/download/logo'
os.makedirs(OUT, exist_ok=True)

BRAND = '#85ced1'
NAVY, TXT, MUTED, DIM = '#0A1622', '#EAF0FA', '#9AA7BF', '#6B7A96'
TEAL_DARK = '#2E9AA6'  # readable teal for light surfaces

# ---------- shaping ----------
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

# ---------- the mark: solid geometric BL (filled, evenodd counters) ----------
# viewBox 0 0 116 100 ; B: 17..67, L: 77..99 ; equal-weight, tight kerning
B_PATH = ('M17 18 H50 C62 18 67 23 67 34 C67 43.5 62.5 49 53 50 '
          'C62.5 51 67 56.5 67 66 C67 77 62 82 50 82 H17 Z '
          'M30 27 H47.5 C53.5 27 55.5 30 55.5 34 C55.5 38 53.5 41 47.5 41 H30 Z '
          'M30 59 H47.5 C53.5 59 55.5 62 55.5 66 C55.5 70 53.5 73 47.5 73 H30 Z')
L_PATH = 'M77 18 H90 V69 H99 V82 H77 Z'

def mark(color, extra=''):
    return (f'<g fill="{color}" fill-rule="evenodd">{extra}'
            f'<path d="{B_PATH}"/><path d="{L_PATH}"/></g>')

def mark_svg(color=NAVY, bg=None, rx=22):
    b = f'<rect width="100" height="100" rx="{rx}" fill="{bg}"/>' if bg else ''
    sc = 0.66 if bg else 1
    tx = (100 - 116 * sc) / 2 if bg else 0
    ty = (100 - 100 * sc) / 2 if bg else 0
    inner = mark(color).replace('<g ', f'<g transform="translate({tx:.1f},{ty:.1f}) scale({sc})" ', 1) if bg else mark(color)
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100" role="img" aria-label="BusinessLink BL">{b}{inner}</svg>'

def mark_svg_116(color=NAVY):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 116 100">{mark(color)}</svg>'

# standalone marks
open(f'{OUT}/logo-mark.svg', 'w').write(mark_svg_116(NAVY))            # light surfaces
open(f'{OUT}/logo-mark-white.svg', 'w').write(mark_svg_116(TXT))       # dark surfaces
# tile (app icon / header chip): brand teal + navy letters
grad = ('<defs><linearGradient id="tg" x1="0" y1="0" x2="1" y2="1">'
        f'<stop offset="0" stop-color="{BRAND}"/><stop offset="1" stop-color="#4FA3B8"/>'
        '</linearGradient></defs>')
tile = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100">{grad}'
        f'<rect width="100" height="100" rx="24" fill="url(#tg)"/>'
        f'<g transform="translate(11.2,17) scale(0.66)" fill="#07131F" fill-rule="evenodd">'
        f'<path d="{B_PATH}"/><path d="{L_PATH}"/></g></svg>')
open(f'{OUT}/logo-tile.svg', 'w').write(tile)

favicon = tile
open('/home/z/my-project/download/favicon.svg', 'w').write(favicon)

# ---------- lockups ----------
def lockup(fg_text, sub_color):
    word_d, word_w = shape('هم‌افزا', FA_XB, 52)
    cap_d, cap_w = shape('BUSINESSLINK.IR', FA_XB, 12)
    text_w = max(word_w, cap_w)
    W = int(20 + 116 + 26 + text_w + 22)
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} 106">
<g transform="translate(20,3) scale(0.864)" fill="{fg_text}" fill-rule="evenodd"><path d="{B_PATH}"/><path d="{L_PATH}"/></g>
<g transform="translate(146,56)"><path d="{word_d}" fill="{fg_text}" fill-rule="nonzero"/></g>
<g transform="translate(148,88)"><path d="{cap_d}" fill="{BRAND if fg_text==TXT else TEAL_DARK}" fill-rule="nonzero"/></g>
</svg>'''

open(f'{OUT}/logo-lockup-dark.svg', 'w').write(lockup(TXT, DIM))
open(f'{OUT}/logo-lockup-light.svg', 'w').write(lockup(NAVY, '#5E6E88'))

# ---------- og-image (1200x630) ----------
def og():
    word_d, word_w = shape('هم‌افزا', FA_XB, 92)
    tag_d, tag_w = shape('بزرگ‌ترین سازمان شبکه‌سازی ایران', FA_XB, 30)
    sub_d, sub_w = shape('BUSINESSLINK.IR — IRAN\'S NETWORKING ORGANIZATION', FA_XB, 19)
    W, H = 1200, 630
    ms = 1.7
    mw = 116 * ms
    mx, my = (W - mw) / 2, 66
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}">
<rect width="{W}" height="{H}" fill="#070B14"/>
<rect x="0" y="0" width="{W}" height="8" fill="{BRAND}"/>
<rect x="{W*0.33:.0f}" y="0" width="{W*0.34:.0f}" height="8" fill="#4FA8F8"/>
<rect x="{W*0.66:.0f}" y="0" width="{W*0.34:.0f}" height="8" fill="#8B7CF8"/>
<g transform="translate({mx:.0f},{my}) scale({ms})" fill="{TXT}" fill-rule="evenodd"><path d="{B_PATH}"/><path d="{L_PATH}"/></g>
<g transform="translate({(W-word_w)/2:.0f},368)"><path d="{word_d}" fill="{TXT}" fill-rule="nonzero"/></g>
<rect x="{(W-3*26-2*10)/2:.0f}" y="414" width="26" height="6" rx="3" fill="{BRAND}"/>
<rect x="{(W-3*26-2*10)/2+36:.0f}" y="414" width="26" height="6" rx="3" fill="#4FA8F8"/>
<rect x="{(W-3*26-2*10)/2+72:.0f}" y="414" width="26" height="6" rx="3" fill="#8B7CF8"/>
<g transform="translate({(W-tag_w)/2:.0f},486)"><path d="{tag_d}" fill="{MUTED}" fill-rule="nonzero"/></g>
<g transform="translate({(W-sub_w)/2:.0f},552)"><path d="{sub_d}" fill="{DIM}" fill-rule="nonzero"/></g>
</svg>'''
og_svg = og()
open(f'{OUT}/og-image.svg', 'w').write(og_svg)

def render(svg, path, w, h=None):
    cairosvg.svg2png(bytestring=svg.encode(), write_to=path, output_width=w, output_height=h)
render(mark_svg_116(NAVY), f'{OUT}/logo-mark-512.png', 512, 440)
render(mark_svg_116(NAVY), f'{OUT}/logo-mark-192.png', 192, 166)
render(favicon, '/home/z/my-project/download/favicon-32.png', 32, 32)
render(favicon, '/home/z/my-project/download/favicon-16.png', 16, 16)
render(favicon, '/home/z/my-project/download/favicon-192.png', 192, 192)
render(favicon, '/home/z/my-project/download/apple-touch-icon.png', 180, 180)
render(og_svg, '/home/z/my-project/download/og-image.png', 1200, 630)

# ---------- preview sheet ----------
dk = Image.new('RGBA', (300, 300), (7, 11, 20, 255))
cairosvg.svg2png(bytestring=mark_svg_116(TXT).encode(), write_to='/tmp/m-dark.png', output_width=220, output_height=190)
dk.alpha_composite(Image.open('/tmp/m-dark.png'), (40, 55))
cairosvg.svg2png(bytestring=tile.encode(), write_to='/tmp/m-tile.png', output_width=220, output_height=220)
cairosvg.svg2png(bytestring=mark_svg_116(NAVY).encode(), write_to='/tmp/m-light.png', output_width=220, output_height=190)
cairosvg.svg2png(bytestring=lockup(TXT, DIM).encode(), write_to='/tmp/lk-dark.png', output_width=520)
cairosvg.svg2png(bytestring=lockup(NAVY, '#5E6E88').encode(), write_to='/tmp/lk-light.png', output_width=520)
cairosvg.svg2png(bytestring=og_svg.encode(), write_to='/tmp/og-s.png', output_width=520)

sheet = Image.new('RGB', (1120, 660), (240, 243, 248))
sheet.paste(Image.open('/tmp/m-light.png').convert('RGB'), (20, 40))       # navy on light
d2 = Image.open('/tmp/m-tile.png').convert('RGBA'); sheet.paste(d2, (20, 260), d2)
sheet.paste(dk.convert('RGB'), (270, 20))                                   # white on dark
sheet.paste(Image.open('/tmp/lk-light.png').convert('RGB'), (280, 260))
sheet.paste(Image.open('/tmp/lk-dark.png').convert('RGB'), (280, 350))
sheet.paste(Image.open('/tmp/og-s.png').convert('RGB'), (270, 430))
sheet.save('/tmp/bl2-sheet.jpg', quality=82)
print('BL v2 generated')
