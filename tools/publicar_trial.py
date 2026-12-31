#!/usr/bin/env python3
"""Sube un Reel de prueba (Trial Reel) por la API oficial de Meta (trial_params, desde el 3-12-2025). Guía: docs/trial-reels.md §3
  IG_TOKEN=... python3 tools/publicar_trial.py probar <slug>     crea el contenedor y mira si Instagram lo acepta; NO publica (caduca solo en 24 h)
  IG_TOKEN=... python3 tools/publicar_trial.py publicar <slug>   lo publica como prueba: solo lo ven no seguidores, no sale en el perfil
  IG_TOKEN=... python3 tools/publicar_trial.py estado todos      solo lee: ¿salen en la lista de la cuenta?, ¿se leen sus comentarios y estadísticas?
Solo slugs trial-*. Modo MANUAL: Instagram nunca lo pasa a los seguidores por su cuenta (lo decide Pol en la app; no hay API para eso).
Guarda en trials/publicados.json el id del vídeo: así se leen sus estadísticas y sus comentarios aunque no salga en la lista del perfil."""
import datetime, json, os, pathlib, re, sys, time, urllib.error, urllib.parse, urllib.request
ROOT = pathlib.Path(__file__).resolve().parent.parent; REG = ROOT / "trials" / "publicados.json"; VER = "v25.0"

def call(method, url, params, intentos=6):
    q = urllib.parse.urlencode(params)
    req = urllib.request.Request(url if method == "POST" else url + "?" + q, data=q.encode() if method == "POST" else None, method=method)
    try:
        with urllib.request.urlopen(req, timeout=120) as r:
            return json.load(r)
    except urllib.error.HTTPError as e:
        try: x = json.loads(e.read()).get("error", {})
        except ValueError: x = {}
        if x.get("code") in (4, 17, 32, 613) and intentos > 1:   # límite de uso de la app: no se ha hecho nada; se espera y se repite (31-12-2026)
            print("Límite de uso de Instagram: espero 90 s"); time.sleep(90); return call(method, url, params, intentos - 1)
        sys.exit(f"Instagram dice que no: HTTP {e.code} · código {x.get('code')}/{x.get('error_subcode')} · {x.get('message')} · {x.get('error_user_title') or ''} {x.get('error_user_msg') or ''}")

def leer(url, params):
    try:
        with urllib.request.urlopen(url + "?" + urllib.parse.urlencode(params), timeout=60) as r: return json.load(r)
    except urllib.error.HTTPError as e:
        try: return {"_error": json.loads(e.read())["error"].get("message", "")[:160]}
        except (ValueError, KeyError): return {"_error": f"HTTP {e.code}"}

def estado():
    tok = os.environ["IG_TOKEN"].strip(); uid = os.environ.get("IG_USER_ID", "").strip() or "17841428832055293"
    base = f"https://graph.{'instagram' if tok.startswith('IG') else 'facebook'}.com/{VER}"; a = {"access_token": tok}
    L = [m["id"] for m in leer(f"{base}/{uid}/media", {"fields": "id", "limit": 25, **a}).get("data", [])]
    for s, x in (json.loads(REG.read_text(encoding="utf-8"))["publicados"] if REG.exists() else {}).items():
        i = x["media_id"]; m = leer(f"{base}/{i}", {"fields": "permalink,timestamp,media_product_type,comments_count,is_comment_enabled", **a})
        c = leer(f"{base}/{i}/comments", {"fields": "id", "limit": 50, **a}); n = leer(f"{base}/{i}/insights", {"metric": "views,reach,shares,ig_reels_avg_watch_time,reels_skip_rate", **a})
        print(f"{s} · en la lista: {'sí' if i in L else 'no'} · {m} · comentarios leídos: {c.get('_error') or len(c.get('data', []))} · datos: {n.get('_error') or {k['name']: (k.get('values') or [{}])[0].get('value') for k in n.get('data', [])}}")

