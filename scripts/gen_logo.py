#!/usr/bin/env python3
"""HamAfza logo generator — flat/minimal mark + Persian wordmark (shaped via HarfBuzz)."""
import os, math
import uharfbuzz as hb
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.misc.transform import Transform
import cairosvg

ASSETS = '/home/z/my-project/scripts/assets'
OUT = '/home/z/my-project/download/logo'
FAV = '/home/z/my-project/download'
os.makedirs(OUT, exist_ok=True)

TEAL, BLUE, PURPLE, INK, BG = '#2DD4A8', '#4FA8F8', '#8B7CF8', '#04121C', '#070B14'
MUTED, DIM = '#9AA7BF', '#6B7A96'

# ---------- Persian/Latin text -> SVG path (proper RTL shaping) ----------
_cache = {}
def font(path):
    if path not in _cache:
        blob = hb.Blob.from_file_path(path)
        face = hb.Face(blob)
        f = hb.Font(face)
        tt = TTFont(path)
        _cache[path] = (f, tt, tt.getGlyphSet(), tt.getGlyphOrder(), tt['head'].unitsPerEm)
    return _cache[path]

def shape(text, font_path, px):
    f, tt, gs, order, upem = font(font_path)
    buf = hb.Buffer(); buf.add_str(text); buf.guess_segment_properties()
    hb.shape(f, buf)
    scale = px / upem
    paths = []; x = 0.0
    for info, pos in zip(buf.glyph_infos, buf.glyph_positions):
        gname = order[info.codepoint]
        pen = SVGPathPen(gs)
        tpen = TransformPen(pen, Transform(scale, 0, 0, -scale,
                                           x + pos.x_offset * scale, pos.y_offset * scale))
        gs[gname].draw(tpen)
        d = pen.getCommands()
        if d: paths.append(d)
        x += pos.x_advance * scale
    return ' '.join(paths), x

FA_XB = os.path.join(ASSETS, 'Vazirmatn-ExtraBold.ttf')
FA_RG = os.path.join(ASSETS, 'Vazirmatn-Regular.ttf')

# ---------- the mark: two arcs (two parties) + diamond (the opportunity) ----------
def mark_svg(size=None, mono=None, bg=None):
    """mono: hex color for monochrome version; bg: rounded-rect background fill"""
    c1 = c2 = c3 = (mono or 'currentColor')
    w = f' width="{size}" height="{size}"' if size else ''
    r = f'<rect x="0" y="0" width="64" height="64" rx="14" fill="{bg}"/>'
    return f'''<svg xmlns="http://www.w3.org/2000/svg"{w} viewBox="0 0 64 64" role="img" aria-label="HamAfza logo">
{r}
<path d="M29 13 A19 19 0 1 0 29 51" fill="none" stroke="{c1}" stroke-width="8.5" stroke-linecap="round"/>
<path d="M35 13 A19 19 0 1 1 35 51" fill="none" stroke="{c2}" stroke-width="8.5" stroke-linecap="round"/>
<path d="M32 21.5 L38.5 32 L32 42.5 L25.5 32 Z" fill="{c3}"/>
</svg>'''

# color variant for files
COLOR_MARK = mark_svg().replace('currentColor', '').replace('stroke=""', 'stroke=""')  # placeholder
def mark_colored():
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" role="img" aria-label="HamAfza logo">
<path d="M29 13 A19 19 0 1 0 29 51" fill="none" stroke="{TEAL}" stroke-width="8.5" stroke-linecap="round"/>
<path d="M35 13 A19 19 0 1 1 35 51" fill="none" stroke="{PURPLE}" stroke-width="8.5" stroke-linecap="round"/>
<path d="M32 21.5 L38.5 32 L32 42.5 L25.5 32 Z" fill="{BLUE}"/>
</svg>'''

MARK = mark_colored()
open(os.path.join(OUT, 'logo-mark.svg'), 'w').write(MARK)
open(os.path.join(OUT, 'logo-mark-white.svg'), 'w').write(mark_svg(mono='#FFFFFF'))

# favicon (dark rounded square + mark, scaled)
fav = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64">
<rect width="64" height="64" rx="14" fill="{BG}"/>
<g transform="translate(4.4,4.4) scale(0.862)">
<path d="M29 13 A19 19 0 1 0 29 51" fill="none" stroke="{TEAL}" stroke-width="8.5" stroke-linecap="round"/>
<path d="M35 13 A19 19 0 1 1 35 51" fill="none" stroke="{PURPLE}" stroke-width="8.5" stroke-linecap="round"/>
<path d="M32 21.5 L38.5 32 L32 42.5 L25.5 32 Z" fill="{BLUE}"/>
</g></svg>'''
open(os.path.join(FAV, 'favicon.svg'), 'w').write(fav)

