"""R6 bodies (torso 2x2x1, limbs 1x2x1, rounded head), the cast, balloons."""
import bpy, bmesh, math, random
from mathutils import Vector
from core import *
import faces

def lathe(profile, seg=48, keep=None):
    verts, fs = [], []
    for r, z in profile:
        for i in range(seg):
            a = 2 * math.pi * i / seg
            verts.append((r * math.sin(a), -r * math.cos(a), z))
    for j in range(len(profile) - 1):
        for i in range(seg):
            f = (j * seg + i, j * seg + (i + 1) % seg, (j + 1) * seg + (i + 1) % seg, (j + 1) * seg + i)
            c = sum((Vector(verts[k]) for k in f), Vector()) / 4
            if keep is None or keep(c): fs.append(f)
    return verts, fs

def rounded_profile(r, h, b, n=8):
    p = [(0.001, -h / 2)]
    for i in range(n + 1):
        a = math.radians(-90 + 90 * i / n)
        p.append((r - b + b * math.cos(a), -h / 2 + b + b * math.sin(a)))
    for i in range(1, 7):                       # straight side, subdivided for the hair cut
        p.append((r, -h / 2 + b + (h - 2 * b) * i / 7))
    for i in range(n + 1):
        a = math.radians(90 * i / n)
        p.append((r - b + b * math.cos(a), h / 2 - b + b * math.sin(a)))
    p.append((0.001, h / 2))
    return p

def smooth_poly(verts, fs, material, parent, loc):
    o = poly(verts, fs, material, parent, loc)
    for p in o.data.polygons: p.use_smooth = True
    return o

def face_material(base, width, rough=.75, spec=.15):
    """Base colour with a face image projected on the front (-Y)."""
    m = bpy.data.materials.new('face'); m.use_nodes = True
    nt = m.node_tree; N, L = nt.nodes, nt.links
    b = N['Principled BSDF']; b.inputs['Roughness'].default_value = rough
    b.inputs['Specular IOR Level'].default_value = spec
    tc = N.new('ShaderNodeTexCoord')
    mp = N.new('ShaderNodeMapping'); mp.vector_type = 'POINT'
    sep = N.new('ShaderNodeSeparateXYZ'); L.new(tc.outputs['Object'], sep.inputs[0])
    def math_(op, a, bv):
        n = N.new('ShaderNodeMath'); n.operation = op
        for i, v in enumerate((a, bv)):
            if isinstance(v, (int, float)): n.inputs[i].default_value = v
            else: L.new(v, n.inputs[i])
        return n.outputs[0]
    u = math_('ADD', math_('DIVIDE', sep.outputs['X'], width), .5)
    v = math_('ADD', math_('DIVIDE', sep.outputs['Z'], width), .5)
    cmb = N.new('ShaderNodeCombineXYZ'); L.new(u, cmb.inputs[0]); L.new(v, cmb.inputs[1])
    tex = N.new('ShaderNodeTexImage'); tex.extension = 'CLIP'; tex.image = faces.image('none')
    L.new(cmb.outputs[0], tex.inputs['Vector'])
    front = math_('LESS_THAN', sep.outputs['Y'], 0.0)
    mix = N.new('ShaderNodeMix'); mix.data_type = 'RGBA'; mix.inputs['A'].default_value = rgb(base)
    L.new(math_('MULTIPLY', tex.outputs['Alpha'], front), mix.inputs['Factor'])
    L.new(tex.outputs['Color'], mix.inputs['B'])
    L.new(mix.outputs['Result'], b.inputs['Base Color'])
    return m, tex

