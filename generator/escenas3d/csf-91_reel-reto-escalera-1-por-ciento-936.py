#!/usr/bin/env python3
"""Escenas 3D del Reel csf-91 (reto de la escalera del 1 %): 12 tarros de cristal, uno por mes, cada uno con más
monedas que el anterior (1 % en enero … 12 % en diciembre), sobre una superficie de tela oscura (superficie nueva).

Las monedas son ESTILIZADAS (discos dorados y cobrizos lisos): no imitan el diseño de ninguna moneda real.

Tomas (30 fps):
  tarros (150 f, 5 s)  gancho: travelling lateral de enero a diciembre; el nivel de monedas sube como una escalera;
                       el último tarro, en primer plano y con su etiqueta "12 %" en dorado.
  caida  (120 f, 4 s)  primer plano del tarro de diciembre: caen monedas dentro, una detrás de otra.

python generator/escenas3d/csf-91_reel-reto-escalera-1-por-ciento-936.py --toma tarros --out /tmp/x --res 360 640 --samples 8 --frames 1,75,150
"""
import sys, pathlib, math, random
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))
import bpy, bmesh
import blender3d as B

A = B.args()
sc = B.reset(30)
B.render_setup(sc, A.res, A.samples, look="AgX - Punchy", exposure=-0.3)
sc.cycles.transparent_max_bounces = 64; sc.cycles.max_bounces = 64
FONT = "/usr/share/fonts/opentype/inter/Inter-Black.otf"
R_IN, H_JAR = 0.036, 0.12       # tarro de 7,2 cm de diámetro interior y 12 cm de alto
CR, CT = 0.0125, 0.0022         # moneda de 2,5 cm de diámetro y 2,2 mm de grosor
GAP = 0.105                     # separación entre tarros
rnd = random.Random(91)

# --- superficie: tela/cuero oscuro (nueva: no repite madera, mármol, piedra, pizarra ni hormigón) ---
bpy.ops.mesh.primitive_plane_add(size=8, location=(0, 0, 0)); suelo = bpy.context.object
tex = B.asset(A.assets, "tex_tela")
if tex and (tex / "maps.json").exists():
    bpy.ops.object.mode_set(mode="EDIT"); bpy.ops.uv.smart_project(); bpy.ops.object.mode_set(mode="OBJECT")
    suelo.data.materials.append(B.mat_pbr_folder("Tela", tex, scale=6.0))
else:
    suelo.data.materials.append(B.mat_principled("Tela", (0.025, 0.018, 0.014), rough=0.8, bump=(220, 0.2)))

# fondo: pared curva oscura lejos (para que el cristal tenga algo que refractar)
bpy.ops.mesh.primitive_plane_add(size=8, location=(0, 1.2, 1.0), rotation=(math.radians(90), 0, 0))
bpy.context.object.data.materials.append(B.mat_principled("Pared", (0.06, 0.055, 0.05), rough=0.9))

# --- materiales ---
def mat_cristal():
    """Cristal fino: transparente + reflejo con Fresnel (sin refracción oscura, para que se vean las monedas)."""
    m = bpy.data.materials.new("Cristal"); m.use_nodes = True; nt = m.node_tree
    for n in list(nt.nodes):
        if n.type != "OUTPUT_MATERIAL": nt.nodes.remove(n)
    out = [n for n in nt.nodes if n.type == "OUTPUT_MATERIAL"][0]
    tr = nt.nodes.new("ShaderNodeBsdfTransparent"); tr.inputs["Color"].default_value = (0.93, 0.97, 0.96, 1)
    gl = nt.nodes.new("ShaderNodeBsdfGlossy"); gl.inputs["Roughness"].default_value = 0.04
    fr = nt.nodes.new("ShaderNodeFresnel"); fr.inputs["IOR"].default_value = 1.5
    mx = nt.nodes.new("ShaderNodeMixShader")
    # por detrás (cara interior) el Fresnel da reflexión total y el tarro sale negro: ahí, solo transparente
    geo = nt.nodes.new("ShaderNodeNewGeometry"); inv = nt.nodes.new("ShaderNodeMath"); inv.operation = "SUBTRACT"
    inv.inputs[0].default_value = 1.0; nt.links.new(geo.outputs["Backfacing"], inv.inputs[1])
    mul = nt.nodes.new("ShaderNodeMath"); mul.operation = "MULTIPLY"
    nt.links.new(fr.outputs["Fac"], mul.inputs[0]); nt.links.new(inv.outputs[0], mul.inputs[1])
    nt.links.new(mul.outputs[0], mx.inputs["Fac"]); nt.links.new(tr.outputs[0], mx.inputs[1])
    nt.links.new(gl.outputs[0], mx.inputs[2]); nt.links.new(mx.outputs[0], out.inputs["Surface"])
    return m
