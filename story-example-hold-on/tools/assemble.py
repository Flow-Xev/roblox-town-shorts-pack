#!/usr/bin/env python3
"""Frames + voice + music/effects + captions -> out/hold_on.mp4 (1080x1920, -14 LUFS).
   --preview uses the stills as a quick animatic."""
import argparse, csv, glob, os, shutil, subprocess
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
p = argparse.ArgumentParser(); p.add_argument('--preview', action='store_true'); p.add_argument('--size', default='1080x1920')
a = p.parse_args()
src = 'stills' if a.preview else 'renders'
seq = f'{ROOT}/out/seq'; shutil.rmtree(seq, ignore_errors=True); os.makedirs(seq)
n, missing = 0, []
for r in csv.DictReader(open(f'{ROOT}/voice/shots.tsv'), delimiter='\t'):
    length = int(r['end_frame']) - int(r['start_frame']) + 1
    have = sorted(glob.glob(f"{ROOT}/{src}/{r['id']}/[0-9]*.png"))
    if not have or (not a.preview and len(have) != length): missing.append(f"{r['id']} ({len(have)}/{length})"); continue
    for i in range(length):
        f = have[min(len(have) - 1, i * len(have) // length)]
        n += 1; os.symlink(f, f'{seq}/{n:05d}.png')
if missing: raise SystemExit('Missing frames, run render.py again: ' + ', '.join(missing))
voice, bed = f'{ROOT}/voice/voice.wav', f'{ROOT}/voice/music_sfx.wav'
cmd = ['ffmpeg', '-y', '-v', 'error', '-framerate', '30', '-i', f'{seq}/%05d.png']
audio = [f for f in (voice, bed) if os.path.exists(f)]
for f in audio: cmd += ['-i', f]
w, h = a.size.split('x')
vf = f"[0:v]scale={w}:{h}:flags=lanczos,ass=captions/captions.ass,format=yuv420p[v]"
if len(audio) == 2: af = ';[2:a]volume=0.28[b];[1:a][b]amix=inputs=2:duration=longest:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=9[a]'
elif audio: af = ';[1:a]loudnorm=I=-14:TP=-1.5:LRA=9[a]'
else: af = ''
cmd += ['-filter_complex', vf + af, '-map', '[v]'] + (['-map', '[a]', '-c:a', 'aac', '-b:a', '192k', '-ar', '48000'] if audio else [])
out = 'out/preview.mp4' if a.preview else 'out/hold_on.mp4'
cmd += ['-c:v', 'libx264', '-preset', 'medium', '-crf', '18', '-t', f'{n / 30:.3f}', '-movflags', '+faststart', out]
if not os.path.exists(voice): print('NOTE: voice/voice.wav not found; the video will have no narration.')
subprocess.run(cmd, cwd=ROOT, check=True); shutil.rmtree(seq); print('->', out)
