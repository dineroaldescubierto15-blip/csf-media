#!/usr/bin/env python3
"""Utilidades para escenas 3D de los Reels con Blender (bpy 5.3, Cycles en CPU, sin ventana).

Las escenas de cada Reel viven en generator/escenas3d/<slug>.py y usan estas funciones. Se renderizan en GitHub
Actions (workflow render-3d.yml: una toma por trabajo, en paralelo) y salen como posts/<slug>/3d/<toma>.mp4, que
el Reel usa de fondo con  <div data-video='{"src":"3d/<toma>.mp4"}'></div>  (ver reel_fx.py).

Conocimiento aplicado (skills blender-lighting-lookdev, blender-time-of-day, blender-pbr-materials,
blender-rendering, blender-animation y las guías de MCP for Blender en .claude/skills/):
  - Escala real (metros) para que la profundidad de campo sea creíble; 85-135 mm y f/2.8-4 en "producto".
  - Luz: key de área grande a 45° y 30-40° de altura, fill a 1/3, rim detrás; HDRI de Poly Haven tenue de relleno.
    Hora del día: luz cálida de "golden hour" (≈3200-3800 K) para el tono dorado de la marca.
  - Materiales PBR: albedo realista (papel kraft ~0,45-0,6), roughness alta en papel, mapas Non-Color.
  - Color: AgX (look "Punchy" o "Medium High Contrast"), exposición controlada; Cycles con muestreo adaptativo,
    denoise OIDN (albedo+normal), persistent data en animación.
  - Animación: claves con interpolación BEZIER y easing, nada lineal salvo cámaras de deriva lenta.

Prueba local (lenta, 2 CPU): python generator/escenas3d/<slug>.py --toma <id> --res 360 640 --samples 8 --frames 1,60
"""
import bpy, math, json, pathlib, argparse, sys, mathutils

ROOT = pathlib.Path(__file__).resolve().parent.parent

def args():
    argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else sys.argv[1:]
    p = argparse.ArgumentParser()
    p.add_argument("--toma", required=True); p.add_argument("--out", default="")
    p.add_argument("--res", nargs=2, type=int, default=[720, 1280]); p.add_argument("--samples", type=int, default=32)
    p.add_argument("--frames", default="all"); p.add_argument("--assets", default="")
    return p.parse_args(argv)

def reset(fps=30):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    sc = bpy.context.scene; sc.render.fps = fps; sc.unit_settings.system = "METRIC"
    return sc

def render_setup(sc, res, samples, look="AgX - Punchy", exposure=0.0):
    sc.render.engine = "CYCLES"; c = sc.cycles
    c.device = "CPU"; c.samples = samples; c.use_adaptive_sampling = True; c.adaptive_threshold = 0.05
    c.use_denoising = True
    try:
        c.denoiser = "OPENIMAGEDENOISE"; c.denoising_input_passes = "RGB_ALBEDO_NORMAL"
    except Exception: pass
    c.max_bounces = 6; c.diffuse_bounces = 3; c.glossy_bounces = 3; c.transmission_bounces = 4
    c.sample_clamp_indirect = 6.0
    sc.render.use_persistent_data = True
    sc.render.resolution_x, sc.render.resolution_y = res; sc.render.resolution_percentage = 100
    sc.render.film_transparent = False
    sc.view_settings.view_transform = "AgX"
    try: sc.view_settings.look = look
    except Exception: pass
    sc.view_settings.exposure = exposure
    sc.render.image_settings.file_format = "JPEG"; sc.render.image_settings.quality = 93

def world_hdri(sc, hdr_path=None, strength=0.35, color=(0.02, 0.018, 0.016)):
    w = bpy.data.worlds.new("W"); sc.world = w; w.use_nodes = True
    nt = w.node_tree; bg = nt.nodes["Background"]
    if hdr_path and pathlib.Path(hdr_path).exists():
        env = nt.nodes.new("ShaderNodeTexEnvironment"); env.image = bpy.data.images.load(str(hdr_path))
        nt.links.new(env.outputs["Color"], bg.inputs["Color"])
    else:
        bg.inputs["Color"].default_value = (*color, 1)
    bg.inputs["Strength"].default_value = strength

