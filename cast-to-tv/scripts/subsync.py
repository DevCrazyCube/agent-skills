#!/usr/bin/env python3
"""Measure how far a WebVTT/SRT subtitle file is off from a film's speech, and write a shifted copy.

  subsync.py FILM SUBS.vtt OUT.vtt [--from 120] [--len 1800]

Finds speech onsets with ffmpeg's silencedetect (voice band only), then tries every offset from -15 to +15 s in
0.1 s steps and keeps the one where the most subtitle starts land on an onset. Prints the scores, so you can see
whether the peak is clear. Run it through `heavy`: it decodes 30 minutes of audio.
"""
import argparse, bisect, re, subprocess

ap = argparse.ArgumentParser()
ap.add_argument('film'); ap.add_argument('subs'); ap.add_argument('out')
ap.add_argument('--from', dest='t0', type=float, default=120); ap.add_argument('--len', type=float, default=1800)
a = ap.parse_args()
r = subprocess.run(['ffmpeg', '-v', 'info', '-nostats', '-ss', str(a.t0), '-t', str(a.len), '-i', a.film, '-vn', '-af',
                    'highpass=f=250,lowpass=f=3500,silencedetect=noise=-32dB:d=0.35', '-f', 'null', '-'],
                   capture_output=True, text=True)
on = sorted(float(x) + a.t0 for x in re.findall(r'silence_end: ([0-9.]+)', r.stderr))
txt = open(a.subs, encoding='utf-8-sig').read()
pat = r'(\d\d):(\d\d):(\d\d)[.,](\d\d\d)'
starts = [int(h) * 3600 + int(m) * 60 + int(s) + int(ms) / 1000
          for h, m, s, ms in re.findall(pat + ' -->', txt)]
starts = [t for t in starts if a.t0 <= t <= a.t0 + a.len]


def score(off):
    c = 0
    for t in starts:
        i = bisect.bisect_left(on, t + off - 0.35)
        c += i < len(on) and on[i] <= t + off + 0.35
    return c


res = sorted(((score(o / 10), o / 10) for o in range(-150, 151)), reverse=True)
best = res[0][1]
print('onsets', len(on), 'cues', len(starts), 'top', res[:5], 'at 0:', score(0))


def sh(m):
    h, mi, s, ms = map(int, m.groups())
    t = max(0, round((h * 3600 + mi * 60 + s + ms / 1000 + best) * 1000))
    return '%02d:%02d:%02d.%03d' % (t // 3600000, t // 60000 % 60, t // 1000 % 60, t % 1000)


out = re.sub(pat, sh, txt)
if not out.startswith('WEBVTT'):
    out = 'WEBVTT\n\n' + out
open(a.out, 'w').write(out)
print('shifted by %+.1f s -> %s' % (best, a.out))
