#!/usr/bin/env python3
"""Escenas 3D genéricas de objetos (una por toma), para que cada Reel tenga un visual distinto:

  candado    (150 f) candado dorado sobre piedra oscura que se abre (el arco sube y gira); órbita lenta de cámara.
  nomina     (150 f) una nómina en papel sobre mármol: filas de texto (barras) y una fila que se marca en dorado;
                     la cámara la recorre de arriba abajo. Config opcional "nomina": {"filas": 9, "marca": [6]}.
  calendario (150 f) 12 hojas de calendario de pie (una por mes); junio y diciembre son dobles y doradas;
                     fondo de estudio pizarra. Config opcional "calendario": {"dobles": [5, 11]}.
Spec: "escenas3d": {"script": "generator/escenas3d/comun_objetos.py", "tomas": {"candado": 150}, ...}
Superficies distintas en cada una (piedra, mármol, pizarra) para no repetir la madera de las monedas y los sobres.
"""
import sys, os, json, pathlib, math, random
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))
spec_path = None
if "--spec" in sys.argv:
    i = sys.argv.index("--spec"); spec_path = sys.argv[i + 1]; del sys.argv[i:i + 2]
import bpy, bmesh
import blender3d as B

ROOT = pathlib.Path(__file__).resolve().parent.parent.parent
spec_path = spec_path or ROOT / "generator" / "specs" / f"{os.environ['SLUG']}.json"
E3D = json.loads(pathlib.Path(spec_path).read_text(encoding="utf-8"))["escenas3d"]
A = B.args()
sc = B.reset(30)
FONT = "/usr/share/fonts/opentype/inter/Inter-Black.otf"
nf = 150; sc.frame_start, sc.frame_end = 1, nf
oro = B.mat_principled("Oro", (0.95, 0.70, 0.22), rough=0.2, metal=1.0, bump=(600, 0.02))
acero = B.mat_principled("Acero", (0.62, 0.62, 0.64), rough=0.25, metal=1.0)
hdr = B.asset(A.assets, "hdri")

def suelo(tex_name, fallback_rgb, scale=2.0, rough=0.5):
    bpy.ops.mesh.primitive_plane_add(size=6, location=(0, 0, 0)); s = bpy.context.object
    tex = B.asset(A.assets, tex_name)
    if tex and (tex / "maps.json").exists():
        bpy.ops.object.mode_set(mode="EDIT"); bpy.ops.uv.smart_project(); bpy.ops.object.mode_set(mode="OBJECT")
        s.data.materials.append(B.mat_pbr_folder("Suelo", tex, scale=scale))
    else:
        s.data.materials.append(B.mat_principled("Suelo", fallback_rgb, rough=rough, bump=(40, 0.15)))
    return s

def track(cam, tgt):
    c = cam.constraints.new("TRACK_TO"); c.target = tgt; c.track_axis = "TRACK_NEGATIVE_Z"; c.up_axis = "UP_Y"

if A.toma == "candado":
    B.render_setup(sc, A.res, A.samples, look="AgX - Punchy", exposure=-0.4)
    suelo("tex_piedra", (0.05, 0.05, 0.055), scale=3.0, rough=0.7)
    # cuerpo
    bpy.ops.mesh.primitive_cube_add(size=1, location=(0, 0, 0.05)); cuerpo = bpy.context.object
    cuerpo.scale = (0.11, 0.045, 0.09); bpy.ops.object.transform_apply(scale=True)
    bv = cuerpo.modifiers.new("b", "BEVEL"); bv.width = 0.012; bv.segments = 5
    cuerpo.data.materials.append(oro)
    for p in cuerpo.data.polygons: p.use_smooth = True
    # ojo de la cerradura
    bpy.ops.mesh.primitive_cylinder_add(radius=0.008, depth=0.003, location=(0, -0.0455, 0.055), rotation=(math.radians(90), 0, 0))
    bpy.context.object.data.materials.append(B.mat_principled("Negro", (0.01, 0.01, 0.01), rough=0.4))
    # arco (medio toro) con pivote en la pata izquierda
    bpy.ops.mesh.primitive_torus_add(major_radius=0.038, minor_radius=0.009, major_segments=48, minor_segments=16,
                                     location=(0, 0, 0.095), rotation=(math.radians(90), 0, 0))
    arco = bpy.context.object
    bm = bmesh.new(); bm.from_mesh(arco.data)
    bmesh.ops.delete(bm, geom=[v for v in bm.verts if v.co.y < -0.002], context="VERTS")   # deja la mitad superior
    bm.to_mesh(arco.data); bm.free()
    for p in arco.data.polygons: p.use_smooth = True
    for side in (-1, 1):
        bpy.ops.mesh.primitive_cylinder_add(radius=0.009, depth=0.03, location=(side * 0.038, 0, 0.082))
        pata = bpy.context.object; pata.data.materials.append(acero); bpy.context.view_layer.update(); pata.parent = arco
        pata.matrix_parent_inverse = arco.matrix_world.inverted()
    arco.data.materials.append(acero)
    piv = bpy.data.objects.new("Piv", None); bpy.context.collection.objects.link(piv); piv.location = (-0.038, 0, 0.095)
    bpy.context.view_layer.update(); arco.parent = piv; arco.matrix_parent_inverse = piv.matrix_world.inverted()
    B.key(piv, 1, location=(-0.038, 0, 0.095), rotation_euler=(0, 0, 0))
    B.key(piv, 70, location=(-0.038, 0, 0.095), rotation_euler=(0, 0, 0))
    B.key(piv, 88, location=(-0.038, 0, 0.125), rotation_euler=(0, 0, 0))
    B.key(piv, 110, location=(-0.038, 0, 0.125), rotation_euler=(0, 0, math.radians(-110)))
    B.ease_all(piv, "BEZIER", "EASE_IN_OUT")
    B.world_hdri(sc, hdr, strength=0.05 if hdr else 0.08)
    B.area_light("Key", (-0.5, -0.45, 0.45), (0, 0, 0.06), 30, 0.4, k=4300)
    B.area_light("Rim", (0.3, 0.5, 0.3), (0, 0, 0.08), 40, 0.3, k=3000)
    B.area_light("Fill", (0.5, -0.3, 0.2), (0, 0, 0.06), 4, 0.5, k=7500)
    tgt = bpy.data.objects.new("T", None); bpy.context.collection.objects.link(tgt); tgt.location = (0, 0, 0.07)
    tgt.location = (0, 0, 0.10)
    cam = B.camera((0.18, -0.62, 0.16), (0, 0, 0.10), lens=70, fstop=3.5, focus=tgt)
    B.key(cam, 1, location=(0.26, -0.60, 0.14)); B.key(cam, nf, location=(-0.16, -0.58, 0.20))
    track(cam, tgt); B.ease_all(cam, "BEZIER", "EASE_IN_OUT")

