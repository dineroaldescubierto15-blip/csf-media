#!/usr/bin/env python3
"""Plantillas en dos mensajes (idea de Pol, 27-12-2026): 1) invitación a seguir con dos botones; 2) al tocar «Quiero mi plantilla»,
la plantilla del Reel y el enlace a todas. Sin webhook: se leen las conversaciones cada pocos segundos. Ver docs/respuestas.md.

  IG_TOKEN=... python3 tools/dm_boton.py --prueba [--minutos 60]   solo contesta a comentarios con la palabra de prueba (BOTON)

El segundo mensaje llega a quien toca el botón, siga o no la cuenta (las normas de spam prohíben condicionar un regalo a seguir).
Registro público: solo recuentos y errores; nunca nombres, ids ni textos de nadie."""
import json, sys, time, datetime, os, re
import responder_comentarios as R

BOTON = "Quiero mi plantilla"  # ≤ 20 caracteres; también es el texto que se busca en la conversación
PERFIL = "https://www.instagram.com/capital.sin.filtros/"
MARCA = "🎁 Todas las plantillas, gratis:"  # está en el segundo mensaje: si ya se envió, no se repite

def entrar(tok):
    """Devuelve (ig, conv, ids, tokconv). Token de Instagram: todo en /me. Token de Facebook: comentarios y envíos en la cuenta de Instagram y conversaciones en la página vinculada."""
    uid = os.environ.get("IG_USER_ID", "").strip() or "17841428832055293"
    if tok.startswith("IG"):
        yo = R.call("GET", "me", {"fields": "user_id,id"}, tok); return yo["id"], yo["id"], {str(yo.get("id")), str(yo.get("user_id"))}, tok
    R.BASE = f"https://graph.facebook.com/{R.VER}"; R.call("GET", uid, {"fields": "id"}, tok)
    for ruta in ("me/accounts", "me"):  # token de usuario o ya de página
        try:
            d = R.call("GET", ruta, {"fields": "id,access_token,instagram_business_account{id}"}, tok)
            for pg in d.get("data", [d]):
                if (pg.get("instagram_business_account") or {}).get("id") == uid: return uid, pg["id"], {uid, pg["id"]}, pg.get("access_token") or tok
        except RuntimeError as e: print(ruta.replace("/", " "), "→", e)
    for ruta, f in (("me/permissions", None), ("me/accounts", "id,instagram_business_account{id},connected_instagram_account{id},tasks"), (uid + "/conversations", "id"), ("debug_token", None)):
        try:
            pr = {"fields": f} if f else {}
            if ruta == "debug_token": pr["input_token"] = tok
            if "conversations" in ruta: pr["platform"] = "instagram"
            d = R.call("GET", ruta, pr, tok); x = d.get("data", d)
            if ruta == "debug_token": print("token:", x.get("type"), x.get("scopes"), "páginas con permiso:", [(g.get("scope"), len(g.get("target_ids") or [])) for g in x.get("granular_scopes", [])], "caduca:", x.get("expires_at"))
            elif "permissions" in ruta: print("permisos:", [(i["permission"], i["status"]) for i in x])
            else: print(ruta.split("/")[-1], "→", len(x), [("ig" if i.get("instagram_business_account") else "sin ig", "coincide" if (i.get("instagram_business_account") or {}).get("id") == uid else "") for i in x][:3])
        except RuntimeError as e: print(ruta.split("/")[-1], "→", e)
    sys.exit("No encuentro la página vinculada a la cuenta de Instagram: faltan permisos en el token (pages_show_list).")

def primero(cfg, user=""):
    hola = f"¡@{user}, " if user else "¡"
    t = (f"{hola}{R.titulo(cfg)} ya está lista! 📩\n\n"
         "Cada día sale un reto de ahorro nuevo, con su plantilla gratis. Si no nos sigues, lo normal es que Instagram no te los enseñe.\n\n"
         f"👉 Sigue la cuenta y no te pierdas ninguno.\n📥 Toca «{BOTON}» y te llega enseguida, con todas las demás.")
    return {"attachment": {"type": "template", "payload": {"template_type": "button", "text": t[:640], "buttons": [
        {"type": "web_url", "url": PERFIL, "title": "Seguir la cuenta"},
        {"type": "postback", "title": BOTON, "payload": "PLANTILLA|" + cfg.get("_slug", "")}]}}}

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

def pulsados(me, pag, ids, tok, claves, n, detalle=False):
    d = R.call("GET", f"{pag}/conversations", {"platform": "instagram", "limit": 25, "fields": "id,updated_time,messages.limit(6){id,created_time,from,message}"}, tok)
    for conv in d.get("data", []):
        ms = (conv.get("messages") or {}).get("data", [])
        if not ms: continue
        i = next((k for k, m in enumerate(ms) if str((m.get("from") or {}).get("id")) not in ids and (m.get("message") or "").strip().lower() == BOTON.lower()), None)
        if detalle and i is None and ms and str((ms[0].get("from") or {}).get("id")) not in ids: n["otros"] = n.get("otros", 0) + 1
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

def prueba(minutos, palabra="BOTON"):
    tok = os.environ["IG_TOKEN"].strip(); me, pag, ids, tokc = entrar(tok)
    claves = json.loads((R.ROOT / "respuestas" / "claves.json").read_text(encoding="utf-8"))
    caps = R.slug_por_caption(set(claves["reels"])); fin = time.time() + minutos * 60; n = {"primeros": 0, "segundos": 0}; k = 0; vistos = set(); antes = None
    while time.time() < fin:
        try:
            ms = R.call("GET", f"{me}/media", {"fields": "id,caption,timestamp", "limit": 8}, tok).get("data", []) if k % 8 == 0 else ms
            for m in ms:
                for c in R.call("GET", f"{m['id']}/comments", {"fields": "id,text,username,from{id},replies{from{id}}", "limit": 30}, tok).get("data", []) if k % 2 == 0 else []:
                    if c["id"] in vistos or not re.search(rf"\b{palabra}\b", R.norm(c.get("text")).upper()): continue
                    vistos.add(c["id"])
                    if any(str((r.get("from") or {}).get("id")) in ids for r in (c.get("replies") or {}).get("data", [])): print("comentario de prueba ya contestado"); continue
                    slug = caps.get(R.caption_key(m.get("caption"))); cfg = claves["reels"].get(slug) or claves["reels"]["csf-94_reel-reto-calendario-5738"]
                    cfg = dict(cfg, _slug=slug or ""); claves["_defecto"] = cfg
                    R.call("POST", f"{me}/messages", {"recipient": {"comment_id": c["id"]}, "message": primero(cfg, c.get("username") or "")}, tok); n["primeros"] += 1; print("PRIMER MENSAJE (con botones) aceptado por Instagram")
                    R.call("POST", f"{c['id']}/replies", {"message": R.publica(c["id"], cfg)}, tok)
            if k == 0: print("Conversaciones legibles:", len(R.call("GET", f"{pag}/conversations", {"platform": "instagram", "limit": 5, "fields": "id"}, tokc).get("data", [])))
            if n["primeros"] or k == 0: pulsados(me, pag, ids, tokc, claves, n, True)
        except (RuntimeError, OSError) as e: print("ERROR:", e)
        if n != antes: print(datetime.datetime.utcnow().strftime("%H:%M:%S"), n, flush=True); antes = dict(n)
        k += 1; time.sleep(10)
    print("FIN", n)

if __name__ == "__main__":
    if "--prueba" not in sys.argv: sys.exit(__doc__)
    prueba(int(sys.argv[sys.argv.index("--minutos") + 1]) if "--minutos" in sys.argv else 60)
