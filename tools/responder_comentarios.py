#!/usr/bin/env python3
"""Responde solo a los comentarios con palabra clave en los Reels de @capital.sin.filtros (petición de Pol, 09-12-2026).

Uso (lo ejecuta el workflow .github/workflows/responder-comentarios.yml: una pasada cada 3 min; también a mano):
  IG_TOKEN=... python3 tools/responder_comentarios.py [--probar] [--dias 7]

Para cada Reel de respuestas/claves.json (slug → palabra, reto y plantilla):
  1. Lee los comentarios de los últimos `--dias` días (Instagram solo deja responder en privado durante 7 días).
  2. Si el comentario contiene la palabra de ESE Reel (o el comodín "RETO"), sin distinguir mayúsculas ni acentos, y
     la cuenta aún no le ha respondido:
     - le envía por mensaje privado la plantilla de su reto COMO IMAGEN (PNG; si Instagram no acepta la imagen, un
       texto con el enlace al PNG). Respuesta privada oficial: un mensaje por comentario,
     - y responde al comentario en público: "¡Enviada! 📩 Mira tus mensajes privados."
  "Ya respondido" se sabe por las respuestas del propio comentario (si una es de la cuenta, se salta): no se guarda
  nada de nadie. En el registro (público en GitHub) solo salen cuentas por Reel, nunca nombres ni textos.
  --probar: no envía nada; solo cuenta lo que haría.
Permisos del token (Instagram API con inicio de sesión de Instagram): instagram_business_basic,
instagram_business_manage_comments e instagram_business_manage_messages. Ver docs/respuestas.md.
"""
import base64, hashlib, hmac, json, os, re, sys, pathlib, tempfile, time, zoneinfo, unicodedata, datetime, urllib.request, urllib.parse, urllib.error

ROOT = pathlib.Path(__file__).resolve().parent.parent
VER = "v22.0"
BASE = f"https://graph.instagram.com/{VER}"
RAW = "https://raw.githubusercontent.com/dineroaldescubierto15-blip/csf-media/main/"
# Respuestas públicas variadas (petición de Pol, 13-12-2026): las idénticas parecen automáticas y una pregunta puede
# abrir conversación bajo el Reel. Se elige una por comentario (estable: el mismo comentario, la misma frase).
PUBLICAS = [  # todas avisan de «Solicitudes»: si no siguen la cuenta, el privado llega ahí (Pol, 13-12-2026)
    "¡Enviada! 📩 Mira tus mensajes privados (si no la ves, en «Solicitudes»).",
    "Ya la tienes en privado 📩 Revisa «Solicitudes» de mensajes. ¿Con qué cantidad empiezas?",
    "📩 Plantilla enviada: mira en «Solicitudes» de mensajes. ¿Lo haces solo o con alguien?",
    "¡Hecho! Te ha llegado por privado 📩 (mira en «Solicitudes»). ¿Cuál es tu meta para 2027?",
    "Enviada 📩 Si no la ves en tus mensajes, está en «Solicitudes».",
    "En tus mensajes privados 📩 (revisa «Solicitudes»). ¿Qué reto te gustaría ver mañana?",
]
# Reels que no son retos (regalo en todos los Reels desde el 14-12-2026, petición de Pol): sin preguntas de retos.
PUBLICAS_GEN = [
    "¡Enviado! 📩 Mira tus mensajes privados (si no lo ves, en «Solicitudes»).",
    "Ya lo tienes en privado 📩 Revisa «Solicitudes» de mensajes.",
    "📩 Te ha llegado por privado: mira en «Solicitudes» de mensajes. ¿Qué tema te gustaría ver?",
    "¡Hecho! En tus mensajes privados 📩 (si no aparece, en «Solicitudes»).",
]
def publica(cid, cfg=None):
    lista = PUBLICAS if not cfg or cfg.get("reto") else PUBLICAS_GEN
    return lista[sum(map(ord, cid)) % len(lista)]
# Cierre de los mensajes privados: una pregunta para que respondan (conversación real; las respuestas las lee Pol)
# y una invitación a seguir la cuenta, SIN condición (las normas de spam prohíben "síguenos para recibirla").
HUB = "https://dineroaldescubierto15-blip.github.io/csf-media/"  # página de la bio (14-12-2026)
CIERRE = ("\n\nCada día sacamos un reto de ahorro nuevo con su plantilla gratis. Si nos sigues, no te pierdes ninguno 😉\n"
          "¿Cuánto quieres ahorrar en 2027? Responde a este mensaje con tu cifra 👇\n"
          "🎁 Todas las plantillas gratis: " + HUB + "\n"
          "Contenido informativo, no es asesoramiento financiero.")
# Estilo A elegido por Pol (14-12-2026): invitación a seguir con un motivo, sin condición (las normas de spam prohíben
# "síguenos para recibirla"), y una pregunta para que respondan.

