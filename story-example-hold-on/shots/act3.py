"""s37-s57: up in the sky, letting go, the whole town."""
import math, random
from mathutils import Vector
from core import *
from shotlib import *
import people, sets
from act2 import dangle, dangle_pose
from act1 import night_pip

@shot
def s37(S):
    """past the roofs, past the birds,"""
    world('sunset'); sets.street()
    m, p, pb, mb = dangle(S, 24)
    birds = []
    for i in range(7):
        e = empty((0, 0, 0))
        wings = [box((1.2, .4, .1), (s * .55, 0, 0), mat('#f8f8ff'), e, .03) for s in (-1, 1)]
        box((.3, .8, .25), (0, 0, 0), mat('#f8f8ff'), e, .08)
        birds.append((e, wings))
    def up(u, t):
        z = 22 + 14 * u
        m.at((-.95, 0, z)); p.at((0, 0, z + 4)); dangle_pose(m, p, t)
        for i, (e, wings) in enumerate(birds):
            e.location = (-16 + 24 * u + (i % 4) * 2.4, -3 + (i % 3) * 3, z + 1 + (i * 1.9) % 9)
            e.rotation_euler.z = math.radians(-90)
            for s, w in zip((-1, 1), wings): w.rotation_euler.y = -s * .6 * math.sin(t * 14 + i)
        S.cam.look((3, -24, z + 19), (0, 2, z + 4), 32)
    return up

@shot
def s38(S):
    """and there is no city up here."""
    world('high'); sets.clouds(14, -16, -8, 55, 5, ymin=6)
    m, p, pb, mb = dangle(S, 0, 'scared', 'shock')
    def up(u, t):
        dangle_pose(m, p, t * .6); m.at((-.95, 0, u)); p.at((0, 0, 4 + u))
        S.cam.frame((0, 0, 8), lerp(22, 36, ease(u)), 35, az=lerp(-25, 20, u), el=6)
    return up

@shot
def s39(S):
    """Only empty shoes, drifting."""
    world('high'); sets.clouds(10, -14, -7, 50, 9, ymin=10)
    R = random.Random(12)
    cols = ['#e8303a', '#1f6fe0', '#38b86a', '#ffc41f', '#ff6fae', '#8a4fd0', '#22222a']
    sh = [(sets.shoe((R.uniform(-5, 5), R.uniform(-2, 22), R.uniform(-7, 9)), cols[i % 7], R.random() * 6, R.uniform(-.6, .6)), R.random()) for i in range(46)]
    hero = sets.shoe((0, -3, 0), '#e8303a'); hero.scale = (1.5,) * 3
    start = [o.location.copy() for o, _ in sh]
    def up(u, t):
        for (o, ph), s in zip(sh, start):
            o.location = s + Vector((math.sin(t + ph * 6) * .4, 0, t * (.4 + ph * .5)))
            o.rotation_euler.z = ph * 6 + t * (ph - .5)
        hero.location = (-.4 + .8 * u, -3, -.8 + 1.4 * u); hero.rotation_euler = (math.radians(15), math.radians(10 * u), math.radians(50 + 40 * u))
        S.cam.look((0, -15, 1), (0, 0, lerp(0, 1.2, u)), 40)
    return up

@shot
def s40(S):
    """The balloons never kept us alive."""
    world('high')
    bl = people.Balloon(S.st, r=3.0, face='evil_balloon', anchor=Vector((0, 0, -9)))
    def up(u, t):
        bl.pos = Vector((0, 0, 0))
        S.cam.frame((0, 0, -.3), lerp(14, 6.0, ease(u)), 50, az=lerp(-14, 0, u), el=-4, roll=lerp(.12, 0, u))
        S.cam.o.location += shake(t, .06 * u)
    return up