# ---------- lockups ----------
def lockup(bg_label, txt_color, sub_color, fname):
    word_d, word_w = shape('هم‌افزا', FA_XB, 46)
    cap_d, cap_w = shape('HAMAFZA', FA_XB, 15)
    mark = f'<g transform="translate(18,18)">{MARK}</g>'
    x_word = 18 + 64 + 26
    # vertical: center mark (64) vs word block: word cap-height ~46*0.75
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {int(x_word+word_w+20)} 100" role="img" aria-label="هم‌افزا HamAfza">
<text x="{x_word}" y="18" font-family="DejaVu Sans" font-size="1" fill="none"> </text>
<g transform="translate({x_word},{54}) scale(1,1)"><path d="{word_d}" fill="{txt_color}" fill-rule="nonzero"/></g>
<g transform="translate({x_word+word_w+2},{70}) scale(1,1)"><path d="{cap_d}" fill="{sub_color}" fill-rule="nonzero" letter-spacing="0"/></g>
{mark}
</svg>'''
    open(os.path.join(OUT, fname), 'w').write(svg)
    return svg

lockup_dark = lockup('dark', '#EAF0FA', DIM, 'logo-lockup-dark.svg')
lockup_light = lockup('light', INK, '#5E6E88', 'logo-lockup-light.svg')

# ---------- PNG exports ----------
def render(svg_str, path, w, h=None):
    cairosvg.svg2png(bytestring=svg_str.encode(), write_to=path,
                     output_width=w, output_height=h, background_color=None)

for s, name in [(512, 'logo-mark-512.png'), (192, 'logo-mark-192.png')]:
    render(MARK, os.path.join(OUT, name), s, s)
render(fav, os.path.join(FAV, 'favicon-32.png'), 32, 32)
render(fav, os.path.join(FAV, 'favicon-16.png'), 16, 16)
render(fav, os.path.join(FAV, 'apple-touch-icon.png'), 180, 180)
render(fav, os.path.join(FAV, 'favicon-192.png'), 192, 192)

# ---------- OG image 1200x630 (flat) ----------
def og_image():
    word_d, word_w = shape('هم‌افزا', FA_XB, 96)
    tag_d, tag_w = shape('شبکهٔ توسعهٔ کسب‌وکار ایران', FA_XB, 34)
    sub_d, sub_w = shape('HAMAFZA — BUSINESSLINK.IR', FA_XB, 22)
    W, H = 1200, 630
    mx = (W - 150) / 2  # mark x
    word_x = (W - word_w) / 2
    tag_x = (W - tag_w) / 2
    sub_x = (W - sub_w) / 2
    # flat 3-segment divider in brand colors
    seg_w, gap = 26, 10
    total = 3 * seg_w + 2 * gap
    dx0 = (W - total) / 2
    segs = ''.join(f'<rect x="{dx0+i*(seg_w+gap)}" y="{446}" width="{seg_w}" height="6" rx="3" fill="{c}"/>'
                   for i, c in enumerate([TEAL, BLUE, PURPLE]))
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}">
<rect width="{W}" height="{H}" fill="{BG}"/>
<rect x="0" y="0" width="{W}" height="8" fill="{TEAL}"/>
<rect x="{W*0.33}" y="0" width="{W*0.34}" height="8" fill="{BLUE}"/>
<rect x="{W*0.66}" y="0" width="{W*0.34}" height="8" fill="{PURPLE}"/>
<g transform="translate({mx},{96}) scale(2.34)">{MARK}</g>
<g transform="translate({word_x},{368})"><path d="{word_d}" fill="#EAF0FA" fill-rule="nonzero"/></g>
{segs}
<g transform="translate({tag_x},{516})"><path d="{tag_d}" fill="{MUTED}" fill-rule="nonzero"/></g>
<g transform="translate({sub_x},{572})"><path d="{sub_d}" fill="{DIM}" fill-rule="nonzero"/></g>
</svg>'''

og = og_image()
open(os.path.join(OUT, 'og-image.svg'), 'w').write(og)
cairosvg.svg2png(bytestring=og.encode(), write_to=os.path.join(FAV, 'og-image.png'),
                 output_width=1200, output_height=630)

print('generated:')
for root, _, files in os.walk(OUT):
    for f in files: print(' ', os.path.join(root, f))
for f in ['favicon.svg', 'favicon-32.png', 'favicon-16.png', 'favicon-192.png',
          'apple-touch-icon.png', 'og-image.png']:
    p = os.path.join(FAV, f)
    print(' ', p, os.path.getsize(p), 'bytes')
