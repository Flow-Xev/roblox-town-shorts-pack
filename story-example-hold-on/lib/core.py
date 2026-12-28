"""Core helpers. 1 Blender unit = 1 stud. Characters face -Y. Colours are sRGB hex."""
import bpy, bmesh, math, random
from mathutils import Vector

def rgb(h, a=1.0):
    h = h.lstrip('#')
    lin = lambda c: c / 12.92 if c <= .04045 else ((c + .055) / 1.055) ** 2.4
    return tuple(lin(int(h[i:i + 2], 16) / 255) for i in (0, 2, 4)) + (a,)

_M, _MESH = {}, {}

def mat(hexc, rough=.8, emit=0.0, spec=.15):
    k = (hexc, rough, emit, spec)
    if k not in _M:
        m = bpy.data.materials.new(hexc); m.use_nodes = True
        b = m.node_tree.nodes['Principled BSDF']
        b.inputs['Base Color'].default_value = rgb(hexc)
        b.inputs['Roughness'].default_value = rough
        b.inputs['Specular IOR Level'].default_value = spec
        if emit:
            b.inputs['Emission Color'].default_value = rgb(hexc)
            b.inputs['Emission Strength'].default_value = emit
        _M[k] = m
    return _M[k]

def link(o, parent=None):
    bpy.context.scene.collection.objects.link(o)
    if parent: o.parent = parent
    return o

def empty(loc=(0, 0, 0), parent=None):
    o = bpy.data.objects.new('e', None); o.location = loc
    return link(o, parent)

def _obj(me, loc, material, parent, rot):
    o = bpy.data.objects.new('m', me); link(o, parent); o.location = loc; o.rotation_euler = rot
    if material:
        o.material_slots[0].link = 'OBJECT'; o.material_slots[0].material = material
    return o

def _finish(bm, key, smooth=False):
    me = bpy.data.meshes.new(str(key)); bm.to_mesh(me); bm.free()
    me.materials.append(None)
    if smooth:
        for p in me.polygons: p.use_smooth = True
    _MESH[key] = me
    return me

def box(size, loc, material, parent=None, bevel=0.0, rot=(0, 0, 0)):
    key = ('box', tuple(round(s, 3) for s in size), bevel)
    if key not in _MESH:
        bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1)
        bmesh.ops.scale(bm, vec=size, verts=bm.verts)
        if bevel:
            bmesh.ops.bevel(bm, geom=bm.edges[:], offset=min(bevel, min(size) * .45),
                            segments=2, profile=.5, affect='EDGES')
        _finish(bm, key)
    return _obj(_MESH[key], loc, material, parent, rot)

def cyl(r, h, loc, material, parent=None, seg=12, r2=None, rot=(0, 0, 0)):
    r2 = r if r2 is None else r2
    key = ('cyl', round(r, 3), round(h, 3), seg, round(r2, 3))
    if key not in _MESH:
        bm = bmesh.new()
        bmesh.ops.create_cone(bm, cap_ends=True, segments=seg, radius1=r, radius2=r2, depth=h)
        _finish(bm, key)
    return _obj(_MESH[key], loc, material, parent, rot)

