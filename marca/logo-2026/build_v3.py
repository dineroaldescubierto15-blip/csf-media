#!/usr/bin/env python3
"""Ronda 3 (Pol: le gusta la Insignia; probar versiones con elementos característicos del perfil)."""
import math, pathlib, importlib.util
spec = importlib.util.spec_from_file_location("v2", pathlib.Path(__file__).parent / "build_v2.py")
src = open(spec.origin).read().split("# ---------- D ·")[0]
g = {"__file__": spec.origin}; exec(src, g)
arc_text, csf, centered, black, bold = g["arc_text"], g["csf"], g["centered"], g["black"], g["bold"]
BG, FG, AU, GR, svg = g["BG"], g["FG"], g["AU"], g["GR"], g["svg"]
OUT = pathlib.Path(__file__).parent / "conceptos-v3"; c = 256

def badge(center, top="CAPITAL", bottom="SIN FILTROS"):
    t = [f'<circle cx="{c}" cy="{c}" r="252" fill="{BG}"/>',
         f'<circle cx="{c}" cy="{c}" r="238" fill="none" stroke="{AU}" stroke-width="5"/>',
         f'<circle cx="{c}" cy="{c}" r="176" fill="none" stroke="{FG}" stroke-opacity=".35" stroke-width="2"/>',
         arc_text(bold, top, 34, c, c, 206, 0, FG, 0.22), arc_text(bold, bottom, 34, c, c, 206, 180, FG, 0.22, bottom=True)]
    for deg in (90, 270):
        a = math.radians(deg); t.append(f'<circle cx="{c+206*math.sin(a):.1f}" cy="{c-206*math.cos(a):.1f}" r="7" fill="{AU}"/>')
    return "".join(t) + center

# 1 · Píldora de subtítulo (el resaltado karaoke de los Reels)
def v1():
    dCS, b = centered(black, "CS", 112, 0, 0, -0.03); dF, bf = centered(black, "F", 112, 0, 0)
    wcs, wf, pad, gap = b[2]-b[0], bf[2]-bf[0], 12, 8; tot = wcs+gap+wf+2*pad; x0 = c-tot/2
    dCS, b = centered(black, "CS", 112, x0+wcs/2, c, -0.03); px = x0+wcs+gap
    dF, _ = centered(black, "F", 112, px+(wf+2*pad)/2, c)
    return (f'<path d="{dCS}" fill="{FG}"/><rect x="{px:.1f}" y="{b[1]-pad:.1f}" width="{wf+2*pad:.1f}" height="{b[3]-b[1]+2*pad:.1f}" rx="14" fill="{AU}"/>'
            f'<path d="{dF}" fill="{BG}"/>')

# 2 · Barras de ahorro: la última sube y es dorada (los retos: el dinero que va creciendo)
def v2():
    m, b = csf(c, c + 34, 104)
    bars = "".join(f'<rect x="{c-66+i*36}" y="{c-40-h}" width="24" height="{h}" rx="4" fill="{AU if i==3 else GR}"/>'
                   for i, h in enumerate([22, 36, 52, 74]))
    return bars + m

# 3 · Moneda: el monograma acuñado en una moneda dorada (las tomas 3D de monedas de los Reels)
def v3():
    t = [f'<circle cx="{c}" cy="{c}" r="138" fill="{AU}"/>',
         f'<circle cx="{c}" cy="{c}" r="122" fill="none" stroke="{BG}" stroke-opacity=".55" stroke-width="4"/>']
    for k in range(60):
        a = math.radians(k * 6); r1, r2 = 128, 136
        t.append(f'<line x1="{c+r1*math.cos(a):.1f}" y1="{c+r1*math.sin(a):.1f}" x2="{c+r2*math.cos(a):.1f}" y2="{c+r2*math.sin(a):.1f}" stroke="{BG}" stroke-opacity=".45" stroke-width="3"/>')
    d, _ = centered(black, "CSF", 96, c, c, -0.03)
    t.append(f'<path d="{d}" fill="{BG}"/>')
    return "".join(t)

# 4 · Lupa: la C del monograma es la lente que mira el dato
def v4():
    m, b = csf(c, c, 116)
    # lupa pequeña encima de la F
    lx, ly = b[2] - 6, b[1] - 6
    return (m + f'<circle cx="{c}" cy="{b[3]+30:.0f}" r="0"/>'
            f'<rect x="{c-78}" y="{b[3]+20:.0f}" width="156" height="8" rx="4" fill="{AU}"/>'
            f'<circle cx="{c+84}" cy="{b[1]-34:.0f}" r="22" fill="none" stroke="{AU}" stroke-width="8"/>'
            f'<path d="M{c+100},{b[1]-18:.0f} L{c+116},{b[1]-2:.0f}" stroke="{AU}" stroke-width="9" stroke-linecap="round"/>')

# 5 · Filtro: líneas de ruido a la izquierda, la F sale limpia en dorado
def v5():
    m, b = csf(c + 18, c, 112)
    lines = "".join(f'<path d="M{c-148},{y} q20,{8 if i%2 else -8} 40,0" fill="none" stroke="{GR}" stroke-width="6" stroke-linecap="round"/>'
                    for i, y in enumerate(range(int(b[1])+6, int(b[3]), 18)))
    return lines + m + f'<rect x="{c-60}" y="{b[3]+20:.0f}" width="156" height="8" rx="4" fill="{AU}"/>'

# 6 · Euro + cifra: rodillo de contador (el efecto "wheel" de las cifras de los Reels)
def v6():
    m, b = csf(c, c - 26, 104)
    cells = []
    digs = "€2027"
    for i, ch in enumerate(digs):
        x = c - 5 * 30 / 2 + i * 30 - 2
        cells.append(f'<rect x="{x:.0f}" y="{b[3]+18:.0f}" width="26" height="40" rx="5" fill="{AU if i==0 else "#1E1E1C"}"/>')
        d, _ = centered(bold, ch, 26, x + 13, b[3] + 38)
        cells.append(f'<path d="{d}" fill="{BG if i==0 else FG}"/>')
    return m + "".join(cells)

V = [("1 Píldora", v1), ("2 Barras", v2), ("3 Moneda", v3), ("4 Lupa", v4), ("5 Filtro", v5), ("6 Contador", v6)]
for i, (n, fn) in enumerate(V, 1):
    (OUT / f"insignia-{i}.svg").write_text(svg(badge(fn())))
print("ok")
