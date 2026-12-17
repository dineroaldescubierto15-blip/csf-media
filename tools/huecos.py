#!/usr/bin/env python3
"""Detecta pantallas casi vacías en un Reel ya renderizado (17-12-2026, petición de Pol: en csf-104 y csf-94 había un
hueco hacia el segundo 4,5-5, justo cuando se decide si la gente se queda). Mira el vídeo a 10 fps, en la zona de
contenido (sin el indicador de pasos de arriba ni los subtítulos de abajo), y avisa de cada tramo ≥ 0,2 s en el que
menos del UMBRAL % de esa zona tiene algo distinto del fondo.
  python3 tools/huecos.py posts/<slug>/reel.mp4     → "Sin huecos" o la lista (código 2 si hay huecos)"""
import subprocess, sys
import numpy as np

UMBRAL = 4.0   # % de píxeles con contenido
W, H = 108, 192

def main(path):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-vf", f"fps=10,scale={W}:{H}", "-f", "rawvideo",
                          "-pix_fmt", "rgb24", "-"], capture_output=True, check=True).stdout
    fr = np.frombuffer(raw, dtype=np.uint8).reshape(-1, H, W, 3).astype(np.int16)
    zona = fr[:, int(H * 0.10):int(H * 0.72), :, :]          # sin pasos (arriba) ni subtítulos (abajo)
    fondo = np.median(zona[:, :3, :3, :].reshape(-1, 3), axis=0)
    cont = (np.abs(zona - fondo).sum(axis=3) > 60).mean(axis=(1, 2)) * 100
    huecos, ini = [], None
    for i, c in enumerate(list(cont) + [100]):
        if c < UMBRAL and ini is None: ini = i
        if c >= UMBRAL and ini is not None:
            if i - ini >= 2 and ini > 0: huecos.append((ini / 10, i / 10, float(cont[ini:i].min())))
            ini = None
    if not huecos:
        print("Sin huecos"); return 0
    for a, b, m in huecos:
        print(f"HUECO {a:.1f}-{b:.1f} s: pantalla casi vacía (mín. {m:.1f} % con contenido)")
    return 2

if __name__ == "__main__":
    sys.exit(main(sys.argv[1]))
