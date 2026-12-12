# Hybrid test (IFNation look): real 3D set (Blender, no outlines, soft AO, DOF) + 2D IFN cast as camera-facing billboards.
# blender -b -P scene.py -- final|still   (needs chars/ from chars.py)
import sys, math, json, bpy, bmesh
sys.path.insert(0, "/home/rasul/Desktop/Animations/longform3d"); import lib3d as L, sets3d as S
from mathutils import Vector
A = sys.argv[sys.argv.index("--") + 1:]; MODE = A[0] if A else "still"
D = "/home/rasul/Desktop/Animations/longform3d/hybrid"; META = json.load(open(f"{D}/chars/meta.json")); N = META["frames"]
L.fresh(); sc = bpy.context.scene; sc["toon"] = 1           # Standard view transform -> 2D colours stay exact
S.bedroom_dressed()
for o in list(bpy.data.objects):                              # deeper room (camera needs ~4 m for full-body shots) + a door on the right
    if o.name.startswith(("bed_floor", "bed_wall", "bed_ceiling", "mirror")): bpy.data.objects.remove(o)
WALL, FLOOR = L.mat("9cc0e0", 0.9), L.mat("9a7050", 0.5); B = L.box
B((4, 7, 0.05), (0, -1.75, -0.025), FLOOR, 0, "floor"); B((4, 0.1, 2.6), (0, 1.75, 1.3), WALL, 0, "wall_back")
B((0.1, 7, 2.6), (-2, -1.75, 1.3), WALL, 0, "wall_left"); B((4.2, 7.2, 0.08), (0, -1.75, 2.64), WALL, 0, "ceiling")
DY0, DY1 = -0.5, 0.5                                          # doorway in the right wall (1.0 m wide, 2.1 m high)
B((0.1, DY0 + 5.25, 2.6), (2, (DY0 - 5.25) / 2, 1.3), WALL, 0, "wall_r1"); B((0.1, 1.75 - DY1, 2.6), (2, (DY1 + 1.75) / 2, 1.3), WALL, 0, "wall_r2")
B((0.1, DY1 - DY0, 0.5), (2, 0, 2.35), WALL, 0, "lintel")
TRIM = L.mat("f4f1ea", 0.5)
for y in (DY0, DY1): B((0.14, 0.06, 2.12), (2, y, 1.06), TRIM, 0.005, "door_frame")
B((0.14, DY1 - DY0 + 0.06, 0.06), (2, 0, 2.12), TRIM, 0.005, "door_top")
leaf = B((0.04, 0.9, 2.05), (0, 0, 0), L.mat("b07a4a", 0.6), 0.008, "door_leaf"); leaf.location = (2.45, DY1 - 0.04, 1.03); leaf.rotation_euler.z = math.radians(-70)
L.sph(0.03, (2.30, DY1 - 0.45, 1.0), L.mat("d8c070", 0.3, metal=0.8))
B((1.6, 2.0, 0.05), (2.8, 0, -0.025), L.mat("c9b79a", 0.6), 0, "hall_floor"); B((0.1, 2.0, 2.6), (3.6, 0, 1.3), L.mat("e6dcc8", 0.9), 0, "hall_wall")
L.box((1.0, 0.03, 0.7), (3.0, 0.98, 1.5), L.mat("6a8fb5", 0.6), 0, "hall_picture")
B((0.9, 0.55, 2.0), (-1.5, -2.6, 1.0), L.mat("c99a66", 0.6), 0.02, "wardrobe")    # dress the new front part of the room
for zz in (0.55, 1.45): L.sph(0.025, (-1.2, -2.32, zz + 0.3), L.mat("d8c070", 0.3, metal=0.8))
S.poster(1.94, -2.0, 1.6, 0.6, 0.8, 21, rot=math.pi / 2); S.rug(-0.2, -1.6, 1.4, 0.9, "4aa39a")
for o in bpy.data.objects:                                    # posters/window were buried in the back wall face (y 1.70)
    if o.type == "MESH" and 1.69 < o.location.y < 1.76 and not o.name.startswith(("wall", "shelf")) and o.dimensions.y < 0.05: o.location.y = 1.682
    if o.type == "MESH" and abs(o.location.x - 0.6) < 0.3 and abs(o.location.y + 0.6) < 0.3 and o.location.z < 0.6: o.location.x += 1.0; o.location.y -= 0.7
