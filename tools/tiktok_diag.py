#!/usr/bin/env python3
"""¿Qué vídeos publicados ya no están en nuestro TikTok? (2-1-2027). Compara tiktok/publicados.json con el perfil público y pregunta a Zernio y a la ficha pública de TikTok (oEmbed) por los que faltan.
  ZERNIO_API_KEY=... NICHO_DIR=<carpeta con nicho.json> python3 tools/tiktok_diag.py        En el registro público solo salen slugs y estados, nunca visualizaciones."""
import json, os, pathlib, re, urllib.error, urllib.request
R = pathlib.Path(__file__).resolve().parent.parent
V = json.loads((pathlib.Path(os.environ["NICHO_DIR"]) / "nicho.json").read_text())["videos"]; ids = {str(v["id"]) for v in V}
def pide(u, h=None):
    try:
        with urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0", **(h or {})}), timeout=40) as r: return json.load(r)
    except urllib.error.HTTPError as e: return {"_error": e.code}
    except Exception as e: return {"_error": type(e).__name__}
n = 0
for s, p in json.loads((R / "tiktok/publicados.json").read_text())["publicados"].items():
    z = p.get("zernio_id")
    if not z or z == "ok": continue
    d = pide(f"https://zernio.com/api/v1/posts/{z}", {"Authorization": "Bearer " + os.environ["ZERNIO_API_KEY"].strip()}); d = d.get("post") or d; f = (d.get("platforms") or [{}])[0]; u = f.get("platformPostUrl") or ""; i = (re.search(r"/(?:video|photo)/(\d+)", u) or [None, str(f.get("platformPostId") or "")])[1]
    if i in ids: continue
    o = pide(f"https://www.tiktok.com/oembed?url=https://www.tiktok.com/@capitalsinfiltros/video/{i}") if i.isdigit() else {}
    n += 1; print("FALTA", s, "| zernio:", f.get("status") or d.get("status") or d.get("_error"), (f.get("errorMessage") or "")[:120], "| id", i or "?", "| ficha pública:", "existe" if o.get("title") is not None else o.get("_error") or o.get("status_msg") or "no consta")
print("en el perfil:", len(ids), "· faltan:", n)
