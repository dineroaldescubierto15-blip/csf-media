#!/usr/bin/env python3
"""Plantillas en dos mensajes (idea de Pol, 27-12-2026): 1) invitación a seguir con dos botones; 2) al tocar «Quiero mi plantilla»,
la plantilla del Reel y el enlace a todas. Sin webhook: se leen las conversaciones cada pocos segundos. Ver docs/respuestas.md.

  IG_TOKEN=... python3 tools/dm_boton.py --prueba [--minutos 60]   solo contesta a comentarios con la palabra de prueba (BOTON)
  IG_TOKEN=... python3 tools/dm_boton.py --toques [--minutos 58]   segundo mensaje a quien toca el botón (de fondo en responder-comentarios.yml)
  IG_TOKEN=... python3 tools/dm_boton.py --balance                solo lee: cuántos tocan y cuántos empiezan a seguir (prueba E19)
El primer mensaje lo envía responder_comentarios.py en los Reels con "boton": true en respuestas/claves.json.

El segundo mensaje llega a quien toca el botón, siga o no la cuenta (las normas de spam prohíben condicionar un regalo a seguir).
Registro público: solo recuentos y errores; nunca nombres, ids ni textos de nadie."""
import json, sys, time, datetime, os, re, urllib.parse, urllib.request
import responder_comentarios as R

BOTON = "Quiero mi plantilla"  # ≤ 20 caracteres; también es el texto que se busca en la conversación
PERFIL = "https://www.instagram.com/capital.sin.filtros/"
MARCA = "🎁 Todas las plantillas, gratis:"  # está en el segundo mensaje: si ya se envió, no se repite

def entrar(tok):
    """Devuelve (ig, conv, ids, tokconv). Token de Instagram: todo en /me. Token de Facebook: todo en la cuenta de Instagram."""
    uid = os.environ.get("IG_USER_ID", "").strip() or "17841428832055293"
    if tok.startswith("IG"):
        yo = R.call("GET", "me", {"fields": "user_id,id"}, tok); return yo["id"], yo["id"], {str(yo.get("id")), str(yo.get("user_id"))}, tok
    R.BASE = f"https://graph.facebook.com/{R.VER}"; R.call("GET", uid, {"fields": "id"}, tok)  # comprobado el 27-12-2026: <ig>/conversations funciona con este token
    return uid, uid, {uid}, tok

def texto(cfg):
    """Texto del botón. Cada regal té el seu (29-12-2026): al tocar-lo, el mateix text diu quina plantilla és, sense rellegir res."""
    return cfg.get("boton_texto") or BOTON

def por_boton(claves):
    """texto del botón (minúsculas) → configuración del regalo. El genérico solo cuenta si lo usa un único regalo."""
    m = {}
    for s, c in claves["reels"].items():
        if c.get("boton"): m.setdefault(texto(c).lower(), []).append(dict(c, _slug=s))
    return {k: L[-1] if len({x.get("web") for x in L}) == 1 else None for k, L in m.items()} | ({} if BOTON.lower() in m else {BOTON.lower(): None})

def primero(cfg, user=""):
    hola = f"¡@{user}, " if user else "¡"
    t = (f"{hola}{R.titulo(cfg)} ya está lista! 📩\n\n"
         "Cada día sale un reto de ahorro nuevo, con su plantilla gratis. Si no nos sigues, lo normal es que Instagram no te los enseñe.\n\n"
         f"👉 Sigue la cuenta y no te pierdas ninguno.\n📥 Toca «{texto(cfg)}» y te llega enseguida, con todas las demás.")
    return {"attachment": {"type": "template", "payload": {"template_type": "button", "text": t[:640], "buttons": [
        {"type": "web_url", "url": PERFIL, "title": "Seguir la cuenta"},
        {"type": "postback", "title": texto(cfg), "payload": "PLANTILLA|" + cfg.get("_slug", "")}]}}}

def segundo(cfg, sigue=None):
    enlace = cfg.get("web") or R.imagen(cfg)
    imp = f"\n\n🖨️ Para imprimir o guardar en el móvil:\n{R.imagen(cfg)}" if cfg.get("web") and cfg.get("recurso") else ""
    seg = "\n\nTodavía no nos sigues: dale a «Seguir» y mañana verás el reto nuevo 👉 " + PERFIL if sigue is False else ""
    return (f"Aquí tienes {R.titulo(cfg)} 📱\n{enlace}{imp}\n\n{MARCA}\n{R.HUB}{seg}\n\n"
            "¿Cuánto quieres ahorrar en 2027? Responde con tu cifra 👇\nContenido informativo, no es asesoramiento financiero.")

