#!/usr/bin/env python3
"""BL logo v4 — two hands shaking (vector), Business meets Link.
Two forearms from opposite sides clasp in the center; left hand (navy = Business)
shakes right hand (teal = Link). Minimal, geometric, filled."""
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
BRAND, TEAL_D2 = '#85ced1', '#3F96A8'
NAVY, TXT, MUTED, DIM = '#0A1622', '#EAF0FA', '#9AA7BF', '#6B7A96'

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

import math
def arm(x0, y0, x1, y1, w, r_end=True):
    """Rounded band from (x0,y0) to (x1,y1) with width w."""
    dx, dy = x1 - x0, y1 - y0
    L = math.hypot(dx, dy); ux, uy = dx / L, dy / L
    px, py = -uy * w / 2, ux * w / 2
    return (f'M{x0 + px:.1f} {y0 + py:.1f} L{x1 + px:.1f} {y1 + py:.1f} '
            f'A{w/2:.1f} {w/2:.1f} 0 1 1 {x1 - px:.1f} {y1 - py:.1f} '
            f'L{x0 - px:.1f} {y0 - py:.1f} A{w/2:.1f} {w/2:.1f} 0 1 1 {x0 + px:.1f} {y0 + py:.1f} Z')

def rrect(x, y, w, h, r):
    return (f'M{x+r} {y} H{x+w-r} A{r} {r} 0 0 1 {x+w} {y+r} V{y+h-r} '
            f'A{r} {r} 0 0 1 {x+w-r} {y+h} H{x+r} A{r} {r} 0 0 1 {x} {y+h-r} '
            f'V{y+r} A{r} {r} 0 0 1 {x+r} {y} Z')

# viewBox 0 0 132 92 — unified clasp knot + two arms
LEFT_ARM = arm(4, 90, 58, 46, 16)
RIGHT_ARM = arm(128, 90, 76, 46, 16)
KNOT = rrect(44, 24, 50, 30, 13)      # full knot (teal = Link palm)
KNOT_L = rrect(44, 24, 28, 30, 13)    # left half (navy = Business fist)
# finger slots of the left hand gripping the teal palm (negative space)
FINGERS = [arm(68, 30.5, 96, 31.5, 4.6), arm(69, 39, 97, 40, 4.8), arm(68, 47.5, 93, 48.2, 4.6)]
THUMB = None

def mark(left=NAVY, right=TEAL_D2, bg="#FFFFFF"):
    return (f'<path d="{RIGHT_ARM}" fill="{right}"/>'
            f'<path d="{LEFT_ARM}" fill="{left}"/>'
            f'<path d="{KNOT}" fill="{right}"/>'
            f'<path d="{KNOT_L}" fill="{left}"/>'
            + ''.join(f'<path d="{d}" fill="{bg}"/>' for d in FINGERS))

def mark_svg(fg=NAVY, bg='#FFFFFF'):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 132 92">{mark(NAVY if fg==NAVY else fg, TEAL_D2, bg)}</svg>'

grad = ('<defs><linearGradient id="tg" x1="0" y1="0" x2="1" y2="1">'
        f'<stop offset="0" stop-color="{BRAND}"/><stop offset="1" stop-color="#4FA3B8"/>'
        '</linearGradient></defs>')
# tile: white handshake on teal gradient
tile = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100">{grad}'
        f'<rect width="100" height="100" rx="24" fill="url(#tg)"/>'
        f'<g transform="translate(13,17) scale(0.56)" fill-rule="nonzero">'
        f'<path d="{RIGHT_ARM}" fill="#062530"/>'
        f'<path d="{LEFT_ARM}" fill="#FFFFFF"/>'
        + ''.join(f'<path d="{d}" fill="#FFFFFF"/>' for d in FINGERS) +
        '</g></svg>')
