#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Builds the 30-second HamAfza intro video (1920x1080, 7 slides, Ken Burns
zoom + crossfades) with:
  - correct RTL Persian typography via PIL/libraqm (direction='rtl', language='fa')
  - fresh, dedicated images (vid-*.jpg) not used anywhere else on the site
  - BusinessLink.ir watermark on every frame
  - a generated cinematic music bed (no narration: TTS cannot speak Persian)
"""
import os, subprocess
from PIL import Image, ImageDraw, ImageFont

SCRIPTS = '/home/z/my-project/scripts'
SRC = f'{SCRIPTS}/assets/img-src'          # raw generated PNGs
IMG = '/home/z/my-project/download/assets/img'
OUT = '/home/z/my-project/download/assets/video'
os.makedirs(OUT, exist_ok=True)
W, H = 1920, 1080
FA_XB = f'{SCRIPTS}/assets/Vazirmatn-ExtraBold.ttf'
FA_RG = f'{SCRIPTS}/assets/Vazirmatn-Regular.ttf'
LAT = f'{SCRIPTS}/assets/Vazirmatn-Regular.ttf'   # has full Latin support
WM = 'BusinessLink.ir'

def fa(text, size, font='xb'):
    return ImageFont.truetype(FA_XB if font == 'xb' else FA_RG, size), text

def watermark(im):
    """Subtle BusinessLink.ir mark, bottom-right corner."""
    d = ImageDraw.Draw(im, 'RGBA')
    fs = 34
    f = ImageFont.truetype(LAT, fs)
    tw = d.textlength(WM, font=f)
    x, y = W - tw - 36, H - fs - 30
    d.rounded_rectangle([x - 16, y - 12, x + tw + 16, y + fs + 10], radius=16, fill=(4, 10, 18, 120))
    d.text((x, y), WM, font=f, fill=(255, 255, 255, 210))
    return im

def slide_intro():
    im = Image.new('RGB', (W, H), (7, 11, 20))
    d = ImageDraw.Draw(im)
    for i in range(H):
        k = i / H
        c = (int(7 + 14 * k), int(11 + 26 * k), int(20 + 44 * k))
        d.line([(0, i), (W, i)], fill=c)
    f1, t1 = fa('هم‌افزا', 120)
    d.text((W//2, 680), t1, font=f1, fill=(255,255,255), anchor='mm', direction='rtl', language='fa')
    f2, t2 = fa('سازمان شبکه‌سازی حرفه‌ای ایران', 52)
    d.text((W//2, 800), t2, font=f2, fill=(133, 206, 209), anchor='mm', direction='rtl', language='fa')
    f3, t3 = fa('بیزینس لینک', 40, 'rg')
    d.text((W//2, 890), t3, font=f3, fill=(150,160,180), anchor='mm', direction='rtl', language='fa')
    return im

def slide_photo(png, top_fa, sub_fa=None):
    im = Image.open(png).convert('RGB')
    r = max(W/im.width, H/im.height)
    im = im.resize((int(im.width*r)+2, int(im.height*r)+2), Image.LANCZOS)
    x0 = (im.width - W)//2; y0 = (im.height - H)//2
    im = im.crop((x0, y0, x0+W, y0+H))
    shade = Image.new('RGBA', (W, H), (0,0,0,0))
    ds = ImageDraw.Draw(shade)
    for i in range(360):
        a = int(215 * (1 - i/360))
        ds.line([(0, H-360+i), (W, H-360+i)], fill=(4,10,18,a))
    im = Image.alpha_composite(im.convert('RGBA'), shade).convert('RGB')
    d = ImageDraw.Draw(im)
    f1, t1 = fa(top_fa, 74)
    d.text((W//2, H-210), t1, font=f1, fill=(255,255,255), anchor='mm', direction='rtl', language='fa')
    if sub_fa:
        f2, t2 = fa(sub_fa, 42, 'rg')
        d.text((W//2, H-115), t2, font=f2, fill=(133,206,209), anchor='mm', direction='rtl', language='fa')
    return im

def slide_cta():
    im = Image.new('RGB', (W, H), (7, 11, 20))
    d = ImageDraw.Draw(im)
    acc = (45, 212, 168)
    f1, t1 = fa('هم‌افزا بیا', 110)
    d.text((W//2, 420), t1, font=f1, fill=(255,255,255), anchor='mm', direction='rtl', language='fa')
    f2, t2 = fa('۱۰۰ صندلی مؤسس ، از هر صنعت فقط یکی', 54)
    d.text((W//2, 550), t2, font=f2, fill=(133,206,209), anchor='mm', direction='rtl', language='fa')
    f3, t3 = fa('همین حالا درخواست دعوت‌نامه بدهید', 44, 'rg')
    d.text((W//2, 650), t3, font=f3, fill=(220,225,235), anchor='mm', direction='rtl', language='fa')
    d.rounded_rectangle([W//2-380, 730, W//2+380, 835], radius=52, outline=acc, width=6)
    f4, t4 = fa('بیزینس‌لینک ، عضویت مؤسس', 40)
    d.text((W//2, 783), t4, font=f4, fill=acc, anchor='mm', direction='rtl', language='fa')
    return im

slides = [
    (slide_intro(), 4.6),
    (slide_photo(f'{SRC}/vid-exclusive.png', 'صندلی انحصاری صنعت', 'از هر حرفه فقط یک عضو'), 4.6),
    (slide_photo(f'{SRC}/vid-referral.png', 'ارجاع گرم به‌جای تبلیغ گران', 'اعتماد منتقل می‌شود، نه اجاره'), 4.6),
    (slide_photo(f'{SRC}/vid-one2one.png', 'گفتگوهای تک‌به‌تک ساختارمند', 'پروفایل گینز ، ۶۰ دقیقهٔ اثرگذار'), 4.6),
    (slide_photo(f'{SRC}/vid-chapter.png', 'آیین هفتگی ۶۰ دقیقه‌ای', 'نور نیاز، دفتر ارجاع، چرخهٔ پیگیری'), 4.6),
    (slide_photo(f'{SRC}/vid-academy.png', 'آکادمی و مسیر رشد اعضا', 'از مهمان تا اتصال‌گر ارشد'), 4.6),
    (slide_cta(), 4.6),
]
tmp = '/tmp/hamafza-video-slides'
os.makedirs(tmp, exist_ok=True)
paths = []
for i, (im, dur) in enumerate(slides):
    p = f'{tmp}/s{i}.png'
    watermark(im).save(p)
    paths.append((p, dur))
    print('slide', i, im.size)

slides[0][0].save(f'{IMG}/hamafza-video-poster.jpg', quality=82, optimize=True)

n = len(paths)
DUR = 4.6
XF = 0.6
inputs = []
for p, _ in paths:
    inputs += ['-loop', '1', '-t', str(DUR), '-i', p]
fc_parts = []
for i in range(n):
    inp = i + 1
    zdir = 'in' if i % 2 == 0 else 'out'
    if zdir == 'in':
        z = "min(zoom+0.0009,1.14)"
    else:
        z = "if(lte(zoom,1.0),1.14,max(1.001,zoom-0.0009))"
    x = "iw/2-(iw/zoom/2)"; y = "ih/2-(ih/zoom/2)"
    fc_parts.append(
        f"[{inp}:v]scale=2400:-2,zoompan=z='{z}':x='{x}':y='{y}':d={int(DUR*30)}:s=1920x1080:fps=30,format=yuv420p[v{i}]")
prev = 'v0'
offset = DUR - XF
for i in range(1, n):
    out = f"x{i}"
    fc_parts.append(f"[{prev}][v{i}]xfade=transition=fade:duration={XF}:offset={offset:.2f}[{out}]")
    prev = out
    offset += DUR - XF
filter = ';'.join(fc_parts)
MUSIC = f'{SCRIPTS}/assets/music-bed.wav'
cmd = ['ffmpeg', '-y', '-i', MUSIC, *inputs,
       '-filter_complex', filter,
       '-map', f'[{prev}]', '-map', '0:a',
       '-t', '30', '-c:v', 'libx264', '-preset', 'medium', '-crf', '22',
       '-pix_fmt', 'yuv420p', '-movflags', '+faststart',
       '-c:a', 'aac', '-b:a', '128k', '-af', 'atrim=0:30,afade=t=in:d=1',
       f'{OUT}/hamafza-intro.mp4']
print('running ffmpeg...')
r = subprocess.run(cmd, capture_output=True, text=True)
print(r.stderr[-900:] if r.returncode else 'OK')
p2 = subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration,size',
                     '-of', 'default=nw=1', f'{OUT}/hamafza-intro.mp4'], capture_output=True, text=True)
print(p2.stdout)
