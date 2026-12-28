"""Faces drawn with signed-distance math (numpy). Canvas = head front, x,z in [-0.6, 0.6] studs."""
import bpy
import numpy as np

N = 384
g = (np.arange(N) + .5) / N * 1.2 - .6
X, Z = np.meshgrid(g, g)                      # row 0 = bottom, as Blender stores pixels
PX = 1.2 / N

def ell(cx, cz, rx, rz):
    return (np.hypot((X - cx) / rx, (Z - cz) / rz) - 1) * min(rx, rz)

def line(pts, w):
    d = np.full(X.shape, 9.0)
    for (ax, az), (bx, bz) in zip(pts, pts[1:]):
        px, pz, dx, dz = X - ax, Z - az, bx - ax, bz - az
        h = np.clip((px * dx + pz * dz) / (dx * dx + dz * dz + 1e-9), 0, 1)
        d = np.minimum(d, np.hypot(px - dx * h, pz - dz * h) - w)
    return d

def curve(cx, cz, half, bend, w):             # bend > 0 = smile, < 0 = frown
    t = np.linspace(-1, 1, 17)
    return line([(cx + half * s, cz + bend * (s * s - .6)) for s in t], w)

class C:
    def __init__(s): s.a = np.zeros((N, N, 4), np.float32)
    def put(s, d, hexc, clip=None):
        c = np.array([int(hexc[i:i + 2], 16) / 255 for i in (0, 2, 4)], np.float32)
        m = np.clip(.5 - d / PX, 0, 1)
        if clip is not None: m = m * np.clip(.5 - clip / PX, 0, 1)
        m = m[..., None]
        s.a[..., :3] = s.a[..., :3] * (1 - m) + c * m
        s.a[..., 3:] = np.maximum(s.a[..., 3:], m)

INK, WHITE, TONGUE, TEAR = '161218', 'ffffff', 'ff6b7d', '5cc8ff'

def classic_eyes(c, z=.11):
    for x in (-.17, .17):
        c.put(ell(x, z, .052, .095), INK)

def big_eyes(c, pupil=.05, z=.09, rx=.125, rz=.15):
    for x in (-.19, .19):
        c.put(ell(x, z, rx + .025, rz + .025), INK)
        c.put(ell(x, z, rx, rz), WHITE)
        c.put(ell(x, z - .01, pupil, pupil * 1.15), INK)
        c.put(ell(x + pupil * .35, z + pupil * .45, pupil * .32, pupil * .32), WHITE)

def brows(c, inner, outer, z=.31):
    for s in (-1, 1):
        c.put(line([(s * .08, z + inner), (s * .30, z + outer)], .026), INK)

def open_mouth(c, z, rx, rz):
    d = ell(0, z, rx, rz)
    c.put(d - .018, INK); c.put(d, '4a0d16'); c.put(ell(0, z - rz * .75, rx * .75, rz * .6), TONGUE, clip=d)

def d_mouth(c, z=-.14, rx=.23, rz=.19):
    d = np.maximum(ell(0, z, rx, rz), Z - z)
    c.put(d - .018, INK); c.put(d, '4a0d16')
    c.put(Z - (z - .02) if False else np.maximum(d, (z - .045) - Z), WHITE)
    c.put(ell(0, z - rz * .9, rx * .6, rz * .45), TONGUE, clip=d)

def draw(name):
    c = C()
    if name == 'smile':
        classic_eyes(c); c.put(curve(0, -.17, .2, .13, .030), INK)
    elif name == 'happy':
        big_eyes(c, .085); d_mouth(c)
    elif name == 'laugh':
        for x in (-.19, .19): c.put(curve(x, .10, .11, -.10, .028), INK)
        d_mouth(c, -.10, .25, .23)
    elif name == 'scared':
        big_eyes(c, .038); brows(c, .09, -.01, .32); open_mouth(c, -.24, .11, .13)
    elif name == 'shock':
        big_eyes(c, .028, .11, .135, .17); brows(c, .05, .05, .36); open_mouth(c, -.25, .13, .17)
    elif name == 'cry':
        big_eyes(c, .075); brows(c, .09, -.02, .32); open_mouth(c, -.27, .17, .13)
        for x in (-.25, .25):
            c.put(line([(x, -.04), (x * 1.08, -.34)], .040), TEAR)
            c.put(ell(x * 1.1, -.38, .062, .075), TEAR)
    elif name == 'worried':
        classic_eyes(c, .09); brows(c, .08, -.02, .28); c.put(curve(0, -.22, .13, -.07, .026), INK)
    elif name == 'angry':
        classic_eyes(c, .08); brows(c, -.07, .03, .26); c.put(curve(0, -.23, .15, -.08, .03), INK)
    elif name == 'determined':
        big_eyes(c, .07, .08, .11, .11); brows(c, -.06, .04, .27); c.put(curve(0, -.2, .17, .06, .03), INK)
    elif name == 'shut':
        for x in (-.18, .18): c.put(curve(x, .08, .1, .07, .028), INK)
        c.put(curve(0, -.21, .09, -.03, .026), INK)
    elif name == 'peek':
        c.put(curve(-.18, .08, .1, .07, .028), INK)
        c.put(ell(.19, .09, .12, .14), INK); c.put(ell(.19, .09, .097, .117), WHITE); c.put(ell(.19, .08, .055, .065), INK)
        c.put(curve(0, -.22, .11, -.02, .026), INK)
    elif name == 'shout':
        big_eyes(c, .05, .12, .11, .12); brows(c, -.02, .06, .31); open_mouth(c, -.21, .19, .2)
    elif name == 'creepy':                    # the too-wide town smile
        big_eyes(c, .045, .13, .1, .12); d_mouth(c, -.08, .33, .29)
    elif name in ('wink_balloon', 'eyes_balloon', 'evil_balloon'):
        xs = (-.2,) if name == 'wink_balloon' else (-.2, .2)
        for x in xs:
            c.put(ell(x, .13, .13, .15), INK); c.put(ell(x, .13, .10, .12), 'ffe93d')
            c.put(ell(x, .13, .028, .10), INK); c.put(ell(x + .04, .18, .022, .022), WHITE)
        if name != 'wink_balloon':
            for s in (-1, 1): c.put(line([(s * .07, .27), (s * .34, .39)], .03), INK)
        if name == 'evil_balloon':
            d = np.maximum(ell(0, -.06, .40, .35), Z - (-.10 + .9 * X * X))
            c.put(d - .022, INK); c.put(d, '2a0508')
            tri = np.abs(((X / .11) % 1) - .5) * 2            # zig-zag teeth
            top = (-.10 + .9 * X * X) - .09 * tri
            c.put(np.maximum(d, top - Z), WHITE)
            bot = -.06 - .35 * np.sqrt(np.clip(1 - (X / .40) ** 2, 0, 1)) + .08 * (1 - tri)
            c.put(np.maximum(d, Z - bot), WHITE)
    elif name != 'none':
        raise ValueError(name)
    return c.a

_cache = {}

def image(name):
    img = _cache.get(name)
    try:
        if img and img.name: return img
    except ReferenceError:
        pass
    img = bpy.data.images.new('face_' + name, N, N, alpha=True)
    img.pixels.foreach_set(draw(name).ravel())
    img.pack()
    _cache[name] = img
    return img