def cfg_de(texto, claves):
    """Qué plantilla se prometió: se lee en nuestro primer mensaje (no se guarda nada de nadie)."""
    c = [dict(v, _slug=s) for s, v in claves["reels"].items() if R.titulo(v) in (texto or "")]
    return max(c, key=lambda v: (len(R.titulo(v)), bool(v.get("web")))) if c else None

def propio(m, ids):
    f = m.get("from") or {}
    return str(f.get("id")) in ids or f.get("username") == "capital.sin.filtros"

def pulsados(me, pag, ids, tok, claves, n, detalle=False):
    d = R.call("GET", f"{pag}/conversations", {"platform": "instagram", "limit": 25, "fields": "id,updated_time,messages.limit(6){id,created_time,from,message}"}, tok)
    for conv in d.get("data", []):
        ms = (conv.get("messages") or {}).get("data", [])
        if detalle: n["propios"] = n.get("propios", 0) + any(propio(m, ids) for m in ms)
        if not ms: continue
        i = next((k for k, m in enumerate(ms) if not propio(m, ids) and (m.get("message") or "").strip().lower() == BOTON.lower()), None)
        if detalle and i is None and ms and not propio(ms[0], ids): n["otros"] = n.get("otros", 0) + 1
        if i is None or any(MARCA in (m.get("message") or "") for m in ms[:i]): continue
        quien = ms[i]["from"]["id"]
        cfg = next((c for c in (cfg_de(m.get("message"), claves) for m in ms[i + 1:]) if c), None) or claves.get("_defecto")
        if not cfg: n["sin_reel"] = n.get("sin_reel", 0) + 1; continue
        try: sigue = R.call("GET", quien, {"fields": "is_user_follow_business"}, tok).get("is_user_follow_business")
        except RuntimeError as e: sigue = None; print("perfil:", e)
        R.call("POST", f"{me}/messages", {"recipient": {"id": quien}, "message": {"text": segundo(cfg, sigue)}}, tok)
        n["segundos"] += 1; n["siguen" if sigue else "no_siguen" if sigue is False else "sin_dato"] = n.get("siguen" if sigue else "no_siguen" if sigue is False else "sin_dato", 0) + 1
        try: hace = (datetime.datetime.now(datetime.timezone.utc) - datetime.datetime.strptime(ms[i]["created_time"], "%Y-%m-%dT%H:%M:%S%z")).seconds
        except Exception: hace = -1
        print(f"SEGUNDO MENSAJE enviado {hace} s después del toque")

def toques(minutos, cada=3):
    """Bucle rápido: cada ~3 s mira qué conversaciones han cambiado y solo lee esas. Corre de fondo en responder-comentarios.yml."""
    tok = os.environ["IG_TOKEN"].strip(); me, pag, ids, tokc = entrar(tok); claves = json.loads((R.ROOT / "respuestas" / "claves.json").read_text(encoding="utf-8"))
    botones = por_boton(claves); es_toque = lambda m: not propio(m, ids) and (m.get("message") or "").strip().lower() in botones
    todas = {"regalo": "todas las plantillas", "web": R.HUB}; fin = time.time() + minutos * 60; visto, hecho, falla = {}, set(), {}; n = {"toques": 0, "siguen": 0, "no_siguen": 0, "sin_dato": 0, "errores": 0}; seg = []; uso = 0
    while time.time() < fin:
        t0 = time.time()
        try:
            url = f"{R.BASE}/{pag}/conversations?" + urllib.parse.urlencode({"platform": "instagram", "limit": 50 if not visto else 20, "fields": "id,updated_time", "access_token": tokc})
            with urllib.request.urlopen(url, timeout=30) as r:
                d = json.load(r)
                if time.time() > uso: print("uso de la API:", R.uso_api(r.headers), flush=True); uso = time.time() + 600
            for conv in d.get("data", []):
                if visto.get(conv["id"]) == conv["updated_time"]: continue
                ms = R.call("GET", conv["id"], {"fields": "messages.limit(8){id,created_time,from,message}"}, tokc).get("messages", {}).get("data", [])
                visto[conv["id"]] = conv["updated_time"]
                i = next((k for k, m in enumerate(ms) if es_toque(m)), None)
                if i is None or ms[i]["id"] in hecho or any(MARCA in (m.get("message") or "") for m in ms[:i]): continue
                hace = (datetime.datetime.now(datetime.timezone.utc) - datetime.datetime.strptime(ms[i]["created_time"], "%Y-%m-%dT%H:%M:%S%z")).total_seconds()
                if hace > 23 * 3600: continue  # fuera de la ventana de 24 h
                quien = ms[i]["from"]["id"]; cfg = botones[ms[i]["message"].strip().lower()] or next((c for c in (cfg_de(m.get("message"), claves) for m in ms[i + 1:]) if c), None) or todas; cfg = R.con_tablero(cfg, quien, tok)  # su tablero personal, como en el mensaje único
                try: sigue = R.call("GET", quien, {"fields": "is_user_follow_business"}, tok).get("is_user_follow_business")
                except RuntimeError: sigue = None
                try: R.call("POST", f"{me}/messages", {"recipient": {"id": quien}, "message": {"text": segundo(cfg, sigue)}}, tok)
                except RuntimeError as e:
                    n["errores"] += 1; falla[ms[i]["id"]] = falla.get(ms[i]["id"], 0) + 1; print("ERROR al enviar el segundo mensaje:", e, flush=True)
                    if falla[ms[i]["id"]] < 3: visto.pop(conv["id"], None)
                    continue
                hecho.add(ms[i]["id"]); n["toques"] += 1; n["siguen" if sigue else "no_siguen" if sigue is False else "sin_dato"] += 1; seg.append(round(hace)); print("segundo mensaje enviado", round(hace), "s después del toque ·", n, flush=True)
        except (RuntimeError, OSError, ValueError, KeyError) as e:
            n["errores"] += 1; print("ERROR en los toques:", type(e).__name__, str(e)[:160] if isinstance(e, RuntimeError) else "", flush=True); time.sleep(min(60, 5 * n["errores"]))
        lento = 30 if R.freno()["espera"] else cada  # con el límite de Instagram alcanzado, menos lecturas (31-12-2026)
        time.sleep(max(.5, lento - (time.time() - t0)))
    print("FIN toques", n, "segundos:", seg[-20:])

