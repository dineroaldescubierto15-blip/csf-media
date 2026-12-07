#!/usr/bin/env python3
"""Escenas 3D del Reel csf-75 (reto de los 100 sobres): 100 sobres de papel kraft numerados sobre una mesa de madera.

Tomas (30 fps):
  sobres  (150 f, 5 s)  gancho: la cuadrícula 10×10 con travelling lento y profundidad de campo; el 100 en dorado.
  ola     (120 f, 4 s)  los sobres se levantan uno detrás de otro del 1 al 100 (ola), cámara baja y lateral.
  parejas (180 f, 6 s)  el 1 y el 100 se juntan, luego el 2 y el 99... (la suma de Gauss: 50 parejas de 101).

python generator/escenas3d/csf-75_reel-reto-100-sobres-5050.py --toma sobres --out posts/<slug>/3d/sobres --assets <dir>
"""
import sys, pathlib, math, random
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))
import bpy, bmesh
import blender3d as B

A = B.args()
sc = B.reset(30)
B.render_setup(sc, A.res, A.samples, look="AgX - Punchy", exposure=-0.6)
FONT = "/usr/share/fonts/opentype/inter/Inter-Black.otf"
EW, EH, ET = 0.16, 0.105, 0.003      # sobre de 16 × 10,5 cm
GX, GY = 0.19, 0.135                  # separación en la cuadrícula
rnd = random.Random(75)

# --- mesa ---
bpy.ops.mesh.primitive_plane_add(size=6, location=(0, 0, 0)); mesa = bpy.context.object
tex = B.asset(A.assets, "tex_madera")
if tex and (tex / "maps.json").exists():
    bpy.ops.object.mode_set(mode="EDIT"); bpy.ops.uv.smart_project(); bpy.ops.object.mode_set(mode="OBJECT")
    mesa.data.materials.append(B.mat_pbr_folder("Madera", tex, scale=3.0))
else:
    mesa.data.materials.append(B.mat_wood_procedural("Madera"))

# --- materiales ---
kraft = B.mat_principled("Kraft", (0.36, 0.22, 0.10), rough=0.85, bump=(180, 0.08))
kraft_os = B.mat_principled("KraftOscuro", (0.27, 0.16, 0.07), rough=0.85, bump=(180, 0.08))
tinta = B.mat_principled("Tinta", (0.025, 0.022, 0.02), rough=0.6)
oro = B.mat_principled("Oro", (0.93, 0.66, 0.18), rough=0.25, metal=1.0)

def sobre(n):
    """Un sobre: cuerpo, solapa (triángulo un pelín más alto) y el número impreso."""
    me = bpy.data.meshes.new(f"S{n}"); bm = bmesh.new()
    bmesh.ops.create_cube(bm, size=1.0); bmesh.ops.scale(bm, vec=(EW, EH, ET), verts=bm.verts)
    bm.to_mesh(me); bm.free()
    o = bpy.data.objects.new(f"Sobre{n}", me); bpy.context.collection.objects.link(o); o.data.materials.append(kraft)
    bev = o.modifiers.new("bev", "BEVEL"); bev.width = 0.0012; bev.segments = 2
    # solapa: triángulo en la mitad superior
    fm = bpy.data.meshes.new(f"F{n}")
    v = [(-EW/2, EH/2, 0), (EW/2, EH/2, 0), (0, EH*0.02, 0)]
    fm.from_pydata(v, [], [(0, 1, 2)]); fl = bpy.data.objects.new(f"Solapa{n}", fm)
    bpy.context.collection.objects.link(fl); fl.parent = o; fl.location = (0, -0.0005, ET/2 + 0.0006)
    fl.data.materials.append(kraft_os)
    sol = fl.modifiers.new("sol", "SOLIDIFY"); sol.thickness = 0.0008
    # número
    cu = bpy.data.curves.new(f"N{n}", "FONT"); cu.body = str(n); cu.align_x = "CENTER"; cu.align_y = "CENTER"
    try: cu.font = bpy.data.fonts.load(FONT, check_existing=True)
    except Exception: pass
    cu.size = 0.052 if n < 100 else 0.044; cu.extrude = 0.0002
    t = bpy.data.objects.new(f"Num{n}", cu); bpy.context.collection.objects.link(t); t.parent = o
    t.location = (0, -EH*0.22, ET/2 + 0.0004)
    t.data.materials.append(oro if n == 100 else tinta)
    return o

def cuadricula():
    objs = {}
    for n in range(1, 101):
        i, j = (n - 1) % 10, (n - 1) // 10
        o = sobre(n)
        o.location = ((i - 4.5) * GX + rnd.uniform(-0.006, 0.006), (4.5 - j) * GY + rnd.uniform(-0.006, 0.006), ET/2)
        o.rotation_euler = (0, 0, math.radians(rnd.uniform(-2.5, 2.5)))
        objs[n] = o
    return objs

hdr = B.asset(A.assets, "hdri")
B.world_hdri(sc, hdr, strength=0.08 if hdr else 0.15)

