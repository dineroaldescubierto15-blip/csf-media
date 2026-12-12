#!/usr/bin/env python3
"""Mide CÓMO están hechos los vídeos (no de qué tratan): ritmo de cortes, voz, gancho, texto en pantalla, cara, movimiento.

Uso:
  python3 tools/formato.py nicho <carpeta con nicho.json> [--max 140]   (workflow nicho.yml: vídeos del nicho)
  python3 tools/formato.py propios <salida.json> [--max 60]             (nuestros Reels: posts/<slug>/reel.mp4)

En modo nicho elige, de cada cuenta con ≥ 8 vídeos, los 3 que más se salen de su mediana y los 2 que menos (y todas
las cuentas de `sin_cara` de nicho/cuentas.json con 4 + 3), descarga cada vídeo SOLO a una carpeta temporal (yt-dlp, sin
sesión; Instagram con el media_url de la API oficial si lo hay), lo mide y lo borra. No se guarda ningún vídeo ni
fotograma: solo números y las primeras palabras de la voz. Salida: <carpeta>/formato.json (se cifra con el resto).

Métricas por vídeo:
  duracion, cortes (detección de escena de ffmpeg), cortes_s (cortes por segundo), plano_medio_s, primer_corte_s,
  palabras_s (faster-whisper, modelo tiny), primera_palabra_s, gancho_voz (primeras ~12 palabras), voz (sí/no),
  texto_inicio (palabras leídas por OCR en el fotograma de 0,5 s, si hay tesseract), cara_pct (% de fotogramas con una
  cara frontal, OpenCV), movimiento (diferencia media entre fotogramas, 0-100), brillo y saturación medios.
"""
import json, os, re, sys, subprocess, tempfile, pathlib, statistics, shutil, urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent
CFG = json.loads((ROOT / "nicho" / "cuentas.json").read_text())
MAX = int(sys.argv[sys.argv.index("--max") + 1]) if "--max" in sys.argv else 140
_W = None

def sh(*a, timeout=300):
    return subprocess.run(a, capture_output=True, text=True, timeout=timeout)

