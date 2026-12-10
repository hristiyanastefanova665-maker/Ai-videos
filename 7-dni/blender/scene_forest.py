"""7 ДНИ - Blender test scene: the ten friends walk through the foggy night forest.

Run headless:
  xvfb-run -a blender -b -P blender/scene_forest.py -- OUT_DIR [frame_start frame_end] [res_pct]
"""
import bpy, math, random, sys
from mathutils import Vector

argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
OUT = argv[0] if argv else "/tmp/forest/"
F0 = int(argv[1]) if len(argv) > 1 else 1
F1 = int(argv[2]) if len(argv) > 2 else 240
PCT = int(argv[3]) if len(argv) > 3 else 100

random.seed(7)
FPS = 24
SPEED = 1.05          # metres per second walking speed
CYCLE = 1.1           # seconds per full gait cycle

bpy.ops.wm.read_factory_settings(use_empty=True)
scn = bpy.context.scene
scn.render.fps = FPS
scn.frame_start, scn.frame_end = F0, F1


# ---------------------------------------------------------------- materials
def mat(name, color, rough=0.7, emit=None, emit_s=0.0, metal=0.0):
    m = bpy.data.materials.get(name)
    if m:
        return m
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = (*color, 1)
    b.inputs["Roughness"].default_value = rough
    b.inputs["Metallic"].default_value = metal
    if emit:
        b.inputs["Emission Color"].default_value = (*emit, 1)
        b.inputs["Emission Strength"].default_value = emit_s
    return m


def srgb(h):
    h = h.lstrip("#")
    c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    return tuple(x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4 for x in c)


SKIN = [mat("skin_a", srgb("#d9a88a"), 0.55), mat("skin_b", srgb("#c99474"), 0.55), mat("skin_c", srgb("#e3b9a0"), 0.55)]
BLACK = mat("cloth_black", srgb("#15151a"), 0.85)
DENIM = mat("denim", srgb("#1f2633"), 0.9)
SHOE = mat("shoe", srgb("#0c0c0c"), 0.6)


# ---------------------------------------------------------------- geometry helpers
def ellipsoid(name, size, loc=(0, 0, 0), material=None, parent=None, segs=24):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=segs, ring_count=segs // 2, radius=1, location=loc)
    o = bpy.context.active_object
    o.name = name
    o.scale = size
    bpy.ops.object.shade_smooth()
    if material:
        o.data.materials.append(material)
    if parent:
        o.parent = parent
    return o


def limb(name, length, r_top, r_bot, material, parent, segs=20):
    """Tapered capsule hanging down from its parent's origin (-Z)."""
    bpy.ops.mesh.primitive_cone_add(vertices=segs, radius1=r_bot, radius2=r_top, depth=length,
                                    location=(0, 0, -length / 2))
    o = bpy.context.active_object
    o.name = name
    bpy.ops.object.shade_smooth()
    o.data.materials.append(material)
    o.parent = parent
    # round caps
    ellipsoid(name + "_capT", (r_top, r_top, r_top), (0, 0, 0), material, parent, 16)
    ellipsoid(name + "_capB", (r_bot, r_bot, r_bot), (0, 0, -length), material, parent, 16)
    return o


def pivot(name, loc, parent):
    e = bpy.data.objects.new(name, None)
    bpy.context.collection.objects.link(e)
    e.empty_display_size = 0.05
    e.location = loc
    e.parent = parent
    e.rotation_mode = "XYZ"
    return e


# ---------------------------------------------------------------- characters (from the sheet)
# top: torso garment colour, hair: (colour, style), extra accessories
CAST = [
    dict(n="Christiana", top="#2b2730", legs=DENIM, hair=("#9a6a3e", "bun_curly"), skin=0, h=1.64, girl=True),
    dict(n="Lyucho", top="#121216", legs=BLACK, hair=("#1c140f", "cap_back"), skin=1, h=1.80, girl=False, light=True),
    dict(n="Gabriela", top="#191919", legs=BLACK, hair=("#e8dcc2", "long_straight"), skin=2, h=1.66, girl=True),
    dict(n="Vanessa", top="#0d0d10", legs=BLACK, hair=("#6b1420", "long_straight"), skin=2, h=1.67, girl=True),
    dict(n="Maria", top="#a9a9ad", legs=DENIM, hair=("#3a2419", "long_straight"), skin=0, h=1.63, girl=True, light=True),
    dict(n="Dimitar", top="#101014", legs=DENIM, hair=("#221812", "short_curly_beard"), skin=1, h=1.83, girl=False, puffer=True),
    dict(n="Ani", top="#1c1a20", legs=BLACK, hair=("#24170f", "long_wavy"), skin=0, h=1.65, girl=True),
    dict(n="Filip", top="#131317", legs=DENIM, hair=("#5a3a22", "curly_big"), skin=2, h=1.76, girl=False, light=True),
    dict(n="Stefan", top="#0f0f12", legs=BLACK, hair=("#1a1410", "fade_goatee"), skin=1, h=1.81, girl=False),
    dict(n="Kaloyan", top="#26262c", legs=DENIM, hair=("#3b2a1e", "side_swept_stubble"), skin=0, h=1.79, girl=False, light=True),
]