@shot
def s41(S):
    """They were waiting until they could carry us away."""
    world('sunset'); sets.clouds(10, -18, -9, 55, 6, ymin=8)
    m, p, pb, mb = dangle(S, 0, 'scared', 'scared')
    cols = ['#f01830', '#1f6fe0', '#ffc41f', '#38b86a', '#8a4fd0', '#ff6fae']
    ring = [people.Balloon(S.st, cols[i % 6], 1.7, face='evil_balloon', anchor=None) for i in range(10)]
    def up(u, t):
        dangle_pose(m, p, t)
        for i, b in enumerate(ring):
            a = i / 10 * 2 * math.pi + t * .35
            R = lerp(15, 9, ease(u))
            z = 6 + 5 * math.sin(i * 2.3)
            # keep the camera side open
            y = math.sin(a) * R
            b.pos = Vector((math.cos(a) * R, max(y, -1.5), z))
            if b.string: b.anchor = b.pos + Vector((.3, 0, -4.5))
        S.cam.frame((0, 0, 7.5), lerp(21, 24, u), 32, az=lerp(-8, 8, u), el=2)
    return up

def skyface(S, face, who, az):
    world('high'); sets.clouds(8, -20, -12, 40, 11, ymin=20)
    m, p, pb, mb = dangle(S, 0, 'cry', 'shout')
    return m, p

@shot
def s42(S):
    """"Pip, let go!\""""
    m, p = skyface(S, 'shout', 'm', 0)
    def up(u, t):
        dangle_pose(m, p, t)
        m.pose(arm_l=(180, 0), arm_r=(62, 40), head=(-8, 0, 0))
        S.cam.frame((-.95, -.2, 3.85), lerp(3.8, 2.7, pop(seg(u, 0, .4))), 50, az=-14, el=4)
        S.cam.o.location += shake(t, .035)
    return up

@shot
def s43(S):
    """"I'll disappear!\""""
    m, p = skyface(S, 'cry', 'p', 0)
    def up(u, t):
        dangle_pose(m, p, t)
        p.pose(arm_r=(172, 8), arm_l=(70, 45), head=(10, 0, 9 * math.sin(t * 9)))
        S.cam.frame((0, 0, 7.0), lerp(3.3, 2.7, u), 55, az=12, el=-6)
        S.cam.o.location += shake(t, .025)
    return up

@shot
def s44(S):
    """So I go first."""
    world('high'); sets.clouds(8, -20, -12, 40, 11, ymin=20)
    m = people.milo(S.st, face='worried'); bl = people.Balloon(S.st, r=.9, holder=(m, 'r'), offset=(-.5, -.2, 2.0))
    def up(u, t):
        k = pop(seg(u, .2, .6))
        m.pose(arm_l=(180, 0), arm_r=(lerp(40, 105, k), 22), head=(2, 0, 0))
        m.face('worried' if u < .35 else 'determined')
        S.cam.frame((-.6, 0, 4.2), lerp(6.4, 5.0, ease(u)), 50, az=-4, el=2)
    return up

@shot
def s45(S):
    """I open my hand."""
    world('high')
    box((1.3, 1.3, 3.4), (0, 0, -1.75), mat('#1f6fe0'), bevel=.14)
    hand = box((1.26, 1.26, .9), (0, 0, .4), mat('#f2c29b'), bevel=.16)
    bl = people.Balloon(S.st, r=.9, anchor=Vector((0, -.7, .4)))
    def up(u, t):
        k = seg(u, .35, 1)
        a = Vector((0, -.7, .4 + 4.2 * k * k))
        bl.anchor = a if u > .35 else Vector((0, -.7, -.3))
        bl.pos = Vector((.2 + .5 * k, -.5, 4.6 + 5 * k * k))
        hand.scale = (1 + .12 * pop(seg(u, .3, .55)),) * 2 + (1 - .18 * seg(u, .3, .55),)
        S.cam.frame((0, 0, lerp(1.6, 2.6, k)), lerp(6.0, 7.4, u), 55, az=14, el=6)
    return up

def free_milo(S, face):
    world('high'); sets.clouds(8, -20, -12, 40, 11, ymin=20)
    m = people.milo(S.st, face=face)
    return m