CIERRE_GEN = ("\n\nCada día sacamos un vídeo nuevo con un regalo gratis como este. Si nos sigues, no te pierdes ninguno 😉\n"
              "¿Te ha servido? Responde a este mensaje con tu duda y la miramos 👇\n"
              "🎁 Todas las plantillas gratis: " + HUB + "\n"
              "Contenido informativo, no es asesoramiento financiero.")

def titulo(cfg):
    """Lo que se regala: "regalo" en claves.json (p. ej. "tu calculadora de alquiler o compra") o la plantilla del reto."""
    return cfg.get("regalo") or f"tu plantilla del {cfg['reto']}"

def cierre(cfg):
    return "\n\n" + cfg["cierre"] + "\n🎁 Todas las plantillas gratis: " + HUB + "\nContenido informativo, no es asesoramiento financiero." if cfg.get("cierre") else \
        (CIERRE if cfg.get("reto") else CIERRE_GEN)

# Freno (31-12-2026): el 30-12, con csf-167 disparado, Instagram empezó a rechazar los envíos con «(#4) Application request limit
# reached» y cada pasada reintentaba cientos de comentarios, sin que saliera ninguno en horas. Ahora, al primer rechazo por límite
# se paran los envíos y se vuelve a probar con UNO al cabo de 10 min y luego cada 20; al recuperarse, como mucho TOPE por pasada y espaciados.
FRENO = pathlib.Path(tempfile.gettempdir()) / "csf_freno.json"
TOPE, PAUSA = int(os.environ.get("CSF_TOPE") or 15), 4

# Diagnóstico (31-12-2026): el uso de la app estaba al 2.388 % de su límite por hora, casi todo por esos reintentos. Meta manda el
# porcentaje en la cabecera x-app-usage: al pasar de USO_MAX se dejan los envíos para la pasada siguiente, antes de que los corte.
USO = {"pct": None}; USO_MAX = 90

def reserva():
    """Con Reels de prueba aprobados pendientes hoy, los regalos solo usan una parte del límite: publicar gasta del mismo (31-12-2026: no salieron tres)."""
    global USO_MAX
    try:
        import plan_trials; n = plan_trials.quedan_hoy()
    except Exception as e: print("reserva:", type(e).__name__); return
    if n: USO_MAX = 50; print(f"reserva para {n} Reels de prueba: tope de uso {USO_MAX} %")

def mira_uso(h):
    v = uso_api(h).get("x-app-usage")
    if v: USO["pct"] = max([x for x in v.values() if isinstance(x, (int, float))], default=None)

# Marcas de privados ya enviados cuya respuesta pública queda para después (modo pico, 31-12-2026). El repositorio es público:
# solo se guarda una huella firmada con el token (no se puede deshacer) y la fecha; se borran a los 8 días.
MARCAS = ROOT / "respuestas" / "enviados.json"

def firma(tok):
    """Clave para firmar huellas y enlaces personales. Desde el 1-1-2027 es el permiso antiguo (secreto IG_TOKEN, aunque caduque): si cambiara, quien comenta otra vez recibiría un tablero vacío."""
    return (os.environ.get("CSF_FIRMA", "").strip() or tok).encode()

def huella(cid, tok):
    return base64.urlsafe_b64encode(hmac.new(firma(tok), b"c|" + cid.encode(), hashlib.sha256).digest()[:9]).decode()

def lee_marcas():
    try: d = json.loads(MARCAS.read_text(encoding="utf-8"))
    except Exception: d = {}
    lim = (datetime.date.today() - datetime.timedelta(days=8)).isoformat()
    return {k: v for k, v in d.items() if v >= lim}

def avisa_bloqueo(pend, slugs):
    """Regalos parados más de 15 min (31-12-2026: el 30-12 pasaron horas sin que Pol lo supiera). De 8 a 24 h y como mucho uno cada 6 h."""
    fr = freno(); ahora = time.time(); h = datetime.datetime.now(zoneinfo.ZoneInfo("Europe/Madrid")).hour
    if not pend or not fr.get("desde") or ahora - fr["desde"] < 900 or h < 8: return
    f = ROOT / "respuestas" / "avisos.json"
    try: ya = json.loads(f.read_text(encoding="utf-8"))
    except Exception: ya = {}
    tg, chat = os.environ.get("CSF_TG_TOKEN", "").strip(), os.environ.get("CSF_TG_CHAT", "").strip()
    if ahora - ya.get("_bloqueo", 0) < 6 * 3600 or not tg or not chat: return
    txt = (f"⚠️ Instagram ha limitat els enviaments: hi ha {pend} regals esperant ({', '.join(s[:7].rstrip('_') for s in slugs)}). S'enviaran sols quan es desbloquegi.\n\n"
           "Mentrestant, fixa aquest comentari al vídeo:\n«¿No te ha llegado la plantilla? La tienes gratis en el enlace del perfil 📅»")
    urllib.request.urlopen(f"https://api.telegram.org/bot{tg}/sendMessage", urllib.parse.urlencode({"chat_id": chat, "text": txt}).encode(), timeout=30).read()
    ya["_bloqueo"] = int(ahora); f.write_text(json.dumps(ya, indent=1), encoding="utf-8"); print("Aviso enviado: regalos bloqueados")