cristal = mat_cristal()
oro = B.mat_principled("Oro", (0.95, 0.70, 0.22), rough=0.22, metal=1.0, bump=(500, 0.01))
cobre = B.mat_principled("Cobre", (0.80, 0.42, 0.24), rough=0.28, metal=1.0, bump=(500, 0.01))
tapa_m = B.mat_principled("Tapa", (0.05, 0.05, 0.05), rough=0.35, metal=1.0)
tinta = B.mat_principled("Tinta", (0.80, 0.80, 0.78), rough=0.6)

FNT = None
try: FNT = bpy.data.fonts.load(FONT, check_existing=True)
except Exception: pass

def texto(nombre, body, size, loc, mat, rot=(math.radians(90), 0, 0)):
    cu = bpy.data.curves.new(nombre, "FONT"); cu.body = body; cu.align_x = "CENTER"; cu.align_y = "CENTER"
    if FNT: cu.font = FNT
    cu.size = size; cu.extrude = 0.0006
    t = bpy.data.objects.new(nombre, cu); bpy.context.collection.objects.link(t)
    t.location = loc; t.rotation_euler = rot; t.data.materials.append(mat); return t

# malla de moneda compartida (instancias ligeras)
bpy.ops.mesh.primitive_cylinder_add(radius=CR, depth=CT, vertices=40, location=(0, 0, -5))
_c = bpy.context.object; bv = _c.modifiers.new("b", "BEVEL"); bv.width = 0.0005; bv.segments = 2
bpy.ops.object.modifier_apply(modifier="b")
for p in _c.data.polygons: p.use_smooth = True
MESH_ORO = _c.data; MESH_ORO.materials.append(oro)
MESH_COBRE = MESH_ORO.copy(); MESH_COBRE.materials.clear(); MESH_COBRE.materials.append(cobre)
bpy.data.objects.remove(_c)

def moneda(loc, rot, dorada=True):
    o = bpy.data.objects.new("Moneda", MESH_ORO if dorada else MESH_COBRE)
    bpy.context.collection.objects.link(o); o.location = loc; o.rotation_euler = rot; return o

def tarro(x, y, n_capas, etiqueta, dorado=False):
    # vaso de cristal (cilindro abierto con grosor) + tapa negra apoyada al lado
    bpy.ops.mesh.primitive_cylinder_add(radius=R_IN + 0.003, depth=H_JAR, vertices=64, location=(x, y, H_JAR / 2))
    v = bpy.context.object
    bm = bmesh.new(); bm.from_mesh(v.data)
    top = [f for f in bm.faces if f.normal.z > 0.9]; bmesh.ops.delete(bm, geom=top, context="FACES")
    bm.to_mesh(v.data); bm.free()
    so = v.modifiers.new("s", "SOLIDIFY"); so.thickness = 0.003; so.offset = -1
    v.data.materials.append(cristal)
    for p in v.data.polygons: p.use_smooth = True
    # monedas en capas desordenadas (4 por capa)
    for c in range(n_capas):
        z = 0.004 + c * (CT * 1.05) + CT / 2
        for k in range(4):
            a = k * math.pi / 2 + c * 0.7 + rnd.uniform(-0.3, 0.3)
            rr = rnd.uniform(0.010, 0.019)
            moneda((x + rr * math.cos(a), y + rr * math.sin(a), z),
                   (math.radians(rnd.uniform(-8, 8)), math.radians(rnd.uniform(-8, 8)), 0),
                   dorada=(rnd.random() < (0.75 if dorado else 0.45)))
    # etiqueta en el suelo, delante
    texto(f"Et{etiqueta}", etiqueta, 0.028, (x, y - R_IN - 0.035, 0.016), oro if dorado else tinta,
          rot=(math.radians(70), 0, 0))
    return v

