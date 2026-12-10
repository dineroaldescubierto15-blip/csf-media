#!/usr/bin/env python3
"""Ronda 2 del logo CSF (Pol: "no tan minimalista"). Emblemas con más detalle, en los colores de la marca."""
import math, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).parent))
import importlib.util
spec = importlib.util.spec_from_file_location("b1", pathlib.Path(__file__).parent / "build_conceptos.py")
b1 = importlib.util.module_from_spec(spec)
b1.save = lambda *a, **k: None  # no reescribir la ronda 1
src = open(spec.origin).read().split("INK = \"#000\"")[0]
exec(src, b1.__dict__)
black, bold, semi, centered = b1.black, b1.bold, b1.semi, b1.centered
OUT = pathlib.Path(__file__).parent / "conceptos-v2"
BG, FG, AU, GR = "#0A0A0A", "#F5F5F2", "#F4C542", "#6B6B68"

def svg(body, w=512, h=512):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">{body}</svg>\n'

def arc_text(face, s, size, cx, cy, r, center_deg, fill, track=0.12, bottom=False):
    """Texto sobre un arco (arriba en sentido horario; abajo, legible de izquierda a derecha)."""
    sc = size / face.upm; widths = []
    for ch in s:
        g = face.cmap[ord(ch)]; widths.append(face.gs[g].width * sc + track * size)
    total = sum(widths) - track * size
    ang_total = total / r
    out = []; acc = 0.0
    for ch, w in zip(s, widths):
        mid = acc + (w - track * size) / 2
        if not bottom:
            a = math.radians(center_deg) - ang_total / 2 + mid / r
            x, y = cx + r * math.sin(a), cy - r * math.cos(a); rot = math.degrees(a)
        else:
            a = math.radians(center_deg) + ang_total / 2 - mid / r
            x, y = cx + r * math.sin(a), cy - r * math.cos(a); rot = math.degrees(a) + 180
        if ch != " ":
            cap = size * 0.727  # altura de mayúsculas de Inter
            d, _ = face.text(ch, -(w - track * size) / 2, cap / 2, size)
            out.append(f'<path transform="translate({x:.2f},{y:.2f}) rotate({rot:.2f})" d="{d}" fill="{fill}"/>')
        acc += w
    return "".join(out)

def csf(cx, cy, size, c1=FG, cf=AU):
    dCS, b = centered(black, "CS", size, 0, 0, -0.03)
    dF, bf = centered(black, "F", size, 0, 0)
    gap = size * 0.02; wcs = b[2] - b[0]; wf = bf[2] - bf[0]; tot = wcs + gap + wf; x0 = cx - tot / 2
    dCS, b = centered(black, "CS", size, x0 + wcs / 2, cy, -0.03)
    dF, _ = centered(black, "F", size, x0 + wcs + gap + wf / 2, cy)
    return f'<path d="{dCS}" fill="{c1}"/><path d="{dF}" fill="{cf}"/>', b

# ---------- D · Insignia: sello circular con anillos, texto en arco y monograma ----------
def d_body():
    c = 256
    t = [f'<circle cx="{c}" cy="{c}" r="252" fill="{BG}"/>',
         f'<circle cx="{c}" cy="{c}" r="238" fill="none" stroke="{AU}" stroke-width="5"/>',
         f'<circle cx="{c}" cy="{c}" r="176" fill="none" stroke="{FG}" stroke-opacity=".35" stroke-width="2"/>',
         arc_text(bold, "CAPITAL", 34, c, c, 206, 0, FG, 0.22),
         arc_text(bold, "SIN FILTROS", 34, c, c, 206, 180, FG, 0.22, bottom=True)]
    for deg in (90, 270):  # separadores
        a = math.radians(deg); t.append(f'<circle cx="{c+206*math.sin(a):.1f}" cy="{c-206*math.cos(a):.1f}" r="7" fill="{AU}"/>')
    m, b = csf(c, c - 8, 132)
    t.append(m)
    # subrayado de "dato clave" bajo la F + línea fina
    t.append(f'<rect x="{c-70}" y="{b[3]+22:.0f}" width="140" height="8" rx="4" fill="{AU}"/>')
    return "".join(t)

# ---------- E · Filtro: muchas líneas de ruido entran, sale una sola línea dorada (el dato limpio) ----------
def e_body():
    c = 256; t = [f'<circle cx="{c}" cy="{c}" r="252" fill="{BG}"/>']
    fx = 236  # el filtro
    ys = [150, 188, 226, 264, 302, 340]
    for i, y in enumerate(ys):
        amp = 14 if i % 2 else -14
        t.append(f'<path d="M70,{y} C120,{y+amp} 160,{y-amp} {fx-14},{y*0.55+245*0.45:.0f}" fill="none" stroke="{GR}" stroke-width="9" stroke-linecap="round"/>')
    t.append(f'<rect x="{fx-14}" y="120" width="28" height="250" rx="14" fill="{FG}"/>')
    t.append(f'<path d="M{fx+14},245 L420,245" stroke="{AU}" stroke-width="22" stroke-linecap="round"/>')
    d, _ = centered(black, "CSF", 64, c, 430, 0.02)
    t.append(f'<path d="{d}" fill="{FG}"/>')
    return "".join(t)

# ---------- F · Lupa: el monograma bajo la lente, una barra dorada destaca entre las grises ----------
def f_body():
    c = 256; t = [f'<circle cx="{c}" cy="{c}" r="252" fill="{BG}"/>']
    lx, ly, r = 230, 214, 128
    # mango a 45°
    a = math.radians(45); hx0, hy0 = lx + (r + 6) * math.cos(a), ly + (r + 6) * math.sin(a)
    t.append(f'<path d="M{hx0:.1f},{hy0:.1f} L{hx0+92*math.cos(a):.1f},{hy0+92*math.sin(a):.1f}" stroke="{AU}" stroke-width="40" stroke-linecap="round"/>')
    t.append(f'<circle cx="{lx}" cy="{ly}" r="{r}" fill="none" stroke="{FG}" stroke-width="26"/>')
    bars = [(-66, 36), (-30, 56), (6, 46), (42, 92)]
    for i, (dx, h) in enumerate(bars):
        col = AU if i == 3 else GR
        t.append(f'<rect x="{lx+dx-14}" y="{ly+64-h}" width="28" height="{h}" rx="5" fill="{col}"/>')
    t.append(f'<rect x="{lx-84}" y="{ly+70}" width="168" height="6" rx="3" fill="{FG}" fill-opacity=".5"/>')
    d, _ = centered(black, "CSF", 58, 236, 438, 0.04)
    t.append(f'<path d="{d}" fill="{FG}"/>')
    return "".join(t)

for k, fn in (("d", d_body), ("e", e_body), ("f", f_body)):
    (OUT / f"{k}-emblema.svg").write_text(svg(fn())); print("ok", k)
