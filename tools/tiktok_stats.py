#!/usr/bin/env python3
"""Visualizaciones de nuestros vídeos en TikTok (27-12-2026): lee el perfil PÚBLICO con yt-dlp (sin sesión, solo lectura).
  NICHO_DIR=<temporal> python3 tools/tiktok_stats.py [usuario]   → $NICHO_DIR/nicho.json (se cifra: CSF_CRYPTO_NOMBRE=tiktok)
En el registro (público) solo salen cuántos vídeos se han leído."""
import datetime, json, os, pathlib, subprocess, sys
u = sys.argv[1] if len(sys.argv) > 1 else "capitalsinfiltros"
def leer(url):
    r = subprocess.run(["yt-dlp", "--flat-playlist", "-J", url], capture_output=True, text=True, timeout=240)
    try: d = json.loads(r.stdout or "{}") or {}
    except ValueError: d = {}
    return [{"id": e.get("id"), "fecha": datetime.datetime.fromtimestamp(e["timestamp"], datetime.timezone.utc).isoformat() if e.get("timestamp") else None, "dur": e.get("duration"), "vistas": e.get("view_count"),
             "likes": e.get("like_count"), "comentarios": e.get("comment_count"), "compartidos": e.get("repost_count"), "guardados": e.get("save_count"), "caption": (e.get("description") or e.get("title") or "")[:160]} for e in d.get("entries") or [] if e], r.stderr


V, err = leer(f"https://www.tiktok.com/@{u}")
if not V and os.environ.get("ZERNIO_API_KEY"):  # respaldo: analítica de Zernio, si el plan la da
    import urllib.request
    for ruta in ("/analytics?platform=tiktok&limit=100", "/posts?platform=tiktok&limit=100"):
        try:
            q = urllib.request.Request("https://zernio.com/api/v1" + ruta, headers={"Authorization": "Bearer " + os.environ["ZERNIO_API_KEY"].strip(), "User-Agent": "csf/1.0"})
            z = json.load(urllib.request.urlopen(q, timeout=60)); L = z.get("posts") or z.get("data") or []
            forma = sorted(L[0]) if L else sorted(z); print("Zernio", ruta.split("?")[0], len(L), "campos:", forma[:25])
            for x in L:
                a = x.get("analytics") or (((x.get("platforms") or [{}])[0]) or {}).get("analytics") or {}
                if a.get("views") is not None: V.append({"id": x.get("_id"), "fecha": x.get("publishedAt") or x.get("createdAt"), "vistas": a.get("views"), "likes": a.get("likes"), "comentarios": a.get("comments"), "compartidos": a.get("shares"), "caption": (x.get("content") or "")[:160]})
            if V: break
        except Exception as e: print("Zernio", ruta.split("?")[0], type(e).__name__, getattr(e, "code", ""))
r = type("R", (), {"stderr": err})
o = pathlib.Path(os.environ["NICHO_DIR"]); o.mkdir(parents=True, exist_ok=True); (o / "nicho.json").write_text(json.dumps({"usuario": u, "leido": datetime.datetime.now(datetime.timezone.utc).isoformat(), "videos": V}, ensure_ascii=False))
print("vídeos leídos:", len(V)); print((r.stderr or "")[-300:]) if not V else None
sys.exit(0 if V else 1)