elif A.toma == "nomina":
    B.render_setup(sc, A.res, A.samples, look="AgX - Medium High Contrast", exposure=-0.2)
    suelo("tex_marmol", (0.55, 0.55, 0.56), scale=1.5, rough=0.25)
    cfg = E3D.get("nomina", {}); filas = int(cfg.get("filas", 9)); marca = set(cfg.get("marca", [6]))
    PW, PH = 0.21, 0.297
    bpy.ops.mesh.primitive_plane_add(size=1, location=(0, 0, 0.0008)); papel = bpy.context.object
    papel.scale = (PW, PH, 1); bpy.ops.object.transform_apply(scale=True)
    papel.data.materials.append(B.mat_principled("Papel", (0.86, 0.85, 0.82), rough=0.8, bump=(300, 0.03)))
    tinta = B.mat_principled("Tinta", (0.08, 0.08, 0.09), rough=0.6)
    rnd = random.Random(73)
    cu = bpy.data.curves.new("Tit", "FONT"); cu.body = "NÓMINA"; cu.size = 0.018; cu.align_x = "LEFT"
    try: cu.font = bpy.data.fonts.load(FONT, check_existing=True)
    except Exception: pass
    t = bpy.data.objects.new("Tit", cu); bpy.context.collection.objects.link(t); t.location = (-PW / 2 + 0.018, PH / 2 - 0.04, 0.0012)
    t.data.materials.append(tinta)
    for i in range(filas):
        y = PH / 2 - 0.075 - i * 0.022
        for x0, w in ((-PW / 2 + 0.018, rnd.uniform(0.06, 0.10)), (PW / 2 - 0.018 - 0.035, 0.035)):
            bpy.ops.mesh.primitive_plane_add(size=1, location=(x0 + w / 2, y, 0.0011)); b = bpy.context.object
            b.scale = (w, 0.006, 1); b.data.materials.append(tinta)
        if i in marca:
            bpy.ops.mesh.primitive_plane_add(size=1, location=(0, y, 0.0010)); mk = bpy.context.object
            mk.scale = (0.0001, 0.016, 1)
            mk.data.materials.append(B.mat_principled("Marca", (0.96, 0.72, 0.18), rough=0.5))
            B.key(mk, 1, scale=(0.0001, 0.016, 1)); B.key(mk, 60, scale=(0.0001, 0.016, 1)); B.key(mk, 85, scale=(PW - 0.02, 0.016, 1))
            B.ease_all(mk, "BEZIER", "EASE_OUT")
    B.world_hdri(sc, hdr, strength=0.06 if hdr else 0.08)
    B.area_light("Key", (-0.35, -0.25, 0.55), (0, 0, 0), 7, 0.5, k=4300)
    B.area_light("Rim", (0.3, 0.4, 0.3), (0, 0, 0), 5, 0.4, k=3200)
    tgt = bpy.data.objects.new("T", None); bpy.context.collection.objects.link(tgt)
    B.key(tgt, 1, location=(0, PH * 0.3, 0)); B.key(tgt, nf, location=(0, -PH * 0.15, 0))
    cam = B.camera((0.10, -0.12, 0.42), (0, 0, 0), lens=60, fstop=3.2, focus=tgt)
    B.key(cam, 1, location=(0.12, 0.00, 0.40)); B.key(cam, nf, location=(0.05, -0.28, 0.34))
    track(cam, tgt); B.ease_all(cam, "BEZIER", "EASE_IN_OUT"); B.ease_all(tgt, "BEZIER", "EASE_IN_OUT")

