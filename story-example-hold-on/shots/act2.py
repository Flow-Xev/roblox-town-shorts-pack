"""s18-s36: the mayor, the ceremony, the balloon wakes up."""
import math, random
from mathutils import Vector
from core import *
from shotlib import *
import people, sets

def doorstep(S, face, rz):
    world('day'); sets.door_wall()
    m = people.mayor(S.st, pos=(-1.3, .9, 0), face=face, rz=rz)
    bl = people.Balloon(S.st, '#ffc41f', 3.4, (m, 'r'), (-2.6, 1.0, 7.0))
    return m, bl

@shot
def s18(S):
    """Then on Friday, the mayor knocks on our door."""
    m, bl = doorstep(S, 'happy', 50)
    def up(u, t):
        k = abs(math.sin(clamp((u - .35) / .55) * math.pi * 3))
        m.pose(arm_l=(80 + 22 * k, -8), arm_r=HOLD, head=(0, -28, 0))
        S.cam.look((lerp(-3, -1, u), lerp(-22, -16, ease(u)), 6), (-.3, 1, 5), 38)
    return up

@shot
def s19(S):
    """"Congratulations!" he says."""
    m, bl = doorstep(S, 'laugh', 0)
    conf = Burst((-.5, -.5, 7.5), ['#ff3f7f', '#ffd23a', '#38d0ff', '#52c83c'], 90, 7, .2, 7)
    def up(u, t):
        k = pop(seg(u, 0, .3))
        m.pose(arm_l=(60, 75 * k), arm_r=(60, 75 * k), head=(-6, 0, 6 * math.sin(t * 8)))
        conf(t - .08)
        S.cam.frame((-1.3, .5, 4.8), lerp(9, 6.4, k), 40, az=0, el=-3)
    return up

@shot
def s20(S):
    """"A balloon that big goes to Sky City.\""""
    m, bl = doorstep(S, 'happy', 12)
    def up(u, t):
        k = pop(seg(u, .25, .6))
        m.pose(arm_l=(lerp(30, 165, k), 18), arm_r=HOLD, head=(-22 * k, 0, 0))
        S.cam.look((1.2, -12, 2.4), (-1.2, .5, lerp(4.6, 6.0, seg(u, .3, .9))), 36)
    return up

@shot
def s21(S):
    """Sky City is where the special people live."""
    world('high')
    R = random.Random(8)
    for i in range(13):
        x = -13 + i * 2.2; h = R.uniform(5, 11) + (5 if i in (5, 7) else 0) + (9 if i == 6 else 0)
        y = 10 + R.uniform(0, 4)
        box((1.8, 1.8, h), (x, y, h / 2), mat('#ffd34a' if i % 2 else '#fff2c0', .3, spec=.5))
        cyl(1.35, 2.2, (x, y, h + 1.1), mat('#f0a020', .3), seg=4, r2=0)
        for z in range(1, int(h) - 1, 2):
            box((.7, .1, 1.0), (x, y - .95, z + .5), mat('#4aa8ff', emit=.6))
    m = mat('#ffffff', 1.0, emit=.15)
    for i in range(70):
        ball(R.uniform(1.6, 3.2), (R.uniform(-17, 17), R.uniform(5, 14), R.uniform(-3.5, .8)), m, None, (1.3, 1, .8), seg=20)
    stars = Burst((0, 8, 11), ['#fff6a0', '#ffffff'], 45, 9, .25, 0, 9, 0)
    def up(u, t):
        stars(.35 + t * .6)
        S.cam.look((lerp(-5, 3, ease(u)), lerp(-38, -30, ease(u)), 6), (0, 10, 8), 40)
    return up

