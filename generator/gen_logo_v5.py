#!/usr/bin/env python3
"""BL logo v5 — «شبکهٔ رشد» (Growth Network): minimal network graph.
Two hub nodes (Business & Link) joined by a highlighted gradient edge —
the warm introduction — orbited by three satellite nodes. Pure vector, unique."""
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
BRAND, TEAL_D2, NAVY = '#85ced1', '#3F96A8', '#0A1622'
TXT, MUTED, DIM, BG = '#EAF0FA', '#9AA7BF', '#6B7A96', '#070B14'
ACC1, ACC2 = '#4FA8F8', '#8B7CF8'  # existing site accents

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

# ---- mark geometry (viewBox 0 0 100 100) ----
HUB_A = (33, 63)   # Business (navy)
HUB_B = (67, 40)   # Link (teal) — the referral edge joins these two
SAT = [(17, 26, 6.5), (86, 66, 6.5), (46, 87, 6.0), (83, 12, 5.2)]
R_A, R_B = 11.5, 11.5
EDGES = [  # satellite → hub thin edges
    ((17, 26), HUB_A), ((17, 26), HUB_B),
    ((86, 66), HUB_B), ((46, 87), HUB_A), ((46, 87), HUB_B),
    ((83, 12), HUB_B),
]

def line(x1, y1, x2, y2, w, color, cap='round'):
    return (f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{color}" '
            f'stroke-width="{w}" stroke-linecap="{cap}"/>')

def circle(cx, cy, r, fill, extra=''):
    return f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{fill}"{extra}/>'

def mark(light=True, ref_edge=ACC1):
    """light=True: for dark backgrounds (light nodes). light=False: navy/teal on light bg."""
    hub_a = TXT if light else NAVY
    hub_b = TEAL_D2
    thin = 'rgba(234,240,250,.45)' if light else 'rgba(10,22,34,.30)'
    ring = 'none'
    s = f'<g>'
    for (x1, y1), (x2, y2) in EDGES:
        s += line(x1, y1, x2, y2, 4.5, thin)
    # highlighted referral edge A→B on top
    s += line(*HUB_A, *HUB_B, 8, ref_edge)
    for cx, cy, r in SAT:
        s += circle(cx, cy, r, hub_a if not light else MUTED)
    s += circle(*HUB_A, R_A, hub_a)
    s += circle(*HUB_B, R_B, hub_b)
    # small inner dot on hub B = handshake point energy
    s += circle(HUB_B[0], HUB_B[1], R_B * 0.38, '#FFFFFF' if not light else '#0A1622')
    s += '</g>'
    return s

grad_defs = ('<defs>'
    f'<linearGradient id="rg" x1="0" y1="1" x2="1" y2="0">'
    f'<stop offset="0" stop-color="{ACC1}"/><stop offset="1" stop-color="{ACC2}"/>'
    '</linearGradient>'
    '<linearGradient id="tg" x1="0" y1="0" x2="1" y2="1">'
    f'<stop offset="0" stop-color="{BRAND}"/><stop offset="1" stop-color="#3D8FB5"/>'
    '</linearGradient>'
    '</defs>')

# tile: white network on teal gradient
tile = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100">{grad_defs}'
        f'<rect width="100" height="100" rx="26" fill="url(#tg)"/>'
        '<g>'
        + ''.join(line(x1, y1, x2, y2, 4.5, 'rgba(255,255,255,.5)') for (x1, y1), (x2, y2) in EDGES)
        + line(*HUB_A, *HUB_B, 8, '#FFFFFF')
        + ''.join(circle(cx, cy, r, 'rgba(255,255,255,.85)') for cx, cy, r in SAT)
        + circle(*HUB_A, R_A, '#FFFFFF')
        + circle(*HUB_B, R_B, '#FFFFFF')
        + circle(HUB_B[0], HUB_B[1], R_B * 0.38, '#1E7C99')
        + '</g></svg>')
open(f'{OUT}/logo-tile.svg', 'w').write(tile)
open('/home/z/my-project/download/favicon.svg', 'w').write(tile)