def build_person(c, x, y):
    s = c["h"] / 1.75
    root = pivot(c["n"], (x, y, 0), None)
    root.scale = (s, s, s)
    top = mat("top_" + c["n"], srgb(c["top"]), 0.9 if not c.get("puffer") else 0.45)
    hair_m = mat("hair_" + c["n"], srgb(c["hair"][0]), 0.5)
    skin = SKIN[c["skin"]]
    girl = c["girl"]

    hips = pivot(c["n"] + "_hips", (0, 0, 0.95), root)
    ellipsoid("pelvis", (0.17 if girl else 0.16, 0.11, 0.12), (0, 0, 0), c["legs"], hips)
    chest = pivot(c["n"] + "_chest", (0, 0, 0.08), hips)
    tw = 1.25 if c.get("puffer") else 1.0
    ellipsoid("torso", (0.17 * tw * (0.92 if girl else 1), 0.11 * tw, 0.30), (0, 0, 0.27), top, chest)
    ellipsoid("shoulders", (0.21 * tw * (0.88 if girl else 1), 0.115 * tw, 0.09), (0, 0, 0.47), top, chest)
    if girl:
        ellipsoid("bust", (0.14, 0.07, 0.07), (0, 0.06, 0.38), top, chest)
    if c["n"] in ("Lyucho", "Maria", "Filip"):   # hoodie hood
        ellipsoid("hood", (0.15, 0.10, 0.07), (0, -0.10, 0.55), top, chest)
    neck = pivot(c["n"] + "_neck", (0, 0, 0.56), chest)
    ellipsoid("neckm", (0.05, 0.05, 0.07), (0, 0, 0.03), skin, neck)
    head = pivot(c["n"] + "_head", (0, 0, 0.10), neck)
    ellipsoid("head", (0.085 if girl else 0.09, 0.10, 0.115), (0, 0.01, 0.09), skin, head)
    ellipsoid("jaw", (0.07, 0.075, 0.06), (0, 0.03, 0.02), skin, head)
    ellipsoid("nose", (0.012, 0.018, 0.025), (0, 0.1, 0.075), skin, head, 12)
    eye_m = mat("eye", (0.01, 0.01, 0.01), 0.2)
    for sx in (-1, 1):
        ellipsoid("eye", (0.011, 0.006, 0.007), (sx * 0.033, 0.093, 0.105), eye_m, head, 12)
        ellipsoid("brow", (0.025, 0.008, 0.006), (sx * 0.037, 0.098, 0.135), hair_m, head, 12)
        ellipsoid("ear", (0.012, 0.02, 0.03), (sx * 0.09, 0.0, 0.09), skin, head, 12)

    st = c["hair"][1]
    if st == "bun_curly":
        ellipsoid("hair", (0.095, 0.11, 0.10), (0, -0.01, 0.13), hair_m, head)
        ellipsoid("bun", (0.07, 0.07, 0.065), (0, -0.05, 0.26), hair_m, head)
        for i in range(5):
            a = i * 1.3
            ellipsoid("curl", (0.02, 0.02, 0.05), (0.08 * math.cos(a) * 0.9, 0.04, 0.05 + 0.02 * i), hair_m, head, 10)
    elif st == "cap_back":
        cap = mat("cap", srgb("#0a0a0a"), 0.6)
        ellipsoid("cap", (0.10, 0.11, 0.075), (0, 0, 0.17), cap, head)
        ellipsoid("brim", (0.075, 0.08, 0.012), (0, -0.14, 0.16), cap, head)
        ellipsoid("beard", (0.075, 0.07, 0.04), (0, 0.04, 0.00), hair_m, head)
    elif st in ("long_straight", "long_wavy"):
        ellipsoid("hair", (0.10, 0.115, 0.11), (0, -0.01, 0.12), hair_m, head)
        ellipsoid("hair_back", (0.11, 0.06, 0.24 if st == "long_straight" else 0.22), (0, -0.07, -0.06), hair_m, head)
        for sx in (-1, 1):
            ellipsoid("hair_side", (0.035, 0.05, 0.18), (sx * 0.085, 0.0, -0.02), hair_m, head)
    elif st == "short_curly_beard":
        ellipsoid("hair", (0.098, 0.108, 0.085), (0, -0.01, 0.15), hair_m, head)
        ellipsoid("beard", (0.08, 0.075, 0.06), (0, 0.04, 0.0), hair_m, head)
    elif st == "curly_big":
        for i in range(14):
            a = random.uniform(0, 2 * math.pi)
            ellipsoid("curl", (0.05, 0.05, 0.045), (0.07 * math.cos(a), 0.075 * math.sin(a) - 0.01, 0.17 + random.uniform(-0.03, 0.03)), hair_m, head, 12)
        ellipsoid("hair", (0.1, 0.11, 0.09), (0, -0.01, 0.15), hair_m, head)
    elif st == "fade_goatee":
        ellipsoid("hair", (0.093, 0.104, 0.075), (0, -0.01, 0.15), hair_m, head)
        ellipsoid("goatee", (0.03, 0.03, 0.035), (0, 0.085, -0.01), hair_m, head, 12)
    elif st == "side_swept_stubble":
        ellipsoid("hair", (0.096, 0.108, 0.08), (0, -0.01, 0.155), hair_m, head)
        ellipsoid("fringe", (0.08, 0.05, 0.035), (0.02, 0.07, 0.2), hair_m, head)
        ellipsoid("stubble", (0.078, 0.07, 0.05), (0, 0.04, 0.0), mat("stubble", srgb("#6e5446"), 0.8), head)

    joints = {}
    for side, sx in (("L", 1), ("R", -1)):
        sh = pivot(f"{c['n']}_sh{side}", (sx * (0.19 if not girl else 0.17) * tw, 0, 0.47), chest)
        limb("uparm", 0.28, 0.055 * tw, 0.045, top, sh)
        el = pivot(f"{c['n']}_el{side}", (0, 0, -0.28), sh)
        limb("forearm", 0.25, 0.045, 0.035, top, el)
        ellipsoid("hand", (0.035, 0.022, 0.05), (0, 0, -0.29), skin, el, 12)
        hp = pivot(f"{c['n']}_hp{side}", (sx * 0.09, 0, -0.02), hips)
        limb("thigh", 0.43, 0.075, 0.055, c["legs"], hp)
        kn = pivot(f"{c['n']}_kn{side}", (0, 0, -0.43), hp)
        limb("shin", 0.42, 0.052, 0.04, c["legs"], kn)
        ellipsoid("foot", (0.045, 0.12, 0.04), (0, 0.05, -0.46), SHOE, kn, 12)
        joints[side] = (sh, el, hp, kn)

    if c.get("light"):
        sh, el, _, _ = joints["R"]
        torch = ellipsoid("torch", (0.02, 0.02, 0.08), (0, 0.0, -0.30), mat("metal", (0.05, 0.05, 0.05), 0.3, metal=1), el, 10)
        bpy.ops.object.light_add(type="SPOT", location=(0, 0.0, -0.36))
        L = bpy.context.active_object
        L.parent = el
        L.data.energy = 1100
        L.data.color = (1.0, 0.92, 0.78)
        L.data.spot_size = math.radians(28)
        L.data.spot_blend = 0.6
        L.data.shadow_soft_size = 0.02
    return dict(root=root, hips=hips, chest=chest, head=head, j=joints, phase=random.uniform(0, 1),
                look=random.uniform(0, 100), light=c.get("light", False), s=s)