@shot
def s22(S):
    """Nobody has ever come back."""
    world('sunset')
    box((30, 1, 30), (0, 1.2, 4), mat('#6b4a62'))
    R = random.Random(3)
    for j in range(4):
        for i in range(4):
            x, z = -4.8 + i * 3.2, 1.6 + j * 3.6
            box((2.6, .2, 3.0), (x, .6, z), mat('#e0a820', .35, spec=.5))
            box((2.2, .12, 2.6), (x, .47, z), mat('#8d8aa0'))
            c = people.person(S.st, i + j * 4 + 2, pos=(x, .2, z - 2.9), scale=.6, face=R.choice(['smile', 'happy', 'creepy']))
            c.root.scale = (.6, .15, .6)
            c.body.hide_render = True
            hide(c.legs['l'], True); hide(c.legs['r'], True); hide(c.arms['l'], True); hide(c.arms['r'], True)
            box((1.5, .1, .7), (x, .35, z - .95), mat(SH[(i + j) % 4]))
            ball(.2, (x + .75, .33, z + .9), mat('#f01830', .3))
    def up(u, t):
        S.cam.look((lerp(-2.5, 2.5, u), -17, lerp(8.5, 6, u)), (lerp(-1, 1, u), 0, lerp(8, 6, u)), 45)
    return up
SH = ['#e8423f', '#38b86a', '#1f6fe0', '#ffb020']

@shot
def s23(S):
    """Because why would you?"""
    world('day'); sets.street()
    m = people.milo(S.st, pos=(-.9, 0, 0), face='worried'); hold(S, m, up=2.8, dx=-.5)
    p = people.pip(S.st, pos=(1.6, .4, 0), face='smile'); hold(S, p, up=2.6, r=.75, dx=.5)
    def up(u, t):
        k = pop(seg(u, .1, .5))
        m.pose(arm_l=(25 * k, 45 * k), arm_r=(48, 14 + 28 * k), head=(0, 6, 12 * k))
        idle(p, t, 1)
        S.cam.frame((0, 0, 3.6), lerp(8.6, 7.6, u), 50, az=-6, el=3)
    return up

def ceremony(S, pip_z=1.15, pip_face='worried', n=0):
    world('sunset'); sets.street(); sets.stage_platform(8)
    p = people.pip(S.st, pos=(0, 7.4, pip_z), face=pip_face)
    bl = people.Balloon(S.st, r=1.7, holder=(p, 'r'), offset=(0, 0, 3.6))
    return p, bl

@shot
def s24(S):
    """At sunset,"""
    p, bl = ceremony(S)
    m = people.mayor(S.st, pos=(3.2, 8, 1.15), face='happy'); hold(S, m, '#ffc41f', 3.0, 7.5, dx=1.5)
    crowd(S, 18, (-5.5, 5.5, -10, 2), seed=5)
    def up(u, t):
        for i, c in enumerate(S.st.chars[2:]): idle(c, t, i)
        idle(p, t); idle(m, t, arm_l=(120, 30))
        S.cam.look(vlerp((0, -27, 17), (0, -22, 13), ease(u)), (0, 6, 6), 32)
    return up

@shot
def s25(S):
    """the whole town claps."""
    world('sunset'); sets.street()
    cs = crowd(S, 15, (-4.6, 4.6, 0, 9), face='laugh', seed=6, balloons=False)
    for i, c in enumerate(cs):
        people.Balloon(S.st, r=.6, anchor=c.root.location + Vector((0, .6, 3))).pos = c.root.location + Vector((0, .8, 7.4))
    def up(u, t):
        for i, c in enumerate(cs):
            a = -26 + 22 * abs(math.sin(t * 9 + i))
            c.pose(arm_l=(85, a), arm_r=(85, a), head=(0, 0, 5 * math.sin(t * 5 + i)))
        S.cam.look((lerp(-3, 3, u), -13, 7.5), (0, 4, 4), 40)
    return up

