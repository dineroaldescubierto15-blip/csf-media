#!/usr/bin/env python3
"""Publica YA un Reel en @capital.sin.filtros, solo cuando Pol lo pide (p. ej. "penja el següent ara").

Uso (workflow .github/workflows/publicar-ahora.yml, a mano): IG_TOKEN=... python3 tools/publicar_reel.py <slug>
Lee posts/<slug>/post.json (caption y video_url) y hace lo mismo que el escenario de Make: Reel con su portada
propia (portada.jpg; si no hay, el fotograma de 2,5 s) y también en el feed. Después hay que marcar el registro del data store como publicado
(estado "publicado", publicado_en = ahora), como hace Make, para que no se vuelva a publicar.
"""
import json, os, sys, time, pathlib, urllib.request, urllib.parse, urllib.error

ROOT = pathlib.Path(__file__).resolve().parent.parent
VER = "v22.0"

def call(method, url, params):
    data = urllib.parse.urlencode(params).encode() if method == "POST" else None
    if method == "GET":
        url += "?" + urllib.parse.urlencode(params)
    try:
        with urllib.request.urlopen(urllib.request.Request(url, data=data, method=method), timeout=120) as r:
            return json.load(r)
    except urllib.error.HTTPError as e:
        sys.exit(f"Error de Instagram: HTTP {e.code}: {e.read().decode('utf-8', 'replace')[:300]}")

def main():
    slug = sys.argv[1]
    tok = os.environ["IG_TOKEN"].strip()
    uid = os.environ.get("IG_USER_ID", "").strip() or "17841428832055293"
    post = json.loads((ROOT / "posts" / slug / "post.json").read_text(encoding="utf-8"))
    base = f"https://graph.facebook.com/{VER}" if not tok.startswith("IG") else f"https://graph.instagram.com/{VER}"
    c = call("POST", f"{base}/{uid}/media", {"media_type": "REELS", "video_url": post["video_url"], "caption": post["caption"],
                                             **({"cover_url": post["cover_url"]} if str(post.get("cover_url", "")).endswith("portada.jpg") else {"thumb_offset": 2500}), "share_to_feed": "true", "access_token": tok})
    cid = c["id"]
    for _ in range(60):
        st = call("GET", f"{base}/{cid}", {"fields": "status_code,status", "access_token": tok})
        if st.get("status_code") == "FINISHED":
            break
        if st.get("status_code") in ("ERROR", "EXPIRED"):
            sys.exit(f"Instagram no ha procesado el vídeo: {st}")
        time.sleep(10)
    else:
        sys.exit("El vídeo tarda demasiado en procesarse")
    p = call("POST", f"{base}/{uid}/media_publish", {"creation_id": cid, "access_token": tok})
    print(f"PUBLICADO: {slug}")

if __name__ == "__main__":
    main()