def duracion(f):
    r = sh("ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f)
    try: return float(r.stdout.strip())
    except ValueError: return None

def cortes(f):
    # umbral bajo (0,15) porque las transiciones animadas sobre fondo oscuro puntúan 0,15-0,3; se fusionan cambios a < 0,5 s
    r = sh("ffmpeg", "-hide_banner", "-i", f, "-vf", "select='gt(scene,0.15)',showinfo", "-an", "-f", "null", "-", timeout=600)
    out = []
    for t in (float(x) for x in re.findall(r"pts_time:([\d.]+)", r.stderr)):
        if t > 0.2 and (not out or t - out[-1] >= 0.5): out.append(t)
    return out

def voz(f):
    global _W
    try:
        if _W is None:
            from faster_whisper import WhisperModel
            _W = WhisperModel("tiny", device="cpu", compute_type="int8")
        segs, info = _W.transcribe(f, vad_filter=True, word_timestamps=True)
        words = [w for s in segs for w in (s.words or [])]
    except Exception as e:
        print("   voz:", e); return None
    if len(words) < 3: return {"voz": "no", "palabras_s": 0, "primera_palabra_s": None, "gancho_voz": "", "idioma_voz": info.language}
    habla = sum(w.end - w.start for w in words) or 1
    return {"voz": "sí", "palabras_s": round(len(words) / max(words[-1].end - words[0].start, 1), 2),
            "primera_palabra_s": round(words[0].start, 2), "gancho_voz": " ".join(w.word.strip() for w in words[:12])[:140],
            "idioma_voz": info.language}

def visual(f, dur):
    import cv2
    cap = cv2.VideoCapture(f)
    casc = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_frontalface_default.xml")
    n = 16; caras = 0; movs = []; bri = []; sat = []; prev = None; ocr = None
    for i in range(n):
        t = 0.5 if i == 0 else dur * i / n
        cap.set(cv2.CAP_PROP_POS_MSEC, t * 1000)
        ok, fr = cap.read()
        if not ok: continue
        small = cv2.resize(fr, (270, 480))
        g = cv2.cvtColor(small, cv2.COLOR_BGR2GRAY)
        if len(casc.detectMultiScale(g, 1.15, 5, minSize=(40, 40))): caras += 1
        hsv = cv2.cvtColor(small, cv2.COLOR_BGR2HSV); bri.append(hsv[..., 2].mean()); sat.append(hsv[..., 1].mean())
        # movimiento: diferencia con el fotograma 0,2 s después
        cap.set(cv2.CAP_PROP_POS_MSEC, (t + 0.2) * 1000); ok2, fr2 = cap.read()
        if ok2: movs.append(cv2.absdiff(g, cv2.cvtColor(cv2.resize(fr2, (270, 480)), cv2.COLOR_BGR2GRAY)).mean())
        if i == 0 and shutil.which("tesseract"):
            with tempfile.NamedTemporaryFile(suffix=".png") as im:
                cv2.imwrite(im.name, cv2.resize(fr, (720, 1280)))
                r = sh("tesseract", im.name, "stdout", "-l", "spa+eng", "--psm", "11", timeout=60)
                ocr = len([w for w in re.findall(r"[A-Za-zÁÉÍÓÚÑáéíóúñ0-9€$%]{2,}", r.stdout)])
    cap.release()
    return {"cara_pct": round(100 * caras / n), "movimiento": round(statistics.mean(movs), 1) if movs else None,
            "brillo": round(statistics.mean(bri)) if bri else None, "saturacion": round(statistics.mean(sat)) if sat else None,
            "texto_inicio": ocr}

def medir(f):
    dur = duracion(f)
    if not dur: return None
    c = cortes(f)
    m = {"duracion": round(dur, 1), "cortes": len(c), "cortes_s": round(len(c) / dur, 3),
         "plano_medio_s": round(dur / (len(c) + 1), 2), "primer_corte_s": round(c[0], 2) if c else None}
    m.update(visual(f, dur))
    v = voz(f)
    if v: m.update(v)
    return m

def bajar(v, carpeta):
    out = os.path.join(carpeta, "v.mp4")
    if v.get("media_url", "").startswith("https://"):
        try:
            urllib.request.urlretrieve(v["media_url"], out); return out
        except Exception: pass
    if not (v.get("url") or "").startswith("https://"): return None
    r = sh("yt-dlp", "-q", "--no-playlist", "-f", "mp4/best[ext=mp4]/best", "--max-filesize", "80M", "-o", out, v["url"], timeout=240)
    return out if os.path.exists(out) else None

def elegir(vids):
    sin_cara = {h.lower() for h in CFG.get("sin_cara", [])}
    por = {}
    for v in vids:
        if v.get("multiplicador") is None or v.get("tipo") in ("image", "carousel_album", "carrusel") or not v.get("cuenta"): continue
        por.setdefault((v["plataforma"], v["cuenta"]), []).append(v)
    sel = []
    for (p, c), xs in sorted(por.items(), key=lambda kv: (kv[0][1].lower() not in sin_cara, kv[0][1])):
        if len(xs) < 8: continue
        xs.sort(key=lambda v: -v["multiplicador"])
        top, bot = (4, 3) if c.lower() in sin_cara else (3, 2)
        for v in xs[:top]: sel.append((v, "alto"))
        for v in xs[-bot:]: sel.append((v, "bajo"))
    return sel[:MAX]

def modo_nicho(carpeta):
    d = json.loads((pathlib.Path(carpeta) / "nicho.json").read_text())
    rows = []
    sel = elegir(d["videos"])
    print(f"Formato: {len(sel)} vídeos")
    for i, (v, grupo) in enumerate(sel):
        with tempfile.TemporaryDirectory() as td:
            try:
                f = bajar(v, td)
                m = medir(f) if f else None
            except Exception as e:
                print(f"  {v['cuenta']}: {e}"); m = None
        if not m: print(f"  [{i+1}] @{v['cuenta']}: no se pudo bajar/medir"); continue
        rows.append({"id": f"{v['plataforma'][:2]}-{v['id']}", "plataforma": v["plataforma"], "cuenta": v["cuenta"],
                     "idioma": v.get("idioma"), "grupo": grupo, "multiplicador": v["multiplicador"], "vistas": v.get("vistas"),
                     "tema": v.get("tema"), "gancho_tipo": v.get("gancho_tipo"), "gancho": (v.get("gancho") or "")[:140],
                     "url": v.get("url"), **m})
        print(f"  [{i+1}] @{v['cuenta']} {grupo} ×{v['multiplicador']}: {m['cortes_s']} cortes/s, {m.get('palabras_s')} pal/s, cara {m['cara_pct']} %")
    (pathlib.Path(carpeta) / "formato.json").write_text(json.dumps({"rows": rows}, ensure_ascii=False))
    print(f"OK formato: {len(rows)} vídeos medidos")

def modo_propios(salida):
    rows = []
    reels = sorted(ROOT.glob("posts/csf-*/reel.mp4"), key=lambda p: int(re.search(r"csf-(\d+)", str(p)).group(1)))[-MAX:]
    for f in reels:
        slug = f.parent.name
        m = medir(str(f))
        if m: rows.append({"reel": slug.split("_")[0], "slug": slug, **m}); print(f"  {slug}: {m['cortes_s']} cortes/s, {m.get('palabras_s')} pal/s")
    pathlib.Path(salida).write_text(json.dumps({"rows": rows}, ensure_ascii=False))
    print(f"OK propios: {len(rows)}")

if __name__ == "__main__":
    (modo_nicho if sys.argv[1] == "nicho" else modo_propios)(sys.argv[2])