@shot
def s26(S):
    """Everyone tells her to smile."""
    world('sunset'); sets.street()
    p = people.pip(S.st, pos=(0, -1.6, 0), face='worried'); hold(S, p, up=3.6, r=1.0, dx=-.9)
    cs = [people.person(S.st, i + 2, pos=(x, y, 0), face='creepy', scale=1.0)
          for i, (x, y) in enumerate(((-2.6, 0), (2.6, 0), (-1.3, 2.2), (1.3, 2.2), (0, 3.6)))]
    def up(u, t):
        k = ease(u)
        for i, c in enumerate(cs):
            x = c.root.location.x
            c.pose(lean=14 * k, head=(6 * k, 0, (8 if x < 0 else -8) * k))
        p.pose(arm_r=HOLD, arm_l=(4, 2), head=(8, 16 * math.sin(t * 5), 0))
        S.cam.frame((0, 0, 3.6), lerp(9, 6.6, k), 40, az=0, el=4)
    return up

@shot
def s27(S):
    """Pip's balloon swells."""
    p, bl = ceremony(S)
    def up(u, t):
        k = pop(seg(u, .1, .8))
        p.pose(arm_r=(150, 12), head=(-22 * k, 0, 0)); p.face('worried' if u < .4 else 'shock')
        bl.r = lerp(1.7, 3.6, k); bl.offset = Vector((0, 0, lerp(3.6, 5.6, k)))
        S.cam.look((2, -9, 3.0), (0, 7.4, lerp(6.0, 8.0, k)), 36)
        S.cam.o.location += shake(t, .07 * (1 - u))
    return up

@shot
def s28(S):
    """Her shoes lift off the road."""
    world('sunset'); sets.street()
    p = people.pip(S.st, face='shock')
    bl = people.Balloon(S.st, r=2.4, holder=(p, 'r'), offset=(0, 0, 4))
    def up(u, t):
        z = 1.5 * seg(u, .2, 1)
        p.at((0, 0, z))
        p.pose(arm_r=(172, 6), arm_l=(30, 45), leg_l=10 * math.sin(t * 8) * (z > 0), leg_r=-10 * math.sin(t * 8) * (z > 0))
        S.cam.look((3.2, -6.5, .75), (0, 0, lerp(.9, 1.5, u)), 50)
    return up

@shot
def s29(S):
    """Then I see it."""
    world('sunset'); sets.street()
    m = people.milo(S.st, face='worried'); hold(S, m, up=2.6)
    def up(u, t):
        idle(m, t, head=(-14 * seg(u, .2, .5), 0, 0))
        m.face('worried' if u < .3 else 'shock')
        S.cam.frame((0, -.3, 3.9), 5.0 if u < .32 else lerp(2.7, 2.35, seg(u, .32, 1)), 60, az=4, el=-4)
        if u > .32: S.cam.o.location += shake(t, .02)
    return up

def evil(S, face, u_open=0.0):
    world('sunset')
    p = people.pip(S.st, pos=(0, 0, -.6), face='scared')
    bl = people.Balloon(S.st, r=2.4, holder=(p, 'r'), offset=(.99, 0, 3.2))
    return p, bl

def balloon_shot(S, before, after, at, h0, h1):
    p, bl = evil(S, before)
    def up(u, t):
        p.pose(arm_r=(175, 6), head=(-24, 0, 0))
        bl.face(None if (before is None and u < at) else (before if u < at else after))
        z = 1.95 + 3.2 - .6 + .3
        S.cam.frame((0, 0, 5.6), lerp(h0, h1, pop(seg(u, at, at + .3))), 70, az=0, el=-6)
        S.cam.o.location += shake(t, .05 * (u >= at) * (1 - seg(u, at, 1)))
    return up

@shot
def s30(S):
    """Her balloon opens one eye."""
    return balloon_shot(S, None, 'wink_balloon', .4, 10.5, 7.8)

@shot
def s31(S):
    """Then another."""
    return balloon_shot(S, 'wink_balloon', 'eyes_balloon', .3, 7.8, 6.8)

@shot
def s32(S):
    """Then it smiles."""
    return balloon_shot(S, 'eyes_balloon', 'evil_balloon', .3, 7.6, 6.2)

