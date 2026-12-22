# blender -b -P anim.py -- gears|tower|rocket [test]    Sculta GLB -> animated EEVEE frames
import bpy, sys, math, os, random, time
from mathutils import Vector
a = sys.argv[sys.argv.index("--") + 1:]; W = a[0]; TEST = len(a) > 1 and a[1] == "test"
H = os.path.dirname(os.path.abspath(__file__)); FPS = 24; N = 144
bpy.ops.wm.read_factory_settings(use_empty=True)
S = bpy.context.scene; S.render.fps = FPS; S.frame_end = N
bpy.ops.import_scene.gltf(filepath=f"{H}/out/{W}.glb")
O = {o.name.split(".")[0]: o for o in S.objects if o.type == "MESH"}
def L(f): return f / FPS
def key(o, path, f, v, interp="BEZIER"):
    setattr(o, path, v); o.keyframe_insert(path, frame=f)
def mat(name, col, rough=.8, emit=0, alpha=1):
    m = bpy.data.materials.new(name); m.use_nodes = True; b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = (*col, 1); b.inputs["Roughness"].default_value = rough
    if emit: b.inputs["Emission Color"].default_value = (*col, 1); b.inputs["Emission Strength"].default_value = emit
    return m
def light(kind, loc, e, col, size=3, tgt=(0, 0, 1)):
    d = bpy.data.lights.new("l", kind); d.energy = e; d.color = col
    if kind == "AREA": d.size = size
    if kind == "SUN": d.angle = .08
    o = bpy.data.objects.new("l", d); S.collection.objects.link(o); o.location = loc
    o.rotation_euler = (Vector(tgt) - Vector(loc)).to_track_quat("-Z", "Y").to_euler(); return o
def world(c, s=1):
    w = bpy.data.worlds.new("w"); S.world = w; w.use_nodes = True
    w.node_tree.nodes["Background"].inputs[0].default_value = (*c, 1); w.node_tree.nodes["Background"].inputs[1].default_value = s
def camera(lens=45):
    c = bpy.data.objects.new("cam", bpy.data.cameras.new("cam")); c.data.lens = lens; S.collection.objects.link(c); S.camera = c
    t = bpy.data.objects.new("aim", None); S.collection.objects.link(t); k = c.constraints.new("TRACK_TO"); k.target = t; return c, t
def ball(r, loc, m, sub=2):
    bpy.ops.mesh.primitive_ico_sphere_add(radius=r, subdivisions=sub, location=loc); o = bpy.context.object; o.data.materials.append(m)
    for p in o.data.polygons: p.use_smooth = True
    return o
def spin_about(o, c, fn):
    """rotate a mesh whose origin is the world origin around the vertical axis through c"""
    c = Vector(c); e = bpy.data.objects.new(o.name + "_ax", None); S.collection.objects.link(e); e.location = c
    m = o.matrix_world.copy(); o.parent = e; o.matrix_parent_inverse = e.matrix_basis.inverted(); 
    for f in range(1, N + 1): e.rotation_euler = (0, 0, fn(f)); e.keyframe_insert("rotation_euler", frame=f)
    return e
cam, aim = camera()
if W == "gears":
    world((.05, .06, .12), 1.0)
    fl = mat("floor", (.07, .09, .20), .6); bpy.ops.mesh.primitive_plane_add(size=60, location=(0, 0, -.6)); bpy.context.object.data.materials.append(fl)
    light("AREA", (-3, -5, 6), 900, (1, .86, .68), 3, (1, 0, 0)); light("AREA", (6, 3, 4), 700, (.45, .6, 1), 3, (1, 0, 0)); light("AREA", (0, 6, 2), 400, (1, .4, .6), 2, (1, 0, 0))
    ang = lambda f: 1.6 * max(0, L(f) - .5) ** 2 / 2 if L(f) < 1.5 else .8 + 1.6 * (L(f) - 1.5)
    for n, c, r in (("gear_a", (0, 0, 0), 1), ("gear_b", (2, 0, 0), -24 / 16), ("gear_c", (2, -1.4, 0), 24 / 12)):
        spin_about(O[n], c, lambda f, r=r: r * ang(f))
    aim.location = (.95, -.25, 0)
    for f, p in ((1, (-1.2, -5.2, 2.2)), (N, (2.6, -5.4, 4.6))): key(cam, "location", f, p)
