#!/usr/bin/env python3
"""Escena 3D genérica: curvas de crecimiento que se dibujan (tubos luminosos) sobre un suelo negro brillante con rejilla.

Spec: "escenas3d": {"script": "generator/escenas3d/comun_curva.py", "tomas": {"curva": 150},
        "curva": {"series": [[...], [...]], "colores": ["oro", "gris"], "etiquetas": ["0,2 %", "1,8 %"]}}
  - series: valores (misma longitud o no); se normalizan a la serie mayor. La primera se dibuja delante.
  - colores: "oro" | "gris" | "blanco" | "rojo".  etiquetas: texto 3D al final de cada curva.
Toma "curva": las curvas se dibujan de izquierda a derecha con una cámara que las acompaña (travelling + ligero giro).
Estética distinta de la madera/monedas: estudio oscuro, reflejos y emisión (blender-lighting-lookdev, blender-pbr-materials).
"""
import sys, os, json, pathlib, math
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))
spec_path = None
if "--spec" in sys.argv:
    i = sys.argv.index("--spec"); spec_path = sys.argv[i + 1]; del sys.argv[i:i + 2]
import bpy
import blender3d as B

ROOT = pathlib.Path(__file__).resolve().parent.parent.parent
spec_path = spec_path or ROOT / "generator" / "specs" / f"{os.environ['SLUG']}.json"
CFG = json.loads(pathlib.Path(spec_path).read_text(encoding="utf-8"))["escenas3d"]["curva"]
A = B.args()
sc = B.reset(30)
B.render_setup(sc, A.res, A.samples, look="AgX - Medium High Contrast", exposure=-0.3)
FONT = "/usr/share/fonts/opentype/inter/Inter-Bold.otf"
COL = {"oro": (0.96, 0.62, 0.10), "gris": (0.55, 0.55, 0.53), "blanco": (0.92, 0.92, 0.90), "rojo": (0.85, 0.22, 0.18)}
SER = [[float(v) for v in s] for s in CFG["series"]]
VMAX = max(max(s) for s in SER); VMIN = min(min(s) for s in SER)
LX, LZ = 1.6, 0.9                       # largo y alto del gráfico (m)

# suelo negro brillante + rejilla emisiva tenue
bpy.ops.mesh.primitive_plane_add(size=12, location=(0, 0, 0)); suelo = bpy.context.object
m = bpy.data.materials.new("Suelo"); m.use_nodes = True; nt = m.node_tree; bs = nt.nodes["Principled BSDF"]
bs.inputs["Base Color"].default_value = (0.012, 0.012, 0.014, 1); bs.inputs["Roughness"].default_value = 0.3
tc = nt.nodes.new("ShaderNodeTexCoord"); br = nt.nodes.new("ShaderNodeTexBrick")
br.inputs["Scale"].default_value = 30; br.inputs["Mortar Size"].default_value = 0.01
br.inputs["Color1"].default_value = (0.012, 0.012, 0.014, 1); br.inputs["Color2"].default_value = (0.012, 0.012, 0.014, 1)
br.inputs["Mortar"].default_value = (0.09, 0.08, 0.06, 1); br.offset = 0.0
nt.links.new(tc.outputs["Generated"], br.inputs["Vector"]); nt.links.new(br.outputs["Color"], bs.inputs["Base Color"])
suelo.data.materials.append(m)

def mat_emit(name, rgb, strength):
    mm = bpy.data.materials.new(name); mm.use_nodes = True; n = mm.node_tree; b = n.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = (*rgb, 1); b.inputs["Metallic"].default_value = 0.6; b.inputs["Roughness"].default_value = 0.25
    b.inputs["Emission Color"].default_value = (*rgb, 1); b.inputs["Emission Strength"].default_value = strength
    return mm

nf = int(CFG.get("frames", 150)); sc.frame_start, sc.frame_end = 1, nf
for k, s in enumerate(SER):
    cu = bpy.data.curves.new(f"C{k}", "CURVE"); cu.dimensions = "3D"; cu.bevel_depth = 0.012 if k == 0 else 0.008
    cu.bevel_resolution = 6; cu.use_fill_caps = True
    sp = cu.splines.new("BEZIER"); sp.bezier_points.add(len(s) - 1)
    y = -0.12 * k
    for i, v in enumerate(s):
        p = sp.bezier_points[i]
        p.co = (-LX / 2 + LX * i / (len(s) - 1), y, 0.03 + LZ * (v - 0) / VMAX)
        p.handle_left_type = p.handle_right_type = "AUTO"
    ob = bpy.data.objects.new(f"Curva{k}", cu); bpy.context.collection.objects.link(ob)
    colname = (CFG.get("colores") or ["oro", "gris", "blanco"])[k]
    ob.data.materials.append(mat_emit(f"M{k}", COL.get(colname, COL["gris"]), 1.1 if k == 0 else 0.35))
    cu.bevel_factor_end = 0.0; cu.keyframe_insert("bevel_factor_end", frame=6)
    cu.bevel_factor_end = 1.0; cu.keyframe_insert("bevel_factor_end", frame=int(nf * 0.8))
    et = (CFG.get("etiquetas") or [""] * len(SER))[k]
    if et:
        t = bpy.data.curves.new(f"E{k}", "FONT"); t.body = et; t.size = 0.08; t.extrude = 0.004
        try: t.font = bpy.data.fonts.load(FONT, check_existing=True)
        except Exception: pass
        to = bpy.data.objects.new(f"Et{k}", t); bpy.context.collection.objects.link(to)
        to.location = (LX / 2 + 0.06, y, 0.03 + LZ * s[-1] / VMAX - 0.03); to.rotation_euler = (math.radians(90), 0, 0)
        to.data.materials.append(mat_emit(f"ME{k}", COL.get(colname, COL["gris"]), 0.9 if k == 0 else 0.3))
        to.hide_render = True; to.keyframe_insert("hide_render", frame=1); to.keyframe_insert("hide_render", frame=int(nf * 0.8) - 1)
        to.hide_render = False; to.keyframe_insert("hide_render", frame=int(nf * 0.8))

hdr = B.asset(A.assets, "hdri")
B.world_hdri(sc, hdr, strength=0.03 if hdr else 0.05)
B.area_light("Key", (-1.6, 0.6, 1.6), (0, 0, 0.3), 70, 1.5, k=5200)
rim = B.area_light("Rim", (0.2, 2.4, 1.8), (0, 0, 0.3), 120, 1.2, k=3200)
key = None
for o in (rim,):
    try: o.visible_glossy = False          # que no salga como mancha en el suelo brillante
    except Exception: pass
tgt = bpy.data.objects.new("T", None); bpy.context.collection.objects.link(tgt)
B.key(tgt, 1, location=(-LX * 0.35, 0, LZ * 0.25)); B.key(tgt, nf, location=(LX * 0.38, 0, LZ * 0.55))
cam = B.camera((-1.1, -2.1, 0.55), (0, 0, 0.4), lens=40, fstop=2.0, focus=tgt)
B.key(cam, 1, location=(-1.2, -2.2, 0.45)); B.key(cam, nf, location=(0.25, -2.35, 0.8))
cc = cam.constraints.new("TRACK_TO"); cc.target = tgt; cc.track_axis = "TRACK_NEGATIVE_Z"; cc.up_axis = "UP_Y"
B.ease_all(cam, "BEZIER", "EASE_IN_OUT"); B.ease_all(tgt, "BEZIER", "EASE_IN_OUT")
B.render(sc, A.out or f"/tmp/curva_{A.toma}", A.frames)
