"""Places. Street runs along +Y, sidewalks at x = ±6..±11, houses face the road."""
import math, random
from core import *

HOUSE = ['#c8385a', '#1546d8', '#2fa08a', '#e8713f', '#e8385f', '#59c07a', '#f0a030']
TRIM, ROOF = '#f4f1fb', '#4a2230'

def house(x, y, col, side):
    """side: +1 = house on the right of the road, -1 = left. Built facing -Y, then turned."""
    h = empty((x, y, 0)); h.rotation_euler.z = math.radians(-90 if side > 0 else 90)
    W, T, C, R = mat(col), mat(TRIM), mat('#24426e', .2, spec=.5), mat(ROOF)
    w, d, ht = 9.0, 7.0, 11.0
    box((w, d, ht), (0, 0, ht / 2), W, h)
    a, b = w / 2 + .4, d / 2 + .35
    V = [(-a, -b, ht), (a, -b, ht), (0, -b, ht + 3.4), (-a, b, ht), (a, b, ht), (0, b, ht + 3.4)]
    poly(V[:], [(0, 2, 5, 3), (1, 4, 5, 2)], R, h)
    poly([(-w / 2, -d / 2 - .01, ht), (w / 2, -d / 2 - .01, ht), (0, -d / 2 - .01, ht + 3.0)], [(0, 1, 2)], W, h)
    for s in (-1, 1):                                                    # white eave trim
        L = math.hypot(a, 3.4)
        box((L, .2, .25), (s * a / 2, -b, ht + 1.7), T, h, rot=(0, s * math.atan2(3.4, a), 0))
    def window(wx, wz, ww=1.5, wh=2.0):
        y0 = -d / 2
        box((ww + .35, .12, wh + .35), (wx, y0 - .04, wz), T, h)
        box((ww, .1, wh), (wx, y0 - .09, wz), C, h)
        box((.1, .06, wh), (wx, y0 - .16, wz), T, h); box((ww, .06, .1), (wx, y0 - .16, wz), T, h)
    for wx in (-2.6, 0, 2.6): window(wx, 8.4)
    window(-2.4, 2.9, 2.0, 2.4)
    box((1.9, .12, 4.0), (1.9, -d / 2 - .04, 2.2), T, h); box((1.55, .1, 3.7), (1.9, -d / 2 - .1, 2.1), mat('#2c5a46'), h)
    # porch: floor, roof, posts, railing
    box((w + .2, 2.6, .35), (0, -d / 2 - 1.3, .18), T, h)
    box((w + .8, 3.0, .28), (0, -d / 2 - 1.4, 5.3), R, h, rot=(math.radians(12), 0, 0))
    box((w + .8, .2, .35), (0, -d / 2 - 2.85, 4.92), T, h)
    for px in (-4.4, -1.5, .7, 3.4, 4.4):
        box((.26, .26, 4.7), (px, -d / 2 - 2.45, 2.65), T, h)
    for x0, x1 in ((-4.4, .7), (3.4, 4.4)):
        box((x1 - x0, .14, .16), ((x0 + x1) / 2, -d / 2 - 2.45, 1.75), T, h)
        for i in range(int((x1 - x0) / .45)):
            box((.11, .11, 1.4), (x0 + .3 + i * .45, -d / 2 - 2.45, 1.0), T, h)
    return h

def lamp(x, y, side, night=False):
    P = mat('#6a5868', .5)
    box((.8, .8, .9), (x, y, .65), mat('#a8948c'))
    cyl(.18, 10, (x, y, 5.5), P)
    box((2.2, .18, .18), (x - side * 1.0, y, 10.3), P)
    ball(.45, (x - side * 2.1, y, 10.2), mat('#ffe79a', emit=5 if night else 1.6), None, (1.2, 1, .6), seg=12)
    if night: light((x - side * 2.1, y, 9.6), 600, '#ffd890', .6)

def tree(x, y, s=1.0):
    box((.7 * s, .7 * s, 3 * s), (x, y, 1.5 * s), mat('#7a4a2a'))
    g1, g2 = mat('#2f9e3a'), mat('#48bf48')
    box((3 * s, 3 * s, 2.2 * s), (x, y, 3.8 * s), g1, bevel=.15)
    box((2.1 * s, 2.1 * s, 1.7 * s), (x + .2 * s, y - .1, 5.5 * s), g2, bevel=.15)

def palm(x, y):
    T = mat('#4a3628')
    for i in range(7):
        cyl(.45 - i * .025, 2.1, (x + i * .08, y, 1 + i * 2), T, seg=8)
    for i in range(7):
        a = i * 2 * math.pi / 7
        ex, ey = math.cos(a), math.sin(a)
        c = (x + .56, y, 14.2)
        tip = (c[0] + ex * 5, c[1] + ey * 5, 12.8)
        mid = (c[0] + ex * 2.6, c[1] + ey * 2.6, 15.0)
        side = (-ey * 1.0, ex * 1.0, 0)
        V = [c, (mid[0] + side[0], mid[1] + side[1], mid[2] - .4), tip, (mid[0] - side[0], mid[1] - side[1], mid[2] - .4), mid]
        poly(V, [(0, 1, 4), (4, 1, 2), (0, 4, 3), (4, 2, 3)], mat('#127a48' if i % 2 else '#17915a'))