if W == "tower":
    world((.10, .36, .88), .75)
    light("SUN", (6, -8, 9), 3.0, (1, .80, .58)); light("AREA", (-7, -3, 5), 500, (.6, .7, 1), 5, (0, 0, 3))
    names = sorted(n for n in O if n[0] == "p")
    for i, n in enumerate(names):
        o = O[n]; z = o.location.z; f0 = 4 + i * 11
        o.scale = (0, 0, 0); o.keyframe_insert("scale", frame=f0 - 1); o.scale = (1, 1, 1); o.keyframe_insert("scale", frame=f0)
        for df, dz in ((0, 5.0), (9, 0), (12, .22), (15, 0)):
            o.location.z = z + dz; o.keyframe_insert("location", frame=f0 + df)
    cl = mat("cloud", (1, 1, 1), 1)
    random.seed(4)
    for x, y, z, s in ((-6, 5, 1, 1.1), (6.5, 6, 3.2, 1.3), (-5, 7, 5.6, .9), (5, 4, -1.4, .8), (-3.6, 1.5, -2.4, .7)):
        for k in range(5):
            b = ball(s * random.uniform(.6, 1), (x + (k - 2) * s * .8, y + random.uniform(-.3, .3), z + random.uniform(0, .4) * s), cl)
            key(b, "location", 1, b.location.copy()); key(b, "location", N, b.location + Vector((.9, 0, 0)))
    [key(aim, "location", f, (0, 0, z)) for f, z in ((1, 2.75), (90, 2.75), (116, 3.75))]
    for i in range(0, N + 1, 6):
        u = i / N; t = math.radians(-125 + 60 * u); key(cam, "location", max(1, i), (17.5 * math.cos(t), 17.5 * math.sin(t), 3.4 + 2.6 * u))
    cam.data.lens = 40
if W == "rocket":
    world((.035, .035, .16), 1.0)
    gm = mat("ground", (.50, .30, .42), .95); bpy.ops.mesh.primitive_plane_add(size=300, location=(0, 0, -.5)); bpy.context.object.data.materials.append(gm)
    light("SUN", (-6, -7, 5), 2.8, (1, .74, .58)); light("AREA", (6, 3, 6), 700, (.45, .5, 1), 5, (0, 0, 2))
    st = mat("star", (1, 1, 1), 1, 6); random.seed(2)
    for i in range(70): ball(random.uniform(.05, .13), (random.uniform(-60, 60), 60, random.uniform(6, 75)), st, 1)
    root = bpy.data.objects.new("root", None); S.collection.objects.link(root)
    for n, o in O.items():
        if n != "pad": o.parent = root
    fire = [ball(1, (0, 0, 0), mat("f%d" % i, c, 1, e), 3) for i, (c, e) in enumerate((((1, .16, .01), 2.2), ((1, .52, .06), 3.0)))]
    pl = light("POINT", (0, 0, 0), 0, (1, .5, .2)); T0 = 36
    alt = lambda f: 0 if f < T0 else 1.15 * L(f - T0) ** 2.3
    for f in range(1, N + 1):
        on = min(1, max(0, (f - 20) / 12)); j = .02 * on * (1 if f < T0 + 10 else .4); z = alt(f)
        key(root, "location", f, (j * math.sin(f * 2.3), j * math.cos(f * 3.1), z))
        for i, b in enumerate(fire):
            ln = on * (1.0 if i == 0 else .62) * (1 + .15 * math.sin(f * (2.1 + i))) * (1 + min(1.2, z * .3))
            key(b, "scale", f, (max(.001, on * (.36 - .12 * i)),) * 2 + (max(.001, ln),)); key(b, "location", f, (0, 0, z + .16 - ln * .85))
        pl.location = (0, -.4, z - .6); pl.keyframe_insert("location", frame=f); pl.data.energy = 1500 * on; pl.data.keyframe_insert("energy", frame=f)
    sm = mat("smoke", (.93, .88, .95), 1)
    for i in range(64):                                       # puffs roll outwards along the ground, then thin out
        t0 = 22 + i * .75; an = i * 2.399; sp = random.uniform(2.2, 4.6); b = ball(1, (0, 0, -.2), sm, 2); mx = random.uniform(.55, 1.05)
        for q in (0, .12, .3, .6, 1):
            f = t0 + q * 66; d = .5 + sp * (1 - (1 - q) ** 2)
            key(b, "location", f, (d * math.cos(an), d * math.sin(an), -.25 + .9 * q * mx)); s = mx * (0.001 if q == 0 else min(1, q * 3) * (1 if q < .7 else .55)); key(b, "scale", f, (s, s, s))
        b.scale = (.001,) * 3; b.keyframe_insert("scale", frame=1)
    for f in range(1, N + 1, 3):
        z = alt(f); key(aim, "location", f, (0, 0, 2.2 + z * .86)); key(cam, "location", f, (3.6, -11.5, 1.6 + z * .45))
    cam.data.lens = 38
for ac in bpy.data.actions:                                   # per-frame tracks stay linear
    if ac.name.startswith(("root", "gear")):
        for fc in ac.fcurves:
            for k in fc.keyframe_points: k.interpolation = "LINEAR"
R = S.render; R.engine = "BLENDER_EEVEE_NEXT"; R.resolution_x, R.resolution_y = 1280, 720
S.eevee.taa_render_samples = 16; S.eevee.use_raytracing = W == "gears"; S.view_settings.view_transform = "AgX" if W == "gears" else "Standard"
if W == "gears": S.view_settings.look = "AgX - Medium High Contrast"
R.image_settings.file_format = "JPEG"; R.image_settings.quality = 93; R.use_motion_blur = False
os.makedirs(f"{H}/out/{W}", exist_ok=True)
for f in ((20, 60, 110) if TEST else range(1, N + 1)):
    p = f"{H}/out/{W}/{'t' if TEST else ''}{f:04d}.jpg"
    if not TEST and os.path.exists(p): continue
    S.frame_set(f); R.filepath = p; t = time.time(); bpy.ops.render.render(write_still=True); print("FR", f, round(time.time() - t, 1), flush=True)
