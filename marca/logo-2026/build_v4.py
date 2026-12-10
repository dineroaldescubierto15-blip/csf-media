#!/usr/bin/env python3
"""Ronda 4 (Pol: probar direcciones distintas). Formas y composiciones variadas, colores de la marca."""
import math, pathlib, importlib.util
spec = importlib.util.spec_from_file_location("v2", pathlib.Path(__file__).parent / "build_v2.py")
src = open(spec.origin).read().split("# ---------- D ·")[0]
g = {"__file__": spec.origin}; exec(src, g)
arc_text, csf, centered, black, bold, semi = g["arc_text"], g["csf"], g["centered"], g["black"], g["bold"], g["semi"]
BG, FG, AU, GR, svg = g["BG"], g["FG"], g["AU"], g["GR"], g["svg"]
OUT = pathlib.Path(__file__).parent / "conceptos-v4"; c = 256
def P(d, f): return f'<path d="{d}" fill="{f}"/>'
def txt(face, s, size, cx, cy, f, tr=0.0): return P(centered(face, s, size, cx, cy, tr)[0], f)

# 1 · Escudo: blasón moderno, banda dorada con el nombre
def v1():
    sh = "M96,70 H416 V250 C416,360 340,420 256,456 C172,420 96,360 96,250 Z"
    t = [f'<path d="{sh}" fill="{BG}" stroke="{AU}" stroke-width="10" stroke-linejoin="round"/>']
    m, b = csf(c, 190, 112); t.append(m)
    t.append(f'<rect x="96" y="266" width="320" height="58" fill="{AU}"/>')
    t.append(txt(bold, "CAPITAL SIN FILTROS", 23, c, 295, BG, 0.06))
    t.append(txt(semi, "DESDE 2026", 18, c, 362, FG, 0.3))
    return "".join(t)

# 2 · Toro geométrico: el animal del logo antiguo, rehecho en planos (sin flecha ni gráfico)
def v2():
    t = [f'<circle cx="{c}" cy="{c}" r="252" fill="{BG}"/>']
    # cuernos
    t.append(f'<path d="M190,170 C150,160 120,120 126,78 C150,112 178,128 214,138 Z" fill="{AU}"/>')
    t.append(f'<path d="M322,170 C362,160 392,120 386,78 C362,112 334,128 298,138 Z" fill="{AU}"/>')
    # cabeza en planos
    t.append(f'<path d="M186,140 H326 L306,262 L256,300 L206,262 Z" fill="{FG}"/>')
    t.append(f'<path d="M256,140 H326 L306,262 L256,300 Z" fill="#D9D9D4"/>')
    t.append(f'<path d="M226,250 L256,272 L286,250 L278,226 H234 Z" fill="{BG}" fill-opacity=".9"/>')
    t.append(f'<rect x="216" y="186" width="22" height="10" rx="5" fill="{BG}"/><rect x="274" y="186" width="22" height="10" rx="5" fill="{BG}"/>')
    t.append(txt(black, "CSF", 70, c, 372, FG, 0.02))
    t.append(f'<rect x="{c-50}" y="414" width="100" height="7" rx="3.5" fill="{AU}"/>')
    return "".join(t)

# 3 · Diagonal: círculo partido negro/dorado, CSF cruza los dos lados (lo de fuera y lo de dentro del filtro)
def v3():
    t = ['<defs><clipPath id="k"><circle cx="256" cy="256" r="252"/></clipPath></defs>',
         f'<g clip-path="url(#k)"><rect width="512" height="512" fill="{BG}"/><path d="M512,0 V512 H170 Z" fill="{AU}"/></g>']
    d, b = centered(black, "CSF", 150, c, 250, -0.03)
    t.append('<defs><clipPath id="L"><path d="M0,0 H512 L170,512 H0 Z"/></clipPath><clipPath id="Rr"><path d="M512,0 V512 H170 Z"/></clipPath></defs>')
    t.append(f'<g clip-path="url(#L)">{P(d, FG)}</g><g clip-path="url(#Rr)">{P(d, BG)}</g>')
    dt, _ = centered(bold, "CAPITAL SIN FILTROS", 24, c - 20, 352, 0.12)
    t.append(f'<g clip-path="url(#L)">{P(dt, FG)}</g><g clip-path="url(#Rr)">{P(dt, BG)}</g>')
    return "".join(t)

# 4 · Cabecera editorial: como la portada de una revista financiera, dentro de un cuadrado
def v4():
    t = [f'<rect x="6" y="6" width="500" height="500" rx="64" fill="{BG}"/>',
         f'<rect x="56" y="96" width="400" height="5" fill="{AU}"/>',
         txt(semi, "FINANZAS · SIN HUMO", 20, c, 74, GR, 0.25),
         txt(black, "CAPITAL", 98, c, 168, FG, -0.02),
         txt(black, "SIN", 98, c, 270, FG, -0.02)]
    d, b = centered(black, "FILTROS", 98, 0, 0, -0.02)
    t.append(f'<rect x="56" y="318" width="400" height="104" rx="12" fill="{AU}"/>')
    t.append(txt(black, "FILTROS", 90, c, 372, BG, -0.02))
    t.append(f'<rect x="56" y="440" width="400" height="5" fill="{AU}"/>')
    return "".join(t)

# 5 · Octágono-moneda: pieza dorada facetada con el monograma en negro
def v5():
    pts = " ".join(f"{c+250*math.cos(math.radians(22.5+45*k)):.1f},{c+250*math.sin(math.radians(22.5+45*k)):.1f}" for k in range(8))
    pin = " ".join(f"{c+214*math.cos(math.radians(22.5+45*k)):.1f},{c+214*math.sin(math.radians(22.5+45*k)):.1f}" for k in range(8))
    t = [f'<polygon points="{pts}" fill="{AU}"/>', f'<polygon points="{pin}" fill="{BG}"/>']
    m, b = csf(c, 236, 128); t.append(m)
    t.append(txt(bold, "CAPITAL SIN FILTROS", 22, c, 336, FG, 0.16))
    return "".join(t)

# 6 · Ligadura: C grande que abraza "SF", con el punto dorado del dato
def v6():
    t = [f'<circle cx="{c}" cy="{c}" r="252" fill="{BG}"/>']
    a = math.radians(38); R1, R2 = 190, 150
    o1 = (c + R1*math.cos(a), c - R1*math.sin(a)); o2 = (c + R1*math.cos(a), c + R1*math.sin(a))
    i1 = (c + R2*math.cos(a), c - R2*math.sin(a)); i2 = (c + R2*math.cos(a), c + R2*math.sin(a))
    t.append(f'<path d="M{o1[0]:.1f},{o1[1]:.1f} A{R1},{R1} 0 1 0 {o2[0]:.1f},{o2[1]:.1f} L{i2[0]:.1f},{i2[1]:.1f} A{R2},{R2} 0 1 1 {i1[0]:.1f},{i1[1]:.1f} Z" fill="{AU}"/>')
    t.append(txt(black, "SF", 150, c + 6, c, FG, -0.03))
    return "".join(t)

names = ["Escut", "Toro", "Diagonal", "Capçalera", "Octàgon", "Lligadura"]
for i, fn in enumerate([v1, v2, v3, v4, v5, v6], 1):
    (OUT / f"v4-{i}.svg").write_text(svg(fn()))
print("ok")
