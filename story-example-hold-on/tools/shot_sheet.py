#!/usr/bin/env python3
"""One sheet with every shot (3 frames each, 4 shots per row, in order). python3 tools/shot_sheet.py [stills|renders]"""
import csv, glob, os, shutil, subprocess, sys, tempfile
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
src = sys.argv[1] if len(sys.argv) > 1 else 'stills'
ids = [r['id'] for r in csv.DictReader(open(f'{ROOT}/voice/shots.tsv'), delimiter='\t')]
if len(sys.argv) > 2: ids = sys.argv[2].split(',')
tmp = tempfile.mkdtemp(); n = 0
for sid in ids:
    have = sorted(glob.glob(f'{ROOT}/{src}/{sid}/[0-9]*.png'))
    for k in range(3):
        f = have[k * (len(have) - 1) // 2]
        lab = f",drawtext=text='{sid}':x=4:y=4:fontsize=20:fontcolor=white:box=1:boxcolor=black" if k == 0 else ''
        subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-vf', f'scale=150:266{lab},pad=150+{6 if k == 2 else 0}:272:0:0:black', '-s', '156x272', f'{tmp}/{n:04d}.png'], check=True); n += 1
os.makedirs(f'{ROOT}/out', exist_ok=True)
rows = -(-len(ids) // 4)
subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', f'{tmp}/%04d.png', '-vf', f'tile=12x{rows}', '-frames:v', '1', f'{ROOT}/out/shot_sheet.png'], check=True)
shutil.rmtree(tmp); print('out/shot_sheet.png')
