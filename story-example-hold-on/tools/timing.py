#!/usr/bin/env python3
"""Put every shot and caption on the voice.
   python3 tools/timing.py                          estimate (about 3.6 words/s), no audio needed
   python3 tools/timing.py --voice voice/voice.wav  real word times (needs: pip install faster-whisper)
   python3 tools/timing.py --words words.json       word times from your TTS: [{"word":..,"start":..,"end":..}]
Writes voice/shots.tsv, voice/words.json, captions/captions.ass and .srt."""
import argparse, difflib, json, os, re, subprocess
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FPS = 30
p = argparse.ArgumentParser(); p.add_argument('--voice'); p.add_argument('--words')
a = p.parse_args()
rows = [l.rstrip('\n').split('|') for l in open(f'{ROOT}/voice/phrases.tsv') if l.strip()]
words = [dict(w=w, shot=r[0], beat=r[1]) for r in rows for w in r[2].split()]
norm = lambda s: {'1': 'one', '2': 'two', '3': 'three', '12': 'twelve', '6': 'six'}.get(k := re.sub(r'[^a-z0-9]', '', s.lower()), k)

def estimate():
    t = .05
    for i, x in enumerate(words):
        syl = max(1, len(re.findall(r'[aeiouy]+', x['w'].lower())))
        d = .07 + .10 * syl
        x['s'], x['e'] = t, t + d
        t += d
        end = x['w'].rstrip('"')
        if end.endswith(('.', '?', '!')): t += .18
        elif end.endswith(','): t += .07
        if i + 1 < len(words) and words[i + 1]['shot'] != x['shot']:
            if x['shot'] in ('s04', 's17', 's32', 's47'): t += .35      # room for the picture
            if words[i + 1]['beat'] != x['beat']: t += .15
    return t + 1.0

def duration(f):
    return float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f]))

def align(heard):
    m = difflib.SequenceMatcher(None, [norm(x['w']) for x in words], [norm(h['word']) for h in heard], autojunk=False)
    for i, j, n in m.get_matching_blocks():
        for k in range(n):
            words[i + k]['s'], words[i + k]['e'] = heard[j + k]['start'], heard[j + k]['end']
    known = sum('s' in x for x in words)
    if known < .7 * len(words): raise SystemExit(f'Only {known}/{len(words)} words matched: does the audio read voice/story.txt?')
    i = 0
    while i < len(words):                                  # interpolate the misses
        if 's' in words[i]: i += 1; continue
        j = i
        while j < len(words) and 's' not in words[j]: j += 1
        t0 = words[i - 1]['e'] if i else 0.0
        t1 = words[j]['s'] if j < len(words) else heard[-1]['end']
        for k in range(i, j):
            words[k]['s'] = t0 + (t1 - t0) * (k - i) / (j - i); words[k]['e'] = t0 + (t1 - t0) * (k - i + 1) / (j - i)
        i = j
    print(f'matched {known}/{len(words)} words')

if a.words:
    heard = json.load(open(a.words)); align(heard); total = heard[-1]['end'] + 1.0
elif a.voice:
    total = duration(a.voice) + .8
    try:
        from faster_whisper import WhisperModel
        segs, _ = WhisperModel('base.en', device='cpu', compute_type='int8').transcribe(a.voice, word_timestamps=True)
        align([dict(word=w.word, start=w.start, end=w.end) for s in segs for w in s.words])
    except ImportError:
        print('WARNING: faster-whisper not installed; stretching the estimate to the audio length (sync is only rough).')
        est = estimate(); k = (total - .8) / (est - 1.0)
        for x in words: x['s'] *= k; x['e'] *= k
else:
    total = estimate()

starts = [next(x['s'] for x in words if x['shot'] == r[0]) for r in rows]
starts[0] = 0.0
F = [round(s * FPS) for s in starts] + [round(total * FPS)]
for i in range(1, len(F)): F[i] = max(F[i], F[i - 1] + 9)     # never shorter than 0.3 s
with open(f'{ROOT}/voice/shots.tsv', 'w') as f:
    f.write('id\tbeat\tstart\tend\tstart_frame\tend_frame\twords\tpicture\n')
    for i, r in enumerate(rows):
        f.write(f'{r[0]}\t{r[1]}\t{F[i] / FPS:.3f}\t{F[i + 1] / FPS:.3f}\t{F[i] + 1}\t{F[i + 1]}\t{r[2]}\t{r[3]}\n')
