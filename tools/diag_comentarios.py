#!/usr/bin/env python3
"""Diagnóstico: por qué Instagram cuenta comentarios en un Reel y la API no los devuelve (15-12-2026).
Prueba varias consultas sobre los Reels recientes y compara con comments_count. Solo lee; imprime recuentos,
ids, fechas y el principio del texto (los comentarios son públicos), nunca el token.
  IG_TOKEN=... python3 tools/diag_comentarios.py [n_reels]"""
import json, os, sys, urllib.request, urllib.parse, urllib.error

TOK = os.environ["IG_TOKEN"].strip()
N = int(sys.argv[1]) if len(sys.argv) > 1 and sys.argv[1].isdigit() else 4

def get(base, path, params):
    q = urllib.parse.urlencode(dict(params, access_token=TOK))
    try:
        with urllib.request.urlopen(f"{base}/{path}?{q}", timeout=60) as r:
            return json.load(r)
    except urllib.error.HTTPError as e:
        return {"_error": e.code, "_body": e.read().decode("utf-8", "replace")[:300]}

UID = os.environ.get("IG_USER_ID", "").strip() or "17841428832055293"
for base, who in (("https://graph.instagram.com/v22.0", "me"), ("https://graph.facebook.com/v22.0", UID)):
    me = get(base, who, {"fields": "id,username"})
    if "_error" not in me and "--permisos" in sys.argv:
        print("permisos:", get(base, "me/permissions", {}), "app:", get(base, "app", {}))
    print("API", base.split("/")[2], {k: me.get(k) for k in ("id", "username", "_error")})
    if "_error" not in me:
        break
uid = me["id"]
if "--uno" in sys.argv:  # un Reel, todas las vías (27-12-2026, csf-175: Instagram contaba 7 y la API, 0)
    mid = sys.argv[sys.argv.index("--uno") + 1]
    ver = lambda n, d: print(f"{n:46s}", d.get("_error") and (d["_error"], d["_body"][:150]) or [((c.get("text") or "")[:24], len((c.get("replies") or {}).get("data", []))) for c in d.get("data", [])])
    print(get(base, mid, {"fields": "comments_count,like_count,is_comment_enabled,media_product_type,timestamp,permalink"}))
    F = "id,text,timestamp,hidden,replies{id,text}"
    for v in ("v19.0", "v21.0", "v22.0", "v23.0", "v24.0", "v25.0"):
        b = base.rsplit("/", 1)[0] + "/" + v; ver(v + " /comments", get(b, f"{mid}/comments", {"fields": F, "limit": 50}))
    for n, pr in (("sin campos", {}), ("filter=stream", {"filter": "stream", "fields": F}), ("order=chronological", {"order": "chronological", "fields": F}), ("reverse", {"order": "reverse_chronological", "fields": F}), ("limit 1", {"limit": 1})): ver(n, get(base, f"{mid}/comments", pr))
    d = get(base, mid, {"fields": "comments.limit(50){" + F + "}"}); ver("anidada", d.get("comments", d if "_error" in d else {}))
    if "--vigila" in sys.argv:  # 12 min: avisa cuando cambia lo que entrega la API en los 6 últimos Reels
        import time; prev = {}
        for _ in range(30):
            for m in get(base, f"{uid}/media", {"fields": "id,caption,comments_count,comments.limit(50){id,text,timestamp,replies{id}}", "limit": 6}).get("data", []):
                q = (m.get("comments") or {}).get("data", []); v = (m["comments_count"], len(q))
                if prev.get(m["id"]) != v: prev[m["id"]] = v; print(time.strftime("%H:%M:%S"), (m.get("caption") or "")[:26], "· cuenta", v[0], "· entrega", v[1], "·", [((c.get("text") or "")[:20], c["timestamp"][11:19]) for c in q[:3]], flush=True)
            time.sleep(20)
        sys.exit()
    d = get(base, uid, {"fields": "media.limit(1){comments_count,comments{" + F + "}}"}); print("desde la cuenta:", str(d)[:300])
    sys.exit()
