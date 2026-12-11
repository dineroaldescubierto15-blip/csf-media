#!/usr/bin/env python3
"""Escenas 3D del Reel csf-88 (reto de los billetes de 5 €): una caja metálica llena de billetes de 5 € sobre hormigón.

Los billetes son ESTILIZADOS (gris, un "5" grande y "EURO"): no imitan el diseño real del billete del BCE.

Tomas (30 fps):
  caja   (150 f, 5 s)  gancho: la caja abierta y llena de billetes, travelling lento hacia dentro con profundidad de campo.
  caida  (120 f, 4 s)  tres billetes caen girando, uno detrás de otro, dentro de la caja (la regla: no se gasta, a la caja).

python generator/escenas3d/csf-88_reel-reto-billetes-5-euros-780.py --toma caja --out /tmp/x --res 360 640 --samples 8 --frames 1,75
"""
import sys, pathlib, math, random
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))
import bpy, bmesh
import blender3d as B

A = B.args()
sc = B.reset(30)
B.render_setup(sc, A.res, A.samples, look="AgX - Punchy", exposure=-0.5)
FONT = "/usr/share/fonts/opentype/inter/Inter-Black.otf"
BW, BH, BT = 0.120, 0.062, 0.0004      # billete de 12 × 6,2 cm (tamaño real del de 5 €)
CW, CD, CH = 0.30, 0.17, 0.075         # caja de 30 × 17 × 7,5 cm
rnd = random.Random(88)

# --- suelo de hormigón (superficie nueva: no repite madera, mármol, piedra ni pizarra) ---
bpy.ops.mesh.primitive_plane_add(size=6, location=(0, 0, 0)); suelo = bpy.context.object
tex = B.asset(A.assets, "tex_hormigon")
if tex and (tex / "maps.json").exists():
    bpy.ops.object.mode_set(mode="EDIT"); bpy.ops.uv.smart_project(); bpy.ops.object.mode_set(mode="OBJECT")
    suelo.data.materials.append(B.mat_pbr_folder("Hormigon", tex, scale=3.0))
else:
    suelo.data.materials.append(B.mat_principled("Hormigon", (0.16, 0.16, 0.155), rough=0.85, bump=(60, 0.25)))

# --- materiales ---
papel = B.mat_principled("Billete", (0.20, 0.235, 0.225), rough=0.7, bump=(400, 0.03))
papel2 = B.mat_principled("Billete2", (0.17, 0.20, 0.205), rough=0.7, bump=(400, 0.03))
tinta = B.mat_principled("Tinta", (0.75, 0.77, 0.74), rough=0.6)
oro = B.mat_principled("Oro", (0.93, 0.66, 0.18), rough=0.25, metal=1.0)
metal = B.mat_principled("Lata", (0.05, 0.05, 0.055), rough=0.32, metal=1.0, bump=(900, 0.01))

FNT = None
try: FNT = bpy.data.fonts.load(FONT, check_existing=True)
except Exception: pass

def texto(nombre, body, size, parent, loc, mat):
    cu = bpy.data.curves.new(nombre, "FONT"); cu.body = body; cu.align_x = "CENTER"; cu.align_y = "CENTER"
    if FNT: cu.font = FNT
    cu.size = size; cu.extrude = 0.00005
    t = bpy.data.objects.new(nombre, cu); bpy.context.collection.objects.link(t); t.parent = parent
    t.location = loc; t.data.materials.append(mat); return t