def street(night=False, ymin=-44, ymax=110, lamps=True):
    box((600, 900, 1), (0, 200, -.6), mat('#5cae58'))
    box((12, 600, .2), (0, 200, -.06), mat('#23252e', .9))
    for x in (-.28, .28):
        box((.22, 600, .04), (x, 200, .06), mat('#ffcc18', emit=.25))
    for s in (-1, 1):
        box((5.2, 600, .35), (s * 8.6, 200, .03), mat('#c9c5cf'))
        for i, y in enumerate(range(ymin, ymax, 11)):
            house(s * 17.0, y, HOUSE[(i * 2 + (s > 0) * 3 + 1) % len(HOUSE)], s)
            if i % 2 == 0: tree(s * 12.5, y + 5.5, .75)
        if lamps:
            for y in range(ymin + 8, ymax, 22):
                lamp(s * 7.0, y, s, night)
    R = random.Random(4)
    for i in range(10):                                                  # tall blocks behind
        s = -1 if i % 2 else 1
        x, y, h = s * R.uniform(32, 52), 10 + i * 17, R.uniform(24, 52)
        col = R.choice(['#3a7ae8', '#f09048', '#7fd0a8', '#b8506a', '#4a8ae0'])
        box((11, 11, h), (x, y, h / 2), mat(col))
        box((12, 12, 1.4), (x, y, h), mat(col))
        for k in range(-4, 5, 2):
            box((.9, 11.3, h - 6), (x, y + k, h / 2 - 1), mat('#8fb4ff', .25, spec=.5))
    palm(11.5, 30); palm(-11.5, 78)
    red = mat('#e8708a')
    for x in (-8, 8):
        box((1.4, 1.4, 34), (x, ymax + 80, 17), red)
    for z in (14, 24, 32):
        box((17, 1, 1.2), (0, ymax + 80, z), red)
    for x in (-8, 8):
        for i in range(-7, 8):
            h = 4 + 28 * (i / 7) ** 2 if abs(i) < 7 else 4
            box((.25, .25, h), (x, ymax + 80 + i * 4, h / 2 + 4), red)
            box((.5, 4.2, .5), (x, ymax + 80 + i * 4, 4), red)

def stage_platform(y=0.0):
    box((11, 6, 1.0), (0, y, .5), mat('#b06a3a'))
    box((11.4, 6.4, .2), (0, y, 1.05), mat('#d89058'))
    for x in (-5.2, 5.2):
        box((.35, .35, 9), (x, y + 2.6, 5.5), mat(TRIM))
    cols = ['#f01830', '#ffc41f', '#1f6fe0', '#38b86a']
    for i in range(14):                                                  # bunting
        x = -5 + i * .77
        z = 9.6 - .9 * (1 - (x / 5.2) ** 2)
        poly([(x - .33, y + 2.6, z), (x + .33, y + 2.6, z), (x, y + 2.6, z - .8)], [(0, 1, 2)], mat(cols[i % 4]))

def fountain(x=0.0, y=0.0):
    st, w = mat('#d8d4e0'), mat('#35b8f0', .08, spec=.6)
    cyl(5.2, 1.3, (x, y, .65), st, seg=40); cyl(4.6, .2, (x, y, 1.35), w, seg=40)
    for i in range(32):
        a = i / 32 * 2 * math.pi
        box((1.1, .7, .6), (x + 4.9 * math.cos(a), y + 4.9 * math.sin(a), 1.55), st, rot=(0, 0, a + math.pi / 2), bevel=.12)