def recuperar(slug, enlace):
    """Anota un Reel ya publicado cuyo registro se perdió: busca su id por el enlace. No publica nada."""
    tok = os.environ["IG_TOKEN"].strip(); uid = os.environ.get("IG_USER_ID", "").strip() or "17841428832055293"
    url = f"https://graph.{'instagram' if tok.startswith('IG') else 'facebook'}.com/{VER}/{uid}/media"
    cod = re.search(r"/reel/([\w-]+)", enlace)[1]
    for m in call("GET", url, {"fields": "id,permalink,timestamp", "limit": 25, "access_token": tok}).get("data", []):
        if f"/{cod}/" in m.get("permalink", ""):
            reg = json.loads(REG.read_text(encoding="utf-8"))
            reg["publicados"].setdefault(slug, {"media_id": m["id"], "permalink": m["permalink"], "fecha": m["timestamp"]})
            REG.write_text(json.dumps(reg, ensure_ascii=False, indent=1) + "\n", encoding="utf-8"); print(f"RECUPERADO: {slug} · {m['id']}"); return
    sys.exit("No sale en la lista de vídeos de la cuenta")

def calienta(url):
    """Descarga el archivo una vez para que la CDN lo tenga listo cuando lo pida Instagram."""
    if not url: return
    try:
        with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"}), timeout=60) as r: print(f"CDN {r.status} · {r.headers.get('Content-Type')} · {len(r.read()) / 1e6:.1f} MB")
    except Exception as e: print(f"CDN: {type(e).__name__} {getattr(e, 'code', '')} {url[-60:]}")

def main():
    modo, slug = sys.argv[1], sys.argv[2]
    if modo == "estado": return estado()
    if modo == "recuperar": return recuperar(slug, sys.argv[3])
    if modo not in ("probar", "publicar") or not re.fullmatch(r"trial-[a-z0-9-]+", slug):
        sys.exit("Uso: publicar_trial.py probar|publicar trial-…")
    reg = json.loads(REG.read_text(encoding="utf-8")) if REG.exists() else {"publicados": {}}
    if slug in reg["publicados"]:
        sys.exit(f"{slug} ya se publicó el {reg['publicados'][slug]['fecha']}")
    tok = os.environ["IG_TOKEN"].strip(); uid = os.environ.get("IG_USER_ID", "").strip() or "17841428832055293"
    base = f"https://graph.{'instagram' if tok.startswith('IG') else 'facebook'}.com/{VER}"
    post = json.loads((ROOT / "posts" / slug / "post.json").read_text(encoding="utf-8"))
    p = {"media_type": "REELS", "video_url": post["video_url"], "caption": post["caption"], "trial_params": json.dumps({"graduation_strategy": "MANUAL"}), "access_token": tok}
    p.update({"cover_url": post["cover_url"]} if str(post.get("cover_url", "")).endswith("portada.jpg") else {"thumb_offset": 2500})
    # 30-12-2026: a veces Instagram no puede bajar el vídeo a la primera (error 2207052, la CDN aún no lo tiene). Se calienta la CDN y se reintenta; hasta media_publish no hay nada publicado
    calienta(post["video_url"]); calienta(p.get("cover_url")); fin = ""
    for intento in range(4):
        if intento: print(f"Intento {intento + 1}: {fin}"); time.sleep(25); calienta(post["video_url"])
        cid = call("POST", f"{base}/{uid}/media", p)["id"]; fin = "El vídeo tarda demasiado en procesarse"
        for _ in range(45):
            st = call("GET", f"{base}/{cid}", {"fields": "status_code,status", "access_token": tok})
            if st.get("status_code") == "FINISHED": fin = ""; break
            if st.get("status_code") in ("ERROR", "EXPIRED"): fin = f"Instagram no ha procesado el vídeo: {st.get('status')}"; break
            time.sleep(4)
        if not fin or "2207052" not in fin: break
    if fin: sys.exit(fin)
    if modo == "probar":
        print(f"PRUEBA OK: Instagram acepta {slug} como Reel de prueba. No se ha publicado."); return
    mid = call("POST", f"{base}/{uid}/media_publish", {"creation_id": cid, "access_token": tok})["id"]
    link = leer(f"{base}/{mid}", {"fields": "permalink", "access_token": tok}).get("permalink")
    reg["publicados"][slug] = {"media_id": mid, "permalink": link, "fecha": datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds"), **({"franja": os.environ["FRANJA"]} if os.environ.get("FRANJA") else {})}
    REG.parent.mkdir(exist_ok=True); REG.write_text(json.dumps(reg, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"PUBLICADO COMO PRUEBA: {slug} · {link}")

if __name__ == "__main__":
    main()