def billete(n, dorado=False):
    me = bpy.data.meshes.new(f"B{n}"); bm = bmesh.new()
    bmesh.ops.create_grid(bm, x_segments=8, y_segments=2, size=0.5)
    bmesh.ops.scale(bm, vec=(BW, BH, 1), verts=bm.verts)
    bm.to_mesh(me); bm.free()
    o = bpy.data.objects.new(f"Billete{n}", me); bpy.context.collection.objects.link(o)
    o.data.materials.append(papel if n % 3 else papel2)
    so = o.modifiers.new("s", "SOLIDIFY"); so.thickness = BT
    bend = o.modifiers.new("curva", "SIMPLE_DEFORM"); bend.deform_method = "BEND"; bend.deform_axis = "Y"
    bend.angle = math.radians(rnd.uniform(-3, 3))
    z = BT / 2 + 0.0006
    # marco fino
    fm = bpy.data.meshes.new(f"M{n}"); bm = bmesh.new()
    bmesh.ops.create_grid(bm, x_segments=1, y_segments=1, size=0.5)
    bmesh.ops.scale(bm, vec=(BW * 0.9, BH * 0.8, 1), verts=bm.verts); bm.to_mesh(fm); bm.free()
    fr = bpy.data.objects.new(f"Marco{n}", fm); bpy.context.collection.objects.link(fr); fr.parent = o
    fr.location = (0, 0, z); fr.data.materials.append(tinta)
    wf = fr.modifiers.new("w", "WIREFRAME"); wf.thickness = 0.0012; wf.use_replace = True
    texto(f"Cinco{n}", "5", 0.046, o, (-BW * 0.27, 0, z), oro if dorado else tinta)
    texto(f"Euro{n}", "EURO", 0.012, o, (BW * 0.2, BH * 0.18, z), tinta)
    texto(f"Sim{n}", "€", 0.03, o, (BW * 0.24, -BH * 0.08, z), oro if dorado else tinta)
    return o

def caja():
    me = bpy.data.meshes.new("Caja"); bm = bmesh.new()
    bmesh.ops.create_cube(bm, size=1.0); bmesh.ops.scale(bm, vec=(CW, CD, CH), verts=bm.verts)
    top = [f for f in bm.faces if f.normal.z > 0.9]; bmesh.ops.delete(bm, geom=top, context="FACES")
    bm.to_mesh(me); bm.free()
    o = bpy.data.objects.new("Caja", me); bpy.context.collection.objects.link(o); o.location = (0, 0, CH / 2)
    so = o.modifiers.new("s", "SOLIDIFY"); so.thickness = 0.0035; so.offset = 1
    bv = o.modifiers.new("b", "BEVEL"); bv.width = 0.004; bv.segments = 4; bv.limit_method = "ANGLE"
    o.data.materials.append(metal)
    for p in o.data.polygons: p.use_smooth = True
    # tapa apoyada detrás, inclinada
    bpy.ops.mesh.primitive_cube_add(size=1, location=(0, CD / 2 + 0.05, 0.06)); tapa = bpy.context.object
    tapa.scale = (CW + 0.008, 0.012, CD * 0.9); bpy.ops.object.transform_apply(scale=True)
    tapa.rotation_euler = (math.radians(-18), 0, 0)
    tb = tapa.modifiers.new("b", "BEVEL"); tb.width = 0.004; tb.segments = 3
    tapa.data.materials.append(metal)
    return o

def montones(n_capas, z0=0.004, relleno=0.0):
    """Billetes amontonados dentro de la caja (capas desordenadas). relleno: altura de un bloque de billetes debajo."""
    objs = []; k = 0
    if relleno > 0:
        bpy.ops.mesh.primitive_cube_add(size=1, location=(0, 0, relleno / 2)); r = bpy.context.object
        r.scale = (CW - 0.01, CD - 0.01, relleno); bpy.ops.object.transform_apply(scale=True); r.data.materials.append(papel2)
        z0 = relleno + 0.001
    for c in range(n_capas):
        for (x, y) in ((-0.07, -0.036), (0.07, -0.034), (-0.068, 0.036), (0.072, 0.036)):
            b = billete(k, dorado=(c == n_capas - 1 and k % 4 == 1)); k += 1
            b.location = (x + rnd.uniform(-0.006, 0.006), y + rnd.uniform(-0.004, 0.004), z0 + c * 0.0022 + rnd.uniform(0, 0.0008))
            b.rotation_euler = (math.radians(rnd.uniform(-3, 3)), math.radians(rnd.uniform(-3, 3)), math.radians(rnd.uniform(-9, 9)))
            objs.append(b)
    return objs

hdr = B.asset(A.assets, "hdri")
B.world_hdri(sc, hdr, strength=0.08 if hdr else 0.15)

