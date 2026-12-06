#!/usr/bin/env python3
"""Assemble the HamAfza hero video (BNI-style) from 6 AI-generated scenes.
Pass 1: each still -> 96-frame Ken-Burns clip. Pass 2: crossfade chain + watermark.
Output ~15.7s 1080p, target <= 3MB."""
import subprocess, os, sys, shutil

FRAMES = '/home/z/my-project/download/hero-frames'
TMP = '/home/z/my-project/download/hero-frames/clips'
OUT_DIR = '/home/z/my-project/download/assets/video'
os.makedirs(OUT_DIR, exist_ok=True)
if os.path.exists(TMP): shutil.rmtree(TMP)
os.makedirs(TMP)
MP4 = f'{OUT_DIR}/hamafza-hero.mp4'
POSTER = '/home/z/my-project/download/assets/img/hamafza-hero-poster.jpg'

SCENES = [f'{FRAMES}/scene{i}.png' for i in range(1, 7)]
for s in SCENES:
    if not os.path.exists(s) or os.path.getsize(s) < 50000:
        sys.exit(f'MISSING scene: {s}')

N = len(SCENES)
CLIP = 3.2   # seconds per scene (96 frames @ 30fps)
FADE = 0.7
FPS = 30
D = int(CLIP * FPS)

# ---- pass 1: per-scene clips ----
for i, s in enumerate(SCENES, 1):
    z = "min(zoom+0.0009,1.18)" if i % 2 == 1 else "if(lte(zoom,1.0),1.18,max(1.001,zoom-0.0009))"
    vf = (f"scale=3840:2160,zoompan=z='{z}':"
          f"x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={D}:s=1920x1080:fps={FPS},"
          f"format=yuv420p")
    r = subprocess.run(['ffmpeg', '-y', '-i', s, '-vf', vf, '-frames:v', str(D),
                        '-c:v', 'libx264', '-preset', 'fast', '-crf', '20',
                        '-video_track_timescale', '15360', f'{TMP}/clip{i}.mp4'],
                       capture_output=True, text=True)
    if r.returncode != 0:
        sys.exit(f'clip{i} failed: {r.stderr[-400:]}')
    print(f'clip{i} ok')

# ---- pass 2: crossfades + watermark + fade-out ----
inputs = []
for i in range(1, N + 1):
    inputs += ['-i', f'{TMP}/clip{i}.mp4']

filters = []
last = '0:v'
offset = CLIP - FADE
for i in range(2, N + 1):
    out = f'x{i}'
    filters.append(f"[{last}][{i-1}:v]xfade=transition=fade:duration={FADE}:offset={offset:.3f}[{out}]")
    last = out
    offset += CLIP - FADE

TOTAL = N * CLIP - (N - 1) * FADE
wm = ("drawtext=text='BusinessLink\\.ir':fontcolor=white@0.55:fontsize=30:"
      "x=w-tw-36:y=h-th-28:font='DejaVu Sans'")
fc = ';'.join(filters) + f';[{last}]{wm},fade=t=out:st={TOTAL-0.6:.2f}:d=0.6[vout]'

print('TOTAL duration ~%.1fs' % TOTAL)
r = subprocess.run(['ffmpeg', '-y', *inputs, '-filter_complex', fc, '-map', '[vout]',
                    '-c:v', 'libx264', '-preset', 'slow', '-crf', '27', '-pix_fmt', 'yuv420p',
                    '-movflags', '+faststart', '-an', MP4], capture_output=True, text=True)
if r.returncode != 0:
    sys.exit('pass2 failed: ' + r.stderr[-500:])
print('video ok: %.1f MB' % (os.path.getsize(MP4) / 1e6))

# ---- poster: frame at 2.8s ----
r = subprocess.run(['ffmpeg', '-y', '-ss', '2.8', '-i', MP4, '-frames:v', '1',
                    '-q:v', '4', POSTER], capture_output=True, text=True)
if r.returncode != 0:
    sys.exit('poster failed: ' + r.stderr[-300:])
print('poster ok:', os.path.getsize(POSTER), 'bytes')
shutil.rmtree(TMP)
print('done')
