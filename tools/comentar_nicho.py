#!/usr/bin/env python3
"""Borradores de comentarios para posts RECIÉN publicados del nicho (22-12-2026, petición de Pol).

Qué hace (solo lectura + Telegram; NO comenta nada: Pol copia y publica a mano, decisión de Pol y regla de CLAUDE.md):
  1. Lee con la API oficial (business_discovery, la misma que tools/nicho.py) las últimas publicaciones de las cuentas
     de nicho/cuentas.json en español (sin las de "ingles").
  2. Se queda con las publicadas hace ≤ EDAD_MAX min que no se hayan enviado antes (nicho/comentados.json): un comentario
     temprano en un post de una cuenta grande lo ve casi toda la gente que llega después.
  3. Ordena por frescura y tamaño de la cuenta, toma ≤ POR_TANDA y escribe un borrador con Gemini que aporte valor a
     quien lea el post (tono de la marca, sin enlaces, sin «sígueme», sin cifras inventadas).
  4. Lo manda a Pol por Telegram: cuenta, minutos desde que se publicó, enlace, de qué va y el comentario listo.
Límites: de 9 a 23 h (Madrid), ≤ POR_TANDA por tanda y ≤ MAX_DIA al día (para que el ritmo manual parezca y sea humano).

Uso (lo llama el workflow responder-comentarios.yml cada ~30 min):
  IG_TOKEN=… GEMINI_API_KEY=… CSF_TG_TOKEN=… CSF_TG_CHAT=… python3 tools/comentar_nicho.py [--probar]
--probar: no envía a Telegram ni guarda nada, solo imprime.
"""
import datetime, json, os, pathlib, re, sys, urllib.parse, urllib.request
from zoneinfo import ZoneInfo

ROOT = pathlib.Path(__file__).resolve().parent.parent
CFG = json.loads((ROOT / "nicho" / "cuentas.json").read_text())
ESTADO = ROOT / "nicho" / "comentados.json"
VER, UID = "v22.0", os.environ.get("IG_USER_ID", "").strip() or "17841428832055293"
EDAD_MAX, POR_TANDA, MAX_DIA = 60, 5, 20
MADRID = ZoneInfo("Europe/Madrid")
PROBAR = "--probar" in sys.argv

def http(url, params=None, data=None, headers=None):
    if params:
        url += "?" + urllib.parse.urlencode(params)
    req = urllib.request.Request(url, data=data, headers=headers or {})
    with urllib.request.urlopen(req, timeout=60) as r:
        return json.load(r)