@shot
def s33(S):
    """"Milo!" she screams."""
    world('sunset'); sets.street()
    p = people.pip(S.st, face='cry')
    bl = people.Balloon(S.st, r=2.6, holder=(p, 'r'), offset=(0, .5, 4.6), face='evil_balloon')
    def up(u, t):
        z = 3 + 1.8 * u
        p.at((0, 0, z), 0)
        p.pose(arm_r=(176, 8), arm_l=(95, 20), leg_l=18 * math.sin(t * 10), leg_r=-18 * math.sin(t * 10), head=(-4, 0, 8 * math.sin(t * 7)))
        S.cam.frame((.1, 0, z + 3.1), lerp(4.6, 3.6, pop(seg(u, 0, .35))), 45, az=0, el=8)
        S.cam.o.location += shake(t, .04)
    return up

@shot
def s34(S):
    """I run. I jump."""
    world('sunset'); sets.street()
    m = people.milo(S.st, face='determined'); hold(S, m, up=2.8, dx=-.8)
    def up(u, t):
        run = u < .55; j = clamp((u - .55) / .45)
        y = lerp(16, 4, clamp(u / .55)) if run else lerp(4, 0, j)
        z = abs(math.sin(t * 13)) * .35 if run else 4.0 * ease(j)
        s = math.sin(t * 13) * 55
        m.at((0, y, z), 0)
        if run: m.pose(arm_r=(70, 12), arm_l=(-s, 6), leg_l=s, leg_r=-s, lean=14, head=(-10, 0, 0))
        else: m.pose(arm_r=(70, 30), arm_l=(178 * ease(j * 1.6), 6), leg_l=30, leg_r=-25, head=(-14, 0, 0))
        S.cam.look((3.5, -12, 1.6), (0, y * .6, 3 + z * .7), 40)
    return up

def dangle(S, z, pip_face='cry', milo_face='determined', evil_face='evil_balloon'):
    """Pip hangs from her balloon, Milo hangs from her ankle. z = Milo's feet."""
    m = people.milo(S.st, pos=(-.95, 0, z), face=milo_face)
    p = people.pip(S.st, pos=(0, 0, z + 4.0), face=pip_face)
    pb = people.Balloon(S.st, r=3.0, holder=(p, 'r'), offset=(.6, .8, 5.2), face=evil_face)
    mb = people.Balloon(S.st, r=.8, holder=(m, 'r'), offset=(-1.6, .3, 2.6))
    return m, p, pb, mb

def dangle_pose(m, p, t):
    s = math.sin(t * 6)
    m.pose(arm_l=(180, 0), arm_r=(62, 40), leg_l=16 * s, leg_r=-16 * s, head=(-18, 0, 0))
    p.pose(arm_r=(172, 8), arm_l=(40, 50), leg_l=4 * s, leg_r=-10 - 6 * s, head=(8, 0, 6 * s))

@shot
def s35(S):
    """I grab her ankle."""
    world('sunset'); sets.street()
    m, p, pb, mb = dangle(S, 1.0, 'shock')
    def up(u, t):
        k = pop(seg(u, 0, .4))
        dangle_pose(m, p, t * .4)
        m.pose(arm_l=(lerp(130, 180, k), 0), arm_r=(62, 40), head=(-22, 0, 0))
        S.cam.frame((-.1, 0, lerp(4.6, 5.3, u)), lerp(6.5, 3.8, k), 55, az=16, el=-8)
        S.cam.o.location += shake(t, .08 * (1 - seg(u, .1, .7)))
    return up

@shot
def s36(S):
    """And now we're both going up,"""
    world('sunset'); sets.street()
    m, p, pb, mb = dangle(S, 2.0)
    def up(u, t):
        z = 2 + 9 * ease(u)
        m.at((-.95, 0, z)); p.at((0, 0, z + 4)); dangle_pose(m, p, t)
        S.cam.look((13, -26, 7), (0, 0, z + 7), 34)
    return up