for o in list(bpy.data.objects):                              # posters overlapped the window -> move them to free wall
    if 1.67 < o.location.y < 1.69 and o.location.z > 1.2 and (abs(o.location.x + 0.4) < 0.3 or abs(o.location.x - 0.95) < 0.25): bpy.data.objects.remove(o)
S.poster(-1.15, 1.682, 1.65, 0.5, 0.7, 11); S.poster(-1.15, 1.682, 0.95, 0.4, 0.4, 12)
win = bpy.data.objects.get("window")                          # daytime window
if win:
    win.data.materials[0] = L.mat("8ec8f2", 0.3, emit=1.0); wx, wy, wz = win.location
    for dx in (-0.6, 0, 0.6): B((0.06, 0.05, 1.06), (wx + dx, wy - 0.03, wz), TRIM, 0.004, "win_bar")
    for dz in (-0.5, 0.5): B((1.26, 0.05, 0.06), (wx, wy - 0.03, wz + dz), TRIM, 0.004, "win_bar")
    B((1.4, 0.12, 0.05), (wx, wy - 0.06, wz - 0.55), TRIM, 0.005, "sill")
    L.sph(0.22, (wx - 0.3, wy - 0.002, wz - 0.25), L.mat("bfe3a0", 0.8, emit=0.8), scale=(1, 0.02, 0.8))   # tree tops outside
    L.sph(0.18, (wx + 0.35, wy - 0.002, wz - 0.3), L.mat("a8d890", 0.8, emit=0.8), scale=(1, 0.02, 0.8))
S.plant(1.25, -2.55, 0, 0.6)                                  # foreground prop, passes through the blur
S.lamp(-1.75, -0.9, 0, 1.45)
L.world(L.hexc("dfe8f2"), 0.4); L.interior_lights((0.3, 1.2, 2.2), 150, 110)
bpy.ops.object.light_add(type="AREA", location=(0, -1.0, 2.5)); top = bpy.context.object; top.data.energy = 130; top.data.size = 5
CAM = L.camera("cam", (1.25, -3.75, 1.38), (0.15, 0.3, 0.85), lens=28, dof=2.2)
tgt = CAM.constraints[0].target
for f, cl, tl in ((1, (1.25, -3.75, 1.38), (0.15, 0.3, 0.85)), (N, (-0.55, -3.05, 1.2), (0.05, 0.15, 0.8))):
    CAM.location = cl; CAM.keyframe_insert("location", frame=f); tgt.location = tl; tgt.keyframe_insert("location", frame=f)
for o in (CAM, tgt):
    for fc in o.animation_data.action.fcurves:
        for k in fc.keyframe_points: k.interpolation = "SINE"
sc.camera = CAM

def billboard(name, height_m, loc):
    cw, chh = META["canvas"]; s = height_m / META["hs_px"]; below = (chh - META["feet_px"]) * s
    me = bpy.data.meshes.new(name); bm = bmesh.new(); uv = bm.loops.layers.uv.new()
    vs = [bm.verts.new(v) for v in ((-cw / 2 * s, 0, -below), (cw / 2 * s, 0, -below), (cw / 2 * s, 0, chh * s - below), (-cw / 2 * s, 0, chh * s - below))]
    face = bm.faces.new(vs)
    for lp, (u, v) in zip(face.loops, ((0, 0), (1, 0), (1, 1), (0, 1))): lp[uv].uv = (u, v)
    bm.to_mesh(me); ob = bpy.data.objects.new(name, me); sc.collection.objects.link(ob); ob.location = loc
    c = ob.constraints.new("LOCKED_TRACK"); c.target = CAM; c.track_axis = "TRACK_NEGATIVE_Y"; c.lock_axis = "LOCK_Z"
    img = bpy.data.images.load(f"{D}/chars/{name}/0001.png"); img.source = "SEQUENCE"; img.alpha_mode = "STRAIGHT"
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear()
    tex = nt.nodes.new("ShaderNodeTexImage"); tex.image = tex.image or img; tex.interpolation = "Smart"
    iu = tex.image_user; iu.frame_duration = N; iu.frame_start = 1; iu.frame_offset = 0; iu.use_auto_refresh = True
    em = nt.nodes.new("ShaderNodeEmission"); tr = nt.nodes.new("ShaderNodeBsdfTransparent"); mx = nt.nodes.new("ShaderNodeMixShader")
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    nt.links.new(tex.outputs["Color"], em.inputs["Color"]); nt.links.new(tex.outputs["Alpha"], mx.inputs[0])
    nt.links.new(tr.outputs[0], mx.inputs[1]); nt.links.new(em.outputs[0], mx.inputs[2]); nt.links.new(mx.outputs[0], out.inputs[0])
    try: m.surface_render_method = "DITHERED"
    except Exception: pass
    m.use_backface_culling = False; me.materials.append(m); ob.visible_shadow = False
    return ob