def es_limite(e):
    return bool(re.search(r"code (4|17|32|613|80002|80006)[,)]", str(e)))

# Vía de la página (31-12-2026): con el token general, cada privado gastaba un 5-6 % del tiempo de proceso de la app (total_time) y solo salían
# unos 18 por hora. Meta documenta el mismo envío como POST /{página}/messages con el token de la página, que tiene su propio límite.
def pagina(tok, ig):
    """(id de la página, token de la página) de la cuenta de Instagram, o None. Nunca se imprime."""
    if tok.startswith("IG"): return None
    try:                                                  # token de página (desde el 1-1-2027): «me» ya es la página
        d = call("GET", "me", {"fields": "id,instagram_business_account{id}"}, tok)
        if str((d.get("instagram_business_account") or {}).get("id")) == str(ig): return d["id"], tok
    except RuntimeError: pass                             # token de usuario: no tiene ese campo; se buscan sus páginas
    for ruta in ("me/accounts", "me/assigned_pages"):
        try: d = call("GET", ruta, {"fields": "id,access_token,instagram_business_account{id}", "limit": 50}, tok).get("data", []); print(f"{ruta}: {len(d)} páginas")
        except RuntimeError as e: print("vía de la página:", str(e)[:120]); continue
        for p in d:
            if str((p.get("instagram_business_account") or {}).get("id")) == str(ig): return p["id"], p.get("access_token") or tok
    return None

def freno():
    try: return json.loads(FRENO.read_text())
    except Exception: return {"hasta": 0, "espera": 0}

def frena():
    fr = freno(); esp = min(20, max(10, 2 * fr["espera"]))
    FRENO.write_text(json.dumps({"hasta": time.time() + esp * 60, "espera": esp, "desde": fr.get("desde") or time.time()}))
    return esp

def uso_api(h):
    """Porcentajes de uso que manda Meta en las cabeceras, sin identificadores (el registro es público)."""
    out = {}
    for k in ("x-app-usage", "x-page-usage", "x-business-use-case-usage"):
        try: v = json.loads(h.get(k) or "null")
        except ValueError: continue
        if v: out[k] = [x for l in v.values() for x in l] if k.startswith("x-b") else v
    return out

def call(method, path, params, tok):
    params = dict(params, access_token=tok)
    data = None
    url = f"{BASE}/{path}"
    if method == "GET":
        url += "?" + urllib.parse.urlencode(params)
    else:
        data = json.dumps(params).encode()
    req = urllib.request.Request(url, data=data, method=method, headers={"Content-Type": "application/json"}); t0 = time.time()
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            mira_uso(r.headers)
            if method == "POST" and path.endswith("/messages"): u = uso_api(r.headers).get("x-app-usage") or {}; print(f"aceptado: {len(json.dumps(params.get('message')))} caracteres, {time.time() - t0:.1f} s, uso {u.get('call_count')} llamadas y {u.get('total_time')} % de tiempo")
            return json.load(r)
    except urllib.error.HTTPError as e:
        mira_uso(e.headers)
        try:
            err = json.loads(e.read().decode("utf-8", "replace")).get("error", {})
        except Exception:
            err = {}
        if method == "POST":  # qué envío falla: el privado (messages) o la respuesta pública (replies)
            print(f"rechazado {path.split('/')[-1]}: code {err.get('code')}, subcode {err.get('error_subcode')}, uso {uso_api(e.headers)}, tipo {err.get('type')}, transitorio {err.get('is_transient')}, aviso {err.get('error_user_title')!r}: {(err.get('error_user_msg') or '')[:200]!r}")
        raise RuntimeError(f"HTTP {e.code}: {err.get('message', '')[:160]} (code {err.get('code')}, subcode {err.get('error_subcode')})")

def norm(s):
    s = unicodedata.normalize("NFD", (s or "").lower())
    return "".join(c for c in s if unicodedata.category(c) != "Mn")

def caption_key(s):
    return re.sub(r"[^\w]+", " ", (s or "").lower()).strip()[:80]

def slug_por_caption(preferidos=()):
    """caption (primeros 80 caracteres) → slug. Si dos Reels empiezan igual (p. ej. csf-82 y csf-83, o csf-78 y csf-84,
    rehechos con la plantilla), gana el que está en respuestas/claves.json: si no, el Reel con plantilla se quedaba sin
    respuestas (fallo visto el 11-12-2026)."""
    m = {}
    for pj in sorted(ROOT.glob("posts/*/post.json")):
        try:
            d = json.loads(pj.read_text(encoding="utf-8"))
        except Exception:
            continue
        if d.get("caption"):
            k = caption_key(d["caption"])
            if k in m and m[k] in preferidos and pj.parent.name not in preferidos:
                continue
            m[k] = pj.parent.name
    return m

def distancia(a, b):
    prev = list(range(len(b) + 1))
    for i, ca in enumerate(a, 1):
        cur = [i]
        for j, cb in enumerate(b, 1):
            cur.append(min(prev[j] + 1, cur[j - 1] + 1, prev[j - 1] + (ca != cb)))
        prev = cur
    return prev[-1]