@shot
def s46(S):
    """One. Two. Three."""
    m = free_milo(S, 'shut')
    nums = [number(str(i + 1), ((-.8, .8, 0)[i], -.6, (4.9, 4.9, 5.55)[i]), 1.15, ('#ffffff', '#ffe93d', '#ff3040')[i]) for i in range(3)]
    def up(u, t):
        m.pose(arm_l=(180, 0), arm_r=(20, 22), head=(4, 0, 0))
        m.face('shut' if u < .74 else 'peek')
        for i, n in enumerate(nums):
            at = i * .32
            hide(n, u < at); n.scale = (max(pop(seg(u, at, at + .14)), .01),) * 3
        S.cam.frame((0, 0, 4.0), lerp(5.2, 4.6, u), 55, az=0, el=2)
    return up

@shot
def s47(S):
    """I'm still here."""
    m = free_milo(S, 'peek')
    bl = people.Balloon(S.st, r=.9, anchor=Vector((0, 0, 0)))
    def up(u, t):
        m.pose(arm_l=(180, 0), arm_r=(35, 30), head=(0, 0, 8 * seg(u, .3, .7)))
        m.face('peek' if u < .25 else 'happy')
        bl.pos = Vector((-1.8 - 1.2 * u, 3, 4.5 + 7 * u)); bl.anchor = bl.pos + Vector((.3, 0, -3.4))
        S.cam.frame((-.6, 0, 4.0), lerp(4.6, 7.2, ease(u)), 50, az=8, el=0)
    return up

@shot
def s48(S):
    """Pip looks at me, and lets go."""
    world('high'); sets.clouds(8, -20, -12, 40, 11, ymin=20)
    m = people.milo(S.st, pos=(-.95, 0, 0), face='happy')
    p = people.pip(S.st, pos=(0, 0, 4.0), face='worried')
    bl = people.Balloon(S.st, r=2.6, holder=(p, 'r'), offset=(.3, .6, 4.6), face='evil_balloon')
    def up(u, t):
        go = seg(u, .66, 1)
        m.at((-.95, 0, -2.5 * go)); p.at((0, 0, 4 - 2.5 * go))
        m.pose(arm_l=(180, 0), arm_r=(40, 40), head=(-18, 0, 0))
        p.pose(arm_r=(172 - 90 * go, 8 + 40 * go), arm_l=(30, 40), head=(22, 0, 0))
        p.face('worried' if u < .3 else ('determined' if u < .66 else 'shut'))
        if u >= .66:
            bl.holder = None; bl.pos = Vector((1.0, .8, 13 + 14 * go)); bl.anchor = bl.pos + Vector((0, 0, -6))
            bl.face('wink_balloon')
        else: bl.holder = (p, 'r')
        S.cam.frame((-.2, 0, 6.7 - 1.0 * go), lerp(4.6, 7.0, seg(u, .5, .9)), 50, az=6, el=4)
    return up

@shot
def s49(S):
    """We bounce off the mayor's balloon,"""
    world('sunset'); sets.street()
    m = people.mayor(S.st, pos=(5.0, 2, 0), face='shock')
    big = people.Balloon(S.st, '#ffc41f', 4.2, (m, 'r'), (-2.0, 0, 7.5))
    a = people.milo(S.st, face='shout'); b = people.pip(S.st, face='laugh')
    def up(u, t):
        top = 7.5 + 1.3 + 4.2 * 1.18 + 1.6
        hit = .48
        if u < hit:
            k = (u / hit) ** 2; z = lerp(top + 11, top - .6, k); x = 0.0
        else:
            k = (u - hit) / (1 - hit); z = top - .6 + 26 * k * (1 - k) - 3 * k; x = -5 * k
        sq = math.sin(math.pi * clamp((u - hit + .05) / .28))
        for c, dx, sgn in ((a, -1.5, 1), (b, 1.3, -1)):
            c.at((x + dx, 0, z)); c.root.rotation_euler.y = sgn * (.25 + (u > hit) * (u - hit) * 5)
            c.pose(arm_l=(150, 60), arm_r=(150, 60), leg_l=35, leg_r=-20)
        idle(m, t, head=(-30, 0, 0))
        big.offset = Vector((-3.4, 0, 7.5 - 1.3 * sq))
        S.cam.look((-3, -36, 12), (0, 0, 12), 38)
        S.cam.o.location += shake(t, .25 * sq)
    return up