# ---------------------------------------------------------------- forest
ground = bpy.ops.mesh.primitive_plane_add(size=1, location=(0, 25, 0))
g = bpy.context.active_object
g.scale = (60, 90, 1)
gm = bpy.data.materials.new("ground")
gm.use_nodes = True
nt = gm.node_tree
bsdf = nt.nodes["Principled BSDF"]
noise = nt.nodes.new("ShaderNodeTexNoise")
noise.inputs["Scale"].default_value = 3.0
noise.inputs["Detail"].default_value = 8
ramp = nt.nodes.new("ShaderNodeValToRGB")
ramp.color_ramp.elements[0].color = (*srgb("#0d0f0b"), 1)
ramp.color_ramp.elements[1].color = (*srgb("#2a2a22"), 1)
nt.links.new(noise.outputs["Fac"], ramp.inputs["Fac"])
nt.links.new(ramp.outputs["Color"], bsdf.inputs["Base Color"])
bump = nt.nodes.new("ShaderNodeBump")
bump.inputs["Strength"].default_value = 0.6
nt.links.new(noise.outputs["Fac"], bump.inputs["Height"])
nt.links.new(bump.outputs["Normal"], bsdf.inputs["Normal"])
bsdf.inputs["Roughness"].default_value = 0.95
g.data.materials.append(gm)

