#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Prepare the founder profile photo: square, transparent, optimized for web."""
from PIL import Image
src = Image.open('/home/z/my-project/upload/picofme (6).png').convert('RGBA')
print('src:', src.size, src.mode)
# center square crop
w, h = src.size
s = min(w, h)
x0, y0 = (w - s) // 2, (h - s) // 2
img = src.crop((x0, y0, x0 + s, y0 + s))
img = img.resize((900, 900), Image.LANCZOS)
out = '/home/z/my-project/download/assets/img/amir.png'
img.save(out, optimize=True)
import os
print('saved', out, os.path.getsize(out) // 1024, 'KB')
# small round-ish variant for author boxes / cards (square is fine, CSS rounds it)
sm = img.resize((320, 320), Image.LANCZOS)
sm.save('/home/z/my-project/download/assets/img/amir-320.png', optimize=True)
print('small saved', os.path.getsize('/home/z/my-project/download/assets/img/amir-320.png') // 1024, 'KB')