def formas():
    """Diagnóstico (solo lee, sin textos ni nombres): cómo devuelve la API nuestros mensajes con botones."""
    import collections
    tok = os.environ["IG_TOKEN"].strip(); me, pag, ids, tokc = entrar(tok); c = collections.Counter(); after = None; nc = 0
    for _ in range(12):
        d = R.call("GET", f"{pag}/conversations", {"platform": "instagram", "limit": 20, "fields": "id,updated_time,messages.limit(6){created_time,from,message,attachments,is_unsupported}", **({"after": after} if after else {})}, tokc)
        for conv in d.get("data", []):
            nc += 1; ms = (conv.get("messages") or {}).get("data", []); toca = any(not propio(m, ids) and (m.get("message") or "").strip().lower() == BOTON.lower() for m in ms)
            for m in ms:
                a = (m.get("attachments") or {}).get("data", []); x = m.get("message") or ""
                c[("nuestro" if propio(m, ids) else "suyo", "texto vacío" if not x else "ya está lista" if "ya está lista" in x else "segundo" if MARCA in x else "toque" if x.strip().lower() == BOTON.lower() else "otro texto", "adjuntos:" + "/".join(sorted({k for y in a for k in y}) or ["-"]), "claves:" + "/".join(sorted({k for y in a for k in (y.get("generic_template") or {})})), "hay toque" if toca else "")] += 1
        after = d.get("paging", {}).get("cursors", {}).get("after")
        if not after or not d.get("data"): break
    print("CONVERSACIONES", nc)
    for k, v in c.most_common(): print("FORMA", v, k)