def kelvin(k):
    """Color aproximado de un cuerpo negro (RGB lineal) para luces cálidas/frías."""
    t = k / 100.0
    r = 255 if t <= 66 else 329.698727446 * ((t - 60) ** -0.1332047592)
    g = 99.4708025861 * math.log(t) - 161.1195681661 if t <= 66 else 288.1221695283 * ((t - 60) ** -0.0755148492)
    b = 255 if t >= 66 else (0 if t <= 19 else 138.5177312231 * math.log(t - 10) - 305.0447927307)
    srgb = [max(0, min(255, v)) / 255 for v in (r, g, b)]
    return tuple(((v + 0.055) / 1.055) ** 2.4 if v > 0.04045 else v / 12.92 for v in srgb)

def area_light(name, loc, target, energy, size, k=4500, shape="RECTANGLE", size_y=None):
    d = bpy.data.lights.new(name, "AREA"); d.energy = energy; d.shape = shape; d.size = size
    if size_y: d.size_y = size_y
    d.color = kelvin(k)
    o = bpy.data.objects.new(name, d); bpy.context.collection.objects.link(o); o.location = loc
    look_at(o, target); return o

def look_at(obj, target):
    v = mathutils.Vector(target) - obj.location
    obj.rotation_euler = v.to_track_quat("-Z", "Y").to_euler()

def camera(loc, target, lens=85, fstop=2.8, focus=None):
    d = bpy.data.cameras.new("Cam"); d.lens = lens; d.sensor_width = 36
    o = bpy.data.objects.new("Cam", d); bpy.context.collection.objects.link(o); o.location = loc
    look_at(o, target); bpy.context.scene.camera = o
    d.dof.use_dof = True; d.dof.aperture_fstop = fstop; d.dof.aperture_blades = 7
    if focus is not None:
        if isinstance(focus, (int, float)): d.dof.focus_distance = focus
        else: d.dof.focus_object = focus
    return o

def mat_principled(name, color, rough=0.5, metal=0.0, bump=None, spec=0.5):
    m = bpy.data.materials.new(name); m.use_nodes = True
    b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = (*color, 1); b.inputs["Roughness"].default_value = rough
    b.inputs["Metallic"].default_value = metal
    if bump:
        nt = m.node_tree; n = nt.nodes.new("ShaderNodeTexNoise"); n.inputs["Scale"].default_value = bump[0]
        n.inputs["Detail"].default_value = 8; bp = nt.nodes.new("ShaderNodeBump"); bp.inputs["Strength"].default_value = bump[1]
        nt.links.new(n.outputs["Fac"], bp.inputs["Height"]); nt.links.new(bp.outputs["Normal"], b.inputs["Normal"])
    return m

def mat_pbr_folder(name, folder, scale=1.0):
    """Material PBR desde una textura de Poly Haven (tools/polyhaven.py bajar textures ...)."""
    f = pathlib.Path(folder); maps = json.loads((f / "maps.json").read_text())
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; b = nt.nodes["Principled BSDF"]
    tc = nt.nodes.new("ShaderNodeTexCoord"); mp = nt.nodes.new("ShaderNodeMapping")
    mp.inputs["Scale"].default_value = (scale, scale, scale); nt.links.new(tc.outputs["UV"], mp.inputs["Vector"])
    def tex(key, noncolor):
        t = nt.nodes.new("ShaderNodeTexImage"); t.image = bpy.data.images.load(maps[key])
        if noncolor: t.image.colorspace_settings.name = "Non-Color"
        nt.links.new(mp.outputs["Vector"], t.inputs["Vector"]); return t
    if "Diffuse" in maps: nt.links.new(tex("Diffuse", False).outputs["Color"], b.inputs["Base Color"])
    if "Rough" in maps: nt.links.new(tex("Rough", True).outputs["Color"], b.inputs["Roughness"])
    elif "arm" in maps:
        sep = nt.nodes.new("ShaderNodeSeparateColor"); nt.links.new(tex("arm", True).outputs["Color"], sep.inputs["Color"])
        nt.links.new(sep.outputs["Green"], b.inputs["Roughness"])
    if "nor_gl" in maps:
        nm = nt.nodes.new("ShaderNodeNormalMap"); nt.links.new(tex("nor_gl", True).outputs["Color"], nm.inputs["Color"])
        nt.links.new(nm.outputs["Normal"], b.inputs["Normal"])
    return m