light_mark = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100">{grad_defs}{mark(True)}</svg>'
dark_mark = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100">{grad_defs}{mark(False, ref_edge="url(#rg)")}</svg>'
open(f'{OUT}/logo-mark.svg', 'w').write(dark_mark)
open(f'{OUT}/logo-mark-white.svg', 'w').write(light_mark)

def lockup(fg, cap_color, ref):
    word_d, word_w = shape('هم‌افزا', FA_XB, 52)
    cap_d, cap_w = shape('BUSINESSLINK.IR', FA_XB, 11.5)
    W = int(22 + 100 + 30 + max(word_w, cap_w) + 22)
    thin = 'rgba(234,240,250,.45)' if fg == TXT else 'rgba(10,22,34,.30)'
    sat_fill = MUTED if fg == TXT else NAVY
    inner = '#0A1622' if fg == TXT else '#FFFFFF'
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} 100">
<g transform="translate(22,0)">
{''.join(line(x1, y1, x2, y2, 4.5, thin) for (x1, y1), (x2, y2) in EDGES)}
{line(*HUB_A, *HUB_B, 8, ref)}
{''.join(circle(cx, cy, r, sat_fill) for cx, cy, r in SAT)}
{circle(*HUB_A, R_A, fg)}
{circle(*HUB_B, R_B, TEAL_D2)}
{circle(HUB_B[0], HUB_B[1], R_B * 0.38, inner)}
</g>
<g transform="translate(142,50)"><path d="{word_d}" fill="{fg}" fill-rule="nonzero"/></g>
<g transform="translate(144,86)"><path d="{cap_d}" fill="{cap_color}" fill-rule="nonzero"/></g>
</svg>'''
open(f'{OUT}/logo-lockup-dark.svg', 'w').write(lockup(TXT, BRAND, ACC1))
open(f'{OUT}/logo-lockup-light.svg', 'w').write(lockup(NAVY, TEAL_D2, 'url(#rg)'))

def og():
    word_d, word_w = shape('هم‌افزا', FA_XB, 88)
    tag_d, tag_w = shape('بزرگ‌ترین سازمان شبکه‌سازی ایران', FA_XB, 29)
    sub_d, sub_w = shape("BUSINESSLINK.IR — IRAN'S NETWORKING ORGANIZATION", FA_XB, 18.5)
    W, H = 1200, 630; ms = 2.3; mw = 100 * ms
    mx, my = (W - mw) / 2, 24
    thin = 'rgba(234,240,250,.45)'
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}">{grad_defs}
<rect width="{W}" height="{H}" fill="{BG}"/><rect width="{W}" height="8" fill="{BRAND}"/>
<rect x="{W*0.33:.0f}" width="{W*0.34:.0f}" height="8" fill="{ACC1}"/><rect x="{W*0.66:.0f}" width="{W*0.34:.0f}" height="8" fill="{ACC2}"/>
<g transform="translate({mx:.0f},{my:.0f}) scale({ms})">
{''.join(line(x1, y1, x2, y2, 4.5, thin) for (x1, y1), (x2, y2) in EDGES)}
{line(*HUB_A, *HUB_B, 8, ACC1)}
{''.join(circle(cx, cy, r, MUTED) for cx, cy, r in SAT)}
{circle(*HUB_A, R_A, TXT)}
{circle(*HUB_B, R_B, TEAL_D2)}
{circle(HUB_B[0], HUB_B[1], R_B * 0.38, BG)}
</g>
<g transform="translate({(W-word_w)/2:.0f},352)"><path d="{word_d}" fill="{TXT}" fill-rule="nonzero"/></g>
<g transform="translate({(W-tag_w)/2:.0f},470)"><path d="{tag_d}" fill="{MUTED}" fill-rule="nonzero"/></g>
<g transform="translate({(W-sub_w)/2:.0f},548)"><path d="{sub_d}" fill="{DIM}" fill-rule="nonzero"/></g>
</svg>'''
og_svg = og(); open(f'{OUT}/og-image.svg', 'w').write(og_svg)

# ---- preview sheet ----
cairosvg.svg2png(bytestring=dark_mark.encode(), write_to='/tmp/n5-light.png', output_width=230, output_height=230)
cairosvg.svg2png(bytestring=light_mark.encode(), write_to='/tmp/n5-dark.png', output_width=230, output_height=230)
cairosvg.svg2png(bytestring=tile.encode(), write_to='/tmp/n5-tile.png', output_width=230, output_height=230)
cairosvg.svg2png(bytestring=lockup(NAVY, TEAL_D2, 'url(#rg)').encode(), write_to='/tmp/n5-lkl.png', output_width=460)
cairosvg.svg2png(bytestring=lockup(TXT, BRAND, ACC1).encode(), write_to='/tmp/n5-lkd.png', output_width=460)
sheet = Image.new('RGB', (760, 560), (240, 243, 247))
sheet.paste(Image.open('/tmp/n5-light.png').convert('RGB'), (30, 30))
t = Image.open('/tmp/n5-tile.png'); sheet.paste(t.convert('RGB'), (30, 290))
d = Image.new('RGBA', (290, 260), (7, 11, 20, 255)); dk = Image.open('/tmp/n5-dark.png')
d.alpha_composite(dk, (30, 15)); sheet.paste(d.convert('RGB'), (290, 30))
sheet.paste(Image.open('/tmp/n5-lkl.png').convert('RGB'), (280, 310))
sheet.paste(Image.open('/tmp/n5-lkd.png').convert('RGB'), (280, 400))
sheet.save('/tmp/n5-sheet.jpg', quality=82)

# ---- production PNGs ----
cairosvg.svg2png(bytestring=tile.encode(), write_to='/home/z/my-project/download/favicon-32.png', output_width=32, output_height=32)
cairosvg.svg2png(bytestring=tile.encode(), write_to='/home/z/my-project/download/favicon-16.png', output_width=16, output_height=16)
cairosvg.svg2png(bytestring=tile.encode(), write_to='/home/z/my-project/download/favicon-192.png', output_width=192, output_height=192)
cairosvg.svg2png(bytestring=tile.encode(), write_to='/home/z/my-project/download/apple-touch-icon.png', output_width=180, output_height=180)
cairosvg.svg2png(bytestring=og_svg.encode(), write_to='/home/z/my-project/download/og-image.png', output_width=1200, output_height=630)
cairosvg.svg2png(bytestring=dark_mark.encode(), write_to=f'{OUT}/logo-mark-512.png', output_width=512, output_height=512)
cairosvg.svg2png(bytestring=dark_mark.encode(), write_to=f'{OUT}/logo-mark-192.png', output_width=192, output_height=192)
print('logo v5 (growth network) generated')
