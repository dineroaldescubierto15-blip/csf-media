#!/usr/bin/env python3
"""Analiza vídeos de referencia que envía Pol (TikTok, Instagram, YouTube Shorts) para copiar su FORMA, no su contenido.

Uso (workflow referencia.yml): REF_DIR=<carpeta temporal> python3 tools/referencia.py <url> [<url> ...]
Por cada vídeo: lo baja a una carpeta temporal (yt-dlp sin sesión; si falla en Instagram y existe
SCRAPECREATORS_API_KEY, pide el enlace del vídeo a ScrapeCreators: 1 crédito), mide el formato (tools/formato.py),
transcribe toda la voz con tiempos, y hace una hoja de contactos (un fotograma cada ~1,5 s con su segundo) y los 3
primeros segundos en detalle (0; 0,5; 1; 1,5; 2; 3 s). Escribe en REF_DIR referencias.json y hojas/<n>.jpg; el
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

def transcripcion(f):
    formato.voz(f)  # carga el modelo
    segs, info = formato._W.transcribe(f, vad_filter=True)
    return [{"t": round(s.start, 1), "texto": s.text.strip()} for s in segs]

def main():
    (OUT / "hojas").mkdir(parents=True, exist_ok=True)
    res = []
    for i, url in enumerate([u for u in sys.argv[1:] if u.startswith("https://")], 1):
        with tempfile.TemporaryDirectory() as td:
            f = bajar(url, td)
            if not f: print(f"[{i}] no se pudo bajar: {url}"); res.append({"n": i, "url": url, "error": "no se pudo bajar"}); continue
            m = formato.medir(f); hoja(f, m["duracion"], str(OUT / "hojas" / f"{i}.jpg"))
            c = formato.cortes(f)
            res.append({"n": i, "url": url, **m, "cortes_t": [round(x, 1) for x in c], "transcripcion": transcripcion(f)})
            print(f"[{i}] {m['duracion']} s · {m['cortes']} cortes · {m.get('palabras_s')} pal/s · cara {m['cara_pct']} %")
    (OUT / "referencias.json").write_text(json.dumps(res, ensure_ascii=False, indent=1))

if __name__ == "__main__":
    import urllib.parse
    main()
