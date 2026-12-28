#!/usr/bin/env python3
"""Micro pausas dentro de una cifra (28-12-2026, Pol: «entre 300 i 65 fa una mini pausa»). Solo mide.
  python3 tools/junta.py <audio> […]   valles de volumen de ≥ 40 ms dentro del habla: segundo, duración y profundidad. En una «s» o una «t» es normal hasta ~60-70 ms."""
import sys, subprocess, numpy as np
for f in sys.argv[1:]:
    x = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", f, "-ac", "1", "-ar", "16000", "-f", "s16le", "-"], capture_output=True, check=True).stdout, np.int16).astype(float) / 32768
    h = 80; e = np.array([np.sqrt((x[i:i + 320] ** 2).mean()) for i in range(0, len(x) - 320, h)]); db = 20 * np.log10(e + 1e-6); ref = np.percentile(db, 90); q = db < ref - 26; o, i = [], 0
    while i < len(q):
        if q[i]:
            j = i
            while j < len(q) and q[j]: j += 1
            if (j - i) * 5 >= 40 and i > 10 and j < len(q) - 10: o.append(f"{i * .005:.2f} s {(j - i) * 5} ms ({db[i:j].min() - ref:.0f} dB)")
            i = j
        i += 1
    print(f.split("/")[-1], f"{len(x) / 16000:.2f} s:", " · ".join(o) or "sin cortes")