def contiene(texto, palabra):
    """Palabra exacta o, si tiene 8 letras o más, con hasta 2 errores (13-12-2026: "Calendaro", "calendari" o
    "calendarios" se quedaban sin plantilla). Las cortas (SIETE, SOBRES…) solo exactas: "siente" o "sobre" no cuentan."""
    p, t = norm(palabra), norm(texto)
    if re.search(r"(?<!\w)" + re.escape(p) + r"(?!\w)", t):
        return True
    ws = re.findall(r"\w+", t)
    if len(p) >= 8:
        return any(abs(len(w) - len(p)) <= 2 and distancia(w, p) <= 2 for w in ws)
    # Palabras de 5-7 letras: 1 falta si el comentario es corto (≤ 3 palabras: casi seguro que pide la plantilla)
    return 5 <= len(p) and len(ws) <= 3 and any(abs(len(w) - len(p)) <= 1 and distancia(w, p) <= 1 for w in ws)

def imagen(cfg):
    return RAW + re.sub(r"\.pdf$", ".png", cfg["recurso"])

# Mensaje persuasivo de los retos (opción A, aprobada por Pol el 21-12-2026: «pot ser persuasiu amb tècniques de
# màrqueting… el que no vull és mentir»). Todo lo que dice es verdad: la cifra del Reel, el reto que lo completa, la
# fecha de inicio y la urgencia solo mientras sea cierta (antes de empezar el reto / mientras dure la serie diaria).
COMPLETA = {  # reto que completa a otro (cifras de los Reels)
    "LUNES": ("el reto del finde", "5.738 €", "el calendario entero"),
    "FINDE": ("el reto de lunes a viernes", "5.738 €", "el calendario entero"),
}
INICIO = {"LUNES": ("2027-01-04", "el lunes 4 de enero"), "EDAD": ("2027-01-04", "el lunes 4 de enero"),
          "FINDE": ("2027-01-02", "el sábado 2 de enero"), "PAREJA": ("2027-01-03", "el domingo 3 de enero"), "ZAPATO": ("2027-01-03", "el domingo 3 de enero")}
SERIE_HASTA = datetime.date(2027, 1, 4)  # «un reto nuevo cada día hasta enero» (CLAUDE.md)

def _total(cfg):
    if cfg.get("total"):
        return cfg["total"]
    m = re.search(r"-(\d{3,5})$", cfg.get("_slug", ""))
    return f"{int(m.group(1)):,} €".replace(",", ".") if m else None

def cierre_reto(cfg, hoy=None):
    hoy = hoy or datetime.date.today()
    pal = cfg.get("palabra", "").upper()
    tot = _total(cfg)
    out = []
    if tot:
        lin = f"Con este reto puedes llegar a {tot} en 2027."
        if pal in COMPLETA:
            r, t2, q = COMPLETA[pal]
            lin += f" Pero hay otro que lo completa: {r}. Juntos, {t2}, {q}. 📅"
        out.append(lin)
    iso, txt = INICIO.get(pal, ("2027-01-01", "el 1 de enero"))
    if hoy < SERIE_HASTA:
        lin = "⏳ Hasta enero sale un reto nuevo cada día, cada uno con su plantilla gratis."
        if hoy < datetime.date.fromisoformat(iso):
            lin += f" Empiezas {txt}: te quedan pocos días para elegir los tuyos."
    else:
        lin = "⏳ Siguen saliendo retos nuevos, cada uno con su plantilla gratis."
    out.append(lin)
    out.append("Si no sigues @capital.sin.filtros, lo normal es que Instagram no te los enseñe. "
               "Síguenos y los tendrás todos en tu inicio 👉")
    out.append(f"¿Vas a por los {tot} o a la mitad? Responde aquí con tu plan 👇" if tot else
               "¿Cuánto quieres ahorrar en 2027? Responde aquí con tu cifra 👇")
    out.append("Contenido informativo, no es asesoramiento financiero.")
    return "\n\n" + "\n".join(out)

def saludo(user):
    return f"¡@{user}, aquí tienes" if user else "¡Aquí tienes"

def con_tablero(cfg, quien, tok):
    """Enlace personal (28-12-2026, docs/progreso.md): si la plantilla guarda el progreso en internet, añade ?t=<código>. Es siempre el mismo para la misma persona y plantilla
    (firma con el token, que no se puede deshacer): si comenta dos veces, recupera su tablero. No se guarda quién es."""
    m = re.search(r"/plantillas/([\w-]+\.html)(\?[^#]*)?$", cfg.get("web") or ""); P = ROOT / "docs" / "plantillas"
    try: vale = m and re.search(r'var API="https://', (P / "sync.js").read_text(encoding="utf-8")) and 'src="sync.js"' in (P / m[1]).read_text(encoding="utf-8")
    except OSError: vale = False
    if not vale or not quien: return cfg
    t = base64.urlsafe_b64encode(hmac.new(firma(tok), f"{quien}|{m[1]}{m[2] or ''}".encode(), hashlib.sha256).digest()[:18]).decode()
    return dict(cfg, web=f"{cfg['web']}{'&' if m[2] else '?'}t={t}", web_desc=cfg.get("web_desc") or "Tu tablero personal: se guarda solo y ves lo mismo desde cualquier móvil u ordenador. Guarda este mensaje, es tu enlace")