@shot
def s50(S):
    """and splash into the fountain, totally fine."""
    world('sunset'); sets.street(); sets.fountain(0, 2)
    a = people.milo(S.st, face='shout'); b = people.pip(S.st, face='shout')
    w = Burst((0, 1.6, 2.2), ['#bfeeff', '#35b8f0', '#ffffff'], 170, 11, .3, 15, 4, .9)
    hit = .26
    def up(u, t):
        k = clamp(u / hit)
        for c, x, up_z in ((a, -1.5, .1), (b, 1.4, .7)):
            z = lerp(13, up_z, k * k) if u < hit else up_z
            c.at((x, 2, z))
            if u < .55:
                c.pose(arm_l=(140, 55), arm_r=(140, 55), leg_l=30, leg_r=-20); c.face('shout' if u < hit else 'shock')
            else:
                s = math.sin(t * 8 + x)
                c.pose(arm_l=(100 + 30 * s, 50), arm_r=(100 - 30 * s, 50), head=(-6, 0, 9 * s)); c.face('laugh')
        w(t - hit * S.dur)
        S.cam.look((2, lerp(-17, -13, seg(u, .4, 1)), 7), (0, 2, lerp(4.5, 3.2, seg(u, 0, .5))), 38)
        if u > hit: S.cam.o.location += shake(t, .22 * (1 - seg(u, hit, hit + .2)))
    return up

@shot
def s51(S):
    """The whole town stares."""
    world('sunset'); sets.street()
    cs = [people.person(S.st, i + 20, pos=((i - 3.5) * 2.9 * .78, (i % 2) * 2.2, 0), face='shock') for i in range(8)]
    for c in cs: hold(S, c, r=.7, up=2.2)
    def up(u, t):
        for i, c in enumerate(cs):
            c.pose(arm_r=HOLD, head=(0, 0, 0))
        x = lerp(-4.5, 4.5, ease(u))
        S.cam.look((x, -10.5, 4.6), (x, 1, 4.3), 42)
    return up

@shot
def s52(S):
    """Then my teacher opens her hand."""
    world('sunset'); sets.street()
    c = people.teacher(S.st, face='worried')
    bl = people.Balloon(S.st, '#b23cd8', .25, (c, 'r'), (0, 0, .9))
    def up(u, t):
        c.pose(arm_r=(100, 20), head=(-14 * seg(u, .5, .8), -14, 0))
        c.face('worried' if u < .3 else ('determined' if u < .55 else 'happy'))
        if u >= .42:
            k = (u - .42) / .58
            bl.holder = None; bl.pos = Vector((-1.9 - .4 * k, -1.2, 4.9 + 3.4 * k * k)); bl.anchor = bl.pos + Vector((.1, 0, -1.2))
        else: bl.holder = (c, 'r')
        S.cam.frame((-.8, -.3, lerp(4.3, 5.0, u)), lerp(4.8, 6.2, ease(u)), 55, az=-8, el=0)
    return up

@shot
def s53(S):
    """Then everyone."""
    world('day'); sets.street()
    cs = crowd(S, 20, (-5.5, 5.5, 0, 34), face='laugh', seed=9, balloons=False)
    R = random.Random(5); cols = ['#f01830', '#1f6fe0', '#ffc41f', '#38b86a', '#8a4fd0', '#ff6fae']
    fly = []
    for i in range(170):
        pos = Vector((R.uniform(-13, 13), R.uniform(0, 70), R.uniform(2, 16)))
        fly.append((ball(.75, pos, mat(cols[i % 6], .22, spec=.5), None, (1, 1, 1.18), seg=20), pos, R.uniform(6, 13)))
    def up(u, t):
        for o, pos, v in fly: o.location = pos + Vector((math.sin(t * 2 + v) * .3, 0, v * t))
        for i, c in enumerate(cs): c.pose(arm_l=(165, 25), arm_r=(165, 25), head=(-22, 0, 0))
        S.cam.look((0, -17, lerp(5, 9, u)), (0, 14, lerp(6, 12, ease(u))), 28)
    return up

