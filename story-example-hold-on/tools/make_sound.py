#!/usr/bin/env python3
"""Synthesises a music bed and effects on the cuts -> voice/music_sfx.wav (needs voice/shots.tsv)."""
import csv, os, wave
import numpy as np
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); SR = 44100
rows = list(csv.DictReader(open(f'{ROOT}/voice/shots.tsv'), delimiter='\t'))
total = float(rows[-1]['end']); mix = np.zeros(int(total * SR) + SR, np.float32)
rng = np.random.default_rng(1)
T = lambda d: np.arange(int(d * SR)) / SR
def add(sig, at, gain=1.0):
    i = int(at * SR); n = min(len(sig), len(mix) - i)
    if n > 0: mix[i:i + n] += sig[:n].astype(np.float32) * gain
hz = lambda n: 440 * 2 ** ((n - 69) / 12)
def note(n, d, attack=.01, decay=3.0):
    t = T(d); f = hz(n)
    s = np.sin(2 * np.pi * f * t) + .3 * np.sin(4 * np.pi * f * t) + .12 * np.sin(6 * np.pi * f * t)
    return s * np.minimum(t / attack, 1) * np.exp(-decay * t) * np.minimum((d - t) / .05, 1)
MOOD = {'HOOK': ([[60, 64, 67], [57, 60, 64]], .34), 'YOU SEE': ([[60, 64, 67], [65, 69, 72], [67, 71, 74], [65, 69, 72]], .27),
        'BUT': ([[57, 60, 64], [65, 69, 72]], .4), 'TURN': ([[62, 65, 69], [58, 62, 65]], .36),
        'ESCALATION': ([[57, 60, 64], [57, 60, 63]], .2), 'TWIST': ([[52, 55, 59], [53, 56, 60]], .24),
        'PAYOFF': ([[60, 64, 67], [67, 71, 74], [69, 72, 76], [65, 69, 72]], .26), 'END': ([[65, 69, 72], [60, 64, 67]], .5)}
beats = []
for r in rows:
    if not beats or beats[-1][0] != r['beat']: beats.append([r['beat'], float(r['start']), float(r['end'])])
    else: beats[-1][2] = float(r['end'])
for name, t0, t1 in beats:
    chords, step = MOOD[name]; t, k = t0, 0
    while t < t1:
        ch = chords[(k // 8) % len(chords)]
        if k % 8 == 0:
            for n in ch: add(note(n - 12, min(step * 8, t1 - t) + .2, .3, .5), t, .05)
        add(note(ch[(0, 1, 2, 1)[k % 4]] + 12, .5, .005, 7), t, .07)
        t += step; k += 1
def noise_sweep(d, lo, hi, env):
    x = rng.standard_normal(int(d * SR)); y = np.zeros_like(x); v = 0.0
    a = np.linspace(lo, hi, len(x))
    for i in range(len(x)): v += a[i] * (x[i] - v); y[i] = v
    return y * env(np.linspace(0, 1, len(x)))
pop = note(84, .09, .002, 40)
whoosh = noise_sweep(.35, .02, .3, lambda u: np.sin(np.pi * u) ** 2)
t = T(.9); boom = np.sin(2 * np.pi * (70 * t - 22 * t * t)) * np.exp(-4.5 * t)
splash = noise_sweep(1.1, .6, .08, lambda u: np.exp(-4 * u))
clap = noise_sweep(.05, .5, .4, lambda u: np.exp(-6 * u))
for i, r in enumerate(rows):
    s, d, sid = float(r['start']), float(r['end']) - float(r['start']), r['id']
    if i: add(whoosh if i % 3 == 0 else pop, max(0, s - (.1 if i % 3 == 0 else 0)), .16 if i % 3 == 0 else .09)
    if sid in ('s04', 's19', 's30', 's31', 's32', 's35', 's40'): add(boom, s + d * (.3 if sid[:2] == 's3' else .05), .4)
    if sid == 's25':
        for k in np.arange(0, d, .17): add(clap, s + k, .25); add(clap, s + k + .03, .18)
    if sid == 's49': add(boom, s + d * .48, .45)
    if sid == 's50': add(splash, s + d * .26, .45)
    if sid in ('s02', 's46', 's57'):
        for k, n in enumerate((76, 79, 84)): add(note(n, .8, .005, 4), s + d * (.58 if sid == 's02' else .05) + k * .09, .1)
mix = mix[:int(total * SR)]; mix *= .8 / max(.001, np.abs(mix).max())
with wave.open(f'{ROOT}/voice/music_sfx.wav', 'wb') as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix * 32767).astype(np.int16).tobytes())
print('voice/music_sfx.wav', f'{total:.1f} s')