def bedroom():
    """Room 14 wide, back wall at y = +5, open towards the camera. Bed on the left."""
    wall, floor, white = mat('#6a78c8'), mat('#9a6440'), mat(TRIM)
    box((60, 40, 1), (0, -8, -.5), floor)
    box((60, .6, 30), (0, 5.3, 15), wall)
    for x in (-10, 10): box((.6, 24, 30), (x, -6, 15), mat('#5a68b8'))
    # window with night sky
    box((4.6, .15, 4.6), (3.4, 4.95, 6.3), white)
    box((4.1, .1, 4.1), (3.4, 4.88, 6.3), mat('#1b2a78', emit=.7))
    ball(.55, (4.3, 4.8, 7.3), mat('#fff4c0', emit=2.0), None, (1, .15, 1))
    for i in range(9):
        ball(.05, (1.7 + (i * 1.37) % 3.4, 4.8, 4.6 + (i * .91) % 3.4), mat('#ffffff', emit=3), None, seg=8)
    box((4.2, .1, .15), (3.4, 4.8, 6.3), white); box((.15, .1, 4.2), (3.4, 4.8, 6.3), white)
    # bed
    box((4.6, 6.4, 1.1), (-3.4, 1.4, .75), mat('#7a4a2a'), bevel=.15)
    box((4.3, 6.1, .6), (-3.4, 1.4, 1.55), white, bevel=.2)
    box((4.4, 3.7, .3), (-3.4, .1, 1.98), mat('#ff5f9e'), bevel=.14)
    box((2.8, 1.3, .5), (-3.4, 3.7, 2.05), mat('#ffe27a'), bevel=.22)
    box((4.8, .4, 3.0), (-3.4, 4.75, 1.8), mat('#8a5632'), bevel=.15)
    # shelf, lamp, rug, pictures
    box((1.6, 1.4, 1.8), (.2, 4.2, .9), mat('#a86a3c'), bevel=.08)
    cyl(.55, .7, (.2, 4.2, 2.9), mat('#ffd070', emit=1.6), r2=.35); cyl(.08, .8, (.2, 4.2, 2.2), white)
    light((.2, 3.6, 3.2), 180, '#ffc880', .7)
    light((-2, -7, 9), 900, '#b8c8ff', 3.0)
    cyl(3.6, .08, (.8, -1.2, .04), mat('#38b8a8'), seg=40)
    for x, col in ((-6.6, '#ffc41f'), (-1.0, '#38b86a')):
        box((1.8, .1, 2.2), (x, 4.95, 7.4), white); box((1.5, .1, 1.9), (x, 4.9, 7.4), mat(col))

def clouds(n, zlo, zhi, spread=60, seed=2, ymin=14):
    R = random.Random(seed); m = mat('#ffffff', 1.0, emit=.12)
    for _ in range(n):
        c = (R.uniform(-spread, spread), R.uniform(ymin, ymin + spread), R.uniform(zlo, zhi))
        for k in range(6):
            ball(R.uniform(1.4, 3.6), (c[0] + R.uniform(-5, 5), c[1] + R.uniform(-2, 2), c[2] + R.uniform(-.8, .8)),
                 m, None, (1.3, 1, .75), seg=20)

def shoe(loc, col, rz=0.0, tilt=0.0):
    e = empty(loc); e.rotation_euler = (tilt, 0, rz)
    box((.55, 1.0, .35), (0, -.1, 0), mat(col), e, .15)
    box((.55, .5, .5), (0, .2, .25), mat(col), e, .15)
    box((.6, 1.08, .14), (0, -.1, -.22), mat('#ffffff'), e, .05)
    return e

def frog(loc):
    e = empty(loc); g = mat('#46d24a', .5)
    ball(.45, (0, 0, .3), g, e, (1.2, 1, .7))
    for x in (-.24, .24):
        ball(.19, (x, -.2, .66), g, e); ball(.11, (x, -.35, .7), mat('#ffffff'), e); ball(.055, (x, -.45, .71), mat('#101010'), e)
        box((.25, .7, .15), (x * 2.2, .05, .1), g, e, .06)
    return e

def sandwich(loc, s=1.0):
    e = empty(loc); e.scale = (s,) * 3
    for z, w, col in ((0, 1.7, '#d89a50'), (.3, 1.85, '#52c83c'), (.48, 1.75, '#e8303a'), (.66, 1.8, '#ffd23a'), (.96, 1.7, '#d89a50')):
        box((w, 1.2, .32 if col == '#d89a50' else .18), (0, 0, z), mat(col), e, .08)
    return e

def door_wall():
    """Front of the kids' blue house, seen straight on; door right of centre."""
    W, T = mat('#1546d8'), mat(TRIM)
    box((60, 60, 1), (0, 0, -.5), mat('#c9c5cf'))
    box((24, 1, 16), (0, 3.5, 8), W)
    box((3.8, .2, 6.9), (2.0, 2.95, 3.45), T); box((3.2, .2, 6.4), (2.0, 2.85, 3.2), mat('#2c5a46'))
    ball(.18, (.85, 2.68, 3.1), mat('#ffc41f', .3, spec=.5))
    for x in (-5, 7.2):
        box((2.9, .2, 3.6), (x, 2.95, 5.2), T); box((2.4, .2, 3.1), (x, 2.85, 5.2), mat('#24426e', .2, spec=.5))
        box((.14, .1, 3.1), (x, 2.72, 5.2), T); box((2.4, .1, .14), (x, 2.72, 5.2), T)
    box((24, 3, .5), (0, 2.0, 11.0), mat(ROOF)); box((24, .25, .4), (0, .5, 10.7), T)
    for x in (-8.5, 8.8): box((.45, .45, 11), (x, .6, 5.4), T)
