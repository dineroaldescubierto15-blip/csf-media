#!/usr/bin/env python3
"""Diagnóstico: por qué Instagram cuenta comentarios en un Reel y la API no los devuelve (15-12-2026).
Prueba varias consultas sobre los Reels recientes y compara con comments_count. Solo lee; imprime recuentos,
ids, fechas y el principio del texto (los comentarios son públicos), nunca el token.
  IG_TOKEN=... python3 tools/diag_comentarios.py [n_reels]"""
import json, os, sys, urllib.request, urllib.parse, urllib.error

TOK = os.environ["IG_TOKEN"].strip()
N = int(sys.argv[1]) if len(sys.argv) > 1 else 4

def get(base, path, params):
    q = urllib.parse.urlencode(dict(params, access_token=TOK))
    try:
        with urllib.request.urlopen(f"{base}/{path}?{q}", timeout=60) as r:
            return json.load(r)
    except urllib.error.HTTPError as e:
        return {"_error": e.code, "_body": e.read().decode("utf-8", "replace")[:300]}

for ver in ("v22.0", "v23.0", "v24.0"):
    base = f"https://graph.instagram.com/{ver}"
    me = get(base, "me", {"fields": "id,username,account_type"})
    print("VER", ver, {k: me.get(k) for k in ("id", "username", "account_type", "_error")})
    if "_error" not in me:
        break
uid = me["id"]
ms = get(base, f"{uid}/media", {"fields": "id,caption,timestamp,media_product_type,comments_count", "limit": N})
for m in ms.get("data", []):
    mid = m["id"]
    print(f"\n== {m['timestamp']} {m.get('media_product_type')} comments_count={m.get('comments_count')} "
          f"«{(m.get('caption') or '')[:40]}» id={mid}")
    pruebas = {
        "comments(id,text,timestamp)": (f"{mid}/comments", {"fields": "id,text,timestamp", "limit": 50}),
        "comments(+from,replies)": (f"{mid}/comments", {"fields": "id,text,timestamp,from{id},replies{from{id}}", "limit": 50}),
        "comments(+username,like_count,hidden)": (f"{mid}/comments", {"fields": "id,text,timestamp,username,like_count,hidden", "limit": 50}),
        "comments sin fields": (f"{mid}/comments", {}),
        "media?fields=comments{...}": (mid, {"fields": "comments_count,comments.limit(50){id,text,timestamp,username,hidden}"}),
    }
    for nombre, (path, p) in pruebas.items():
        d = get(base, path, p)
        if "_error" in d:
            print(f"  {nombre}: ERROR {d['_error']} {d['_body'][:200]}"); continue
        datos = d.get("data") if "data" in d else (d.get("comments") or {}).get("data", [])
        print(f"  {nombre}: {len(datos or [])} comentarios; paging={list((d.get('paging') or (d.get('comments') or {}).get('paging') or {}).keys())}")
        for c in (datos or [])[:8]:
            print(f"     {c.get('timestamp')} hidden={c.get('hidden')} user={c.get('username')} «{(c.get('text') or '')[:40]}»")
