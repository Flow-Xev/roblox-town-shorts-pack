"""s01-s17: the rule, the town, Milo and Pip."""
import math
from mathutils import Vector
from core import *
from shotlib import *
import people, sets

@shot
def s01(S):
    """In this world, everyone is born holding a red balloon"""
    world('day'); sets.street()
    a = people.milo(S.st, pos=(-1.3, 2, 0), face='happy'); hold(S, a, up=2.6)
    b = people.pip(S.st, pos=(1.3, 1.6, 0), face='happy'); hold(S, b, up=2.4, r=.75)
    cs = crowd(S, 16, (-5.5, 5.5, 5, 30))
    def up(u, t):
        for i, c in enumerate([a, b] + cs): idle(c, t, i)
        S.cam.look(vlerp((0, -17, 9), (0, -10.5, 5.5), ease(u)), vlerp((0, 8, 6), (0, 5, 4.8), ease(u)), 34)
    return up

@shot
def s02(S):
    """and if you let go, you disappear."""
    world('day'); sets.street()
    m = people.person(S.st, 3, face='smile', pos=(0, 0, 0), style='short')
    bl = hold(S, m, up=2.8)
    poof = Burst((0, 0, 3), ['#ffffff', '#bfe6ff', '#ffd8e8'], 90, 7, .28, 2)
    def up(u, t):
        gone = u > .58
        idle(m, t, arm_r=HOLD if u < .28 else (70, 35))
        m.face('smile' if u < .3 else 'shock')
        if u >= .28:
            v = u - .28
            bl.holder = None; bl.anchor = None
            bl.pos = Vector((-2.0, -.6, 7.0 + v * 9))
        else:
            bl.holder = (m, 'r')
        m.root.scale = (m.sc * (1 - .8 * seg(u, .46, .58)), m.sc, m.sc * (1 + .15 * seg(u, .46, .58)))
        hide(m.root, gone)
        if bl.string: hide(bl.string, u >= .28)
        poof((u - .58) * S.dur)
        S.cam.frame((-.4, 0, 4.6), lerp(10.5, 9.5, u), 45, az=8, el=3)
    return up

def night_pip(S):
    world('night'); sets.bedroom()
    p = people.pip(S.st, pos=(-3.4, .8, 2.45), face='shut')
    p.root.rotation_euler.x = math.radians(-90)
    box((2.6, 1.7, .4), (-3.4, .7, 2.45), mat('#ff5f9e'), bevel=.2)
    light((-2.0, .5, 6.0), 250, '#cdd8ff', 1.5)
    bl = people.Balloon(S.st, r=.9, anchor=Vector((-2.5, 2.2, 3.0)))
    return p, bl

@shot
def s03(S):
    """Last night, my little sister's balloon"""
    p, bl = night_pip(S)
    def up(u, t):
        p.pose(arm_l=(12, 8), arm_r=(12, 8), head=(0, 6 * math.sin(t), 0))
        bl.pos = Vector((-.9, 2.4, 5.5))
        S.cam.frame(vlerp((-2.7, 3.0, 3.8), (-2.6, 3.0, 3.9), u), lerp(10, 8, ease(u)), 40, az=18, el=42)
    return up

@shot
def s04(S):
    """grew bigger than our bedroom."""
    p, bl = night_pip(S)
    def up(u, t):
        k = pop(seg(u, .05, .85))
        p.pose(arm_l=(12, 8), arm_r=(12, 8))
        p.face('shut' if u < .6 else 'shock')
        bl.r = lerp(.9, 4.3, k); bl.pos = Vector((lerp(-2.4, -.4, k), lerp(2.2, .6, k), lerp(5.7, 9.0, k)))
        S.cam.frame((-1.6, 1.5, lerp(4.8, 6.2, ease(u))), lerp(10, 16.5, ease(u)), 30, az=8, el=8)
        S.cam.o.location += shake(t, .09 * seg(u, .1, .5) * (1 - seg(u, .7, 1)))
    return up

@shot
def s05(S):
    """You see, big balloons mean you're special."""
    world('day'); sets.street()
    cs = []
    for i, (x, r, up_, col) in enumerate(((-3.6, .35, 1.6, '#f01830'), (0, 1.0, 3.2, '#f01830'), (3.9, 2.7, 6.0, '#f01830'))):
        c = people.person(S.st, i + 1, pos=(x, i * 1.2, 0), face=('worried', 'smile', 'laugh')[i])
        hold(S, c, col, r, up_, dx=(0, 0, .8)[i]); cs.append(c)
    def up(u, t):
        for i, c in enumerate(cs): idle(c, t, i)
        x = lerp(-3.0, 2.5, seg(u, .15, .9))
        S.cam.look((x * .6, -lerp(17, 21, u), 6), (x, 1, lerp(5.5, 7.5, u)), 38)
    return up

def the_mayor(S, pos=(0, 0, 0), r=5.0, face='happy', up_=8.5):
    m = people.mayor(S.st, pos=pos, face=face)
    bl = hold(S, m, '#ffc41f', r, up_, dx=1.4)
    return m, bl