if A.toma == "caja":
    sc.frame_start, sc.frame_end = 1, 150
    caja(); montones(5, relleno=CH - 0.022)
    # unos billetes fuera, en abanico, delante de la caja
    for i in range(4):
        b = billete(500 + i, dorado=(i == 3))
        b.location = (0.05 + i * 0.03, -CD / 2 - 0.08 - i * 0.004, 0.0006 + i * 0.0007)
        b.rotation_euler = (0, 0, math.radians(-30 + i * 14))
    B.area_light("Key", (-0.9, -0.7, 0.9), (0, 0, 0.03), 70, 0.7, k=3900)
    B.area_light("Fill", (1.0, -0.6, 0.6), (0, 0, 0.03), 10, 1.2, k=7500)
    B.area_light("Rim", (0.3, 1.1, 0.55), (0, 0, 0.03), 60, 0.8, k=3000)
    cam = B.camera((0.32, -0.78, 0.55), (0, 0, 0.03), lens=70, fstop=2.2, focus=0.95)
    B.key(cam, 1, location=(0.36, -0.86, 0.60)); B.key(cam, 150, location=(0.18, -0.58, 0.46))
    tgt = bpy.data.objects.new("T", None); bpy.context.collection.objects.link(tgt)
    B.key(tgt, 1, location=(0.02, -0.02, 0.03)); B.key(tgt, 150, location=(0.0, 0.0, 0.04))
    c = cam.constraints.new("TRACK_TO"); c.target = tgt; c.track_axis = "TRACK_NEGATIVE_Z"; c.up_axis = "UP_Y"
    cam.data.dof.focus_object = tgt
    B.ease_all(cam, "BEZIER", "EASE_IN_OUT"); B.ease_all(tgt, "BEZIER", "EASE_IN_OUT")

elif A.toma == "caida":
    sc.frame_start, sc.frame_end = 1, 120
    caja(); top = montones(3, relleno=CH - 0.03)
    ztop = CH - 0.03 + 0.001 + 3 * 0.0022 + 0.002
    for i in range(3):
        b = billete(900 + i, dorado=(i == 2))
        f0 = 6 + i * 34; f1 = f0 + 26
        x1, y1 = rnd.uniform(-0.05, 0.05), rnd.uniform(-0.03, 0.03)
        B.key(b, 1, location=(x1 + 0.04, y1 - 0.02, 0.62), rotation_euler=(math.radians(60), math.radians(-30), 0))
        B.key(b, f0, location=(x1 + 0.04, y1 - 0.02, 0.62), rotation_euler=(math.radians(60), math.radians(-30), 0))
        B.key(b, f0 + 13, location=(x1 + 0.015, y1 + 0.01, 0.22), rotation_euler=(math.radians(25), math.radians(20), math.radians(70)))
        B.key(b, f1, location=(x1, y1, ztop + i * 0.0018), rotation_euler=(0, 0, math.radians(rnd.uniform(-30, 30))))
        B.ease_all(b, "BEZIER", "EASE_OUT")
    B.area_light("Key", (-0.8, -0.5, 1.0), (0, 0, 0.03), 75, 0.7, k=3900)
    B.area_light("Fill", (0.9, -0.7, 0.6), (0, 0, 0.03), 10, 1.2, k=7500)
    B.area_light("Rim", (0.0, 1.0, 0.7), (0, 0, 0.03), 70, 0.9, k=3000)
    cam = B.camera((0.05, -0.50, 0.40), (0, 0, 0.1), lens=40, fstop=4.0, focus=0.62)
    B.key(cam, 1, location=(0.07, -0.52, 0.38)); B.key(cam, 120, location=(-0.03, -0.46, 0.44))
    tgt = bpy.data.objects.new("T", None); bpy.context.collection.objects.link(tgt); tgt.location = (0, 0, 0.11)
    c = cam.constraints.new("TRACK_TO"); c.target = tgt; c.track_axis = "TRACK_NEGATIVE_Z"; c.up_axis = "UP_Y"
    B.ease_all(cam, "BEZIER", "EASE_IN_OUT")
else:
    sys.exit("toma: caja | caida")

B.render(sc, A.out or f"/tmp/csf88_{A.toma}", A.frames)