bark = mat("bark", srgb("#1a1511"), 0.95)
leaves = mat("needles", srgb("#0c140f"), 0.9)
for i in range(170):
    side = random.choice((-1, 1))
    x = side * random.uniform(2.6, 26)
    y = random.uniform(-10, 70)
    h = random.uniform(9, 17)
    r = random.uniform(0.12, 0.32)
    bpy.ops.mesh.primitive_cylinder_add(vertices=10, radius=r, depth=h, location=(x, y, h / 2))
    t = bpy.context.active_object
    t.rotation_euler = (random.uniform(-0.04, 0.04), random.uniform(-0.04, 0.04), 0)
    t.data.materials.append(bark)
    if random.random() < 0.55:  # dead pine top / bare
        for k in range(3):
            bpy.ops.mesh.primitive_cone_add(vertices=9, radius1=random.uniform(1.0, 1.8) * (1 - k * 0.25), depth=3.0,
                                            location=(x, y, h - 4 + k * 1.6))
            bpy.context.active_object.data.materials.append(leaves)
    else:
        for k in range(4):  # bare branches
            a = random.uniform(0, 2 * math.pi)
            z = random.uniform(h * 0.45, h * 0.9)
            ln = random.uniform(1.0, 2.6)
            bpy.ops.mesh.primitive_cylinder_add(vertices=6, radius=r * 0.3, depth=ln,
                                                location=(x + math.cos(a) * ln / 2, y + math.sin(a) * ln / 2, z))
            b = bpy.context.active_object
            b.rotation_euler = (0, math.radians(70), a)
            b.data.materials.append(bark)

# rocks & roots along the path
rock = mat("rock", srgb("#25261f"), 0.9)
for i in range(60):
    x = random.choice((-1, 1)) * random.uniform(1.4, 4)
    ellipsoid("rock", (random.uniform(0.1, 0.4), random.uniform(0.1, 0.4), random.uniform(0.05, 0.18)),
              (x, random.uniform(-5, 60), 0), rock, None, 10)

# ---------------------------------------------------------------- people in a loose line
people = []
order = list(range(10))
for idx, ci in enumerate(order):
    x = (-0.42 if idx % 2 == 0 else 0.42) + random.uniform(-0.2, 0.2)
    y = -idx * 0.95 + random.uniform(-0.15, 0.15)
    people.append(build_person(CAST[ci], x, y))


def animate():
    for f in range(F0, F1 + 1):
        t = f / FPS
        for p in people:
            ph = (t / CYCLE + p["phase"]) * 2 * math.pi
            p["root"].location.y = p["y0"] + SPEED * t
            p["root"].keyframe_insert("location", frame=f)
            # hips bob & sway
            p["hips"].location.z = 0.95 + 0.025 * math.cos(2 * ph)
            p["hips"].rotation_euler = (0, 0.04 * math.sin(ph), 0.07 * math.sin(ph))
            p["hips"].keyframe_insert("location", frame=f)
            p["hips"].keyframe_insert("rotation_euler", frame=f)
            p["chest"].rotation_euler = (-0.06 + 0.015 * math.sin(2 * ph), 0, -0.12 * math.sin(ph))
            p["chest"].keyframe_insert("rotation_euler", frame=f)
            # nervous looking around
            lk = math.sin(t * 0.7 + p["look"]) * 0.45 + 0.15 * math.sin(t * 1.9 + p["look"] * 2)
            p["head"].rotation_euler = (-0.08 + 0.05 * math.sin(t * 0.5 + p["look"]), 0, lk)
            p["head"].keyframe_insert("rotation_euler", frame=f)
            for side, sgn in (("L", 1), ("R", -1)):
                sh, el, hp, kn = p["j"][side]
                q = ph + (0 if side == "L" else math.pi)
                hp.rotation_euler = (0.42 * math.sin(q), 0, 0)                      # thigh swing (+X rot = forward)
                kn.rotation_euler = (-max(0.0, 0.9 * math.sin(q + 1.2)) - 0.05, 0, 0)  # knee bends backwards
                if p["light"] and side == "R":
                    sh.rotation_euler = (1.05 + 0.05 * math.sin(2 * ph) + 0.1 * math.sin(t * 0.9 + p["look"]), 0,
                                         0.25 * math.sin(t * 0.6 + p["look"]))
                    el.rotation_euler = (0.25, 0, 0)
                else:
                    sh.rotation_euler = (-0.32 * math.sin(q), 0, sgn * 0.08)
                    el.rotation_euler = (0.25 + 0.15 * max(0, -math.sin(q)), 0, 0)
                for o in (hp, kn, sh, el):
                    o.keyframe_insert("rotation_euler", frame=f)