def floor_shadow(name, parent, rx, ry):
    bpy.ops.mesh.primitive_circle_add(vertices=32, radius=1, fill_type="NGON", location=(0, 0, 0.004)); o = bpy.context.object; o.name = name
    o.scale = (rx, ry, 1); m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear()
    tc = nt.nodes.new("ShaderNodeTexCoord"); gr = nt.nodes.new("ShaderNodeTexGradient"); gr.gradient_type = "SPHERICAL"
    ramp = nt.nodes.new("ShaderNodeValToRGB"); ramp.color_ramp.elements[0].color = (0, 0, 0, 1); ramp.color_ramp.elements[1].position = 0.75
    ramp.color_ramp.elements[1].color = (0.32, 0.32, 0.32, 1)
    tr = nt.nodes.new("ShaderNodeBsdfTransparent"); bk = nt.nodes.new("ShaderNodeEmission"); bk.inputs["Color"].default_value = (0.02, 0.02, 0.03, 1)
    mx = nt.nodes.new("ShaderNodeMixShader"); out = nt.nodes.new("ShaderNodeOutputMaterial")
    nt.links.new(tc.outputs["Object"], gr.inputs[0]); nt.links.new(gr.outputs["Fac"], ramp.inputs[0])
    nt.links.new(ramp.outputs["Color"], mx.inputs[0]); nt.links.new(tr.outputs[0], mx.inputs[1]); nt.links.new(bk.outputs[0], mx.inputs[2])
    nt.links.new(mx.outputs[0], out.inputs[0]); o.data.materials.append(m)
    try: m.surface_render_method = "DITHERED"
    except Exception: pass
    o.parent = parent; o.location = (0, 0, 0.004 - parent.location.z) if False else (0, 0, 0.004); return o

OWEN = billboard("owen", 1.30, (-0.5, 0.20, 0)); floor_shadow("owen_sh", OWEN, 0.26, 0.13)
MOM = billboard("mom", 1.65, (0, 0, 0)); MS = floor_shadow("mom_sh", MOM, 0.3, 0.15)
END = Vector((0.45, 0.0, 0)); tr = META["mom_travel"]; HM = 1.65
for f in range(1, N + 1):                                    # feet-locked: world travel = H * pose travel
    MOM.location = END + Vector((HM * (tr[f - 1] - tr[-1]), 0, 0)); MOM.keyframe_insert("location", frame=f)
    vis = tr[f - 1] != 0 or f > N // 2
    MS.hide_render = not vis; MS.keyframe_insert("hide_render", frame=f)
for fc in MOM.animation_data.action.fcurves:
    for k in fc.keyframe_points: k.interpolation = "LINEAR"

L.setup("final", res=(1920, 1080), frames=(1, N), samples=32)
sc.view_settings.view_transform = "Standard"
try: sc.eevee.use_gtao = True; sc.eevee.gtao_distance = 0.8
except Exception: pass
if MODE == "still":
    sc.render.resolution_percentage = 50
    for f in (1, 150, 200, 260):
        sc.frame_set(f); sc.render.filepath = f"{D}/out/still_{f}.jpg"; bpy.ops.render.render(write_still=True)
    sys.exit()
sc.render.filepath = f"{D}/out/final/####"; bpy.ops.render.render(animation=True); print("RENDER_DONE")