class Char:
    def __init__(s, stage, skin='#f2c29b', shirt='#1f6fe0', pants='#2b3550', shoes='#23232b',
                 hair=None, style='short', scale=1.0, hoodie=False, face='smile', pos=(0, 0, 0), rz=0.0):
        s.stage = stage; stage.chars.append(s); s.sc = scale
        s.root = empty(pos); s.root.scale = (scale,) * 3; s.root.rotation_euler.z = math.radians(rz)
        s.body = empty((0, 0, 2), s.root)                       # hips: lean pivot
        S, SH, P, K = mat(skin), mat(shirt), mat(pants), mat(shoes)
        s.legs = {}
        for side, x in (('l', .5), ('r', -.5)):
            piv = empty((x, 0, 2), s.root)
            box((.97, .98, 1.62), (0, 0, -.81), P, piv, .07)
            box((.99, 1.04, .40), (0, -.02, -1.80), K, piv, .07)
            s.legs[side] = piv
        box((2, 1, 2), (0, 0, 1), SH, s.body, .09)
        s.arms = {}
        for side, x in (('l', 1.5), ('r', -1.5)):
            piv = empty((x, 0, 1.5), s.body)
            box((.97, .98, 1.55), (0, 0, -.27), SH, piv, .08)
            box((.95, .96, .47), (0, 0, -1.26), S, piv, .08)
            s.arms[side] = piv
        if hoodie:
            dark = mat('#1857b8')
            box((1.55, .55, .6), (0, .55, 1.85), SH, s.body, .22)
            box((1.3, .1, .55), (0, -.52, .5), dark, s.body, .04)
            for x in (-.22, .22):
                box((.07, .05, .7), (x, -.53, 1.55), mat('#ffffff'), s.body, .02)
        s.neck = empty((0, 0, 2), s.body)
        fm, s.tex = face_material(skin, 1.2)
        v, f = lathe(rounded_profile(.62, 1.2, .3))
        s.head = smooth_poly(v, f, None, s.neck, (0, 0, .6))
        s.head.material_slots[0].link = 'OBJECT'; s.head.material_slots[0].material = fm
        if hair: s._hair(hair, style)
        s.face(face)

    def _hair(s, col, style):
        H = mat(col, .6, spec=.25)
        if style == 'bald': return
        zig = lambda x: .34 - .10 * abs(((x * 2.6 + .3) % 1) - .5)
        low = -.28 if style in ('short', 'spiky') else -.55
        def keep(c):
            front = c.y < -.25
            if front: return c.z > zig(c.x) + (0.0 if abs(c.x) < .45 else -.2)
            return c.z > (low if c.y > .1 else .02)
        v, f = lathe(rounded_profile(.67, 1.34, .34, 10), 64, keep)
        smooth_poly(v, f, H, s.head, (0, 0, .02))
        if style == 'spiky':
            for x, y, t in ((-.25, -.35, -25), (.05, -.42, 10), (.3, -.25, 30), (0, .1, 0)):
                cyl(.2, .34, (x, y, .70), H, s.head, seg=6, r2=0, rot=(math.radians(18), math.radians(t), 0))
        if style in ('long', 'pigtails'):
            box((1.2, .35, 1.0), (0, .45, -.45), H, s.head, .16)
        if style == 'pigtails':
            for x in (-.74, .74):
                ball(.27, (x, .12, .1), H, s.head, (1, 1, 1.35))
                ball(.11, (x * .9, .1, .42), mat('#ff3f7f'), s.head)
        if style == 'bun':
            ball(.33, (0, .38, .68), H, s.head)

    def glasses(s):
        k = mat('#202028')
        for x in (-.19, .19):
            for dx, dz, w, h in ((0, .17, .34, .035), (0, -.11, .34, .035), (-.155, .03, .035, .28), (.155, .03, .035, .28)):
                box((w, .04, h), (x + dx, -.66, .06 + dz), k, s.head)
        box((.08, .04, .035), (0, -.66, .14), k, s.head)

    def tophat(s):
        k = mat('#26183d', .5)
        cyl(.82, .09, (0, 0, .66), k, s.head, seg=32); cyl(.52, .75, (0, 0, 1.05), k, s.head, seg=32)
        cyl(.535, .16, (0, 0, .80), mat('#ffc41f', .35, spec=.5), s.head, seg=32)

    def moustache(s, col):
        for x in (-.17, .17):
            ball(.12, (x, -.6, -.1), mat(col), s.head, (1.6, .7, .6))

    def face(s, name): s.tex.image = faces.image(name)

    def pose(s, arm_l=(0, 3), arm_r=(0, 3), leg_l=0.0, leg_r=0.0, head=(0, 0, 0), lean=0.0):
        """Degrees. arm = (forward/up, out to the side). head = (nod down, turn, tilt). lean forward."""
        r = math.radians
        for side, sx, (fw, out) in (('l', 1, arm_l), ('r', -1, arm_r)):
            s.arms[side].rotation_euler = (r(-fw), r(-sx * out), 0)
        s.legs['l'].rotation_euler.x = r(-leg_l); s.legs['r'].rotation_euler.x = r(-leg_r)
        s.neck.rotation_euler = (r(head[0]), r(head[2]), r(head[1]))
        s.body.rotation_euler.x = r(lean)

    def at(s, pos, rz=None):
        s.root.location = pos
        if rz is not None: s.root.rotation_euler.z = math.radians(rz)

    def hand(s, side='r'):
        return s.arms[side].matrix_world @ Vector((0, 0, -1.35))

