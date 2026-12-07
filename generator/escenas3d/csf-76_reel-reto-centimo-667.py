#!/usr/bin/env python3
"""Escenas 3D del Reel csf-76 (reto del céntimo: 1 céntimo el día 1, 2 el día 2... 667,95 € en un año).

Tomas (30 fps):
  moneda (150 f, 5 s)  gancho "día 365": una moneda cae a cámara lenta sobre la torre de diciembre; torres desenfocadas detrás.
  torres (180 f, 6 s)  12 torres de monedas (una por mes, altura proporcional a lo que se mete ese mes: 4,96 € en enero,
                       108,50 € en diciembre) que crecen de enero a diciembre; travelling lateral. Un gráfico de barras en 3D.
"""
import sys, pathlib, math, random
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))
import bpy, bmesh
import blender3d as B

A = B.args()
sc = B.reset(30)
B.render_setup(sc, A.res, A.samples, look="AgX - Punchy", exposure=-0.5)
FONT = "/usr/share/fonts/opentype/inter/Inter-Bold.otf"
R, T = 0.0105, 0.0019                 # moneda de 21 mm (algo mayor que un céntimo para que se lea en el móvil)
MES = [4.96, 12.74, 23.25, 31.65, 42.16, 49.95, 61.07, 70.68, 77.55, 89.59, 95.85, 108.5]   # € por mes (2027)
LET = "EFMAMJJASOND"
NMAX = 64                              # monedas de la torre más alta
SEP = 0.045
rnd = random.Random(76)

bpy.ops.mesh.primitive_plane_add(size=4, location=(0, 0, 0)); mesa = bpy.context.object
tex = B.asset(A.assets, "tex_madera")
if tex and (tex / "maps.json").exists():
    bpy.ops.object.mode_set(mode="EDIT"); bpy.ops.uv.smart_project(); bpy.ops.object.mode_set(mode="OBJECT")
    mesa.data.materials.append(B.mat_pbr_folder("Madera", tex, scale=5.0))
else:
    mesa.data.materials.append(B.mat_wood_procedural("Madera"))

cobre = B.mat_principled("Cobre", (0.93, 0.56, 0.38), rough=0.28, metal=1.0, bump=(900, 0.04))
oro = B.mat_principled("Oro", (0.95, 0.70, 0.22), rough=0.22, metal=1.0, bump=(900, 0.03))
letra = B.mat_principled("Letra", (0.75, 0.72, 0.66), rough=0.5)

# malla base de la moneda (compartida)
me = bpy.data.meshes.new("Moneda"); bm = bmesh.new()
bmesh.ops.create_cone(bm, cap_ends=True, segments=48, radius1=R, radius2=R, depth=T)
# canto estriado sutil: bisel
bm.to_mesh(me); bm.free()
for p in me.polygons: p.use_smooth = True

def moneda(name, loc, mat=cobre, rot=(0, 0, 0)):
    o = bpy.data.objects.new(name, me.copy() if mat is oro else me); bpy.context.collection.objects.link(o)
    if not o.data.materials: o.data.materials.append(mat)
    o.location = loc; o.rotation_euler = rot
    bv = o.modifiers.new("b", "BEVEL"); bv.width = 0.00045; bv.segments = 2
    return o

def torres(anim_start=None, anim_len=None):
    """Crea las 12 torres; si anim_*: aparecen moneda a moneda de enero a diciembre."""
    alturas = [max(1, round(NMAX * v / max(MES))) for v in MES]
    x0 = -SEP * 5.5
    for k, n in enumerate(alturas):
        x = x0 + k * SEP
        for i in range(n):
            z = T / 2 + i * T * 1.02
            o = moneda(f"M{k}_{i}", (x + rnd.uniform(-0.0006, 0.0006), rnd.uniform(-0.0006, 0.0006), z),
                       rot=(0, 0, rnd.uniform(0, 6.28)))
            if anim_start is not None:
                f = anim_start + k * (anim_len / 12) + i * ((anim_len / 12) / n)
                o.hide_render = True; o.keyframe_insert("hide_render", frame=1)
                o.hide_render = True; o.keyframe_insert("hide_render", frame=max(1, int(f) - 1))
                o.hide_render = False; o.keyframe_insert("hide_render", frame=int(f))
                o.location.z = z + 0.025; o.keyframe_insert("location", frame=int(f))
                o.location.z = z; o.keyframe_insert("location", frame=int(f) + 3)
        cu = bpy.data.curves.new(f"L{k}", "FONT"); cu.body = LET[k]; cu.align_x = "CENTER"; cu.align_y = "CENTER"
        try: cu.font = bpy.data.fonts.load(FONT, check_existing=True)
        except Exception: pass
        cu.size = 0.014; cu.extrude = 0.0003
        t = bpy.data.objects.new(f"Let{k}", cu); bpy.context.collection.objects.link(t)
        t.location = (x, -0.03, 0.0004); t.data.materials.append(letra)
    return alturas