def con_opcion(cfg, texto, claves):
    """Reel con varios regalos para elegir (29-12-2026, trial-lista): "opciones": {"FINDE": "<slug>", …}. Quien escribe un nombre recibe esa plantilla; si pone otra cosa, el regalo general del Reel."""
    s = next((s for w, s in (cfg.get("opciones") or {}).items() if contiene(texto, w)), None)
    return {k: v for k, v in claves["reels"][s].items() if k not in ("boton", "boton_texto")} if s in claves["reels"] else cfg

def con_edad(cfg, texto):
    """«Comenta tu edad» (28-12-2026): si el comentario trae una edad (16-80), el enlace ya se abre con ella (?e=34)."""
    n = next((int(x) for x in re.findall(r"(?<!\d)\d{2}(?!\d)", texto or "") if 16 <= int(x) <= 80), None) if cfg.get("edad_en_enlace") else None
    return dict(cfg, web=f"{cfg['web']}?e={n}") if n else cfg

def mensaje_web(cfg, user=""):
    # Las dos versiones en el MISMO mensaje (petición de Pol, 13-12-2026): solo se puede enviar uno por comentario.
    est = f"\n\n🖨️ Versión para imprimir o guardar en el móvil:\n{imagen(cfg)}" if cfg.get("recurso") else ""
    desc = cfg.get("web_desc") or "Interactiva (marca tu progreso y ve cuánto llevas; se guarda en tu móvil)"
    fin = cierre_reto(cfg) if cfg.get("reto") and not cfg.get("cierre") else cierre(cfg)
    return (f"{saludo(user)} {titulo(cfg)}! 📩\n\n📱 {desc}:\n{cfg['web']}{est}" + fin)

def mensaje(cfg, user=""):
    url = imagen(cfg)  # PNG: GitHub sirve los PDF como descarga y no se abren en Instagram (prueba de Pol, 09-12-2026)
    uso = cfg.get("uso") or "Imprímela y marca cada casilla al ahorrar."
    fin = cierre_reto(cfg) if cfg.get("reto") and not cfg.get("cierre") else cierre(cfg)
    return f"{saludo(user)} {titulo(cfg)}! 📩\n{url}\n\n{uso}" + fin

def avisa_no_entregados(faltan):
    """Instagram cuenta comentarios que la API no entrega (27-12-2026, «Cinco» en csf-165; docs/respuestas.md): avisa a Pol
    en cuanto pasa, no a la mañana siguiente. Un aviso por Reel y otro solo si se triplica: al contestarlos a mano, cada respuesta también cuenta y la API tampoco la entrega (respuestas/avisos.json: slug → recuento)."""
    f = ROOT / "respuestas" / "avisos.json"
    try: ya = json.loads(f.read_text(encoding="utf-8"))
    except Exception: ya = {}
    nuevos = {s: n for s, n in faltan.items() if n >= 8 and n >= 3 * ya.get(s, 0)}
    tg, chat = os.environ.get("CSF_TG_TOKEN", "").strip(), os.environ.get("CSF_TG_CHAT", "").strip()
    if not nuevos or not tg or not chat: return
    txt = "⚠️ Instagram no em deixa llegir alguns comentaris (no els puc contestar jo):\n" + "\n".join(f"• {s[:7].rstrip('_')}: uns {n}" for s, n in nuevos.items()) + "\n\nSolució ràpida: fixa un comentari teu que demani una altra paraula, per exemple «Escribe PLANTILLA y te llega», i respon els que vegis amb el mateix text. Qualsevol paraula serveix: el Reel contesta tot el que rebo."
    d = urllib.parse.urlencode({"chat_id": chat, "text": txt}).encode()
    urllib.request.urlopen(f"https://api.telegram.org/bot{tg}/sendMessage", d, timeout=30).read()
    ya.update(nuevos); f.write_text(json.dumps(ya, indent=1), encoding="utf-8"); print("Aviso enviado: comentarios no entregados en", len(nuevos), "Reels")

# Aviso público de retraso (31-12-2026, texto aprobado por Pol): "retraso" en claves.json. Va a quien aún espera la plantilla de ESE Reel, una vez por
# comentario y despacio. No cuenta como respuesta: cuando le toca, recibe igualmente su privado (y el «¡Enviada!» de siempre).
TOPE_RETRASO, PAUSA_RETRASO, ESPERA_MIN = 8, 6, 30
RETRASO_STOP = pathlib.Path(tempfile.gettempdir()) / "csf_retraso_stop"   # un rechazo lo para hasta la ejecución siguiente

def es_retraso(texto, claves):
    t = norm(texto)
    return any(norm(c["retraso"])[:40] in t for c in claves["reels"].values() if c.get("retraso"))

