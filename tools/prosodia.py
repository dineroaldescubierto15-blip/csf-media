#!/usr/bin/env python3
"""Prosodia de una voz (16-12-2026, petición de Pol: que la voz csf suene más profesional, con la entonación de unos
vídeos de referencia y el timbre de siempre). Solo MIDE; no toca la voz (VOZ BLOQUEADA).

  python3 tools/prosodia.py <audio_o_video> [...]          → JSON por archivo

Métricas (sobre las palabras que da Whisper, sin música si se puede):
  silabas_s       ritmo de habla (sílabas por segundo hablado)
  pausa_media_ms  pausa media entre frases (huecos > 150 ms) · pausas_min  pausas por minuto
  f0_mediana_hz   tono medio · rango_st  rango de tono p10-p90 en semitonos (más = más expresiva)
  var_st          variación del tono palabra a palabra (semitonos)
  final_baja_pct  % de frases que acaban bajando el tono (cierre seguro, "profesional")
  caida_final_st  cuánto baja el tono en la última palabra de cada frase frente a la media de la frase
  enfasis_db      variación del volumen entre palabras (más = más énfasis en palabras clave)
"""
import json, re, subprocess, sys
import numpy as np

SR = 16000
_W = None

def audio(path):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(path), "-ac", "1", "-ar", str(SR),
                          "-af", "highpass=f=80,lowpass=f=5000", "-f", "s16le", "-"], capture_output=True, check=True).stdout
    return np.frombuffer(raw, dtype=np.int16).astype(np.float32) / 32768

def f0(seg):
    seg = seg - seg.mean()
    if len(seg) < 640 or np.sqrt((seg ** 2).mean()) < 3e-3:
        return 0.0
    ac = np.correlate(seg, seg, "full")[len(seg) - 1:]
    lo, hi = SR // 400, SR // 70
    k = lo + int(np.argmax(ac[lo:hi]))
    return SR / k if ac[k] > 0.35 * ac[0] else 0.0

def f0_tramo(x, a, b):
    vals = [f0(x[i:i + 800]) for i in range(int(a * SR), max(int(a * SR) + 1, int(b * SR) - 800), 320)]
    vals = [v for v in vals if v]
    return float(np.median(vals)) if vals else 0.0

def silabas(w):
    return max(1, len(re.findall(r"[aeiouáéíóúü]+", w.lower())))

def medir(path, idioma="es"):
    global _W
    if _W is None:
        from faster_whisper import WhisperModel
        _W = WhisperModel("small", device="cpu", compute_type="int8")
    x = audio(path)
    segs, _ = _W.transcribe(x, language=idioma, word_timestamps=True, vad_filter=True)
    ws = [(w.word.strip(), w.start, w.end) for s in segs for w in s.words if w.word.strip()]
    if len(ws) < 8:
        return {"error": "poca voz"}
    habla = sum(b - a for _, a, b in ws)
    syl = sum(silabas(w) for w, _, _ in ws)
    huecos = [ws[i + 1][1] - ws[i][2] for i in range(len(ws) - 1)]
    pausas = [h for h in huecos if h > 0.15]
    dur = ws[-1][2] - ws[0][1]
    hz = [f0_tramo(x, a, b) for _, a, b in ws]
    db = [20 * np.log10(np.sqrt((x[int(a * SR):int(b * SR)] ** 2).mean()) + 1e-9) for _, a, b in ws]
    v = [h for h in hz if h]
    med = float(np.median(v)) if v else 0.0
    st = [12 * np.log2(h / med) for h in hz if h and med]
    # frases: cortes por puntuación o pausa > 300 ms
    frases, act = [], []
    for i, (w, a, b) in enumerate(ws):
        act.append(i)
        fin = re.search(r"[.?!…]$", w) or (i + 1 < len(ws) and ws[i + 1][1] - b > 0.3) or i == len(ws) - 1
        if fin and len(act) >= 3:
            frases.append(act); act = []
    bajan, caidas = 0, []
    for fr in frases:
        vals = [hz[i] for i in fr if hz[i]]
        if len(vals) < 3 or not hz[fr[-1]]:
            continue
        c = 12 * np.log2(hz[fr[-1]] / float(np.median(vals)))
        caidas.append(c); bajan += c < -0.5
    return {
        "silabas_s": round(syl / habla, 2) if habla else 0,
        "pausa_media_ms": round(1000 * float(np.mean(pausas)), 0) if pausas else 0,
        "pausas_min": round(len(pausas) / (dur / 60), 1) if dur else 0,
        "f0_mediana_hz": round(med, 0),
        "rango_st": round(float(np.percentile(st, 90) - np.percentile(st, 10)), 1) if st else 0,
        "var_st": round(float(np.std(np.diff(st))), 2) if len(st) > 2 else 0,
        "final_baja_pct": round(100 * bajan / len(caidas)) if caidas else None,
        "caida_final_st": round(float(np.mean(caidas)), 1) if caidas else None,
        "enfasis_db": round(float(np.std(db)), 1),
        "frases": len(frases), "palabras": len(ws),
    }

if __name__ == "__main__":
    out = {p: medir(p) for p in sys.argv[1:]}
    print(json.dumps(out, ensure_ascii=False, indent=1))
