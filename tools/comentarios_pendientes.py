#!/usr/bin/env python3
"""Comentarios sin contestar en TODOS los Reels, también las respuestas dentro de un hilo (25-12-2026: un «Completo» se quedó sin contestar).

  IG_TOKEN=… python3 tools/comentarios_pendientes.py [--dias 30] [--buscar completo] [--telegram]

Solo lee: no contesta a nadie. Los textos van únicamente a Pol por Telegram; en el registro (público) solo salen cuentas por Reel.
Un comentario está pendiente si la cuenta no ha respondido en su hilo después de él."""
import datetime, json, os, sys, urllib.parse, urllib.request
import responder_comentarios as R
A = sys.argv; op = lambda k, d: A[A.index(k) + 1] if k in A else d
TS = lambda s: datetime.datetime.strptime(s, "%Y-%m-%dT%H:%M:%S%z")


def todo(path, params, tok, tope=40):
    out, after = [], None
    for _ in range(tope):
        d = R.call("GET", path, dict(params, **({"after": after} if after else {})), tok); out += d.get("data", [])
        after = d.get("paging", {}).get("cursors", {}).get("after")
        if not after or not d.get("paging", {}).get("next"): break
    return out


def main():
    tok = os.environ["IG_TOKEN"].strip(); uid = os.environ.get("IG_USER_ID", "").strip() or "17841428832055293"; dias = int(op("--dias", 30)); busca = R.norm(op("--buscar", "")); yo = None
    for base, me in ((f"https://graph.instagram.com/{R.VER}", "me"), (f"https://graph.facebook.com/{R.VER}", uid)):
        R.BASE = base
        try: yo = R.call("GET", me, {"fields": "id,username"}, tok); break
        except RuntimeError: pass
    if not yo: sys.exit("El token no funciona")
    mio = lambda c: (c.get("from") or {}).get("id") == yo["id"] or c.get("username") == yo.get("username")
    hoy = datetime.datetime.now(datetime.timezone.utc); caps = R.slug_por_caption(); pend, det, tot, falta, todos = [], [], [], [], op("--todos", "").split(",")  # --todos csf-94_,csf-118: además, todos los comentarios de esos Reels (análisis)
    claves = json.loads((R.ROOT / "respuestas" / "claves.json").read_text(encoding="utf-8"))   # el aviso de retraso no cuenta como respuesta
    for m in todo(f"{yo['id']}/media", {"fields": "id,caption,timestamp,permalink,comments_count", "limit": 50}, tok, 6):
        if not m.get("comments_count"): continue
        slug = caps.get(R.caption_key(m.get("caption")), "?")[:7]; n = {"primer": 0, "hilo": 0, "pend1": 0, "pend2": 0, "busca": 0, "retraso": 0, "doble": 0}
        try: C = todo(f"{m['id']}/comments", {"fields": "id,text,timestamp,username,from{id},replies.limit(50){id,text,timestamp,username,from{id}}", "limit": 50}, tok)
        except RuntimeError as e: print(slug, "error:", str(e)[:120]); continue
        if slug in todos: tot.append({"reel": slug, "c": [{"u": c.get("username"), "t": c.get("text"), "f": c["timestamp"], "r": [{"yo": mio(r), "t": r.get("text"), "f": r["timestamp"]} for r in (c.get("replies") or {}).get("data", [])]} for c in C if not mio(c)]})
        for c in C:
            n["primer"] += 1; H = sorted((c.get("replies") or {}).get("data", []), key=lambda r: r["timestamp"]); n["hilo"] += len(H); rt = [r for r in H if mio(r) and R.es_retraso(r.get("text"), claves)]; n["retraso"] += bool(rt); n["doble"] += len(rt) > 1; ult = max([TS(r["timestamp"]) for r in H if mio(r) and r not in rt], default=None)
            for nivel, x in [(1, c)] + [(2, r) for r in H]:
                if mio(x): continue
                if busca and busca in R.norm(x.get("text")): n["busca"] += 1
                t = TS(x["timestamp"])
                if (ult is None or t > ult) and (hoy - t).days < dias: n[f"pend{nivel}"] += 1; pend.append((t, slug, nivel, x.get("username") or "?", x.get("text") or "", m.get("permalink", ""))); det.append({"id": x["id"], "raiz": c["id"], "reel": slug, "nivel": nivel, "fecha": x["timestamp"], "user": x.get("username"), "hilo": [{"yo": mio(r), "user": r.get("username"), "t": r.get("text"), "f": r["timestamp"]} for r in [c] + H]})
        # Comentarios que Instagram cuenta y la API no entrega (27-12-2026: «Cinco» a secas en csf-165; docs/respuestas.md)
        nl = m["comments_count"] - n["primer"] - n["hilo"]
        if nl >= 5 and (hoy - TS(m["timestamp"])).days < dias: falta.append((slug, nl, m.get("permalink", "")))
        print(f"{slug}: Instagram cuenta {m['comments_count']} · leídos {n['primer']} + {n['hilo']} en hilos · sin contestar {n['pend1']} + {n['pend2']} en hilos" + (f" · con la palabra buscada {n['busca']}" if busca else "") + (f" · con aviso de retraso {n['retraso']} (repetidos {n['doble']})" if n["retraso"] else ""))
    print(f"TOTAL sin contestar ({dias} días): {len(pend)}")
    if "--json" in A: json.dump({"pend": det, "todos": tot} if tot else det, open(op("--json", ""), "w"), ensure_ascii=False)  # con textos: solo sale cifrado (stats_crypto.py)
    print("No entregados por la API:", ", ".join(f"{s} {n}" for s, n, _ in falta) or "ninguno")
    if "--telegram" in A and (pend or falta):
        pend.sort(reverse=True); L = [f"💬 Comentaris sense contestar ({len(pend)})\n"] + [f"• {s} · @{u}{' (dins d’un fil)' if v == 2 else ''}, {t:%d-%m}: «{x[:140]}»\n{p}" for t, s, v, u, x, p in pend[:25]]
        if falta: L = ["⚠️ Instagram no em deixa llegir alguns comentaris: s'han de contestar des de l'app"] + [f"• {s}: uns {n}\n{p}" for s, n, p in falta] + [""] + (L if pend else [])
        d = urllib.parse.urlencode({"chat_id": os.environ["CSF_TG_CHAT"].strip(), "text": "\n".join(L)[:4000], "disable_web_page_preview": "true"}).encode(); urllib.request.urlopen(f"https://api.telegram.org/bot{os.environ['CSF_TG_TOKEN'].strip()}/sendMessage", d, timeout=30).read(); print("Enviado a Pol por Telegram")


if __name__ == "__main__": main()
