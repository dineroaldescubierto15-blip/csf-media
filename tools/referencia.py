#!/usr/bin/env python3
"""Analiza vídeos de referencia que envía Pol (TikTok, Instagram, YouTube Shorts) para copiar su FORMA, no su contenido.

Uso (workflow referencia.yml): REF_DIR=<carpeta temporal> python3 tools/referencia.py <url> [<url> ...]
Por cada vídeo: lo baja a una carpeta temporal (yt-dlp sin sesión; si falla en Instagram y existe
SCRAPECREATORS_API_KEY, pide el enlace del vídeo a ScrapeCreators: 1 crédito), mide el formato (tools/formato.py),
transcribe toda la voz con tiempos, y hace una hoja de contactos (un fotograma cada ~1,5 s con su segundo) y los 3
primeros segundos en detalle (0; 0,5; 1; 1,5; 2; 3 s); además, para estudiar la animación, los 2 primeros
segundos a 10 fps y cada transición fotograma a fotograma (hojas/<n>_animacion.jpg) y la paleta de colores. Escribe en REF_DIR referencias.json y hojas/<n>.jpg; el
workflow lo CIFRA (el repo es público y los vídeos son de terceros): nunca se sube el vídeo ni un fotograma sin cifrar.
"""
import json, os, sys, re, subprocess, tempfile, pathlib, urllib.request
sys.path.insert(0, str(pathlib.Path(__file__).parent))
import formato

OUT = pathlib.Path(os.environ.get("REF_DIR") or "/tmp/ref")

def bajar(url, td):
    out = os.path.join(td, "v.mp4")
    subprocess.run(["yt-dlp", "-q", "--no-playlist", "-f", "mp4/best[ext=mp4]/best", "--max-filesize", "150M", "-o", out, url],
                   capture_output=True, timeout=300)
    if os.path.exists(out): return out
    if "instagram.com" in url and os.environ.get("SCRAPECREATORS_API_KEY"):
        try:
            req = urllib.request.Request("https://api.scrapecreators.com/v1/instagram/post?" + urllib.parse.urlencode({"url": url}),
                                         headers={"x-api-key": os.environ["SCRAPECREATORS_API_KEY"]})
            d = json.load(urllib.request.urlopen(req, timeout=60))
            vu = re.search(r'"video_url"\s*:\s*"([^"]+)"', json.dumps(d))
            if vu:
                urllib.request.urlretrieve(vu.group(1).encode().decode("unicode_escape"), out); return out
        except Exception as e:
            print("  ScrapeCreators:", e)
    return None

def hoja(f, dur, dest):
    import cv2, numpy as np
    cap = cv2.VideoCapture(f)
    ts = [0, 0.5, 1, 1.5, 2, 3] + [round(x * 1.5, 1) for x in range(3, int(dur / 1.5) + 1)]
    ims = []
    for t in ts:
        cap.set(cv2.CAP_PROP_POS_MSEC, t * 1000); ok, fr = cap.read()
        if not ok: continue
        fr = cv2.resize(fr, (216, 384)); cv2.rectangle(fr, (0, 0), (70, 26), (0, 0, 0), -1)
        cv2.putText(fr, f"{t:.1f}s", (4, 19), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 2); ims.append(fr)
    cap.release()
    cols = 8; rows = [ims[i:i + cols] for i in range(0, len(ims), cols)]
    rows = [np.hstack(r + [np.zeros_like(ims[0])] * (cols - len(r))) for r in rows]
    cv2.imwrite(dest, np.vstack(rows), [cv2.IMWRITE_JPEG_QUALITY, 80])

