#!/usr/bin/env python3
"""Pestanyes «TikTok», «YouTube» i «Clics» del CSF Studio (2-1-2027, petició de Pol: «posar-me'ls a l'estudi per tenir-ho tot controlat des d'allà»).
  python3 tools/studio_xarxes.py <sortida> [tiktok/nicho.json desxifrat] [clics/nicho.json desxifrat]   → xarxes.json, xar/<slug>.jpg i prv/<slug>.mp4 (vídeo lleuger)
El crida studio_datos.py si existeixen <brut>/tiktok.json i <brut>/clics.json. La sortida no va mai al repo (és públic). Les decisions de Pol són a `perfil/xarxes` de la base de dades del Studio: {yt:{slug:"ok"|"no"}, tt:{slug:"no"}, estil, notes:{slug:text}}; les aplica la tasca diària (docs/youtube.md i docs/tiktok.md)."""
import concurrent.futures, datetime as D, json, pathlib, re, subprocess, sys
R = pathlib.Path(__file__).resolve().parent.parent
def J(p, d=None):
    try: return json.loads(pathlib.Path(p).read_text(encoding="utf-8"))
    except Exception: return d
plano = lambda t: re.sub(r"\W+", "", (t or "").lower())[:45]
def dur(f):
    try: return round(float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(f)], capture_output=True, text=True).stdout))
    except ValueError: return None

def main(out, tt=None, cl=None):
    out = pathlib.Path(out); (out / "xar").mkdir(parents=True, exist_ok=True); (out / "prv").mkdir(exist_ok=True); P = R / "posts"
    ttp, ttc = J(R / "tiktok/publicados.json", {}).get("publicados", {}), J(R / "tiktok/cola.json", {}).get("cola", []); ytp, ytc = J(R / "youtube/publicados.json", {}).get("publicados", {}), J(R / "youtube/cola.json", {}).get("cola", []); no = set(J(R / "youtube/cola.json", {}).get("rebutjats", []))
    fets = sorted((s for s, v in ttp.items() if v.get("fecha")), key=lambda s: ttp[s]["fecha"], reverse=True); st = {plano(v.get("caption")): v for v in (J(tt, {}) or {}).get("videos", [])}
    cua = [s for s in ttc if s not in ttp and (P / s / "reel.mp4").exists()]; fent = [s for s in ttc if s not in ttp and s not in cua]
    yc = [s for s in ytc if s not in ytp and (P / s / "reel.mp4").exists()]; yp = [x.name for x in sorted(P.glob("yt-*")) if (x / "reel.mp4").exists() and x.name not in ytc and x.name not in ytp and x.name not in no and x.name != "yt-llarg-02"]
    def capt(s, f="tiktok.txt"):
        x = P / s / f
        return x.read_text(encoding="utf-8").strip() if x.exists() else (J(P / s / "post.json", {}) or {}).get("caption", "")
    def fitxa(s, preview=True):
        f = P / s / "reel.mp4"; o = {"slug": s, "dur": dur(f)}; y = J(P / s / "youtube.json", {}) or {}; h = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v", "-show_entries", "stream=width,height", "-of", "csv=p=0", str(f)], capture_output=True, text=True).stdout.split(","); o["h"] = int(h[0]) > int(h[1]) if len(h) >= 2 else False
        j = out / "xar" / f"{s}.jpg"; src = P / s / "miniatura.jpg" if (P / s / "miniatura.jpg").exists() else P / s / "portada.jpg" if (P / s / "portada.jpg").exists() else f
        if not j.exists() or j.stat().st_mtime < src.stat().st_mtime: subprocess.run(["ffmpeg", "-v", "error", "-y", *(["-ss", "2.5"] if src == f else []), "-i", str(src), "-frames:v", "1", "-vf", "scale=480:270" if o["h"] else "scale=216:384", "-q:v", "5", str(j)], check=True)
        o["img"] = f"xar/{s}.jpg"; o["titol"] = y.get("titulo") or capt(s).split("\n")[0]; o["text"] = y.get("descripcion", ""); o["llarg"] = bool(o["h"] and not s.startswith("yt-prova"))
        if preview and (o["dur"] or 0) <= 240:
            m = out / "prv" / f"{s}.mp4"
            if not m.exists() or m.stat().st_mtime < f.stat().st_mtime: subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(f), "-vf", "scale=768:432" if o["h"] else "scale=432:768", "-c:v", "libx264", "-preset", "veryfast", "-crf", "30", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "64k", "-ac", "1", "-movflags", "+faststart", str(m)], check=True)
            o["prv"] = f"prv/{s}.mp4"
        return o
    vol = {s: 1 for s in cua + yc + yp}; vol.update({s: 0 for s in fets[:24] if s not in vol and (P / s / "reel.mp4").exists()}); vol.update({s: 0 for s in ytp if s not in vol and (P / s / "reel.mp4").exists()})
    with concurrent.futures.ThreadPoolExecutor(3) as ex: F = {o["slug"]: o for o in ex.map(lambda k: fitxa(k[0], k[1]), vol.items())}
    a = D.datetime.now(D.timezone.utc); d0 = a.date(); aldia = J(R / "youtube/config.json", {}).get("al_dia", 1); nhoy = sum((v.get("fecha") or "")[:10] == d0.isoformat() for v in ytp.values())
    def pubtt(s):
        v = st.get(plano(capt(s))) or {}; return {**F[s], "titol": capt(s).split("\n")[0], "data": ttp[s]["fecha"], "stats": {k: v.get(k) for k in ("vistas", "likes", "comentarios", "compartidos", "guardados")} if v else None, "enllac": f"https://www.tiktok.com/@capitalsinfiltros/video/{v['id']}" if v.get("id") else None}
    X = {"actualizado": a.isoformat(), "tiktok": {"cua": [{**F[s], "titol": capt(s).split("\n")[0], "text": capt(s)} for s in cua], "fent": fent, "fets": [pubtt(s) for s in fets[:24] if s in F], "usuari": "capitalsinfiltros"},
         "youtube": {"cua": [{**F[s], "dia": (d0 + D.timedelta((i + nhoy) // aldia)).isoformat()} for i, s in enumerate(yc)], "pendents": [F[s] for s in yp], "fets": [{**F[s], "data": v.get("fecha"), "enllac": f"https://youtu.be/{v['id']}" if v.get("id") else None} for s, v in ytp.items() if s in F], "canal": J(R / "youtube/config.json", {}).get("canal")},
         "clics": (J(cl, {}) or {}).get("clics", []), "recerca": J(R / "panel/recerca_xarxes.json", None)}
    (out / "xarxes.json").write_text(json.dumps(X, ensure_ascii=False, separators=(",", ":")), encoding="utf-8"); print("xarxes:", len(cua), "TikTok a la cua ·", len(yc), "YouTube a la cua ·", len(yp), "per aprovar ·", len(X["clics"]), "files de clics")

if __name__ == "__main__":
    if len(sys.argv) < 2: sys.exit(__doc__)
    main(*sys.argv[1:4])