ms = get(base, f"{uid}/media", {"fields": "id,caption,timestamp,media_product_type,comments_count", "limit": N})
for m in ms.get("data", []):
    mid = m["id"]
    print(f"\n== {m['timestamp']} {m.get('media_product_type')} comments_count={m.get('comments_count')} "
          f"«{(m.get('caption') or '')[:40]}» id={mid}")
    if "--versiones" in sys.argv and m.get("comments_count"):
        for v in ("v17.0", "v19.0", "v21.0", "v22.0", "v24.0"):
            b2 = base.rsplit("/", 1)[0] + "/" + v
            for extra in ({}, {"order": "chronological"}, {"filter": "toplevel"}, {"filter": "stream"}):
                d = get(b2, f"{mid}/comments", dict({"fields": "id,timestamp", "limit": 50}, **extra))
                print(f"  {v} {extra}: {len(d.get('data', []))}" + (f" ERROR {d.get('_body','')[:120]}" if "_error" in d else ""))
        continue
    if "--vias" in sys.argv:  # 27-12-2026: «Cinco» a secas no llega y «5» o «Cinco gracias» sí. Solo recuentos.
        if (m.get("comments_count") or 0) < 20: continue
        import collections, re as _re
        def lee(b, path, p, clave=None):
            ids, after, pag, err = {}, None, 0, ""
            while pag < 14:
                d = get(b, path, dict(p, **({"after": after} if after else {}))); pag += 1
                if "_error" in d: err = d["_body"][:140]; break
                if clave: d = d.get(clave) or {}
                ids.update({c["id"]: c for c in d.get("data", [])}); after = d.get("paging", {}).get("cursors", {}).get("after")
                if clave or not after or not d.get("paging", {}).get("next"): break
            return ids, err
        ref, _ = lee(base, f"{mid}/comments", {"fields": "id,text", "limit": 50})
        tx = collections.Counter(_re.sub(r"\s+", " ", (c.get("text") or "")).strip() for c in ref.values()); print("  referencia:", len(ref), "· textos repetidos:", {t[:14]: n for t, n in tx.items() if n > 1})
        raiz = base.rsplit("/", 1)[0]
        for nom, b, path, p, cl in [(v, f"{raiz}/{v}", f"{mid}/comments", {"fields": "id", "limit": 100}, None) for v in ("v19.0", "v21.0", "v23.0", "v24.0", "v25.0")] + [
            ("anidado", base, mid, {"fields": "comments.limit(100){id}"}, "comments"), ("filter=stream", base, f"{mid}/comments", {"fields": "id", "limit": 50, "filter": "stream"}, None),
            ("filter=toplevel", base, f"{mid}/comments", {"fields": "id", "limit": 50, "filter": "toplevel"}, None), ("sin fields", base, f"{mid}/comments", {}, None), ("limit 5", base, f"{mid}/comments", {"fields": "id", "limit": 5}, None)]:
            ids, err = lee(b, path, p, cl); print(f"  {nom}: {len(ids)}, nuevos {len(set(ids) - set(ref))} {err}")
        continue
    if "--completo" in sys.argv:  # 27-12-2026: todas las páginas por cada vía; ¿alguna devuelve los que faltan?
        if (m.get("comments_count") or 0) < 20: continue
        base_ids = set()
        for nom, extra in (("normal", {}), ("cronológico", {"order": "chronological"}), ("inverso", {"order": "reverse_chronological"}), ("lotes de 10", {"limit": 10}), ("sin next", {"_seguir": 1})):
            seguir = extra.pop("_seguir", None); ids, after, pag, d = {}, None, 0, {}
            while pag < 60:
                d = get(base, f"{mid}/comments", dict({"fields": "id,timestamp,hidden,parent_id", "limit": 50}, **extra, **({"after": after} if after else {})))
                if "_error" in d: print("   ERROR", d["_body"][:160]); break
                pag += 1; ids.update({c["id"]: c for c in d.get("data", [])})
                nuevo = d.get("paging", {}).get("cursors", {}).get("after")
                if not nuevo or nuevo == after or not (seguir or d.get("paging", {}).get("next")): break
                after = nuevo
            base_ids = base_ids or set(ids); ts = sorted(c["timestamp"] for c in ids.values())
            print(f"  {nom}: {len(ids)} en {pag} páginas, {len(set(ids) - base_ids)} nuevos, ocultos {sum(bool(c.get('hidden')) for c in ids.values())}, {ts[0] if ts else '-'} → {ts[-1] if ts else '-'}")
        continue
    if "--rapido" in sys.argv:
        d = get(base, f"{mid}/comments", {"fields": "id,timestamp", "limit": 50})
        print(f"  API: {len(d.get('data', []))} de primer nivel" + (f" ERROR {d.get('_body','')[:150]}" if "_error" in d else "")); continue
    pruebas = {
        "comments(id,text,timestamp)": (f"{mid}/comments", {"fields": "id,text,timestamp", "limit": 50}),
        "comments(+from,replies)": (f"{mid}/comments", {"fields": "id,text,timestamp,from{id},replies{from{id}}", "limit": 50}),
        "comments(+username,like_count,hidden)": (f"{mid}/comments", {"fields": "id,text,timestamp,like_count,hidden", "limit": 50}),
        "comments sin fields": (f"{mid}/comments", {}),
        "media?fields=comments{...}": (mid, {"fields": "comments_count,comments.limit(50){id,text,timestamp,hidden}"}),
    }
    for nombre, (path, p) in pruebas.items():
        d = get(base, path, p)
        if "_error" in d:
            print(f"  {nombre}: ERROR {d['_error']} {d['_body'][:200]}"); continue
        datos = d.get("data") if "data" in d else (d.get("comments") or {}).get("data", [])
        print(f"  {nombre}: {len(datos or [])} comentarios; paging={list((d.get('paging') or (d.get('comments') or {}).get('paging') or {}).keys())}")
        if datos: print(f"     más reciente: {datos[0].get('timestamp')}")