def ball(r, loc, material, parent=None, scale=(1, 1, 1), seg=32):
    key = ('ball', round(r, 3), seg)
    if key not in _MESH:
        bm = bmesh.new()
        bmesh.ops.create_uvsphere(bm, u_segments=seg, v_segments=seg // 2, radius=r)
        _finish(bm, key, True)
    o = _obj(_MESH[key], loc, material, parent, (0, 0, 0)); o.scale = scale
    return o

def poly(verts, faces, material, parent=None, loc=(0, 0, 0)):
    me = bpy.data.meshes.new('p'); me.from_pydata(verts, [], faces); me.materials.append(None)
    return _obj(me, loc, material, parent, (0, 0, 0))

def between(o, a, b):
    """Stretch a unit-height cylinder (h=1) between two world points."""
    a, b = Vector(a), Vector(b); d = b - a
    o.location = (a + b) / 2; o.scale = (1, 1, max(d.length, .001))
    o.rotation_mode = 'QUATERNION'; o.rotation_quaternion = d.to_track_quat('Z', 'Y')

# ---------------------------------------------------------------- scene, sky, light, camera
SKIES = {  # zenith, horizon, cloud, sun colour, sun strength, sky strength
    'day':     ('#1560d8', '#a8ddff', '#ffffff', '#fff1dc', 2.6, .80),
    'sunset':  ('#4a4fb8', '#ffb08a', '#ffd9c0', '#ffb070', 2.6, .75),
    'night':   ('#14245e', '#4560a8', '#6478b8', '#a8c0ff', 1.1, .85),
    'high':    ('#0e50c8', '#cfeeff', '#ffffff', '#fff4e4', 2.4, .85),
}

def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    _M.clear(); _MESH.clear()

def world(kind):
    zen, hor, cloud, sunc, suns, skys = SKIES[kind]
    w = bpy.data.worlds.new('w'); bpy.context.scene.world = w; w.use_nodes = True
    nt = w.node_tree; N = nt.nodes; L = nt.links
    for n in list(N): N.remove(n)
    tc = N.new('ShaderNodeTexCoord')
    sep = N.new('ShaderNodeSeparateXYZ'); L.new(tc.outputs['Generated'], sep.inputs[0])
    mr = N.new('ShaderNodeMapRange'); mr.inputs[2].default_value = .55; L.new(sep.outputs['Z'], mr.inputs[0])
    grad = N.new('ShaderNodeMix'); grad.data_type = 'RGBA'
    grad.inputs['A'].default_value = rgb(hor); grad.inputs['B'].default_value = rgb(zen)
    L.new(mr.outputs[0], grad.inputs['Factor'])
    mp = N.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (1, 1, 2.6)
    L.new(tc.outputs['Generated'], mp.inputs[0])
    nz = N.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = 2.6
    nz.inputs['Detail'].default_value = 8; nz.inputs['Roughness'].default_value = .62
    L.new(mp.outputs[0], nz.inputs['Vector'])
    cr = N.new('ShaderNodeMapRange'); cr.interpolation_type = 'SMOOTHSTEP'
    cr.inputs[1].default_value = .50; cr.inputs[2].default_value = .70
    L.new(nz.outputs['Fac'], cr.inputs[0])
    cm = N.new('ShaderNodeMix'); cm.data_type = 'RGBA'; cm.inputs['B'].default_value = rgb(cloud)
    L.new(cr.outputs[0], cm.inputs['Factor']); L.new(grad.outputs['Result'], cm.inputs['A'])
    bg = N.new('ShaderNodeBackground'); bg.inputs['Strength'].default_value = skys
    L.new(cm.outputs['Result'], bg.inputs['Color'])
    out = N.new('ShaderNodeOutputWorld'); L.new(bg.outputs[0], out.inputs[0])
    sun = bpy.data.lights.new('sun', 'SUN'); sun.energy = suns; sun.color = rgb(sunc)[:3]
    sun.angle = math.radians(12)                       # wide sun = soft shadows
    so = link(bpy.data.objects.new('sun', sun))
    el = 24 if kind == 'sunset' else 48
    so.rotation_euler = (math.radians(90 - el), 0, math.radians(-32))

def light(loc, energy, hexc='#ffd9a0', size=1.0):
    l = bpy.data.lights.new('l', 'POINT'); l.energy = energy; l.color = rgb(hexc)[:3]
    l.shadow_soft_size = size
    o = link(bpy.data.objects.new('l', l)); o.location = loc
    return o

class Camera:
    def __init__(self):
        c = bpy.data.cameras.new('c'); c.sensor_fit = 'VERTICAL'; c.sensor_height = 36
        c.clip_end = 3000
        self.o = link(bpy.data.objects.new('c', c)); bpy.context.scene.camera = self.o

    def look(self, pos, tgt, lens=45, roll=0.0):
        d = Vector(tgt) - Vector(pos)
        q = d.to_track_quat('-Z', 'Y')
        e = q.to_euler(); self.o.location = pos; self.o.rotation_euler = e
        if roll: self.o.rotation_euler = (q @ __import__('mathutils').Quaternion((0, 0, 1), roll)).to_euler()
        self.o.data.lens = lens

    def frame(self, tgt, h, lens=45, az=0.0, el=4.0, roll=0.0):
        """Frame `h` studs of height around tgt. az: degrees around the subject (0 = from the front, -Y)."""
        dist = h * lens / 36
        a, e = math.radians(az), math.radians(el)
        pos = Vector(tgt) + Vector((math.sin(a) * math.cos(e), -math.cos(a) * math.cos(e), math.sin(e))) * dist
        self.look(pos, tgt, lens, roll)

def settings(w, h, samples, engine='eevee'):
    """Call after the shot is built (it also sets up the lights' shadows)."""
    s = bpy.context.scene
    if engine == 'eevee':                            # fast, noise-free; needs a (virtual) display
        s.render.engine = 'BLENDER_EEVEE'; e = s.eevee
        e.taa_render_samples = samples
        e.use_gtao = True; e.gtao_distance = 2.0; e.use_soft_shadows = True; e.shadow_cascade_size = '2048'
        for l in bpy.data.lights:
            if l.type == 'SUN': l.shadow_cascade_max_distance = 150; l.use_contact_shadow = True
    else:                                            # slow, works without a display (grainy: Ubuntu has no denoiser)
        s.render.engine = 'CYCLES'; s.cycles.device = 'CPU'; s.cycles.samples = samples
        s.cycles.max_bounces = 3; s.cycles.diffuse_bounces = 1; s.cycles.use_denoising = False
    s.render.use_persistent_data = True
    s.render.resolution_x, s.render.resolution_y = w, h
    s.render.image_settings.file_format = 'PNG'; s.render.image_settings.compression = 30
    s.view_settings.view_transform = 'Standard'      # keeps the saturated Roblox colours

# small maths
def clamp(x, a=0.0, b=1.0): return max(a, min(b, x))
def lerp(a, b, u): return a + (b - a) * u
def vlerp(a, b, u): return Vector(a).lerp(Vector(b), u)
def ease(u): u = clamp(u); return u * u * (3 - 2 * u)
def seg(u, a, b): return ease((u - a) / (b - a))
def pop(u):                                   # overshoot 0 -> 1
    u = clamp(u) - 1; return 1 + 2.7 * u ** 3 + 1.7 * u ** 2
