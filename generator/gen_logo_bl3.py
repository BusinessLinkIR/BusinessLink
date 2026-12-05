#!/usr/bin/env python3
"""BL logo v3 — letters of Business + Link fused on one shared foundation bar.
B and L stand on the same base = synergy. Unique, simple, filled geometric."""
import os
import uharfbuzz as hb
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.misc.transform import Transform
import cairosvg
from PIL import Image

OUT = '/home/z/my-project/download/logo'
os.makedirs(OUT, exist_ok=True)
BRAND = '#85ced1'; NAVY, TXT, MUTED, DIM = '#0A1622', '#EAF0FA', '#9AA7BF', '#6B7A96'
TEAL_DARK = '#23808C'

_c = {}
def _font(p):
    if p not in _c:
        blob = hb.Blob.from_file_path(p); face = hb.Face(blob); f = hb.Font(face)
        tt = TTFont(p); _c[p] = (f, tt.getGlyphSet(), tt.getGlyphOrder(), tt['head'].unitsPerEm)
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

FA_XB = '/home/z/my-project/scripts/assets/Vazirmatn-ExtraBold.ttf'

# ---------- mark v3: B + L on a shared foundation bar ----------
# viewBox 0 0 116 100 — letters y 18..82; bar y 72..82 spans x14..102
# B: stem 18-31, top bowl to x62, bottom bowl to x70 (merges into bar)
# L: stem 78-91, its foot IS the bar continuing right to 102
B_PATH = ('M18 18 H44 C56.5 18 62.5 23 62.5 32.5 C62.5 41.5 57.5 46.5 49.5 47.8 '
          'C58.5 49.2 64.5 54.5 64.5 63.5 C64.5 68.5 62.5 71.5 58 72 H18 Z '
          'M31 26 H43 C49.5 26 51.5 29 51.5 32.5 C51.5 36.5 49.5 39.5 43 39.5 H31 Z '
          'M31 56 H43.5 C49.5 56 51.5 58.5 51.5 63.5 C51.5 68.5 49.5 70.5 43.5 72 H31 Z')
L_PATH = 'M78 18 H91 V72 H78 Z'
BAR_PATH = 'M14 72 H102 C103.7 72 105 73.3 105 75 V79 C105 80.7 103.7 82 102 82 H14 Z'

def mark(color):
    return (f'<g fill="{color}" fill-rule="evenodd">'
            f'<path d="{B_PATH}"/><path d="{L_PATH}"/><path d="{BAR_PATH}"/></g>')

def mark_svg_116(color=NAVY):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 116 100">{mark(color)}</svg>'

# tile: teal gradient + navy BL
grad = ('<defs><linearGradient id="tg" x1="0" y1="0" x2="1" y2="1">'
        f'<stop offset="0" stop-color="{BRAND}"/><stop offset="1" stop-color="#4FA3B8"/>'
        '</linearGradient></defs>')
tile = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100">{grad}'
        f'<rect width="100" height="100" rx="24" fill="url(#tg)"/>'
        f'<g transform="translate(9.5,15.5) scale(0.695)" fill="#07131F" fill-rule="evenodd">'
        f'<path d="{B_PATH}"/><path d="{L_PATH}"/><path d="{BAR_PATH}"/></g></svg>')
open(f'{OUT}/logo-tile.svg', 'w').write(tile)
open('/home/z/my-project/download/favicon.svg', 'w').write(tile)

open(f'{OUT}/logo-mark.svg', 'w').write(mark_svg_116(NAVY))
open(f'{OUT}/logo-mark-white.svg', 'w').write(mark_svg_116(TXT))