def balance(dias=3):
    """¿Sirve el botón para ganar seguidores? (29-12-2026, prueba E19). Solo recuentos: invitaciones, toques, quién ya seguía al tocar y quién NO seguía entonces y ahora sí."""
    tok = os.environ["IG_TOKEN"].strip(); me, pag, ids, tokc = entrar(tok); desde = datetime.datetime.now(datetime.timezone.utc) - datetime.timedelta(days=dias)
    n = {"invitados": 0, "tocan": 0, "no_seguian_al_tocar": 0, "ahora_siguen": 0, "ya_no_se_sabe": 0}; after = None; TS = lambda s: datetime.datetime.strptime(s, "%Y-%m-%dT%H:%M:%S%z")
    botones = por_boton(json.loads((R.ROOT / "respuestas" / "claves.json").read_text(encoding="utf-8"))); es_toque = lambda m: not propio(m, ids) and (m.get("message") or "").strip().lower() in botones
    for _ in range(30):
        d = R.call("GET", f"{pag}/conversations", {"platform": "instagram", "limit": 25, "fields": "id,updated_time,messages.limit(10){created_time,from,message,attachments}", **({"after": after} if after else {})}, tokc)
        for conv in d.get("data", []):
            ms = (conv.get("messages") or {}).get("data", [])
            # la API devuelve vacío el texto de los mensajes con botones: se reconocen por el adjunto (comprobado el 29-12-2026 con --formas)
            if not any(propio(m, ids) and TS(m["created_time"]) >= desde and any(y.get("generic_template") for y in (m.get("attachments") or {}).get("data", [])) for m in ms): continue
            n["invitados"] += 1; toque = next((m for m in ms if es_toque(m)), None)
            if not toque: continue
            n["tocan"] += 1
            if not any("Todavía no nos sigues" in (m.get("message") or "") for m in ms): continue
            n["no_seguian_al_tocar"] += 1
            try: s = R.call("GET", toque["from"]["id"], {"fields": "is_user_follow_business"}, tok).get("is_user_follow_business")
            except RuntimeError: s = None
            n["ahora_siguen" if s else "ya_no_se_sabe"] += s is not False
        after = d.get("paging", {}).get("cursors", {}).get("after")
        if not after or not d.get("data") or TS(d["data"][-1]["updated_time"]) < desde: break
    print("BALANCE", dias, "días:", n)

def prueba(minutos, palabra="BOTON"):
    tok = os.environ["IG_TOKEN"].strip(); me, pag, ids, tokc = entrar(tok)
    claves = json.loads((R.ROOT / "respuestas" / "claves.json").read_text(encoding="utf-8"))
    caps = R.slug_por_caption(set(claves["reels"])); fin = time.time() + minutos * 60; n = {"primeros": 0, "segundos": 0}; k = 0; vistos = set(); antes = None
    while time.time() < fin:
        try:
            ms = R.call("GET", f"{me}/media", {"fields": "id,caption,timestamp", "limit": 8}, tok).get("data", []) if k % 8 == 0 else ms
            if k % 18 == 0:
                for m in ms: d = R.call("GET", m["id"], {"fields": "comments_count,comments.limit(50){id,text,timestamp}"}, tok); q = (d.get("comments") or {}).get("data", []); print("  ", (caps.get(R.caption_key(m.get("caption"))) or "?")[:7], "Instagram cuenta", d.get("comments_count"), "· la API entrega", len(q), "· último", max([c["timestamp"] for c in q], default="-")[:19], "· con palabra", sum(palabra in R.norm(c.get("text")).upper() for c in q))
            for m in ms:
                for c in R.call("GET", f"{m['id']}/comments", {"fields": "id,text,username,from{id},replies{from{id}}", "limit": 50}, tok).get("data", []) if k % 2 == 0 else []:
                    if c["id"] in vistos or not re.search(rf"\b{palabra}\b", R.norm(c.get("text")).upper()): continue
                    vistos.add(c["id"])
                    if any(str((r.get("from") or {}).get("id")) in ids for r in (c.get("replies") or {}).get("data", [])): print("comentario de prueba ya contestado"); continue
                    slug = caps.get(R.caption_key(m.get("caption"))); cfg = claves["reels"].get(slug) or claves["reels"]["csf-94_reel-reto-calendario-5738"]
                    cfg = dict(cfg, _slug=slug or ""); claves["_defecto"] = cfg
                    R.call("POST", f"{me}/messages", {"recipient": {"comment_id": c["id"]}, "message": primero(cfg, c.get("username") or "")}, tok); n["primeros"] += 1; print("PRIMER MENSAJE (con botones) aceptado por Instagram")
                    R.call("POST", f"{c['id']}/replies", {"message": R.publica(c["id"], cfg)}, tok)
            if k == 0: print("Conversaciones legibles:", len(R.call("GET", f"{pag}/conversations", {"platform": "instagram", "limit": 5, "fields": "id"}, tokc).get("data", [])))
            pulsados(me, pag, ids, tokc, claves, n, k == 0)
        except (RuntimeError, OSError) as e: print("ERROR:", e)
        if n != antes: print(datetime.datetime.utcnow().strftime("%H:%M:%S"), n, flush=True); antes = dict(n)
        k += 1; time.sleep(10)
    print("FIN", n)

if __name__ == "__main__":
    minutos = float(sys.argv[sys.argv.index("--minutos") + 1]) if "--minutos" in sys.argv else 60
    try: formas() if "--formas" in sys.argv else balance() if "--balance" in sys.argv else toques(minutos) if "--toques" in sys.argv else prueba(minutos) if "--prueba" in sys.argv else sys.exit(__doc__)
    except KeyboardInterrupt: print("Toques: fin de la pasada")
