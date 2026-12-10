#!/usr/bin/env python3
"""Escena 3D genérica y reutilizable: torres de monedas = gráfico de barras en 3D (cobre; las marcadas, en oro).

Se configura desde el spec del Reel (no hace falta un script por Reel):
  "escenas3d": {"script": "generator/escenas3d/comun_torres.py", "tomas": {"torres": 150},
                "torres": {"valores": [34000, 54000], "etiquetas": ["1,8 %", "0,2 %"], "oro": [1],
                           "max_monedas": 60, "orden": "crecen"}, ...}
  - valores: alturas relativas (se escala la mayor a max_monedas). etiquetas: texto 3D delante de cada torre (corto).
  - oro: índices de las torres doradas (la cifra clave). orden: "crecen" (de izquierda a derecha) | "juntas".
  - superficie (opcional): clave de la textura de Poly Haven del spec ("tex_madera" por defecto; p. ej. "tex_pizarra"
    con "polyhaven": {"tex_pizarra": [...]}) para no repetir la madera (variedad visual). escala_superficie: 5.0.
Tomas:
  torres (≈150 f): las torres crecen moneda a moneda y la cámara hace un travelling lateral con profundidad de campo.
  caida  (≈120 f): plano macro de una moneda de oro que cae sobre la torre más alta (para ganchos).
El slug sale de la variable de entorno SLUG (la pone render-3d.yml) o de --spec <ruta>.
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
CFG = json.loads(pathlib.Path(spec_path).read_text(encoding="utf-8"))["escenas3d"]["torres"]
A = B.args()
sc = B.reset(30)
B.render_setup(sc, A.res, A.samples, look="AgX - Punchy", exposure=-0.5)
FONT = "/usr/share/fonts/opentype/inter/Inter-Bold.otf"
R, T = 0.0105, 0.0019
VAL = [float(v) for v in CFG["valores"]]; ETQ = CFG.get("etiquetas", [""] * len(VAL)); ORO = set(CFG.get("oro", []))
NMAX = int(CFG.get("max_monedas", 60)); N = len(VAL)
SEP = 0.045 if N > 6 else (0.06 if N > 3 else 0.075)
rnd = random.Random(sum(int(v) for v in VAL) % 9973)

bpy.ops.mesh.primitive_plane_add(size=4, location=(0, 0, 0)); mesa = bpy.context.object
SUP = CFG.get("superficie", "tex_madera")   # otra textura de Poly Haven (p. ej. "tex_pizarra") para variar el visual
tex = B.asset(A.assets, SUP)
if tex and (tex / "maps.json").exists():
    bpy.ops.object.mode_set(mode="EDIT"); bpy.ops.uv.smart_project(); bpy.ops.object.mode_set(mode="OBJECT")
    mesa.data.materials.append(B.mat_pbr_folder("Superficie", tex, scale=float(CFG.get("escala_superficie", 5.0))))
elif SUP == "tex_madera":
    mesa.data.materials.append(B.mat_wood_procedural("Madera"))
else:
    mesa.data.materials.append(B.mat_principled("Superficie", (0.05, 0.05, 0.055), rough=0.7, bump=(40, 0.15)))
cobre = B.mat_principled("Cobre", (0.93, 0.56, 0.38), rough=0.28, metal=1.0, bump=(900, 0.04))
oro = B.mat_principled("Oro", (0.95, 0.70, 0.22), rough=0.22, metal=1.0, bump=(900, 0.03))
letra = B.mat_principled("Letra", (0.78, 0.75, 0.70), rough=0.5)
mes = {}
def malla(mat):
    if mat.name not in mes:
        me = bpy.data.meshes.new("Moneda" + mat.name); bm = bmesh.new()
        bmesh.ops.create_cone(bm, cap_ends=True, segments=48, radius1=R, radius2=R, depth=T); bm.to_mesh(me); bm.free()
        for p in me.polygons: p.use_smooth = True
        me.materials.append(mat); mes[mat.name] = me
    return mes[mat.name]

def moneda(name, loc, mat):
    o = bpy.data.objects.new(name, malla(mat)); bpy.context.collection.objects.link(o)
    o.location = loc; o.rotation_euler = (0, 0, rnd.uniform(0, 6.28))
    bv = o.modifiers.new("b", "BEVEL"); bv.width = 0.00045; bv.segments = 2
    return o

def torres(anim=None):
    alt = [max(1, round(NMAX * v / max(VAL))) for v in VAL]
    x0 = -SEP * (N - 1) / 2
    for k, n in enumerate(alt):
        x = x0 + k * SEP; mat = oro if k in ORO else cobre
        for i in range(n):
            z = T / 2 + i * T * 1.02
            o = moneda(f"M{k}_{i}", (x + rnd.uniform(-0.0006, 0.0006), rnd.uniform(-0.0006, 0.0006), z), mat)
            if anim:
                a0, ln = anim
                f = (a0 + k * (ln / N) + i * ((ln / N) / n)) if CFG.get("orden", "crecen") == "crecen" else (a0 + i * (ln / n))
                o.hide_render = True; o.keyframe_insert("hide_render", frame=1)
                o.keyframe_insert("hide_render", frame=max(1, int(f) - 1))
                o.hide_render = False; o.keyframe_insert("hide_render", frame=int(f))
                o.location.z = z + 0.025; o.keyframe_insert("location", frame=int(f))
                o.location.z = z; o.keyframe_insert("location", frame=int(f) + 3)
        if k < len(ETQ) and ETQ[k]:
            cu = bpy.data.curves.new(f"L{k}", "FONT"); cu.body = ETQ[k]; cu.align_x = "CENTER"; cu.align_y = "CENTER"
            try: cu.font = bpy.data.fonts.load(FONT, check_existing=True)
            except Exception: pass
            cu.size = 0.012 if len(ETQ[k]) > 4 else 0.014; cu.extrude = 0.0003
            t = bpy.data.objects.new(f"Let{k}", cu); bpy.context.collection.objects.link(t)
            t.location = (x, -0.032, 0.0004); t.data.materials.append(oro if k in ORO else letra)
    return alt, x0

hdr = B.asset(A.assets, "hdri")
B.world_hdri(sc, hdr, strength=0.06 if hdr else 0.12)
B.area_light("Key", (-0.45, -0.35, 0.40), (0, 0, 0.04), 18, 0.35, k=4100)
B.area_light("Fill", (0.5, -0.4, 0.25), (0, 0, 0.04), 3, 0.5, k=7800)
B.area_light("Rim", (0.15, 0.45, 0.25), (0, 0, 0.05), 22, 0.3, k=3000)
W = SEP * (N - 1) / 2

if A.toma == "torres":
    nf = 150; sc.frame_start, sc.frame_end = 1, nf
    alt, x0 = torres(anim=(6, nf * 0.75))
    hmax = max(alt) * T * 1.02
    tgt = bpy.data.objects.new("T", None); bpy.context.collection.objects.link(tgt)
    B.key(tgt, 1, location=(-W * 0.8, 0, hmax * 0.35)); B.key(tgt, nf, location=(W * 0.8, 0, hmax * 0.6))
    d = max(0.30, W * 2.2 + 0.18)
    cam = B.camera((-W - 0.08, -d, hmax * 0.7 + 0.03), (0, 0, hmax * 0.4), lens=50, fstop=2.8, focus=tgt)
    B.key(cam, 1, location=(-W - 0.10, -d - 0.02, hmax * 0.6 + 0.03)); B.key(cam, nf, location=(W + 0.06, -d + 0.03, hmax * 0.9 + 0.04))
    cc = cam.constraints.new("TRACK_TO"); cc.target = tgt; cc.track_axis = "TRACK_NEGATIVE_Z"; cc.up_axis = "UP_Y"
    B.ease_all(cam, "BEZIER", "EASE_IN_OUT"); B.ease_all(tgt, "BEZIER", "EASE_IN_OUT")
elif A.toma == "caida":
    nf = 120; sc.frame_start, sc.frame_end = 1, nf
    alt, x0 = torres()
    k = max(range(N), key=lambda j: alt[j]); xd = x0 + k * SEP; ztop = T / 2 + alt[k] * T * 1.02
    c = moneda("Cae", (xd, 0, ztop + 0.09), oro)
    B.key(c, 1, location=(xd + 0.004, 0.002, ztop + 0.09), rotation_euler=(math.radians(70), math.radians(10), 0))
    B.key(c, 30, location=(xd, 0, ztop + 0.002), rotation_euler=(math.radians(380), math.radians(-6), math.radians(40)))
    B.key(c, 36, location=(xd, 0, ztop + 0.0045), rotation_euler=(math.radians(363), math.radians(2), math.radians(44)))
    B.key(c, 42, location=(xd, 0, ztop), rotation_euler=(math.radians(360), 0, math.radians(46)))
    B.ease_all(c, "BEZIER", "AUTO")
    tgt = bpy.data.objects.new("T", None); bpy.context.collection.objects.link(tgt); tgt.location = (xd, 0, ztop - 0.004)
    cam = B.camera((xd + 0.10, -0.22, ztop + 0.03), (xd, 0, ztop), lens=85, fstop=2.8, focus=tgt)
    B.key(cam, 1, location=(xd + 0.11, -0.24, ztop + 0.035)); B.key(cam, nf, location=(xd + 0.07, -0.18, ztop + 0.02))
    cc = cam.constraints.new("TRACK_TO"); cc.target = tgt; cc.track_axis = "TRACK_NEGATIVE_Z"; cc.up_axis = "UP_Y"
    B.ease_all(cam, "BEZIER", "EASE_IN_OUT")
else:
    sys.exit("toma: torres | caida")

B.render(sc, A.out or f"/tmp/torres_{A.toma}", A.frames)