def detalle(f, cortes_t, dest):
    """Animación: los 2 primeros segundos a 10 fps y ±0,4 s alrededor de los 3 primeros cortes (cada 0,1 s)."""
    import cv2, numpy as np
    cap = cv2.VideoCapture(f)
    filas = [[round(x * 0.1, 1) for x in range(0, 20)]]
    for c in cortes_t[:3]:
        filas.append([round(c + d * 0.1, 1) for d in range(-4, 6)])
    out = []
    for ts in filas:
        ims = []
        for t in ts:
            cap.set(cv2.CAP_PROP_POS_MSEC, max(t, 0) * 1000); ok, fr = cap.read()
            if not ok: continue
            fr = cv2.resize(fr, (144, 256)); cv2.putText(fr, f"{t:.1f}", (3, 14), cv2.FONT_HERSHEY_SIMPLEX, 0.45, (255, 255, 255), 2); ims.append(fr)
        if ims: out.append(np.hstack(ims + [np.zeros_like(ims[0])] * (20 - len(ims))))
    cap.release()
    if out: cv2.imwrite(dest, np.vstack(out), [cv2.IMWRITE_JPEG_QUALITY, 80])

def paleta(f, dur, k=6):
    """Colores dominantes (k-means sobre 8 fotogramas) en hex con su porcentaje."""
    import cv2, numpy as np
    cap = cv2.VideoCapture(f); px = []
    for i in range(8):
        cap.set(cv2.CAP_PROP_POS_MSEC, dur * (i + 0.5) / 8 * 1000); ok, fr = cap.read()
        if ok: px.append(cv2.resize(fr, (54, 96)).reshape(-1, 3))
    cap.release()
    if not px: return []
    data = np.float32(np.vstack(px))
    _, lab, cen = cv2.kmeans(data, k, None, (cv2.TERM_CRITERIA_EPS + cv2.TERM_CRITERIA_MAX_ITER, 20, 1.0), 3, cv2.KMEANS_PP_CENTERS)
    cnt = np.bincount(lab.flatten(), minlength=k)
    return [{"hex": "#%02X%02X%02X" % tuple(int(v) for v in cen[i][::-1]), "pct": round(100 * cnt[i] / cnt.sum())} for i in np.argsort(-cnt)]

def transcripcion(f):
    formato.voz(f)  # carga el modelo
    segs, info = formato._W.transcribe(f, vad_filter=True)
    return [{"t": round(s.start, 1), "texto": s.text.strip()} for s in segs]

def main():
    (OUT / "hojas").mkdir(parents=True, exist_ok=True)
    res = []
    solo_voz = os.environ.get("SOLO_PROSODIA") == "1"   # 16-12-2026: comparar entonaciones sin hojas ni fotogramas
    for i, url in enumerate([u for u in sys.argv[1:] if u.startswith("https://") or os.path.isfile(u)], 1):
        with tempfile.TemporaryDirectory() as td:
            f = url if os.path.isfile(url) else bajar(url, td)
            if f and solo_voz:
                import prosodia
                try:
                    pr = prosodia.medir(f)
                except Exception as e:
                    pr = {"error": str(e)[:200]}
                res.append({"n": i, "url": url, "prosodia": pr, "transcripcion": transcripcion(f)})
                print(f"[{i}] prosodia: {pr}"); continue
            if not f: print(f"[{i}] no se pudo bajar: {url}"); res.append({"n": i, "url": url, "error": "no se pudo bajar"}); continue
            m = formato.medir(f); hoja(f, m["duracion"], str(OUT / "hojas" / f"{i}.jpg"))
            c = formato.cortes(f)
            detalle(f, c, str(OUT / "hojas" / f"{i}_animacion.jpg"))
            if os.environ.get("REF_FULL") == "1":   # 20-12-2026: fotogramas a resolución completa para leer pantallas (cifrados)
                subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", f, "-vf", "fps=2", "-q:v", "3",
                                str(OUT / "hojas" / f"{i}_full_%03d.jpg")], timeout=300)
            res.append({"n": i, "url": url, **m, "cortes_t": [round(x, 1) for x in c], "paleta": paleta(f, m["duracion"]),
                        "transcripcion": transcripcion(f)})
            print(f"[{i}] {m['duracion']} s · {m['cortes']} cortes · {m.get('palabras_s')} pal/s · cara {m['cara_pct']} %")
    (OUT / "referencias.json").write_text(json.dumps(res, ensure_ascii=False, indent=1))

if __name__ == "__main__":
    import urllib.parse
    main()