open(f'{OUT}/logo-tile.svg', 'w').write(tile)
open('/home/z/my-project/download/favicon.svg', 'w').write(tile)
open(f'{OUT}/logo-mark.svg', 'w').write(mark_svg(NAVY, '#FFFFFF'))
open(f'{OUT}/logo-mark-white.svg', 'w').write(
    f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 132 92">{mark(TXT, TEAL_D2, "#07131F")}</svg>')

def lockup(fg, cap_color):
    word_d, word_w = shape('هم‌افزا', FA_XB, 50)
    cap_d, cap_w = shape('BUSINESSLINK.IR', FA_XB, 11.5)
    W = int(24 + 132 + 30 + max(word_w, cap_w) + 24)
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} 100">
<g transform="translate(24,4) scale(0.79)" fill-rule="nonzero"><path d="{RIGHT_ARM}" fill="{TEAL_D2}"/><path d="{LEFT_ARM}" fill="{fg}"/><path d="{KNOT}" fill="{TEAL_D2 if fg==NAVY else TEAL_D2}"/><path d="{KNOT_L}" fill="{fg}"/>{''.join(f'<path d="{d}" fill="{"#FFFFFF" if fg==NAVY else "#07131F"}"/>' for d in FINGERS)}</g>
<g transform="translate(176,52)"><path d="{word_d}" fill="{fg}" fill-rule="nonzero"/></g>
<g transform="translate(178,86)"><path d="{cap_d}" fill="{cap_color}" fill-rule="nonzero"/></g>
</svg>'''
open(f'{OUT}/logo-lockup-dark.svg', 'w').write(lockup(TXT, BRAND))
open(f'{OUT}/logo-lockup-light.svg', 'w').write(lockup(NAVY, TEAL_D2))

def og():
    word_d, word_w = shape('هم‌افزا', FA_XB, 88)
    tag_d, tag_w = shape('بزرگ‌ترین سازمان شبکه‌سازی ایران', FA_XB, 29)
    sub_d, sub_w = shape("BUSINESSLINK.IR — IRAN'S NETWORKING ORGANIZATION", FA_XB, 18.5)
    W, H = 1200, 630; ms = 2.6; mw = 132 * ms
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}">
<rect width="{W}" height="{H}" fill="#070B14"/><rect width="{W}" height="8" fill="{BRAND}"/>
<rect x="{W*0.33:.0f}" width="{W*0.34:.0f}" height="8" fill="#4FA8F8"/><rect x="{W*0.66:.0f}" width="{W*0.34:.0f}" height="8" fill="#8B7CF8"/>
<g transform="translate({(W-mw)/2:.0f},26) scale({ms})"><path d="{RIGHT_ARM}" fill="{TEAL_D2}"/><path d="{LEFT_ARM}" fill="{TXT}"/><path d="{KNOT}" fill="{TEAL_D2}"/><path d="{KNOT_L}" fill="{TXT}"/>{''.join(f'<path d="{d}" fill="#07131F"/>' for d in FINGERS)}</g>
<g transform="translate({(W-word_w)/2:.0f},352)"><path d="{word_d}" fill="{TXT}" fill-rule="nonzero"/></g>
<g transform="translate({(W-tag_w)/2:.0f},470)"><path d="{tag_d}" fill="{MUTED}" fill-rule="nonzero"/></g>
<g transform="translate({(W-sub_w)/2:.0f},548)"><path d="{sub_d}" fill="{DIM}" fill-rule="nonzero"/></g>
</svg>'''
og_svg = og(); open(f'{OUT}/og-image.svg', 'w').write(og_svg)

cairosvg.svg2png(bytestring=mark_svg(NAVY, '#FFFFFF').encode(), write_to='/tmp/hs-light.png', output_width=240, output_height=168)
cairosvg.svg2png(bytestring=tile.encode(), write_to='/tmp/hs-tile.png', output_width=220, output_height=220)
cairosvg.svg2png(bytestring=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 132 92">{mark(TXT, TEAL_D2, "#07131F")}</svg>'.encode(), write_to='/tmp/hs-dark.png', output_width=240, output_height=168)
cairosvg.svg2png(bytestring=lockup(NAVY, TEAL_D2).encode(), write_to='/tmp/hs-lkl.png', output_width=520)
cairosvg.svg2png(bytestring=lockup(TXT, BRAND).encode(), write_to='/tmp/hs-lkd.png', output_width=520)
sheet = Image.new('RGB', (820, 520), (242, 245, 249))
sheet.paste(Image.open('/tmp/hs-light.png').convert('RGB'), (20, 30))
sheet.paste(Image.open('/tmp/hs-tile.png').convert('RGBA'), (20, 240), Image.open('/tmp/hs-tile.png'))
d = Image.new('RGBA', (270, 220), (7, 11, 20, 255))
d.alpha_composite(Image.open('/tmp/hs-dark.png'), (15, 26)); sheet.paste(d.convert('RGB'), (290, 20))
sheet.paste(Image.open('/tmp/hs-lkl.png').convert('RGB'), (280, 260))
sheet.paste(Image.open('/tmp/hs-lkd.png').convert('RGB'), (280, 340))
sheet.save('/tmp/hs-sheet.jpg', quality=82)

# production PNGs
cairosvg.svg2png(bytestring=tile.encode(), write_to='/home/z/my-project/download/favicon-32.png', output_width=32, output_height=32)
cairosvg.svg2png(bytestring=tile.encode(), write_to='/home/z/my-project/download/favicon-16.png', output_width=16, output_height=16)
cairosvg.svg2png(bytestring=tile.encode(), write_to='/home/z/my-project/download/favicon-192.png', output_width=192, output_height=192)
cairosvg.svg2png(bytestring=tile.encode(), write_to='/home/z/my-project/download/apple-touch-icon.png', output_width=180, output_height=180)
cairosvg.svg2png(bytestring=og_svg.encode(), write_to='/home/z/my-project/download/og-image.png', output_width=1200, output_height=630)
cairosvg.svg2png(bytestring=mark_svg(NAVY, '#FFFFFF').encode(), write_to=f'{OUT}/logo-mark-512.png', output_width=512, output_height=357)
cairosvg.svg2png(bytestring=mark_svg(NAVY, '#FFFFFF').encode(), write_to=f'{OUT}/logo-mark-192.png', output_width=192, output_height=134)
print('handshake v4 generated + PNGs')
