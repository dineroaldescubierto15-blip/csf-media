#!/usr/bin/env python3
"""Publica Shorts en YouTube vía Zernio (29-12-2026; docs/youtube.md). APAGADO: youtube/config.json → "activo": false.

  python3 tools/youtube_publicar.py --probar        enseña el siguiente vídeo con su título y descripción, sin publicar
  python3 tools/youtube_publicar.py --cuentas       cuentas conectadas en Zernio (solo plataforma y cuántas)
  python3 tools/youtube_publicar.py                 publica UNO, si está activo

Solo sale lo que esté en youtube/cola.json, en ese orden (lista de slugs que Pol ha aprobado). Cada uno necesita posts/<slug>/youtube.json: {"titulo", "descripcion", "etiquetas"}.
El vídeo es posts/<slug>/reel.mp4. No sale nada de azar, ni con «Comenta PALABRA» en la voz: en YouTube no existe la respuesta por privado, así que se usan las versiones yt-* con otro cierre."""
import datetime as D, json, os, pathlib, re, sys
sys.path.insert(0, str(pathlib.Path(__file__).parent)); import tiktok_publicar as TK   # zernio(), AZAR
ROOT = pathlib.Path(__file__).resolve().parent.parent; Y = ROOT / "youtube"
leer = lambda n: json.loads((Y / n).read_text(encoding="utf-8"))

def errores(slug):
    c = ROOT / "posts" / slug; e = []
    if not re.fullmatch(r"[a-z0-9_-]+", slug): return ["slug no válido"]
    if not (c / "reel.mp4").exists(): e.append("falta reel.mp4")
    if not (c / "youtube.json").exists(): return e + ["falta youtube.json"]
    m = json.loads((c / "youtube.json").read_text(encoding="utf-8")); t, d = m.get("titulo", ""), m.get("descripcion", "")
    if not 15 <= len(t) <= 100: e.append(f"título de {len(t)} caracteres (15-100)")
    if re.search(r"[<>]", t + d): e.append("YouTube no admite < ni >")
    if len(d.encode()) > 5000: e.append("descripción demasiado larga")
    if "no es asesoramiento financiero" not in d.lower(): e.append("falta el aviso legal")
    if TK.AZAR.search(slug.replace("-", " ") + " " + t + " " + d): e.append("azar o lotería")
    for s in (ROOT / "generator" / "specs").glob(f"{slug}.json"):
        if re.search(r"\bcomenta\b", " ".join(x.get("voz") or "" for x in json.loads(s.read_text(encoding="utf-8"))["scenes"]), re.I): e.append("la voz dice «Comenta…»: en YouTube no llega ningún privado")
    return e

def main():
    cfg, hechos = leer("config.json"), leer("publicados.json"); P = hechos["publicados"]; probar = "--probar" in sys.argv
    if "--cuentas" in sys.argv:
        c = TK.zernio("GET", "/accounts").get("accounts", []); print("Cuentas en Zernio:", len(c), sorted(a.get("platform") for a in c)); return
    slug = next((s for s in leer("cola.json")["cola"] if s not in P), None)
    if not slug: print("Cola vacía"); return
    e = errores(slug)
    if e: sys.exit(f"{slug}: " + "; ".join(e))
    m = json.loads((ROOT / "posts" / slug / "youtube.json").read_text(encoding="utf-8")); print(f"→ {slug}\n{m['titulo']}\n\n{m['descripcion']}\n")
    if probar: return
    if not cfg["activo"]: print("YouTube está apagado (youtube/config.json)"); return
    ahora = D.datetime.now(D.timezone.utc); hoy = [v for v in P.values() if ahora - D.datetime.fromisoformat(v["fecha"]) < D.timedelta(hours=20 / cfg["al_dia"])]
    if hoy: print("Ya ha salido uno hace poco"); return
    ct = [a for a in TK.zernio("GET", "/accounts").get("accounts", []) if a.get("platform") == "youtube"]
    if len(ct) != 1: sys.exit(f"Cuentas de YouTube en Zernio: {len(ct)} (tiene que haber 1)")
    f = ROOT / "posts" / slug / "reel.mp4"; pre = TK.zernio("POST", "/media/presign", json={"filename": f"{slug}.mp4", "contentType": "video/mp4", "size": f.stat().st_size})
    with f.open("rb") as h: TK.requests.put(pre["uploadUrl"], data=h, headers={"Content-Type": "video/mp4"}, timeout=600).raise_for_status()
    r = TK.zernio("POST", "/posts", json={"content": m["descripcion"], "mediaItems": [{"type": "video", "url": pre["publicUrl"]}], "tags": m.get("etiquetas", []), "publishNow": True,
        "platforms": [{"platform": "youtube", "accountId": ct[0]["_id"], "platformSpecificData": {"title": m["titulo"], "visibility": cfg["visibilidad"], "categoryId": "27", "madeForKids": False, "containsSyntheticMedia": cfg["voz_sintetica"]}}]})
    P[slug] = {"fecha": ahora.isoformat(), "zernio_id": (r.get("post") or {}).get("_id", "ok")}; (Y / "publicados.json").write_text(json.dumps(hechos, ensure_ascii=False, indent=1) + "\n", encoding="utf-8"); print("Publicado en YouTube:", slug)

if __name__ == "__main__": main()