json.dump([dict(word=x['w'], start=round(x['s'], 3), end=round(x['e'], 3)) for x in words], open(f'{ROOT}/voice/words.json', 'w'))

# ---- captions: one word at a time, popping in
RED = {'disappear', 'screams', 'smiles', 'never', 'nobody', 'empty', 'scared', 'carry', 'go', 'eye'}
GOLD = {'sky', 'city', 'special', 'everyone', 'milo', 'pip', 'one', 'two', 'three'}
def ts(t, sep='.'):
    cs = round(t * 100); h, m, s, c = cs // 360000, cs // 6000 % 60, cs // 100 % 60, cs % 100
    return f'{h}:{m:02d}:{s:02d}.{c:02d}' if sep == '.' else f'{h:02d}:{m:02d}:{s:02d},{c * 10:03d}'
head = """[Script Info]
ScriptType: v4.00+
PlayResX: 720
PlayResY: 1280
WrapStyle: 2

[V4+ Styles]
Format: Name,Fontname,Fontsize,PrimaryColour,SecondaryColour,OutlineColour,BackColour,Bold,Italic,Underline,StrikeOut,ScaleX,ScaleY,Spacing,Angle,BorderStyle,Outline,Shadow,Alignment,MarginL,MarginR,MarginV,Encoding
Style: Word,DejaVu Sans,66,&H00FFFFFF,&H00FFFFFF,&H00151015,&H90000000,-1,0,0,0,100,100,0,0,1,6,3,5,20,20,20,1
Style: Name,DejaVu Sans,44,&H0000E5FF,&H00FFFFFF,&H00151015,&H90000000,-1,0,0,0,100,100,1,0,1,5,2,5,20,20,20,1

[Events]
Format: Layer,Start,End,Style,Name,MarginL,MarginR,MarginV,Effect,Text
"""
ev, srt = [], []
for i, x in enumerate(words):
    end = min(words[i + 1]['s'], x['e'] + .5) if i + 1 < len(words) else x['e'] + .6
    end = max(end, x['s'] + .08)
    text = x['w'].strip('",.'); key = norm(x['w'])
    col = ''
    if key in RED: text = text.upper(); col = r'\1c&H3030FF&\fs78'
    elif key in GOLD: col = r'\1c&H20D8FF&'
    ev.append(f"Dialogue: 0,{ts(x['s'])},{ts(end)},Word,,0,0,0,,{{\\pos(360,930){col}\\fscx70\\fscy70\\t(0,80,\\fscx110\\fscy110)\\t(80,140,\\fscx100\\fscy100)}}{text}")
    srt.append(f"{i + 1}\n{ts(x['s'], ',')} --> {ts(end, ',')}\n{x['w'].strip(chr(34))}\n")
for sid, label in (('s06', 'THE MAYOR'), ('s12', 'MILO, 12'), ('s14', 'PIP, 6')):
    i = [r[0] for r in rows].index(sid)
    ev.append(f"Dialogue: 1,{ts(F[i] / FPS)},{ts(F[i] / FPS + 1.4)},Name,,0,0,0,,{{\\pos(360,210)\\fad(80,150)}}{label}")
os.makedirs(f'{ROOT}/captions', exist_ok=True)
open(f'{ROOT}/captions/captions.ass', 'w').write(head + '\n'.join(ev) + '\n')
open(f'{ROOT}/captions/captions.srt', 'w').write('\n'.join(srt))
dur = F[-1] / FPS
print(f'{len(words)} words, {len(rows)} shots, {dur:.1f} s, {F[-1]} frames, {len(words) / dur:.2f} words/s, '
      f'{len(rows) / dur * 60:.0f} shots/min, median shot {sorted((F[i+1]-F[i])/FPS for i in range(len(rows)))[len(rows)//2]:.2f} s')
