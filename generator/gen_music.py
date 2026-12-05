#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Synthesizes a 34s cinematic corporate music bed (Am-F-C-G pad + soft pulse)
for the HamAfza intro video. Fully ours: no licensing issues."""
import numpy as np, wave, subprocess

SR = 44100
DUR = 34.0
N = int(SR * DUR)
t = np.arange(N) / SR

def note_hz(semi):  # semitones above A4=440
    return 440.0 * 2 ** (semi / 12)

# chord progression: Am(9) F(maj7) C(add9) G — 8.5s each
chords = [
    [0, 12, 15, 19, 26],       # A C E +oct
    [-4, 8, 12, 16, 23],       # F A C E
    [3, 15, 19, 22, 27],       # C E G B-ish
    [-2, 10, 14, 17, 24],      # G B D
]
seg = DUR / len(chords)

audio = np.zeros(N)
# ---- warm pad: detuned saw-ish sines with slow attack per chord ----
for i, ch in enumerate(chords):
    i0, i1 = int(i * seg * SR), int(min((i + 1) * seg + 0.8, DUR) * SR)
    tt = t[i0:i1] - i * seg
    env = np.clip(tt / 2.2, 0, 1) * np.clip((min((i + 1) * seg + 0.8, DUR) - i * seg - tt) / 1.8, 0, 1)
    seg_a = np.zeros(i1 - i0)
    for k, semi in enumerate(ch):
        f = note_hz(semi - 12)          # one octave down = warm
        amp = 0.30 / (k + 1.2)
        for det in (0.997, 1.0, 1.004):  # detune = width
            seg_a += amp * np.sin(2 * np.pi * f * det * tt + k)
            seg_a += amp * 0.35 * np.sin(2 * np.pi * (f * 2) * det * tt + k + 1)
    audio[i0:i1] += seg_a * env

# ---- soft plucked piano-ish arpeggio (fifth of each chord) ----
for i, ch in enumerate(chords):
    for j in range(6):                   # 6 plucks per segment
        ts = i * seg + j * (seg / 6) + 0.15
        if ts >= DUR - 1: break
        i0 = int(ts * SR); ln = int(1.2 * SR)
        tt = np.arange(ln) / SR
        semi = ch[j % len(ch)] + (12 if j % 2 else 24)
        f = note_hz(semi)
        env = np.exp(-tt * 3.5)
        audio[i0:i0 + ln] += 0.10 * env * (np.sin(2 * np.pi * f * tt) + 0.4 * np.sin(4 * np.pi * f * tt))

# ---- gentle heartbeat pulse (very low, adds motion) ----
beat = np.exp(-((t % 2.125) * 14) ** 2)
audio += 0.16 * beat * np.sin(2 * np.pi * note_hz(-36) * t)

# ---- master: normalize, fade in/out, mild limiter ----
audio /= np.max(np.abs(audio))
fade = np.minimum(t / 2.5, 1) * np.minimum((DUR - t) / 3.0, 1)
audio *= fade
audio = np.tanh(audio * 1.4) * 0.85
pcm = (audio * 32767).astype(np.int16)

with wave.open('/home/z/my-project/scripts/assets/music-bed.wav', 'w') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes(np.column_stack([pcm, pcm]).tobytes())
print('music bed written')

# mp3 for delivery
subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', '/home/z/my-project/scripts/assets/music-bed.wav',
                '-c:a', 'libmp3lame', '-q:a', '3', '/home/z/my-project/scripts/assets/music-bed.mp3'], check=True)
print('mp3 ok')
