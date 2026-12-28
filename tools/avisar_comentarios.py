#!/usr/bin/env python3
"""Un comentario NUESTRO en un Reel nuestro, para quien comentó y la API no entrega (28-12-2026, csf-175: «Sobres» a secas no llega y «Sobres, gracias» sí; docs/respuestas.md).
  IG_TOKEN=… python3 tools/avisar_comentarios.py <slug> "<texto>" [--en <id de un comentario nuestro>]   publica; con --en, responde dentro de ese comentario (p. ej. para mencionar a la gente)
Solo con el visto bueno de Pol. Nunca en cuentas ajenas. No repite: si ya hay un comentario nuestro con el mismo texto, no hace nada."""
import os, sys
import responder_comentarios as R

def main():
    slug, texto = sys.argv[1], sys.argv[2].strip(); padre = sys.argv[sys.argv.index("--en") + 1] if "--en" in sys.argv else None
    tok = os.environ["IG_TOKEN"].strip(); uid = os.environ.get("IG_USER_ID", "").strip() or "17841428832055293"; yo = None
    for base, me in ((f"https://graph.instagram.com/{R.VER}", "me"), (f"https://graph.facebook.com/{R.VER}", uid)):
        R.BASE = base
        try: yo = R.call("GET", me, {"fields": "id,username"}, tok); break
        except RuntimeError: pass
    if not yo or not 5 < len(texto) <= 1000: sys.exit("El token no funciona o el texto no vale")
    caps, p, m = R.slug_por_caption(), {"fields": "id,caption,permalink", "limit": 50}, None
    for _ in range(4):
        d = R.call("GET", f"{yo['id']}/media", p, tok); m = next((x for x in d.get("data", []) if caps.get(R.caption_key(x.get("caption"))) == slug), None); a = d.get("paging", {}).get("cursors", {}).get("after")
        if m or not a: break
        p["after"] = a
    if not m: sys.exit(f"No encuentro {slug} publicado")
    C = R.call("GET", f"{m['id']}/comments", {"fields": "id,text,username,replies{text,username}", "limit": 50}, tok).get("data", [])
    mios = [c for c in C if c.get("username") == yo["username"]]
    if any(texto == (c.get("text") or "").strip() for c in mios + [r for c in C for r in (c.get("replies") or {}).get("data", []) if r.get("username") == yo["username"]]): print("Ya estaba publicado: no se repite"); return
    if padre and padre not in [c["id"] for c in mios]: sys.exit("--en tiene que ser un comentario nuestro de este Reel")
    r = R.call("POST", f"{padre}/replies" if padre else f"{m['id']}/comments", {"message": texto}, tok); print("Publicado en", m["permalink"], "· id", r.get("id"))

if __name__ == "__main__": main()
