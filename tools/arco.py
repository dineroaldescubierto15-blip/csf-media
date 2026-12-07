#!/usr/bin/env python3
"""Revisa el ARCO MODERNO de un Reel ("¿dónde está mi 70, mi 90 y dónde se aplana?", docs/viralidad.md §0).

Uso: python3 tools/arco.py generator/specs/<slug>.json [salida.png]

Lee "plan.arco" del spec (una entrada por escena: {"escena": n, "nivel": 70 | 90 | "pico" | "respiro" | "cierre", "que": "..."}),
estima los tiempos con la voz (5,8 sílabas/s, como reel.py --sin-voz) y comprueba:
  1. La escena 1 empieza a 70: dentro de la historia, con el gancho completo (nivel 70 o 90).
  2. Hay un 90 (contraste, opinión contraria o dato que choca) que llega entre los 3 y los 10 s.
  3. Sin clímax en medio: desde el 90, picos pequeños apilados; nunca dos "respiro" seguidos ni más de 6 s sin pico.
  4. Hay un bucle abierto que se paga más tarde (campo "bucle" del plan) y el cierre dura ≤ 3 s.
Dibuja la curva de atención (amarillo de la marca) para revisarla de un vistazo.
"""
import json, re, sys, pathlib

def syl(w):
    return max(1, len(re.findall(r"[aeiouáéíóúü]+", w.lower())))

def main():
    spec = json.loads(pathlib.Path(sys.argv[1]).read_text(encoding="utf-8"))
    plan = spec.get("plan", {}); arco = {a["escena"]: a for a in plan.get("arco", [])}
    sc = spec["scenes"]; t = 0.0; filas = []; avisos = []
    tail = 0.25 if spec.get("ritmo") else 0.5
    for i, s in enumerate(sc, 1):
        d = sum(syl(w) for w in s.get("voz", "").split()) / 5.8 + 0.2 + tail
        a = arco.get(i, {}); filas.append((i, t, d, a.get("nivel", "?"), a.get("que", "")))
        t += d
    total = t
    if not arco:
        avisos.append("Falta plan.arco: marca el nivel de cada escena (70, 90, pico, respiro, cierre).")
    else:
        if filas[0][3] not in (70, 90, "70", "90"):
            avisos.append("La escena 1 no empieza a 70: el primer segundo tiene que caer en mitad de la historia.")
        noventa = [f for f in filas if str(f[3]) == "90"]
        if not noventa:
            avisos.append("No hay un 90 (contraste, opinión contraria o dato que choca).")
        elif not 3 <= noventa[0][1] + noventa[0][2] / 2 <= 10.5:
            avisos.append(f"El 90 llega a los {noventa[0][1]:.1f} s: tiene que estar entre los 3 y los 10 s.")
        sin_pico, prev = 0.0, None
        for f in filas[1:]:
            if str(f[3]) in ("respiro", "?"):
                sin_pico += f[2]
                if prev in ("respiro", "?"):
                    avisos.append(f"Escenas {f[0]-1} y {f[0]}: dos respiros seguidos (se aplana).")
            else:
                sin_pico = 0
            if sin_pico > 6:
                avisos.append(f"Escena {f[0]}: más de 6 s sin pico (se aplana).")
            prev = str(f[3])
        if not plan.get("bucle"):
            avisos.append("Falta el bucle abierto (plan.bucle): una promesa al principio que se paga al final.")
        if filas[-1][2] > 3.3:
            avisos.append(f"El cierre dura {filas[-1][2]:.1f} s (máximo 3 s).")
    for i, t0, d, n, q in filas:
        print(f"{i:>2}  {t0:5.1f}-{t0+d:5.1f} s  {str(n):>8}  {q[:90]}")
    print(f"Total estimado: {total:.1f} s")
    print("\n".join("AVISO: " + a for a in avisos) or "Arco OK: empieza a 70, pico a 90 a tiempo y picos apilados.")
    if len(sys.argv) > 2:
        lv = {"70": 70, "90": 92, "pico": 82, "respiro": 66, "cierre": 74, "?": 50}
        W, H, pad = 1000, 420, 50
        pts = []
        for i, t0, d, n, q in filas:
            y = lv.get(str(n), 50)
            pts += [(t0, y if i == 1 else max(60, y - 14)), (t0 + d * 0.35, y), (t0 + d, y - 10)]
        X = lambda s: pad + (W - 2 * pad) * s / total
        Y = lambda v: H - pad - (H - 2 * pad) * (v - 40) / 60
        path = " ".join(f"{'M' if k == 0 else 'L'}{X(a):.0f},{Y(b):.0f}" for k, (a, b) in enumerate(pts))
        marks = "".join(f'<text x="{X(t0+0.2):.0f}" y="{H-14}" fill="#8A8A85" font-size="16">{i}</text>' for i, t0, *_ in filas)
        svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}"><rect width="100%" height="100%" fill="#0A0A0A"/>'
               f'<line x1="{pad}" y1="{Y(70)}" x2="{W-pad}" y2="{Y(70)}" stroke="#333" stroke-dasharray="6 6"/>'
               f'<line x1="{pad}" y1="{Y(90)}" x2="{W-pad}" y2="{Y(90)}" stroke="#333" stroke-dasharray="6 6"/>'
               f'<text x="8" y="{Y(70)+5}" fill="#8A8A85" font-size="16">70</text><text x="8" y="{Y(90)+5}" fill="#8A8A85" font-size="16">90</text>'
               f'<path d="{path}" fill="none" stroke="#F4C542" stroke-width="5" stroke-linejoin="round"/>{marks}</svg>')
        out = pathlib.Path(sys.argv[2]); svgp = out.with_suffix(".svg"); svgp.write_text(svg)
        try:
            import subprocess
            subprocess.run(["convert", str(svgp), str(out)], check=True, capture_output=True)
        except Exception:
            print(f"Curva en {svgp}")
    sys.exit(1 if avisos else 0)

if __name__ == "__main__":
    main()