hdr = B.asset(A.assets, "hdri")
B.world_hdri(sc, hdr, strength=0.10 if hdr else 0.18)

if A.toma == "tarros":
    sc.frame_start, sc.frame_end = 1, 150
    xs = [(i - 5.5) * GAP for i in range(12)]
    for i, x in enumerate(xs):
        y = 0.02 * math.sin(i * 0.9)   # fila con un ligero zigzag
        tarro(x, y, 3 * (i + 1), f"{i + 1} %", dorado=(i == 11))
    B.area_light("Key", (-0.6, -0.9, 0.8), (0, 0, 0.05), 140, 1.2, k=3800)
    B.area_light("Fill", (1.0, -0.7, 0.5), (0, 0, 0.05), 25, 1.4, k=7000)
    B.area_light("Rim", (0.0, 0.9, 0.6), (0, 0, 0.06), 120, 2.0, k=3200)
    cam = B.camera((xs[0] - 0.05, -0.42, 0.16), (xs[0], 0, 0.05), lens=50, fstop=2.8, focus=0.45)
    tgt = bpy.data.objects.new("T", None); bpy.context.collection.objects.link(tgt)
    B.key(tgt, 1, location=(xs[1], 0, 0.04)); B.key(tgt, 150, location=(xs[11], 0, 0.07))
    B.key(cam, 1, location=(xs[0] - 0.12, -0.46, 0.15)); B.key(cam, 150, location=(xs[11] - 0.14, -0.36, 0.17))
    c = cam.constraints.new("TRACK_TO"); c.target = tgt; c.track_axis = "TRACK_NEGATIVE_Z"; c.up_axis = "UP_Y"
    cam.data.dof.focus_object = tgt
    B.ease_all(cam, "BEZIER", "EASE_IN_OUT"); B.ease_all(tgt, "BEZIER", "EASE_IN_OUT")

elif A.toma == "caida":
    sc.frame_start, sc.frame_end = 1, 120
    tarro(0, 0, 30, "12 %", dorado=True)
    tarro(-GAP * 1.1, 0.05, 27, "11 %"); tarro(GAP * 1.1, 0.06, 24, "10 %")
    ztop = 0.004 + 30 * CT * 1.05
    for i in range(5):
        f0 = 4 + i * 20; f1 = f0 + 16
        x1, y1 = rnd.uniform(-0.01, 0.01), rnd.uniform(-0.01, 0.01)
        m = moneda((x1, y1, 0.45), (0, 0, 0), dorada=(i % 2 == 0))
        B.key(m, 1, location=(x1 + 0.02, y1, 0.45), rotation_euler=(math.radians(80), 0, 0))
        B.key(m, f0, location=(x1 + 0.02, y1, 0.45), rotation_euler=(math.radians(80), 0, 0))
        B.key(m, f0 + 9, location=(x1 + 0.006, y1, 0.16), rotation_euler=(math.radians(200), math.radians(30), 0))
        B.key(m, f1, location=(x1, y1, ztop + i * CT * 1.05), rotation_euler=(math.radians(360), 0, math.radians(rnd.uniform(0, 90))))
        B.ease_all(m, "BEZIER", "EASE_IN")
    B.area_light("Key", (-0.5, -0.6, 0.8), (0, 0, 0.06), 90, 0.9, k=3800)
    B.area_light("Fill", (0.7, -0.6, 0.4), (0, 0, 0.06), 15, 1.0, k=7000)
    B.area_light("Rim", (0.1, 0.8, 0.5), (0, 0, 0.08), 90, 1.2, k=3200)
    cam = B.camera((0.03, -0.40, 0.20), (0, 0, 0.09), lens=55, fstop=3.2, focus=0.43)
    B.key(cam, 1, location=(0.05, -0.42, 0.19)); B.key(cam, 120, location=(-0.02, -0.36, 0.23))
    tgt = bpy.data.objects.new("T", None); bpy.context.collection.objects.link(tgt); tgt.location = (0, 0, 0.10)
    c = cam.constraints.new("TRACK_TO"); c.target = tgt; c.track_axis = "TRACK_NEGATIVE_Z"; c.up_axis = "UP_Y"
    B.ease_all(cam, "BEZIER", "EASE_IN_OUT")
else:
    sys.exit("toma: tarros | caida")

B.render(sc, A.out or f"/tmp/csf91_{A.toma}", A.frames)