def recientes(tok, ahora):
    out = []
    ingles = set(CFG.get("ingles", []))
    for h in CFG["instagram"]:
        if h in ingles:
            continue
        f = (f"business_discovery.username({h}){{username,followers_count,"
             f"media.limit(3){{id,caption,media_product_type,comments_count,timestamp,permalink}}}}")
        try:
            d = http(f"https://graph.facebook.com/{VER}/{UID}", {"fields": f, "access_token": tok})["business_discovery"]
        except Exception as e:
            print(f"  @{h}: no disponible ({str(e)[:80]})"); continue
        for m in d.get("media", {}).get("data", []):
            t = datetime.datetime.strptime(m["timestamp"], "%Y-%m-%dT%H:%M:%S%z")
            mins = (ahora - t).total_seconds() / 60
            if mins <= EDAD_MAX:
                out.append({"id": m["id"], "cuenta": d["username"], "seguidores": d.get("followers_count") or 0,
                            "min": round(mins), "url": m.get("permalink"), "caption": (m.get("caption") or "")[:1200],
                            "comentarios": m.get("comments_count") or 0,
                            "tipo": "reel" if m.get("media_product_type") == "REELS" else "post"})
    # más fresco primero; a igual frescura (±10 min), la cuenta más grande
    out.sort(key=lambda p: (p["min"] // 10, -p["seguidores"]))
    return out

PROMPT = """Eres quien lleva la cuenta de Instagram @capital.sin.filtros (finanzas personales para gente de 18-30 años en España,
"sin humo"). Escribe UN comentario para este post de @{cuenta} pensado para la gente que lo lea debajo.
Elige el tipo que mejor encaje CON LO QUE DICE EL POST (22-12-2026, Pol):
- CONSEJO: un paso práctico que complete lo que explica el post («Un truco que ayuda: …»).
- REFLEXIÓN: una idea que haga pensar sobre el tema del post desde el día a día («Lo que casi nadie calcula es…»).
- ADVERTENCIA: el riesgo, la letra pequeña o el error típico relacionado con el post («Ojo con…»).
Tiene que ir sobre el mismo tema del post y sumarle algo, no repetirlo ni cambiar de tema.
Reglas: español de España, tuteo; 1-3 frases y máximo 220 caracteres; sin enlaces, sin hashtags, sin «sígueme», sin
mencionar nuestra cuenta, sin emojis o como mucho uno; nada de promesas de rentabilidad ni recomendaciones personalizadas;
NO inventes cifras ni datos (si das un dato, solo uno muy conocido y seguro, como el FGD de 100.000 €); no halagues por
halagar («¡gran post!»); nada de política ni de opinar sobre partidos, gobiernos o personajes públicos; nada de frases de
relleno («más allá de…», «es importante…», «interesante reflexión»). Si el post es de política, no va de dinero personal o
no se le puede sumar un consejo, una reflexión o una advertencia útil, responde solo: SALTAR.
Texto del post ({tipo}):
---
{caption}
---
Responde solo con el comentario."""

def borrador(p, key):
    body = {"contents": [{"parts": [{"text": PROMPT.format(**p)}]}],
            "generationConfig": {"temperature": 0.7, "maxOutputTokens": 600, "thinkingConfig": {"thinkingBudget": 0}}}
    d = http("https://generativelanguage.googleapis.com/v1beta/models/gemini-flash-latest:generateContent",
             data=json.dumps(body).encode(), headers={"Content-Type": "application/json", "x-goog-api-key": key})
    cand = d["candidates"][0]
    txt = "".join(x.get("text", "") for x in cand["content"]["parts"]).strip().strip('"«»')
    # 22-12-2026: llegaban frases cortadas («Más allá de la política») porque el modelo gastaba el límite pensando.
    # Solo vale un comentario entero: ≥ 60 caracteres, acabado en . ? ! o ) y sin cortar por longitud.
    if txt.upper().startswith("SALTAR") or cand.get("finishReason") not in (None, "STOP"):
        return None
    if len(txt) < 60 or txt[-1] not in ".?!)»":
        return None
    return txt[:300]

def telegram(texto):
    tok, chat = os.environ.get("CSF_TG_TOKEN", "").strip(), os.environ.get("CSF_TG_CHAT", "").strip()
    if not tok or not chat:
        print("Sin CSF_TG_TOKEN/CSF_TG_CHAT"); return
    http(f"https://api.telegram.org/bot{tok}/sendMessage",
         data=urllib.parse.urlencode({"chat_id": chat, "text": texto, "disable_web_page_preview": "true"}).encode())

def main():
    ahora = datetime.datetime.now(datetime.timezone.utc)
    loc = ahora.astimezone(MADRID)
    if not PROBAR and not (9 <= loc.hour < 23):
        print("Fuera de horario (9-23 h)"); return
    tok, key = os.environ.get("IG_TOKEN", "").strip(), os.environ.get("GEMINI_API_KEY", "").strip()
    if not tok or not key:
        print("Falta IG_TOKEN o GEMINI_API_KEY: no se hacen borradores"); return
    est = json.loads(ESTADO.read_text()) if ESTADO.exists() else {"enviados": [], "dias": {}}
    hoy = loc.strftime("%Y-%m-%d")
    hechos_hoy = est["dias"].get(hoy, 0)
    cupo = min(POR_TANDA, MAX_DIA - hechos_hoy)
    if cupo <= 0:
        print(f"Cupo del día lleno ({hechos_hoy}/{MAX_DIA})"); return
    vistos = set(est["enviados"])
    # Política fuera (22-12-2026, Pol: un post sobre Milei «no crec que ens convingui comentar»): se descarta sin preguntar a Gemini
    POLITICA = re.compile(r"\b(milei|trump|biden|maduro|petro|bukele|sheinbaum|lula|s[áa]nchez|feij[óo]o|abascal|ayuso|d[íi]az|puigdemont|psoe|pp|vox|podemos|sumar|junts|kirchner|peronis\w*|congreso|senado|elecciones|izquierda|derecha|comunis\w*|socialis\w*|fascis\w*)\b", re.I)
    cand = [p for p in recientes(tok, ahora) if p["id"] not in vistos and not POLITICA.search(p["caption"])]
    print(f"Posts de ≤ {EDAD_MAX} min sin enviar: {len(cand)}")
    items = []
    for p in cand:
        if len(items) >= cupo:
            break
        b, err = None, None
        for intento in range(3):  # Gemini a veces da 503 (sobrecarga): reintenta
            try:
                b = borrador(p, key); err = None; break
            except Exception as e:
                err = e; __import__("time").sleep(8 * (intento + 1))
        if err:
            print(f"  Gemini falló con @{p['cuenta']}: {str(err)[:80]}"); continue
        vistos.add(p["id"])  # no se repite aunque se salte
        est["enviados"].append(p["id"])
        if b:
            items.append((p, b))
    if not items:
        print("Nada que enviar")
    else:
        # Un missatge per post i el comentari SOL en un missatge a part: a Telegram, mantenir premut → Copiar (22-12-2026, Pol)
        msgs = [f"💬 {len(items)} comentari(s) per publicar ara a posts acabats de sortir.\n"
                "Per a cada un: 1) obre l'enllaç, 2) copia el missatge que comença per 👉 (mantén premut → Copiar),\n"
                "3) enganxa'l com a comentari a Instagram i treu el 👉."]
        for i, (p, b) in enumerate(items, 1):
            tema = p["caption"].split("\n")[0][:140]
            msgs.append(f"{i}/{len(items)} · @{p['cuenta']} · fa {p['min']} min\n{p['url']}\nDe què va el post: «{tema}»")
            msgs.append(f"👉 {b}")
        print("\n\n".join(msgs))
        if not PROBAR:
            for m in msgs:
                telegram(m)
        est["dias"][hoy] = hechos_hoy + len(items)
    if not PROBAR:
        est["enviados"] = est["enviados"][-500:]
        est["dias"] = {k: v for k, v in est["dias"].items() if k >= (loc - datetime.timedelta(days=7)).strftime("%Y-%m-%d")}
        ESTADO.write_text(json.dumps(est, ensure_ascii=False, indent=1) + "\n")

if __name__ == "__main__":
    main()