for p in people:
    p["y0"] = p["root"].location.y
animate()

# ---------------------------------------------------------------- lights
bpy.ops.object.light_add(type="SUN", location=(0, 0, 20))
moon = bpy.context.active_object
moon.data.energy = 0.7
moon.data.color = (0.55, 0.68, 1.0)
moon.rotation_euler = (math.radians(55), 0, math.radians(160))   # back-light / rim
moon.data.angle = math.radians(1.5)

bpy.ops.object.light_add(type="AREA", location=(0, 0, 6))
fill = bpy.context.active_object
fill.data.energy = 60
fill.data.size = 8
fill.data.color = (0.45, 0.55, 0.85)

# world: deep blue night + volumetric fog
w = bpy.data.worlds.new("night")
scn.world = w
w.use_nodes = True
w.node_tree.nodes["Background"].inputs["Color"].default_value = (*srgb("#05070c"), 1)
w.node_tree.nodes["Background"].inputs["Strength"].default_value = 1.0
vol = w.node_tree.nodes.new("ShaderNodeVolumePrincipled")
vol.inputs["Density"].default_value = 0.045
vol.inputs["Color"].default_value = (0.75, 0.8, 0.9, 1)
vol.inputs["Anisotropy"].default_value = 0.35
w.node_tree.links.new(vol.outputs["Volume"], w.node_tree.nodes["World Output"].inputs["Volume"])

# ---------------------------------------------------------------- camera: walking backwards ahead of the group
bpy.ops.object.camera_add()
cam = bpy.context.active_object
scn.camera = cam
cam.data.lens = 40
cam.data.dof.use_dof = True
cam.data.dof.aperture_fstop = 2.8
tgt = pivot("cam_target", (0, 0, 1.4), None)
cam.data.dof.focus_object = tgt
con = cam.constraints.new("TRACK_TO")
con.target = tgt
con.track_axis = "TRACK_NEGATIVE_Z"
con.up_axis = "UP_Y"
for f in range(F0, F1 + 1):
    t = f / FPS
    u = (f - 1) / 239.0
    cam.location = (0.6 * math.sin(t * 0.3) + 0.03 * math.sin(t * 4.1),
                    SPEED * t + 6.5 - 1.2 * u,
                    1.75 + 0.02 * math.sin(t * 5.3) - 0.2 * u)
    tgt.location = (0.05 * math.sin(t * 0.8), SPEED * t - 3.2, 1.0)
    cam.keyframe_insert("location", frame=f)
    tgt.keyframe_insert("location", frame=f)

# ---------------------------------------------------------------- render settings
scn.render.engine = "BLENDER_EEVEE"
ee = scn.eevee
ee.use_volumetric_lights = True
ee.volumetric_tile_size = "4"
ee.volumetric_samples = 48
ee.volumetric_start = 0.5
ee.volumetric_end = 60
ee.use_volumetric_shadows = True
ee.use_soft_shadows = True
ee.use_gtao = True
ee.use_bloom = True
ee.bloom_intensity = 0.04
ee.taa_render_samples = 16
ee.shadow_cube_size = "1024"
ee.shadow_cascade_size = "2048"
scn.view_settings.view_transform = "Filmic"
try:
    scn.view_settings.look = "Filmic - High Contrast"
except TypeError:
    try:
        scn.view_settings.look = "High Contrast"
    except TypeError:
        pass
scn.view_settings.exposure = 1.0
scn.render.resolution_x, scn.render.resolution_y = 1280, 720
scn.render.resolution_percentage = PCT
scn.render.image_settings.file_format = "PNG"
scn.render.filepath = OUT
bpy.ops.render.render(animation=True)