hdr = B.asset(A.assets, "hdri")
B.world_hdri(sc, hdr, strength=0.06 if hdr else 0.12)
B.area_light("Key", (-0.45, -0.35, 0.40), (0, 0, 0.04), 18, 0.35, k=4100)
B.area_light("Fill", (0.5, -0.4, 0.25), (0, 0, 0.04), 3, 0.5, k=7800)
B.area_light("Rim", (0.15, 0.45, 0.25), (0, 0, 0.05), 22, 0.3, k=3000)

if A.toma == "moneda":
    sc.frame_start, sc.frame_end = 1, 150
    alt = torres()
    xd = -SEP * 5.5 + 11 * SEP; ztop = T / 2 + alt[11] * T * 1.02
    c = moneda("Cae", (xd, 0, ztop + 0.09), mat=oro, rot=(math.radians(70), 0, 0))
    B.key(c, 1, location=(xd + 0.004, 0.002, ztop + 0.09), rotation_euler=(math.radians(70), math.radians(10), 0))
    B.key(c, 36, location=(xd, 0, ztop + 0.002), rotation_euler=(math.radians(380), math.radians(-6), math.radians(40)))
    B.key(c, 42, location=(xd, 0, ztop + 0.0045), rotation_euler=(math.radians(363), math.radians(2), math.radians(44)))
    B.key(c, 48, location=(xd, 0, ztop), rotation_euler=(math.radians(360), 0, math.radians(46)))
    B.ease_all(c, "BEZIER", "AUTO")
    tgt = bpy.data.objects.new("T", None); bpy.context.collection.objects.link(tgt); tgt.location = (xd, 0, ztop - 0.01)
    cam = B.camera((xd + 0.10, -0.20, ztop + 0.03), (xd, 0, ztop), lens=100, fstop=2.0, focus=tgt)
    B.key(cam, 1, location=(xd + 0.11, -0.22, ztop + 0.035)); B.key(cam, 150, location=(xd + 0.07, -0.16, ztop + 0.02))
    cc = cam.constraints.new("TRACK_TO"); cc.target = tgt; cc.track_axis = "TRACK_NEGATIVE_Z"; cc.up_axis = "UP_Y"
    B.ease_all(cam, "BEZIER", "EASE_IN_OUT")
elif A.toma == "torres":
    sc.frame_start, sc.frame_end = 1, 180
    torres(anim_start=6, anim_len=150)
    tgt = bpy.data.objects.new("T", None); bpy.context.collection.objects.link(tgt)
    B.key(tgt, 1, location=(-SEP * 4.5, 0, 0.03)); B.key(tgt, 180, location=(SEP * 4.5, 0, 0.07))
    cam = B.camera((-0.20, -0.42, 0.10), (0, 0, 0.04), lens=50, fstop=2.8, focus=tgt)
    B.key(cam, 1, location=(-0.22, -0.44, 0.09)); B.key(cam, 180, location=(0.16, -0.40, 0.14))
    cc = cam.constraints.new("TRACK_TO"); cc.target = tgt; cc.track_axis = "TRACK_NEGATIVE_Z"; cc.up_axis = "UP_Y"
    B.ease_all(cam, "BEZIER", "EASE_IN_OUT"); B.ease_all(tgt, "BEZIER", "EASE_IN_OUT")
else:
    sys.exit("toma: moneda | torres")

B.render(sc, A.out or f"/tmp/csf76_{A.toma}", A.frames)
