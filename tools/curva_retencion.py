#!/usr/bin/env python3
"""Lee la curva de retención de una captura de Pol (Insights del Reel) y la cruza con las escenas del vídeo.
  python3 tools/curva_retencion.py <captura> <slug>      → % que sigue mirando en cada segundo y lo que se pierde en cada escena
Las capturas y las curvas no van al repo (es público): solo conclusiones agregadas en docs/trial-reels.md."""
import json, pathlib, re, subprocess, sys
import numpy as np
from PIL import Image
R = pathlib.Path(__file__).resolve().parent.parent

def curva(f, dur):
    a = np.asarray(Image.open(f).convert("RGB")).astype(int); H, W = a.shape[:2]; k = W / 923
    rosa = (a[..., 0] > 165) & (a[..., 1] < 100) & (a[..., 2] > 145); rosa[:int(950 * k)] = 0; rosa[int(1420 * k):] = 0   # solo la zona del gráfico
    xs = np.where(rosa.any(0))[0]; y = np.array([np.where(rosa[:, x])[0].mean() for x in xs]); x0, x1 = xs[0] + 5 * k, xs[-1] - 5 * k
    gris = a[:, int(600 * k):int(840 * k)].mean(2); fila = gris.mean(1); lin = (np.abs(a[:, int(600 * k):int(840 * k)].mean(2) - fila[:, None]).mean(1) < 3) & (fila > 25) & (fila < 75)
    g = [i for i in range(int(950 * k), int(1420 * k)) if lin[i] and not lin[i - 1]]
    top = min(g, key=lambda i: abs(i - y.min())); sep = 213 * k; base = min(g, key=lambda i: abs(i - (top + sep)))
    assert abs(base - top - sep) < 8 * k, (g, top, base)
    return lambda t: float(100 * (base + 1 - np.interp(x0 + (x1 - x0) * t / dur, xs, y)) / (base - top))

def escenas(slug, dur):
    """Inicio de cada escena: de pronuncia/karaoke no queda registro, así que se reparte por sílabas de la voz y se ajusta a los cortes de imagen."""
    S = json.loads((R / "generator/specs" / f"{slug}.json").read_text())["scenes"]; n = [max(1, len(re.findall(r"[aeiouáéíóúü]+", e["voz"].lower()))) + 1.5 for e in S]
    c = subprocess.run(["ffmpeg", "-i", str(R / "posts" / slug / "reel.mp4"), "-vf", "select='gt(scene,0.06)',showinfo", "-f", "null", "-"], capture_output=True, text=True).stderr
    cortes = [float(x) for x in re.findall(r"pts_time:([\d.]+)", c)]; t, out = 0, []
    for i, e in enumerate(S):
        q = min(cortes, key=lambda x: abs(x - t)) if cortes and i else 0; out.append(q if abs(q - t) < 1.3 else t); t += dur * n[i] / sum(n)
    return [(round(a, 1), b, e["texto"]) for a, b, e in zip(out, out[1:] + [dur], S)]

if __name__ == "__main__":
    f, s = sys.argv[1:3]; dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(R / "posts" / s / "reel.mp4")], capture_output=True, text=True).stdout)
    c = curva(f, dur); print(f"## {s} ({dur:.1f} s)\n" + " ".join(f"{t}:{c(t):.0f}" for t in range(int(dur) + 1)))
    for a, b, t in escenas(s, dur): print(f"  {a:5.1f}-{b:4.1f}  {c(a):3.0f} → {c(b):3.0f}  −{c(a) - c(b):4.1f}  ({(c(a) - c(b)) / max(b - a, .1):.1f}/s · {100 * (1 - (c(b) / c(a)) ** (1 / max(b - a, .1))):.1f} %/s)  {t[:95]}")
