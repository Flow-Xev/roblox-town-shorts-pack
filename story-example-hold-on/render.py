"""xvfb-run -a blender -b --factory-startup -noaudio -P render.py -- [--res 720x1280] [--samples 8] [--engine eevee|cycles] [--shots s01,s05]
   [--stills] [--thumb] [--step 2] [--out renders]      Finished frames are skipped, so you can stop and resume."""
import bpy, sys, os, argparse, shutil, random, csv, time
ROOT = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(ROOT, 'lib'), os.path.join(ROOT, 'shots')]
import core, people, shotlib
import act1, act2, act3

p = argparse.ArgumentParser()
p.add_argument('--res', default='720x1280'); p.add_argument('--samples', type=int, default=8)
p.add_argument('--engine', default='eevee', choices=['eevee', 'cycles'])
p.add_argument('--shots', default=''); p.add_argument('--stills', action='store_true')
p.add_argument('--thumb', action='store_true'); p.add_argument('--step', type=int, default=1)
p.add_argument('--out', default='')
a = p.parse_args(sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else [])
W, H = map(int, a.res.split('x'))
out = os.path.join(ROOT, a.out or ('stills' if a.stills else 'renders'))

rows = list(csv.DictReader(open(os.path.join(ROOT, 'voice/shots.tsv')), delimiter='\t'))
if a.thumb: rows = [dict(id='thumb', start_frame='1', end_frame='1')]
elif a.shots: rows = [r for r in rows if r['id'] in a.shots.split(',')]

for r in rows:
    sid, n = r['id'], int(r['end_frame']) - int(r['start_frame']) + 1
    d = os.path.join(out, sid)
    meta = f'{n} {a.res} {a.samples} {a.step} {a.engine}'
    mf = os.path.join(d, 'meta.txt')
    if os.path.exists(mf) and open(mf).read() != meta: shutil.rmtree(d)   # timing or quality changed
    os.makedirs(d, exist_ok=True); open(mf, 'w').write(meta)
    if a.stills: idx = sorted({int(n * .12), n // 2, int((n - 1) * .93)})
    else: idx = range(0, n, a.step)
    todo = [i for i in idx if not os.path.exists(f'{d}/{i + 1:04d}.png')]
    if todo:
        t0 = time.time()
        core.reset(); random.seed(int(sid[1:]) if sid[1:].isdigit() else 7)
        S = shotlib.Shot(n / 30)
        upd = shotlib.SHOTS[sid](S)
        core.settings(W, H, a.samples, a.engine)
        for i in todo:
            u, t = (i / max(n - 1, 1)), i / 30
            upd(u, t); S.st.finish(t)
            tmp = f'{d}/.tmp.png'
            bpy.context.scene.render.filepath = tmp
            bpy.ops.render.render(write_still=True)
            os.replace(tmp, f'{d}/{i + 1:04d}.png')              # never leaves a half-written frame
        print(f'DONE {sid}: {len(todo)} frames in {time.time() - t0:.0f} s', flush=True)
    if not a.stills and a.step > 1:
        for i in range(n):
            f = f'{d}/{i + 1:04d}.png'
            if not os.path.exists(f): shutil.copyfile(f'{d}/{i - i % a.step + 1:04d}.png', f)