elif A.toma == "calendario":
    B.render_setup(sc, A.res, A.samples, look="AgX - Punchy", exposure=-0.3)
    # estudio pizarra (suelo + fondo curvo)
    s = suelo("tex_pizarra", (0.07, 0.075, 0.08), scale=2.0, rough=0.6)
    bpy.ops.mesh.primitive_plane_add(size=6, location=(0, 1.2, 1.5), rotation=(math.radians(90), 0, 0))
    bpy.context.object.data.materials.append(B.mat_principled("Fondo", (0.05, 0.055, 0.06), rough=0.8))
    cfg = E3D.get("calendario", {}); dobles = set(cfg.get("dobles", [5, 11]))
    MES = ["ENE", "FEB", "MAR", "ABR", "MAY", "JUN", "JUL", "AGO", "SEP", "OCT", "NOV", "DIC"]
    papel = B.mat_principled("Hoja", (0.82, 0.81, 0.78), rough=0.7)
    tinta = B.mat_principled("Tinta", (0.06, 0.06, 0.07), rough=0.6)
    SEPX = 0.075
    for k in range(12):
        x = -SEPX * 5.5 + k * SEPX
        n = 2 if k in dobles else 1
        for j in range(n):
            bpy.ops.mesh.primitive_cube_add(size=1, location=(x + j * 0.008, -j * 0.012, 0.045)); h = bpy.context.object
            h.scale = (0.064, 0.005, 0.09); bpy.ops.object.transform_apply(scale=True)
            bv = h.modifiers.new("b", "BEVEL"); bv.width = 0.002; bv.segments = 2
            h.data.materials.append(oro if k in dobles else papel)
            z0 = h.location.z; f0 = 4 + k * 7 + j * 4
            h.location.z = z0 + 0.12; h.rotation_euler = (math.radians(-25), 0, 0)
            h.keyframe_insert("location", frame=1); h.keyframe_insert("rotation_euler", frame=1)
            h.keyframe_insert("location", frame=f0); h.keyframe_insert("rotation_euler", frame=f0)
            h.location.z = z0; h.rotation_euler = (0, 0, 0)
            h.keyframe_insert("location", frame=f0 + 10); h.keyframe_insert("rotation_euler", frame=f0 + 10)
            B.ease_all(h, "BEZIER", "EASE_OUT")
        cu = bpy.data.curves.new(f"M{k}", "FONT"); cu.body = MES[k]; cu.size = 0.02; cu.align_x = "CENTER"; cu.extrude = 0.0006
        try: cu.font = bpy.data.fonts.load(FONT, check_existing=True)
        except Exception: pass
        t = bpy.data.objects.new(f"T{k}", cu); bpy.context.collection.objects.link(t)
        t.location = (x, -0.0045 - (0.012 if k in dobles else 0), 0.06); t.rotation_euler = (math.radians(90), 0, 0)
        t.data.materials.append(tinta)
        t.hide_render = True; t.keyframe_insert("hide_render", frame=1); t.keyframe_insert("hide_render", frame=4 + k * 7 + 9)
        t.hide_render = False; t.keyframe_insert("hide_render", frame=4 + k * 7 + 10)
    B.world_hdri(sc, hdr, strength=0.08 if hdr else 0.12)
    B.area_light("Key", (-0.6, -0.6, 0.6), (0, 0, 0.05), 45, 0.6, k=4500)
    B.area_light("Rim", (0.4, 0.6, 0.4), (0, 0, 0.05), 35, 0.5, k=3200)
    tgt = bpy.data.objects.new("T", None); bpy.context.collection.objects.link(tgt)
    B.key(tgt, 1, location=(-0.25, 0, 0.04)); B.key(tgt, nf, location=(0.25, 0, 0.05))
    cam = B.camera((-0.30, -0.55, 0.12), (0, 0, 0.05), lens=50, fstop=2.8, focus=tgt)
    B.key(cam, 1, location=(-0.42, -0.52, 0.11)); B.key(cam, nf, location=(0.34, -0.50, 0.15))
    track(cam, tgt); B.ease_all(cam, "BEZIER", "EASE_IN_OUT"); B.ease_all(tgt, "BEZIER", "EASE_IN_OUT")
else:
    sys.exit("toma: candado | nomina | calendario")

B.render(sc, A.out or f"/tmp/obj_{A.toma}", A.frames)