@shot
def s06(S):
    """The mayor's is house-sized,"""
    world('day'); sets.street()
    m, bl = the_mayor(S, (0, 6, 0))
    def up(u, t):
        idle(m, t, arm_l=(10, 40), head=(-8, 0, 0))
        S.cam.look((lerp(3, 1.5, u), -13, 1.6), (0, 6, lerp(4.5, 11, ease(u * 1.2))), 24)
    return up

@shot
def s07(S):
    """so everyone bows."""
    world('day'); sets.street()
    m, bl = the_mayor(S, (0, 9, 0), 3.6, 'laugh', 6.0)
    cs = [people.person(S.st, i + 4, pos=(x, y, 0), rz=100 if x < 0 else -100, face='shut')
          for i, (x, y) in enumerate(((-4, 4), (4, 4), (-4.5, 0), (4.5, 0)))]
    for c in cs: hold(S, c, r=.6, up=2.2)
    def up(u, t):
        k = pop(seg(u, .08, .55))
        for c in cs: c.pose(arm_r=HOLD, arm_l=(-20 * k, 10), lean=58 * k)
        idle(m, t, arm_l=(100, 30))
        S.cam.look((0, lerp(-17, -15, u), 8.5), (0, 6, 5), 34)
    return up

@shot
def s08(S):
    """My teacher's is grape-sized,"""
    world('day'); sets.street()
    c = people.teacher(S.st, pos=(0, 0, 0), face='worried')
    bl = people.Balloon(S.st, '#b23cd8', .2, (c, 'r'), (0, 0, .9))
    def up(u, t):
        c.pose(arm_r=(100, 12), head=(2, -14, 0))
        c.face('worried' if u < .6 else 'shut')
        S.cam.frame((-.85, -.6, 4.6), lerp(6.0, 4.2, pop(seg(u, 0, .4))), 55, az=-6, el=2)
    return up

@shot
def s09(S):
    """so nobody listens."""
    world('day'); sets.street()
    c = people.teacher(S.st, pos=(.2, 4.5, .9), face='shout')
    box((2.6, 2, .9), (.2, 4.5, .45), mat('#b06a3a'), bevel=.1)
    bl = people.Balloon(S.st, '#b23cd8', .2, (c, 'r'), (0, 0, .9))
    ks = [people.person(S.st, i + 11, scale=.72, pos=(x, y, 0), face=f, rz=z)
          for i, (x, y, f, z) in enumerate(((-2.2, .2, 'shut', -20), (.3, -.8, 'smile', 10), (2.5, .4, 'happy', 30)))]
    def up(u, t):
        w = math.sin(t * 9)
        c.pose(arm_r=(150 + 15 * w, 30), arm_l=(120 - 20 * w, 40), head=(0, 6 * w, 0))
        for i, k in enumerate(ks):
            k.pose(arm_l=(25, -12), arm_r=(25, -12), head=(0, (24, -10, -28)[i], 8 * math.sin(t * 2 + i)))
        S.cam.look((0, lerp(-15, -13.5, u), 5.2), (0, 2, 3.8), 42)
    return up

@shot
def s10(S):
    """And Mr. Porter"""
    world('day'); sets.street()
    c = people.porter(S.st, pos=(0, 0, 0), face='laugh')
    sw = sets.sandwich((-2.0, -1.2, 3.3), .8)
    people.Balloon(S.st, r=.9, anchor=Vector((-2.0, -1.2, 4.0))).pos = Vector((-2.3, -1.0, 7.0))
    def up(u, t):
        c.pose(arm_l=(150, 30 + 22 * math.sin(t * 11)), arm_r=(75, -5), head=(0, 8 * math.sin(t * 3), 6))
        S.cam.frame((-.3, 0, 4.6), lerp(10, 8.5, pop(seg(u, 0, .6))), 45, az=6, el=2)
    return up

@shot
def s11(S):
    """ties his to a sandwich."""
    world('day'); sets.street()
    c = people.porter(S.st, pos=(0, .8, 0), face='happy')
    sw = sets.sandwich((0, -1.1, 2.2), 1.2)
    bl = people.Balloon(S.st, r=.8, anchor=Vector((0, -1.1, 3.5)))
    def up(u, t):
        c.pose(arm_l=(68, -12), arm_r=(68, -12), head=(12, 0, 4 * math.sin(t * 4)))
        c.face('happy' if u < .55 else 'laugh')
        bl.pos = Vector((.2, -1.1, 6.6))
        S.cam.frame((0, -.6, lerp(3.4, 4.2, seg(u, .3, .9))), lerp(5.2, 7.4, ease(u)), 45, az=-10, el=6)
    return up

@shot
def s12(S):
    """But I'm Milo,"""
    world('day'); sets.street()
    m = people.milo(S.st, face='smile'); hold(S, m, up=3.6, dx=-.7)
    def up(u, t):
        idle(m, t)
        m.face('smile' if u < .45 else 'happy')
        S.cam.frame((-.35, 0, 3.9), lerp(5.4, 4.4, pop(seg(u, 0, .5))), 55, az=10, el=2)
    return up