def lockup(fg):
    word_d, word_w = shape('هم‌افزا', FA_XB, 52)
    cap_d, cap_w = shape('BUSINESSLINK.IR', FA_XB, 12)
    W = int(20 + 116 + 26 + max(word_w, cap_w) + 22)
    accent = BRAND if fg == TXT else TEAL_DARK
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} 106">
<g transform="translate(20,3) scale(0.864)" fill="{fg}" fill-rule="evenodd"><path d="{B_PATH}"/><path d="{L_PATH}"/><path d="{BAR_PATH}"/></g>
<g transform="translate(146,56)"><path d="{word_d}" fill="{fg}" fill-rule="nonzero"/></g>
<g transform="translate(148,88)"><path d="{cap_d}" fill="{accent}" fill-rule="nonzero"/></g>
</svg>'''
open(f'{OUT}/logo-lockup-dark.svg', 'w').write(lockup(TXT))
open(f'{OUT}/logo-lockup-light.svg', 'w').write(lockup(NAVY))

# ---------- og-image ----------
def og():
    word_d, word_w = shape('هم‌افزا', FA_XB, 92)
    tag_d, tag_w = shape('بزرگ‌ترین سازمان شبکه‌سازی ایران', FA_XB, 30)
    sub_d, sub_w = shape('BUSINESSLINK.IR — IRAN\'S NETWORKING ORGANIZATION', FA_XB, 19)
    W, H = 1200, 630; ms = 1.7; mw = 116 * ms
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}">
<rect width="{W}" height="{H}" fill="#070B14"/>
<rect x="0" y="0" width="{W}" height="8" fill="{BRAND}"/>
<rect x="{W*0.33:.0f}" y="0" width="{W*0.34:.0f}" height="8" fill="#4FA8F8"/>
<rect x="{W*0.66:.0f}" y="0" width="{W*0.34:.0f}" height="8" fill="#8B7CF8"/>
<g transform="translate({(W-mw)/2:.0f},60) scale({ms})" fill="{TXT}" fill-rule="evenodd"><path d="{B_PATH}"/><path d="{L_PATH}"/><path d="{BAR_PATH}"/></g>
<g transform="translate({(W-word_w)/2:.0f},368)"><path d="{word_d}" fill="{TXT}" fill-rule="nonzero"/></g>
<rect x="{(W-3*26-2*10)/2:.0f}" y="414" width="26" height="6" rx="3" fill="{BRAND}"/>
<rect x="{(W-3*26-2*10)/2+36:.0f}" y="414" width="26" height="6" rx="3" fill="#4FA8F8"/>
<rect x="{(W-3*26-2*10)/2+72:.0f}" y="414" width="26" height="6" rx="3" fill="#8B7CF8"/>
<g transform="translate({(W-tag_w)/2:.0f},486)"><path d="{tag_d}" fill="{MUTED}" fill-rule="nonzero"/></g>
<g transform="translate({(W-sub_w)/2:.0f},552)"><path d="{sub_d}" fill="{DIM}" fill-rule="nonzero"/></g>
</svg>'''
og_svg = og(); open(f'{OUT}/og-image.svg', 'w').write(og_svg)

def render(svg, path, w, h):
    cairosvg.svg2png(bytestring=svg.encode(), write_to=path, output_width=w, output_height=h)
render(mark_svg_116(NAVY), f'{OUT}/logo-mark-512.png', 512, 440)
render(mark_svg_116(NAVY), f'{OUT}/logo-mark-192.png', 192, 166)
render(tile, '/home/z/my-project/download/favicon-32.png', 32, 32)
render(tile, '/home/z/my-project/download/favicon-16.png', 16, 16)
render(tile, '/home/z/my-project/download/favicon-192.png', 192, 192)
render(tile, '/home/z/my-project/download/apple-touch-icon.png', 180, 180)
render(og_svg, '/home/z/my-project/download/og-image.png', 1200, 630)

# preview sheet
cairosvg.svg2png(bytestring=mark_svg_116(NAVY).encode(), write_to='/tmp/v3-light.png', output_width=220, output_height=190)
cairosvg.svg2png(bytestring=tile.encode(), write_to='/tmp/v3-tile.png', output_width=220, output_height=220)
cairosvg.svg2png(bytestring=mark_svg_116(TXT).encode(), write_to='/tmp/v3-dark.png', output_width=220, output_height=190)
cairosvg.svg2png(bytestring=lockup(TXT).encode(), write_to='/tmp/v3-lkd.png', output_width=500)
cairosvg.svg2png(bytestring=lockup(NAVY).encode(), write_to='/tmp/v3-lkl.png', output_width=500)
sheet = Image.new('RGB', (780, 500), (242, 245, 249))
sheet.paste(Image.open('/tmp/v3-light.png').convert('RGB'), (20, 30))
sheet.paste(Image.open('/tmp/v3-tile.png').convert('RGBA'), (20, 240), Image.open('/tmp/v3-tile.png'))
d = Image.new('RGBA', (250, 220), (7, 11, 20, 255))
d.alpha_composite(Image.open('/tmp/v3-dark.png'), (15, 15)); sheet.paste(d.convert('RGB'), (280, 20))
sheet.paste(Image.open('/tmp/v3-lkl.png').convert('RGB'), (270, 250))
sheet.paste(Image.open('/tmp/v3-lkd.png').convert('RGB'), (270, 330))
sheet.save('/tmp/bl3-sheet.jpg', quality=82)
print('BL v3 generated')