def atendido(c, me_id, claves):
    """Ya tiene su regalo: hay una respuesta de la cuenta que no es el aviso de retraso."""
    return any((r.get("from") or {}).get("id") == me_id and not es_retraso(r.get("text"), claves) for r in (c.get("replies") or {}).get("data", []))

def avisa_retraso(espera, tok, me_id, claves):
    """espera = comentarios que siguen sin privado; empieza por los que más tardarán."""
    if RETRASO_STOP.exists() or len(espera) <= TOPE: return
    lim = datetime.datetime.now(datetime.timezone.utc) - datetime.timedelta(minutes=ESPERA_MIN)
    lista = [x for x in reversed(espera) if x[4].get("retraso") and datetime.datetime.strptime(x[0], "%Y-%m-%dT%H:%M:%S%z") < lim
             and not any((r.get("from") or {}).get("id") == me_id for r in (x[3].get("replies") or {}).get("data", []))]
    if not lista: return
    try:
        web = call("GET", me_id, {"fields": "website"}, tok).get("website") or ""; print("enlace del perfil:", "correcto" if HUB.rstrip("/").lower() in web.lower() else "NO es la página de plantillas")
        if HUB.rstrip("/").lower() not in web.lower(): return
    except RuntimeError as e: print("enlace del perfil: no se puede leer", str(e)[:80])
    n = 0
    for _, slug, mid, c, cfg in lista[:TOPE_RETRASO]:
        if n: time.sleep(PAUSA_RETRASO)
        try: call("POST", f"{c['id']}/replies", {"message": cfg["retraso"]}, tok); n += 1
        except RuntimeError as e: RETRASO_STOP.touch(); print(f"avisos de retraso parados: {e}"); break
    print(f"avisos de retraso: {n} ahora, quedan {len(lista) - n}")