@shot
def s13(S):
    """and my only job is Pip."""
    world('day'); sets.street()
    m = people.milo(S.st, pos=(-1.5, 0, 0), face='determined'); hold(S, m, up=2.8, dx=-.4)
    p = people.pip(S.st, pos=(1.5, 0, 0), face='smile'); hold(S, p, up=2.6, r=.75, dx=.6)
    def up(u, t):
        k = pop(seg(u, .2, .55))
        m.pose(arm_r=HOLD, arm_l=(62 * k, 26 * k), head=(3, 30 * k, 0))
        idle(p, t, 2)
        p.face('smile' if u < .6 else 'happy')
        S.cam.frame((0, 0, 3.6), lerp(9.5, 8.6, u), 48, az=0, el=4)
    return up

@shot
def s14(S):
    """She's six, scared of everything,"""
    world('day'); sets.street()
    p = people.pip(S.st, face='worried'); hold(S, p, up=2.4, r=.75)
    def up(u, t):
        sc = u > .45
        p.pose(arm_r=HOLD, arm_l=(95, -18) if sc else (5, 4), head=(6, 0, 7 * math.sin(t * 2)))
        p.face('scared' if sc else 'worried')
        S.cam.frame((-.2, 0, 3.0), lerp(4.6, 3.5, ease(u)), 55, az=-8, el=6)
        if sc: S.cam.o.location += shake(t, .025)
    return up

@shot
def s15(S):
    """even frogs."""
    world('day'); sets.street()
    p = people.pip(S.st, pos=(1.0, .8, 0), face='shock'); hold(S, p, up=2.6, r=.75, dx=.5)
    f = sets.frog((-1.6, -1.2, 0)); f.scale = (1.25,) * 3; f.rotation_euler.z = math.radians(35)
    def up(u, t):
        j = math.sin(math.pi * clamp((u - .15) / .7))
        p.at((1.0, .8, 2.4 * j), -20)
        p.pose(arm_r=(70, 50), arm_l=(150, 50), leg_l=45 * j, leg_r=-30 * j)
        p.face('shock' if u < .6 else 'cry')
        f.location = (-1.6, -1.2, .9 * abs(math.sin(u * math.pi * 3)) * (u < .4))
        S.cam.frame((-.2, 0, 2.7), 8.2, 45, az=4, el=12)
    return up

@shot
def s16(S):
    """so every night I tie her string on,"""
    world('night'); sets.bedroom()
    p = people.pip(S.st, pos=(-1.2, -1.0, 0), face='smile', rz=55)
    m = people.milo(S.st, pos=(1.5, -1.0, 0), face='determined', rz=-55)
    bl = people.Balloon(S.st, r=.8, holder=(p, 'l'), offset=(0, 0, 3.0))
    light((0, -5, 6), 500, '#ffe0b0', 2)
    def up(u, t):
        w = math.sin(t * 12)
        p.pose(arm_l=(68, -4), head=(10, 0, 0))
        m.pose(arm_l=(62 + 6 * w, -20), arm_r=(62 - 6 * w, -20), head=(14, 0, 0), lean=10)
        S.cam.frame((.1, -1.0, 3.3), lerp(8.6, 6.8, ease(u)), 45, az=lerp(-10, 4, u), el=8)
    return up

@shot
def s17(S):
    """twice."""
    world('night'); sets.bedroom()
    light((1, -6, 5), 600, '#fff0d8', 1.5)
    cen = Vector((0, -2, 3.6))
    box((5.5, 1.2, 1.2), cen + Vector((-2.2, 0, 0)), mat('#ff6fae'), bevel=.12)
    box((1.8, 1.14, 1.14), cen + Vector((1.45, 0, 0)), mat('#f2c29b'), bevel=.12)
    R, knots = mat('#ffffff', .5, emit=.15), []
    for x in (.95, 1.75):
        e = empty(cen + Vector((x, 0, 0)))
        for dy, dz, sy, sz in ((-.61, 0, .08, 1.3), (.61, 0, .08, 1.3), (0, .61, 1.3, .08), (0, -.61, 1.3, .08)):
            box((.14, sy, sz), (0, dy, dz), R, e, .03)
        for s in (-1, 1):
            box((.6, .1, .14), (s * .24, -.68, .14 * s), R, e, .04, (0, math.radians(-25), 0))
            box((.12, .1, .65), (s * .14, -.68, -.34), R, e, .04, (0, math.radians(-18 * s), 0))
        ball(.15, (0, -.68, 0), mat('#f01830', .3), e)
        knots.append(e)
    s = cyl(.04, 1, (0, 0, 0), R); between(s, cen + Vector((1.75, 0, .6)), cen + Vector((2.6, 0, 5)))
    def up(u, t):
        for e, at in zip(knots, (.02, .45)):
            k = pop(seg(u, at, at + .3)); hide(e, u < at); e.scale = (max(k, .01),) * 3
        S.cam.frame(cen + Vector((1.2, 0, 0)), lerp(6.2, 5.2, u), 60, az=8, el=10)
    return up
