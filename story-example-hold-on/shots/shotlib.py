"""Shared by all shots: registry, per-shot context, little helpers."""
import bpy, math, random
from mathutils import Vector
from core import *
import people, sets

SHOTS = {}
def shot(f): SHOTS[f.__name__] = f; return f

class Shot:
    def __init__(s, dur):
        s.dur = dur; s.st = people.Stage(); s.cam = Camera()

def hold(S, c, color='#f01830', r=.9, up=3.0, dx=0.0, **k):
    """Give a character a balloon held in the right hand."""
    return people.Balloon(S.st, color, r, (c, 'r'), (dx, 0, up), **k)

HOLD = (48, 14)                                    # arm pose while holding

def hide(obj, on):
    obj.hide_render = on
    for ch in obj.children_recursive: ch.hide_render = on

def shake(t, amp):
    return Vector((math.sin(t * 61) * amp, 0, math.sin(t * 47 + 1) * amp))

def blink(c, t, name, off=0.0):
    c.face('shut' if (t + off) % 3.1 < .12 else name)

def idle(c, t, i=0, **k):
    """Breathing and a small head sway."""
    s = math.sin(t * 2.2 + i)
    pose = dict(arm_r=HOLD, arm_l=(2 * s, 4 + s), head=(1.5 * s, 3 * math.sin(t * .9 + i), 0))
    pose.update(k); c.pose(**pose)

def crowd(S, n, area, face='smile', color='#f01830', seed=1, r=.8, balloons=True, avoid=None):
    """n people on a jittered grid inside area = (x0, x1, y0, y1)."""
    R = random.Random(seed); x0, x1, y0, y1 = area
    cols = max(1, round(math.sqrt(n * (x1 - x0) / max(y1 - y0, 1))))
    rows = math.ceil(n / cols); out = []
    for i in range(n):
        cx, cy = i % cols, i // cols
        x = x0 + (cx + .5 + (.25 if cy % 2 else -.25)) * (x1 - x0) / cols
        y = y0 + (cy + .5) * (y1 - y0) / rows + R.uniform(-.6, .6)
        c = people.person(S.st, i + seed * 7, face=face, pos=(x, y, 0), rz=R.uniform(-15, 15))
        if balloons: hold(S, c, color, r * R.uniform(.85, 1.15), R.uniform(2.4, 3.4))
        out.append(c)
    return out

def number(text, loc, size, color):
    cu = bpy.data.curves.new('t', 'FONT'); cu.body = text; cu.size = size
    cu.align_x = 'CENTER'; cu.align_y = 'CENTER'; cu.extrude = .12; cu.bevel_depth = .03
    o = link(bpy.data.objects.new('t', cu)); o.location = loc; o.rotation_euler.x = math.radians(90)
    cu.materials.append(mat(color, .5, emit=.6))
    return o

class Burst:
    """Little cubes flying out of a point: vanish poof, water splash, confetti."""
    def __init__(s, at, colors, n=60, speed=6, size=.22, gravity=9, seed=3, up=.5):
        R = random.Random(seed); s.at = Vector(at); s.g = gravity; s.parts = []
        for i in range(n):
            v = Vector((R.uniform(-1, 1), R.uniform(-1, 1), R.uniform(-1 + up, 1 + up))).normalized() * speed * R.uniform(.35, 1)
            o = box((size,) * 3, s.at, mat(colors[i % len(colors)], .4, emit=.2), rot=(R.random(), R.random(), 0))
            s.parts.append((o, v))
    def __call__(s, t):
        for o, v in s.parts:
            hide(o, t < 0 or t > 1.6)
            if t >= 0: o.location = s.at + v * t + Vector((0, 0, -.5 * s.g * t * t))