def mat_wood_procedural(name, base=(0.045, 0.026, 0.016)):
    """Madera oscura procedural de reserva (si no hay Poly Haven): vetas estiradas con ruido."""
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; b = nt.nodes["Principled BSDF"]
    tc = nt.nodes.new("ShaderNodeTexCoord"); mp = nt.nodes.new("ShaderNodeMapping"); mp.inputs["Scale"].default_value = (0.6, 18, 1)
    nt.links.new(tc.outputs["Object"], mp.inputs["Vector"])
    nz = nt.nodes.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = 3.0; nz.inputs["Detail"].default_value = 10
    nz.inputs["Roughness"].default_value = 0.62; nt.links.new(mp.outputs["Vector"], nz.inputs["Vector"])
    ramp = nt.nodes.new("ShaderNodeValToRGB"); ramp.color_ramp.elements[0].position = 0.35; ramp.color_ramp.elements[1].position = 0.7
    ramp.color_ramp.elements[0].color = (*[c * 0.55 for c in base], 1); ramp.color_ramp.elements[1].color = (*[min(1, c * 1.9) for c in base], 1)
    nt.links.new(nz.outputs["Fac"], ramp.inputs["Fac"]); nt.links.new(ramp.outputs["Color"], b.inputs["Base Color"])
    b.inputs["Roughness"].default_value = 0.38
    bp = nt.nodes.new("ShaderNodeBump"); bp.inputs["Strength"].default_value = 0.08
    nt.links.new(nz.outputs["Fac"], bp.inputs["Height"]); nt.links.new(bp.outputs["Normal"], b.inputs["Normal"])
    return m

def key(obj, frame, **props):
    for k, v in props.items():
        setattr(obj, k, v); obj.keyframe_insert(data_path=k, frame=frame)

def ease_all(obj, interp="BEZIER", easing="AUTO"):
    ad = obj.animation_data
    if not ad or not ad.action: return
    fcs = []
    try:
        for layer in ad.action.layers:
            for strip in layer.strips:
                for cb in strip.channelbags: fcs += list(cb.fcurves)
    except Exception:
        fcs = list(getattr(ad.action, "fcurves", []))
    for fc in fcs:
        for kp in fc.keyframe_points:
            kp.interpolation = interp; kp.easing = easing

def render(sc, out, frames="all"):
    out = pathlib.Path(out); out.mkdir(parents=True, exist_ok=True)
    if frames == "all":
        fr = range(sc.frame_start, sc.frame_end + 1)
    elif "-" in frames:
        a, b = (int(x) for x in frames.split("-")); fr = range(a, b + 1)
    else:
        fr = [int(x) for x in frames.split(",")]
    for f in fr:
        sc.frame_set(f); sc.render.filepath = str(out / f"{f:04d}.jpg")
        bpy.ops.render.render(write_still=True)
    print(f"OK {len(list(fr))} fotogramas en {out}")

def asset(assets_dir, name):
    """Ruta a un asset descargado por el workflow (o None)."""
    if not assets_dir: return None
    d = pathlib.Path(assets_dir)
    for p in sorted(d.glob(name + "*")):
        return p
    return None


def sculta(codigo, nombre="sculta", unidad="mm"):
    """Modela con Sculta (CLI `sculta-3d@0.4.7`, skill .claude/skills/sculta) y lo importa en la escena (15-12-2026).
    `codigo` es Sculta-Pipe (ver la skill): cada parte con nombre se importa como un objeto con su material.
    Devuelve la lista de objetos importados. Sculta solo modela: luz, materiales finos y render siguen en Blender.
    Ejemplo:  monedas = sculta('pila = union([cyl(12, 2.2, segs=64, at=(0, 0, i*2.3)) for i in range(9)])')"""
    import subprocess, tempfile, shutil, os
    tmp = pathlib.Path(tempfile.mkdtemp(prefix="sculta_"))
    glb = tmp / f"{nombre}.glb"
    cli = ["sculta"] if shutil.which("sculta") else ["npx", "-y", "-p", "sculta-3d@0.4.7", "sculta"]
    r = subprocess.run(cli + ["eval", "--strict", "--scene", "--unit", unidad, "--out", str(glb)],
                       input=codigo, capture_output=True, text=True, timeout=300)
    if r.returncode != 0 or not glb.exists():
        raise RuntimeError(f"Sculta no ha podido modelar «{nombre}»:\n{r.stdout[-1500:]}\n{r.stderr[-1500:]}")
    antes = set(bpy.data.objects)
    bpy.ops.import_scene.gltf(filepath=str(glb))
    return [o for o in bpy.data.objects if o not in antes]
