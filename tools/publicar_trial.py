#!/usr/bin/env python3
"""Sube un Reel de prueba (Trial Reel) por la API oficial de Meta (trial_params, desde el 3-12-2025). Guía: docs/trial-reels.md §3
  IG_TOKEN=... python3 tools/publicar_trial.py probar <slug>     crea el contenedor y mira si Instagram lo acepta; NO publica (caduca solo en 24 h)
  IG_TOKEN=... python3 tools/publicar_trial.py publicar <slug>   lo publica como prueba: solo lo ven no seguidores, no sale en el perfil
Solo slugs trial-*. Modo MANUAL: Instagram nunca lo pasa a los seguidores por su cuenta (lo decide Pol en la app; no hay API para eso).
Guarda en trials/publicados.json el id del vídeo: así se leen sus estadísticas y sus comentarios aunque no salga en la lista del perfil."""
import datetime, json, os, pathlib, re, sys, time, urllib.error, urllib.parse, urllib.request
ROOT = pathlib.Path(__file__).resolve().parent.parent; REG = ROOT / "trials" / "publicados.json"; VER = "v25.0"

def call(method, url, params):
    q = urllib.parse.urlencode(params)
    req = urllib.request.Request(url if method == "POST" else url + "?" + q, data=q.encode() if method == "POST" else None, method=method)
    try:
        with urllib.request.urlopen(req, timeout=120) as r:
            return json.load(r)
    except urllib.error.HTTPError as e:
        try: x = json.loads(e.read()).get("error", {})
        except ValueError: x = {}
        sys.exit(f"Instagram dice que no: HTTP {e.code} · código {x.get('code')}/{x.get('error_subcode')} · {x.get('message')} · {x.get('error_user_title') or ''} {x.get('error_user_msg') or ''}")

def main():
    modo, slug = sys.argv[1], sys.argv[2]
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
    cid = call("POST", f"{base}/{uid}/media", p)["id"]
    for _ in range(60):
        st = call("GET", f"{base}/{cid}", {"fields": "status_code,status", "access_token": tok})
        if st.get("status_code") == "FINISHED": break
        if st.get("status_code") in ("ERROR", "EXPIRED"): sys.exit(f"Instagram no ha procesado el vídeo: {st.get('status')}")
        time.sleep(8)
    else: sys.exit("El vídeo tarda demasiado en procesarse")
    if modo == "probar":
        print(f"PRUEBA OK: Instagram acepta {slug} como Reel de prueba. No se ha publicado."); return
    mid = call("POST", f"{base}/{uid}/media_publish", {"creation_id": cid, "access_token": tok})["id"]
    link = call("GET", f"{base}/{mid}", {"fields": "permalink", "access_token": tok}).get("permalink")
    reg["publicados"][slug] = {"media_id": mid, "permalink": link, "fecha": datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds")}
    REG.parent.mkdir(exist_ok=True); REG.write_text(json.dumps(reg, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"PUBLICADO COMO PRUEBA: {slug} · {link}")

if __name__ == "__main__":
    main()