def enviar(cola, tok, me_id, total, errores, informe, frenado, fr, claves):
    """Segunda fase (31-12-2026). cola = [(fecha, slug, media, comentario, config)]. Con más gente esperando que TOPE entra el modo pico:
    hasta el doble por pasada. Las respuestas públicas van por otro límite (comprobado el 31-12: 1 % de uso), así que se hacen siempre;
    si una falla, queda marcada y se repite después sin volver a enviar el privado."""
    marcas = lee_marcas(); H = lambda c: huella(c["id"], tok); n_de = {mid: n for _, mid, _, n in informe}
    publicas = [x for x in cola if H(x[3]) in marcas]; faltan = sorted((x for x in cola if H(x[3]) not in marcas), key=lambda x: x[0])
    total["ya_respondidos"] += len(publicas); salidos = set(); pico = len(faltan) > TOPE; tope = 1 if fr["espera"] else TOPE * (2 if pico else 1); hechos = 0
    # Alterna el más nuevo (aún está mirando el móvil) y el más antiguo (se le acaban los 7 días)
    orden = [faltan[-1 - k // 2] if k % 2 == 0 else faltan[k // 2] for k in range(len(faltan))]
    lleno = lambda: hechos and (USO["pct"] or 0) >= USO_MAX
    if pico: print(f"MODO PICO: {len(faltan)} esperando")
    via = pagina(tok, me_id) if cola and not frenado and os.environ.get("CSF_VIA") != "cuenta" else None
    if cola and not frenado: print("vía de envío:", "página" if via else "cuenta")
    manda = lambda c, m: call("POST", f"{via[0] if via else me_id}/messages", {"recipient": {"comment_id": c["id"]}, "message": m}, via[1] if via else tok)
    for _, slug, mid, c, cfg in orden:
        if frenado or hechos >= tope or lleno(): break
        if hechos: time.sleep(PAUSA)
        cfg = con_edad(cfg, c.get("text")); user = c.get("username") or (c.get("from") or {}).get("username") or ""
        cfg = con_tablero(cfg, (c.get("from") or {}).get("id") or user, tok); texto = {"text": (mensaje_web if cfg.get("web") else mensaje)(cfg, user)}
        try:
            # Texto con el enlace. NO se intenta la imagen: la respuesta privada solo admite UN mensaje por comentario y una imagen rechazada
            # (13-12-2026, subcode 1545121) lo gasta sin entregar nada.
            if cfg.get("boton"):  # dos mensajes (27-12-2026, Pol): invitación con botones; la plantilla la envía tools/dm_boton.py al tocar
                import dm_boton
                try: manda(c, dm_boton.primero(cfg, user))
                except RuntimeError as e:  # si Instagram rechaza los botones, el mensaje de siempre
                    if "2534025" in str(e) or es_limite(e): raise
                    print(f"{slug}: botones rechazados, va el texto: {e}"); manda(c, texto)
                total["con_boton"] = total.get("con_boton", 0) + 1
            else: manda(c, texto)
            hechos += 1; salidos.add(c["id"]); total["enviados"] += 1; n_de[mid]["enviados"] += 1; marcas[H(c)] = datetime.date.today().isoformat()
            call("POST", f"{c['id']}/replies", {"message": publica(c["id"], cfg)}, tok); marcas.pop(H(c), None)
        except RuntimeError as e:
            if es_limite(e):
                frenado = True; total["errores"] += 1; errores.append(f"{slug}: límite de Instagram, se para {frena()} min: {e}"); break
            if "2534025" in str(e):   # ya no admite privado: se contesta en público para no reintentarlo cada pasada
                try:
                    call("POST", f"{c['id']}/replies", {"message": "📩 Te la enviamos por privado: mira en «Solicitudes» de mensajes. Si no te ha llegado, escríbenos por privado y te la pasamos."}, tok)
                    print(f"{slug}: sin privado posible (2534025), contestado en público"); salidos.add(c["id"]); continue
                except RuntimeError: pass
            errores.append(f"{slug}: responder: {e}"); total["errores"] += 1
    if total["enviados"] and not frenado and FRENO.exists(): FRENO.unlink(); print("FRENO quitado: Instagram vuelve a aceptar envíos")
    npub = 0
    if publicas:   # respuestas públicas que quedaron pendientes
        for _, slug, mid, c, cfg in publicas[:TOPE]:
            if (USO["pct"] or 0) >= USO_MAX: break
            time.sleep(PAUSA)
            try: call("POST", f"{c['id']}/replies", {"message": publica(c["id"], cfg)}, tok); marcas.pop(H(c), None); npub += 1
            except RuntimeError as e:
                errores.append(f"{slug}: respuesta pública: {e}"); total["errores"] += 1
                if es_limite(e): break
    if marcas or MARCAS.exists(): MARCAS.write_text(json.dumps(dict(sorted(marcas.items())), indent=0), encoding="utf-8")
    quedan = len(faltan) - total["enviados"]
    if quedan > 0: print(f"pendientes de enviar: {quedan}")
    if publicas: print(f"respuestas públicas atrasadas: {len(publicas) - npub} (hechas ahora: {npub})")
    marcas2 = lee_marcas()
    try: avisa_retraso([x for x in orden if x[3]["id"] not in salidos and H(x[3]) not in marcas2], tok, me_id, claves)
    except Exception as e: print("avisos de retraso:", type(e).__name__)
    if frenado:
        try: avisa_bloqueo(quedan, sorted({x[1] for x in faltan}))
        except Exception as e: print("aviso de bloqueo:", type(e).__name__)

def main():
    tok = os.environ.get("IG_TOKEN", "").strip()
    if not tok:
        sys.exit("Falta IG_TOKEN.")
    probar = "--probar" in sys.argv
    dias = int(sys.argv[sys.argv.index("--dias") + 1]) if "--dias" in sys.argv else 7
    reserva()
    claves = json.loads((ROOT / "respuestas" / "claves.json").read_text(encoding="utf-8"))
    comodin = claves.get("comodin", "RETO")
    global BASE
    uid = os.environ.get("IG_USER_ID", "").strip() or "17841428832055293"
    # Token de inicio de sesión de Instagram ("IG…") → graph.instagram.com/me; de Facebook ("EAA…") → graph.facebook.com/<id>
    yo, errs = None, []
    for base, me in ((f"https://graph.instagram.com/{VER}", "me"), (f"https://graph.facebook.com/{VER}", uid)):
        BASE = base
        try:
            yo = call("GET", me, {"fields": "id,username"}, tok); break
        except RuntimeError as e:
            errs.append(f"{base.split('/')[2]}: {e}")
    if not yo:
        sys.exit("El token no funciona con ninguna API de Instagram: " + " | ".join(errs))
    me_id, me_user = yo["id"], yo.get("username")
    print(f"API: {BASE.split('/')[2]}")
    desde = datetime.datetime.now(datetime.timezone.utc) - datetime.timedelta(days=dias)
    caps = slug_por_caption(set(claves["reels"]))
    recientes = set()  # Reels de los últimos 3 días: solo de esos se avisa
    ncom = {}  # comments_count de Instagram por Reel (diagnóstico, 15-12-2026)
    media, url, params = [], f"{me_id}/media", {"fields": "id,caption,timestamp,media_product_type,comments_count", "limit": 50}
    while True:
        d = call("GET", url, params, tok)
        stop = False
        for m in d.get("data", []):
            if datetime.datetime.strptime(m["timestamp"], "%Y-%m-%dT%H:%M:%S%z") < desde - datetime.timedelta(days=60):
                stop = True; break
            slug = caps.get(caption_key(m.get("caption")))
            if slug in claves["reels"]:
                media.append((slug, m["id"]))
                ncom[m["id"]] = m.get("comments_count")
                if datetime.datetime.strptime(m["timestamp"], "%Y-%m-%dT%H:%M:%S%z") > datetime.datetime.now(datetime.timezone.utc) - datetime.timedelta(days=3): recientes.add(m["id"])
        nxt = d.get("paging", {}).get("cursors", {}).get("after")
        if stop or not nxt or not d.get("paging", {}).get("next"):
            break
        params = dict(params, after=nxt)
    tf = ROOT / "trials" / "publicados.json"  # Reels de prueba subidos por la API: puede que no salgan en la lista de la cuenta (docs/trial-reels.md §3)
    for slug, x in (json.loads(tf.read_text(encoding="utf-8"))["publicados"] if tf.exists() else {}).items():
        if slug in claves["reels"] and all(m[1] != x["media_id"] for m in media):
            try: ncom[x["media_id"]] = call("GET", x["media_id"], {"fields": "comments_count"}, tok).get("comments_count")
            except RuntimeError as e: print(f"{slug}: no se puede leer: {e}"); continue
            media.append((slug, x["media_id"]))
    faltan = {}
    fr = freno(); frenado = time.time() < fr["hasta"]
    if frenado: print(f"FRENO: límite de Instagram, no se envía nada durante {round((fr['hasta'] - time.time()) / 60)} min más")
    total = {"vistos": 0, "con_palabra": 0, "ya_respondidos": 0, "enviados": 0, "errores": 0}
    errores, cola, informe = [], [], []
    for slug, mid in media:
        cfg = claves["reels"][slug]
        n = {"con_palabra": 0, "enviados": 0, "api": 0, "propios": 0, "antiguos": 0, "hilo": 0}
        after, completo = None, True
        while True:
            p = {"fields": "id,text,timestamp,username,from{id,username},replies{from{id},text}", "limit": 50}
            if after: p["after"] = after
            try:
                d = call("GET", f"{mid}/comments", p, tok)
            except RuntimeError as e:
                errores.append(f"{slug}: leer comentarios: {e}"); total["errores"] += 1; completo = False; break
            for c in d.get("data", []):
                total["vistos"] += 1; n["api"] += 1
                rs = c.get("replies") or {}
                n["hilo"] += len(rs.get("data", []))
                if (c.get("from") or {}).get("id") == me_id:
                    n["propios"] += 1
                    continue
                if datetime.datetime.strptime(c["timestamp"], "%Y-%m-%dT%H:%M:%S%z") < desde:
                    n["antiguos"] += 1
                    continue
                cfg_c = cfg
                prueba = next((k for k in claves.get("pruebas", {}) if contiene(c.get("text"), k)), None)
                if prueba:  # palabra de prueba: envía la plantilla de otro Reel (aún no publicado) desde cualquier Reel de la lista
                    cfg_c = claves["reels"].get(claves["pruebas"][prueba], cfg)
                elif not (cfg.get("todos") or any(contiene(c.get("text"), w) for w in [cfg["palabra"], *cfg.get("alias", [])]) or contiene(c.get("text"), comodin)):
                    # "todos": true en claves.json → se contesta CUALQUIER comentario de ese Reel (Pol, 13-12-2026: "val més
                    # contestar i que no ho vulgui que no pas deixar-lo sense contestar", genera desconfiança)
                    if probar:
                        print(f"  sin palabra ({slug[:6]}): {(c.get('text') or '')[:60]!r}")
                    continue
                if not prueba: cfg_c = con_opcion(cfg_c, c.get("text"), claves)
                total["con_palabra"] += 1; n["con_palabra"] += 1
                if atendido(c, me_id, claves):
                    total["ya_respondidos"] += 1
                    continue
                if probar:
                    continue
                cola.append((c["timestamp"], slug, mid, c, dict(cfg_c, _slug=claves["pruebas"][prueba] if prueba else slug)))
            after = d.get("paging", {}).get("cursors", {}).get("after")
            if not after or not d.get("paging", {}).get("next"):
                break
        if completo and ncom.get(mid) and mid in recientes:
            faltan[slug] = ncom[mid] - n["api"] - n["hilo"]
        informe.append((slug, mid, cfg, n))
    usoleer = USO["pct"]; enviar(cola, tok, me_id, total, errores, informe, frenado, fr, claves)
    for slug, mid, cfg, n in informe:
        print(f"{slug}: palabra {cfg['palabra']}: {n['con_palabra']} comentarios con palabra, {n['enviados']} plantillas enviadas"
              f" (Instagram cuenta {ncom.get(mid)}; la API devuelve {n['api']} de primer nivel: {n['propios']} propios, {n['antiguos']} antiguos)")
    print(("PRUEBA (no se envía nada): " if probar else "") + ", ".join(f"{k} {v}" for k, v in total.items()))
    print(f"uso de la app: {usoleer} % tras leer, {USO['pct']} % al acabar (del límite por hora)")
    for e in errores[:10]:
        print("ERROR:", e)
    if not probar:
        try: avisa_no_entregados(faltan)
        except Exception as e: print("aviso de no entregados:", type(e).__name__)
    if errores and not total["enviados"] and total["errores"] >= 1 and any("permission" in e.lower() or "(#10)" in e or "(#200)" in e or "code 10" in e or "code 200" in e or "code 3" in e for e in errores):
        print("Parece un problema de permisos del token: ver docs/respuestas.md (instagram_business_manage_comments y instagram_business_manage_messages).")
        sys.exit(1)

if __name__ == "__main__":
    main()