class Balloon:
    def __init__(s, stage, color='#f01830', r=.9, holder=None, offset=(0, 0, 3.0), face=None, anchor=None, string=True):
        stage.balloons.append(s)
        s.r, s.holder, s.offset, s.anchor = r, holder, Vector(offset), anchor
        s.pos = Vector((0, 0, 8)); s.phase = random.random() * 6.28
        s.root = empty()
        fm, s.tex = face_material(color, 1.5, rough=.22, spec=.5)
        s.body = ball(1.0, (0, 0, 0), fm, s.root, (1, 1, 1.18), seg=48)
        cyl(.16, .2, (0, 0, -1.24), mat(color, .3), s.root, r2=.02)
        s.string = cyl(.028, 1, (0, 0, 0), mat('#f4f4f4'), None, seg=6) if string else None
        if face: s.face(face)

    def face(s, name): s.tex.image = faces.image(name or 'none')

    def place(s, t):
        sway = Vector((math.sin(t * 1.7 + s.phase) * .08, math.cos(t * 1.3 + s.phase) * .06, math.sin(t * 2.1 + s.phase) * .07))
        if s.holder:
            ch, side = s.holder
            end = ch.hand(side)
            s.pos = end + s.offset + sway
        else:
            end = s.anchor
        base = s.pos if s.holder else s.pos + sway
        s.root.location = base; s.root.scale = (s.r,) * 3
        if s.string:
            knot = Vector(base) - Vector((0, 0, 1.3 * s.r))
            between(s.string, end if end is not None else knot - Vector((.1, 0, 1.6)), knot)

class Stage:
    def __init__(s): s.chars, s.balloons = [], []
    def finish(s, t):
        bpy.context.view_layer.update()
        for b in s.balloons: b.place(t)

# ---------------------------------------------------------------- cast
def milo(st, **k):
    return Char(st, **{**dict(shirt='#1f6fe0', pants='#2a3352', hair='#17151c', style='spiky', scale=.85, hoodie=True), **k})

def pip(st, **k):
    return Char(st, **{**dict(shirt='#ff6fae', pants='#8a4fd0', shoes='#ffffff', hair='#f2b84b', style='pigtails', scale=.66), **k})

def mayor(st, **k):
    c = Char(st, **{**dict(shirt='#7a2fbf', pants='#33234d', hair='#cfcfd8', style='short', scale=1.12), **k})
    c.tophat(); c.moustache('#cfcfd8')
    box((.3, .08, 1.5), (0, -.53, 1.1), mat('#ffc41f', .35), c.body, .03)
    return c

def teacher(st, **k):
    c = Char(st, **{**dict(shirt='#2f9e8f', pants='#4a3b5e', hair='#8a3b22', style='bun'), **k})
    c.glasses(); return c

def porter(st, **k):
    c = Char(st, **{**dict(shirt='#3fae4a', pants='#6b4a2f', style='bald', hair='#000000', scale=1.02), **k})
    c.moustache('#5a3418'); return c

SHIRTS = ['#e8423f', '#ffb020', '#38b86a', '#9b59d0', '#14a8c8', '#ff7a45', '#e85d9c', '#5566dd']
HAIRS = ['#3a2416', '#c9862f', '#17151c', '#8c8c94', '#a4431f', '#f0d27a']
SKIN = ['#f2c29b', '#e0a878', '#a9714b', '#ffd7b5', '#7d4f35']

def person(st, i, **k):
    R = random.Random(100 + i)
    return Char(st, **{**dict(skin=R.choice(SKIN), shirt=SHIRTS[i % len(SHIRTS)], pants=R.choice(['#2b3550', '#4b4b55', '#6b4a2f', '#1f5f8b']),
                              hair=R.choice(HAIRS), style=R.choice(['short', 'long', 'short', 'bun', 'spiky']),
                              scale=R.uniform(.86, 1.04)), **k})