if A.toma == "sobres":
    sc.frame_start, sc.frame_end = 1, 150
    S = cuadricula()
    B.area_light("Key", (-1.6, -0.9, 1.1), (0, 0, 0), 110, 0.9, k=4100)
    B.area_light("Fill", (1.8, -0.6, 1.0), (0, 0, 0), 14, 1.6, k=7800)
    B.area_light("Rim", (0.6, 2.2, 0.7), (0, 0, 0), 90, 1.0, k=3000)
    foco = S[56]
    cam = B.camera((0.55, -1.45, 0.62), (0.12, 0.05, 0), lens=85, fstop=1.4, focus=foco)
    B.key(cam, 1, location=(0.70, -1.60, 0.66)); B.key(cam, 150, location=(0.28, -1.20, 0.50))
    tgt = bpy.data.objects.new("T", None); bpy.context.collection.objects.link(tgt)
    B.key(tgt, 1, location=(0.18, 0.08, 0)); B.key(tgt, 150, location=(0.05, 0.02, 0))
    c = cam.constraints.new("TRACK_TO"); c.target = tgt; c.track_axis = "TRACK_NEGATIVE_Z"; c.up_axis = "UP_Y"
    B.ease_all(cam, "BEZIER", "EASE_IN_OUT"); B.ease_all(tgt, "BEZIER", "EASE_IN_OUT")

elif A.toma == "ola":
    sc.frame_start, sc.frame_end = 1, 120
    S = cuadricula()
    B.area_light("Key", (-1.8, -0.4, 1.0), (0, 0, 0), 120, 1.0, k=4100)
    B.area_light("Fill", (1.6, -1.6, 0.8), (0, 0, 0), 14, 1.6, k=7800)
    B.area_light("Rim", (0.2, 2.0, 0.6), (0, 0, 0), 110, 1.2, k=3000)
    for n, o in S.items():
        f0 = 4 + (n - 1) * 0.95; z0 = o.location.z; r0 = o.rotation_euler.copy()
        B.key(o, f0, location=o.location.copy(), rotation_euler=r0)
        o.location.z = z0 + 0.075; o.rotation_euler = (math.radians(-28), r0.y, r0.z + math.radians(8))
        o.keyframe_insert("location", frame=f0 + 6); o.keyframe_insert("rotation_euler", frame=f0 + 6)
        o.location.z = z0; o.rotation_euler = r0
        o.keyframe_insert("location", frame=f0 + 14); o.keyframe_insert("rotation_euler", frame=f0 + 14)
        B.ease_all(o, "BEZIER", "AUTO")
    cam = B.camera((-1.25, -1.35, 0.55), (0.0, 0.1, 0.02), lens=50, fstop=2.8, focus=1.75)
    B.key(cam, 1, location=(-1.30, -1.40, 0.55)); B.key(cam, 120, location=(-0.85, -1.62, 0.50))
    tgt = bpy.data.objects.new("T", None); bpy.context.collection.objects.link(tgt)
    B.key(tgt, 1, location=(-0.25, 0.15, 0.02)); B.key(tgt, 120, location=(0.25, 0.0, 0.02))
    c = cam.constraints.new("TRACK_TO"); c.target = tgt; c.track_axis = "TRACK_NEGATIVE_Z"; c.up_axis = "UP_Y"
    B.ease_all(cam, "BEZIER", "EASE_IN_OUT"); B.ease_all(tgt, "BEZIER", "EASE_IN_OUT")

elif A.toma == "parejas":
    sc.frame_start, sc.frame_end = 1, 180
    B.area_light("Key", (-0.9, -0.6, 0.8), (0, 0, 0), 45, 0.6, k=4100)
    B.area_light("Fill", (0.9, -0.5, 0.7), (0, 0, 0), 6, 1.0, k=7800)
    B.area_light("Rim", (0.0, 1.0, 0.45), (0, 0, 0), 40, 0.8, k=3000)
    PARES = 6
    for k in range(PARES):
        izq, der = sobre(k + 1), sobre(100 - k)
        f0 = 8 + k * 26; z = ET/2 + k * (ET + 0.0012)
        rz = math.radians(rnd.uniform(-3, 3))
        for o, side in ((izq, -1), (der, 1)):
            o.location = (side * 0.62, 0.02 * side, z + 0.03); o.rotation_euler = (0, 0, rz + side * math.radians(14))
            o.keyframe_insert("location", frame=1); o.keyframe_insert("rotation_euler", frame=1)
            o.keyframe_insert("location", frame=f0); o.keyframe_insert("rotation_euler", frame=f0)
            o.location = (side * (EW/2 + 0.004), 0, z); o.rotation_euler = (0, 0, rz)
            o.keyframe_insert("location", frame=f0 + 12); o.keyframe_insert("rotation_euler", frame=f0 + 12)
            B.ease_all(o, "BEZIER", "EASE_OUT")
    cam = B.camera((0.03, -0.36, 0.78), (0, 0, 0.01), lens=40, fstop=2.8, focus=0.86)
    B.key(cam, 1, location=(0.05, -0.40, 0.84)); B.key(cam, 180, location=(0.0, -0.30, 0.66))
    tgt = bpy.data.objects.new("T", None); bpy.context.collection.objects.link(tgt); tgt.location = (0, 0.0, 0.01)
    c = cam.constraints.new("TRACK_TO"); c.target = tgt; c.track_axis = "TRACK_NEGATIVE_Z"; c.up_axis = "UP_Y"
    B.ease_all(cam, "BEZIER", "EASE_IN_OUT")
else:
    sys.exit("toma: sobres | ola | parejas")

B.render(sc, A.out or f"/tmp/csf75_{A.toma}", A.frames)
