#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Converts raw generated PNGs (scripts/assets/img-src/) into the watermarked,
optimized JPGs used by the site (download/assets/img/). Every image gets a
BusinessLink.ir watermark — client rule: no image may ship without our mark."""
import os, glob
from PIL import Image, ImageDraw, ImageFont

SRC = '/home/z/my-project/scripts/assets/img-src'
DST = '/home/z/my-project/download/assets/img'
FONT = '/home/z/my-project/scripts/assets/Vazirmatn-Regular.ttf'
WM = 'BusinessLink.ir'
os.makedirs(DST, exist_ok=True)

def watermark(im):
    W, H = im.size
    fs = max(14, int(W * 0.013))            # small: ~1.3% of width (v2.9.1)
    f = ImageFont.truetype(FONT, fs)
    d = ImageDraw.Draw(im, 'RGBA')
    # v2.9.1 client update: NO box/background — small colored brand text, bottom-right
    tw = d.textlength(WM, font=f)
    mx, my = max(10, int(W * 0.012)), max(8, int(H * 0.02))
    x, y = W - tw - mx, H - fs - my
    d.text((x + 2, y + 2), WM, font=f, fill=(4, 10, 18, 150))   # subtle shadow, not a box
    d.text((x, y), WM, font=f, fill=(133, 206, 209, 235))       # brand teal #85ced1
    return im

n = 0
for p in sorted(glob.glob(f'{SRC}/*.png')):
    name = os.path.splitext(os.path.basename(p))[0]
    im = Image.open(p).convert('RGB')
    im = watermark(im)
    out = f'{DST}/{name}.jpg'
    im.save(out, quality=86, optimize=True, progressive=True)
    n += 1
    print(f'{name}.jpg  {im.size}  {os.path.getsize(out)//1024} KB')
print('watermarked', n, 'images')
