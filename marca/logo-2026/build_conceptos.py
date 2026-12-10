#!/usr/bin/env python3
"""Conceptos del logo nuevo de Capital Sin Filtros (diciembre 2026). Genera SVG en negro (fase de conceptos) a partir de
Inter (OFL, permite uso en logos) convertida a trazados: sin <text> en los archivos."""
import pathlib
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.boundsPen import BoundsPen

OUT = pathlib.Path(__file__).parent / "conceptos"
FONTS = "/usr/share/fonts/opentype/inter/"

class Face:
    def __init__(self, f):
        self.f = TTFont(FONTS + f); self.gs = self.f.getGlyphSet(); self.cmap = self.f.getBestCmap()
        self.upm = self.f["head"].unitsPerEm
    def text(self, s, x, base, size, track=0.0):
        """Trazado SVG de s con línea base en `base` y altura de cuerpo `size` px; devuelve (d, ancho)."""
        sc = size / self.upm; pen = SVGPathPen(self.gs); cx = 0.0
        for ch in s:
            g = self.cmap[ord(ch)]
            tp = TransformPen(pen, (sc, 0, 0, -sc, x + cx, base)); self.gs[g].draw(tp)
            cx += self.gs[g].width * sc + track * size
        return pen.getCommands(), cx - track * size
    def bounds(self, s, size, track=0.0):
        sc = size / self.upm; bp = BoundsPen(self.gs); cx = 0.0
        for ch in s:
            g = self.cmap[ord(ch)]
            self.gs[g].draw(TransformPen(bp, (sc, 0, 0, -sc, cx, 0))); cx += self.gs[g].width * sc + track * size
        return bp.bounds  # xmin, ymin(-top), xmax, ymax

black = Face("InterDisplay-Black.otf"); bold = Face("InterDisplay-Bold.otf"); semi = Face("Inter-SemiBold.otf")

def svg(w, h, body):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">{body}</svg>\n'

def centered(face, s, size, cx, cy, track=0.0):
    x0, y0, x1, y1 = face.bounds(s, size, track)
    x = cx - (x0 + x1) / 2; base = cy - (y0 + y1) / 2
    return face.text(s, x, base, size, track)[0], (x0 + x, y0 + base, x1 + x, y1 + base)

def save(name, w, h, body):
    (OUT / name).write_text(svg(w, h, body)); print("ok", name)

INK = "#000"
# ---------- A · Destacado: CSF con la F dentro del bloque resaltado (como las píldoras de los subtítulos) ----------
def a_body(ink=INK, hi=INK, knock="#fff", w=256, size=84):
    dCS, b = centered(black, "CS", size, 0, 128, -0.02)
    dF, bf = centered(black, "F", size, 0, 128)
    wcs = b[2] - b[0]; wf = bf[2] - bf[0]; pad = 11; gap = 7
    total = wcs + gap + wf + 2 * pad
    ox = (w - total) / 2
    dCS, b = centered(black, "CS", size, ox + wcs / 2, 128, -0.02)
    pill_x = ox + wcs + gap; pill_w = wf + 2 * pad
    top, bot = b[1] - pad, b[3] + pad
    dF, _ = centered(black, "F", size, pill_x + pill_w / 2, 128)
    return (f'<path d="{dCS}" fill="{ink}"/><rect x="{pill_x:.1f}" y="{top:.1f}" width="{pill_w:.1f}" height="{bot-top:.1f}" rx="13" fill="{hi}"/>'
            f'<path d="{dF}" fill="{knock}"/>')
save("a-symbol.svg", 256, 256, a_body())

# ---------- B · Lente: anillo abierto (C) sin cristal + el punto (el dato que importa) ----------
import math
def ring_c(cx, cy, r_out, r_in, gap_deg):
    a = math.radians(gap_deg / 2)
    def p(r, ang): return (cx + r * math.cos(ang), cy - r * math.sin(ang))
    o1, o2 = p(r_out, a), p(r_out, -a); i2, i1 = p(r_in, -a), p(r_in, a)
    return (f"M{o1[0]:.2f},{o1[1]:.2f} A{r_out},{r_out} 0 1 0 {o2[0]:.2f},{o2[1]:.2f} "
            f"L{i2[0]:.2f},{i2[1]:.2f} A{r_in},{r_in} 0 1 1 {i1[0]:.2f},{i1[1]:.2f} Z")
def b_body(ink=INK, dot=INK, cx=128, cy=128):
    return (f'<path d="{ring_c(cx-6, cy, 108, 64, 60)}" fill="{ink}"/>'
            f'<circle cx="{cx+42}" cy="{cy}" r="22" fill="{dot}"/>')
save("b-symbol.svg", 256, 256, b_body())

# ---------- C · Emblema limpio: círculo macizo (el avatar) con CSF y el punto del dato ----------
def c_body(ink=INK, knock="#fff", dot="#fff"):
    d, b = centered(black, "CSF", 92, 128, 122, -0.03)
    return (f'<circle cx="128" cy="128" r="124" fill="{ink}"/><path d="{d}" fill="{knock}"/>'
            f'<rect x="{128-34}" y="{b[3]+14:.1f}" width="68" height="12" rx="6" fill="{dot}"/>')
save("c-symbol.svg", 256, 256, c_body())

# ---------- Lockups horizontales (símbolo + nombre) ----------
def name_block(x, cy, ink=INK, sub=INK):
    d1, _ = bold.text("Capital", x, cy - 6, 64)
    d2, _ = bold.text("Sin Filtros", x, cy + 60, 64)
    return f'<path d="{d1}" fill="{ink}"/><path d="{d2}" fill="{sub}"/>'
for k, body in (("a", a_body()), ("b", b_body()), ("c", c_body())):
    w = 256 + 20 + 360
    save(f"{k}-lockup.svg", w, 256, body + name_block(276, 128))