@shot
def s54(S):
    """All except the mayor. We wave."""
    world('day'); sets.street()
    m = people.mayor(S.st, pos=(0, 9, 5), face='shock')
    big = people.Balloon(S.st, '#ffc41f', 3.4, (m, 'r'), (0, 0, 5.6), face='evil_balloon')
    a = people.milo(S.st, pos=(-1.6, -1, 0), face='happy', rz=15); b = people.pip(S.st, pos=(1.5, -1, 0), face='laugh', rz=-15)
    def up(u, t):
        z = 4.5 + 6 * u
        m.at((0, 9, z))
        m.pose(arm_r=(172, 6), arm_l=(60, 60), leg_l=30 * math.sin(t * 11), leg_r=-30 * math.sin(t * 11))
        for i, c in enumerate((a, b)):
            c.pose(arm_l=(160, 25 + 25 * math.sin(t * 10 + i)), head=(-8, 0, 0))
        S.cam.look((0, -18, 3.2), (0, 6, lerp(7.5, 10, u)), 34)
    return up

@shot
def s55(S):
    """Now when Pip gets scared,"""
    world('night'); sets.bedroom()
    p = people.pip(S.st, pos=(-3.0, .4, 1.1), face='worried')
    def up(u, t):
        p.pose(arm_l=(55, -14), arm_r=(55, -14), leg_l=90, leg_r=90, head=(4, 14 * math.sin(t * 2.4), 0))
        flash = .5 < u < .62
        S.cam.frame((-2.9, .2, 2.9), lerp(6.0, 4.8, ease(u)), 45, az=10, el=10)
        flash_l.data.energy = 4000 if flash else 0
        p.face('scared' if u > .5 else 'worried')
    flash_l = light((3.4, 3.8, 6.5), 0, '#dfe8ff', 1.0)
    return up

def together(S, pip_face, milo_face):
    world('night'); sets.bedroom()
    p = people.pip(S.st, pos=(-3.6, .4, 1.1), face=pip_face)
    m = people.milo(S.st, pos=(-1.5, .4, .75), face=milo_face)
    light((-2, -4, 6), 250, '#ffd9b0', 2)
    return p, m

def sit(p, m, reach, t, milo_head=-14, pip_head=14):
    p.pose(arm_l=(8, lerp(-6, 13, reach)), arm_r=(48, -12), leg_l=90, leg_r=90, head=(0, pip_head * reach, 0))
    m.pose(arm_r=(8, lerp(-6, 13, reach)), arm_l=(40, -10), leg_l=90, leg_r=90, head=(0, milo_head * reach, 0))

@shot
def s56(S):
    """she still holds on tight."""
    p, m = together(S, 'worried', 'smile')
    def up(u, t):
        sit(p, m, pop(seg(u, .15, .75)), t)
        S.cam.frame((-2.75, .2, 2.7), lerp(4.6, 3.4, ease(u)), 55, az=0, el=8)
    return up

@shot
def s57(S):
    """To me."""
    p, m = together(S, 'smile', 'happy')
    def up(u, t):
        sit(p, m, 1, t)
        p.face('smile' if u < .4 else 'shut')
        S.cam.frame((-2.6, .2, 3.1), lerp(4.6, 6.6, ease(u)), 50, az=0, el=6)
    return up

@shot
def thumb(S):
    world('day'); sets.street()
    m = people.milo(S.st, pos=(-1.0, -3, -.2), face='shout', rz=12)
    p = people.pip(S.st, pos=(1.15, -2.6, 1.4), face='cry', rz=-12)
    pb = people.Balloon(S.st, r=3.3, face='evil_balloon', holder=(p, 'r'), offset=(.3, 1.6, 3.4))
    def up(u, t):
        m.pose(arm_l=(110, 30), arm_r=(120, 35), head=(-4, 0, -6))
        p.pose(arm_r=(172, 10), arm_l=(80, 40), leg_l=20, leg_r=-25, head=(0, 0, 8))
        S.cam.look((0, -16.5, 4.0), (0, -2.6, 5.6), 50)
    return up
