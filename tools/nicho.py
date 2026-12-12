#!/usr/bin/env python3
"""Recoge datos PÚBLICOS de vídeos del nicho (finanzas personales en español) en Instagram y TikTok y los analiza.

Uso (lo ejecuta el workflow .github/workflows/nicho.yml; los datos salen CIFRADOS, el repo es público):
  IG_TOKEN=... [SCRAPECREATORS_API_KEY=...] NICHO_DIR=<carpeta temporal> python3 tools/nicho.py [--max 30]

Fuentes (todas de solo lectura; ninguna usa cookies, contraseñas ni la sesión de nadie, y no comenta, ni da like,
ni sigue a nadie):
  1. Instagram, API oficial de Meta con el token de la cuenta (IG_TOKEN, inicio de sesión de Facebook):
     - business_discovery: perfil público y últimas publicaciones de cada cuenta de nicho/cuentas.json
       (seguidores, likes, comentarios, caption, tipo, fecha; la API no da reproducciones de cuentas ajenas).
     - hashtags: top_media y recent_media de cada hashtag de nicho/cuentas.json (si la app tiene el permiso).
  2. TikTok con yt-dlp (lee la página pública como un navegador sin sesión): vistas, likes, comentarios,
     compartidos, guardados, duración y descripción de los últimos vídeos de cada cuenta.
  3. Búsquedas por palabra clave: ScrapeCreators (skill .claude/skills/scrapecreators-api; secreto SCRAPECREATORS_API_KEY)
     mientras tenga créditos; si se acaban, Apify (plan gratuito con ~5 $ de uso al mes; secreto APIFY_TOKEN).
     Las cuentas que destacan en las búsquedas se añaden solas a nicho/cuentas.json (tools/nicho_descubrir.py) y se
     siguen leyendo gratis por las vías 1 y 2 aunque no queden créditos.
     búsqueda de Reels y de vídeos de TikTok por palabra clave y hashtag, con reproducciones.
Salida en $NICHO_DIR: nicho.json ({"videos": [...], "cuentas": [...], "meta": {...}}) y conclusiones.md.
Cada vídeo: plataforma, fuente, cuenta, seguidores, url, fecha, hora/día (Madrid), duración, vistas, likes,
comentarios, compartidos, guardados, caption, gancho (1.ª línea), hashtags, y métricas derivadas: engagement,
"multiplicador" (vistas o interacciones ÷ mediana de esa cuenta: >3 = vídeo que se sale), tema (pilar de la marca),
tipo de gancho, si lleva cifra, si es serie, longitud del caption y del gancho.
"""
import json, os, re, sys, pathlib, statistics, subprocess, datetime, urllib.request, urllib.parse, urllib.error, collections

ROOT = pathlib.Path(__file__).resolve().parent.parent
CFG = json.loads((ROOT / "nicho" / "cuentas.json").read_text())
OUT = pathlib.Path(os.environ.get("NICHO_DIR") or "/tmp/nicho")
VER = "v22.0"
UID = os.environ.get("IG_USER_ID", "").strip() or "17841428832055293"
MAX = int(sys.argv[sys.argv.index("--max") + 1]) if "--max" in sys.argv else 30
LOG = []

def log(*a):
    s = " ".join(str(x) for x in a); print(s, flush=True); LOG.append(s)

def http(url, params=None, headers=None):
    if params: url += ("&" if "?" in url else "?") + urllib.parse.urlencode(params)
    req = urllib.request.Request(url, headers=headers or {"User-Agent": "csf-nicho/1.0"})
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            return json.load(r)
    except urllib.error.HTTPError as e:
        body = e.read().decode("utf-8", "replace")
        try: msg = json.loads(body).get("error", {}).get("message", body[:200])
        except Exception: msg = body[:200]
        raise RuntimeError(f"HTTP {e.code}: {msg}")

# ---------------------------------------------------------------- Instagram (API oficial)
MEDIA_F = "id,caption,media_type,media_product_type,like_count,comments_count,timestamp,permalink,media_url"

def ig_cuentas(tok):
    vids, cuentas = [], []
    for h in CFG["instagram"]:
        f = (f"business_discovery.username({h}){{username,name,followers_count,media_count,"
             f"media.limit({MAX}){{{MEDIA_F}}}}}")
        try:
            d = http(f"https://graph.facebook.com/{VER}/{UID}", {"fields": f, "access_token": tok})["business_discovery"]
        except Exception as e:
            log(f"  IG @{h}: no disponible ({e})"); continue
        cuentas.append({"plataforma": "instagram", "cuenta": d["username"], "nombre": d.get("name", ""),
                        "seguidores": d.get("followers_count"), "publicaciones": d.get("media_count")})
        n = 0
        for m in d.get("media", {}).get("data", []):
            vids.append(ig_row(m, "cuenta", d["username"], d.get("followers_count"))); n += 1
        log(f"  IG @{h}: {d.get('followers_count')} seguidores, {n} publicaciones")
    return vids, cuentas

def ig_row(m, fuente, cuenta, seg):
    return {"plataforma": "instagram", "fuente": fuente, "cuenta": cuenta, "seguidores": seg,
            "id": m.get("id"), "url": m.get("permalink"), "fecha": m.get("timestamp"),
            "tipo": "reel" if m.get("media_product_type") == "REELS" else (m.get("media_type") or "").lower(),
            "duracion": None, "vistas": None, "likes": m.get("like_count"), "comentarios": m.get("comments_count"),
            "compartidos": None, "guardados": None, "caption": m.get("caption") or "",
            "media_url": m.get("media_url") or ""}

def ig_hashtags(tok):
    vids = []
    for tag in CFG["hashtags"]:
        try:
            hid = http(f"https://graph.facebook.com/{VER}/ig_hashtag_search",
                       {"user_id": UID, "q": tag, "access_token": tok})["data"][0]["id"]
        except Exception as e:
            log(f"  IG #{tag}: búsqueda de hashtag no disponible ({e})"); return vids
        for edge in ("top_media", "recent_media"):
            try:
                d = http(f"https://graph.facebook.com/{VER}/{hid}/{edge}",
                         {"user_id": UID, "fields": MEDIA_F.replace(",permalink", ",permalink"), "limit": 50,
                          "access_token": tok})
                rows = [ig_row(m, f"#{tag} ({edge.split('_')[0]})", "", None) for m in d.get("data", [])]
                vids += rows; log(f"  IG #{tag} {edge}: {len(rows)}")
            except Exception as e:
                log(f"  IG #{tag} {edge}: {e}")
    return vids

# ---------------------------------------------------------------- TikTok (yt-dlp, sin sesión)
def tt_cuentas():
    vids, cuentas = [], []
    for h in CFG["tiktok"]:
        try:
            p = subprocess.run(["yt-dlp", "-J", "--skip-download", "--ignore-errors", "--playlist-end", str(MAX),
                                "--extractor-retries", "3", "--sleep-requests", "1", f"https://www.tiktok.com/@{h}"],
                               capture_output=True, text=True, timeout=900)
            d = json.loads(p.stdout or "null") or {}
        except Exception as e:
            log(f"  TT @{h}: error ({e})"); continue
        ents = [e for e in (d.get("entries") or []) if e]
        if not ents:
            log(f"  TT @{h}: sin datos ({(p.stderr or '').strip().splitlines()[-1:]})"); continue
        seg = next((e.get("channel_follower_count") for e in ents if e.get("channel_follower_count")), None)
        cuentas.append({"plataforma": "tiktok", "cuenta": h, "nombre": ents[0].get("uploader") or h,
                        "seguidores": seg, "publicaciones": None})
        for e in ents:
            vids.append(tt_row(e, "cuenta", h, seg))
        log(f"  TT @{h}: {len(ents)} vídeos")
    return vids, cuentas

def tt_row(e, fuente, cuenta, seg):
    ts = e.get("timestamp")
    return {"plataforma": "tiktok", "fuente": fuente, "cuenta": cuenta or e.get("uploader") or "", "seguidores": seg,
            "id": e.get("id"), "url": e.get("webpage_url") or e.get("url"),
            "fecha": datetime.datetime.fromtimestamp(ts, datetime.timezone.utc).isoformat() if ts else None,
            "tipo": "video", "duracion": e.get("duration"), "vistas": e.get("view_count"), "likes": e.get("like_count"),
            "comentarios": e.get("comment_count"), "compartidos": e.get("repost_count"),
            "guardados": e.get("save_count"), "caption": e.get("description") or e.get("title") or ""}

# ---------------------------------------------------------------- ScrapeCreators (opcional, de pago por crédito)
def sc_get(path, params):
    return http(f"https://api.scrapecreators.com{path}", params,
                {"x-api-key": os.environ["SCRAPECREATORS_API_KEY"], "User-Agent": "csf-nicho/1.0"})

def g(d, *keys):
    for k in keys:
        cur = d
        for p in k.split("."):
            cur = cur.get(p) if isinstance(cur, dict) else None
        if cur not in (None, ""): return cur
    return None

def forma(d):
    """Resumen de la forma de una respuesta (claves, sin valores) para ajustar el parser sin gastar más créditos."""
    if isinstance(d, dict):
        return {k: (forma(v) if isinstance(v, dict) else f"lista[{len(v)}]" + (f" de {sorted(v[0])[:25]}" if v and isinstance(v[0], dict) else "") if isinstance(v, list) else type(v).__name__) for k, v in list(d.items())[:30]}
    return type(d).__name__

def fecha_iso(ts):
    """Acepta segundos epoch (número o texto) o una fecha ISO; devuelve ISO UTC o None."""
    if ts in (None, ""): return None
    try:
        return datetime.datetime.fromtimestamp(int(ts), datetime.timezone.utc).isoformat()
    except (TypeError, ValueError):
        try: return datetime.datetime.fromisoformat(str(ts).replace("Z", "+00:00")).isoformat()
        except ValueError: return None

SC_MIN = 2  # deja de llamar cuando quedan menos créditos que esto

def scrapecreators():
    """Devuelve (vídeos, agotado). agotado=True si no quedan créditos (o la clave ya no sirve)."""
    vids = []
    restantes = None
    for q in CFG["busquedas"]:
        try:
            if restantes is not None and restantes < SC_MIN:
                log("  SC: sin créditos; paso a la alternativa"); return vids, True
            d = sc_get("/v2/instagram/reels/search", {"query": q}); restantes = d.get("credits_remaining", restantes)
            if q == CFG["busquedas"][0]: log(f"    forma IG: {json.dumps(forma(d), ensure_ascii=False)[:1500]}")
            items = d.get("reels") or d.get("items") or d.get("data") or []
            for it in items:
                m = it.get("media", it)
                ts = g(m, "taken_at", "taken_at_timestamp")
                vids.append({"plataforma": "instagram", "fuente": f"busqueda: {q}",
                             "cuenta": g(m, "user.username", "owner.username") or "",
                             "seguidores": g(m, "user.follower_count", "owner.follower_count", "owner.edge_followed_by.count"),
                             "id": g(m, "id", "pk"), "url": g(m, "url") or (f"https://www.instagram.com/reel/{m['code']}" if m.get("code") else None),
                             "fecha": fecha_iso(ts),
                             "tipo": "reel", "duracion": g(m, "video_duration"),
                             "vistas": g(m, "video_view_count", "play_count", "ig_play_count", "video_play_count", "view_count"),
                             "likes": g(m, "like_count", "edge_liked_by.count"), "comentarios": g(m, "comment_count"),
                             "compartidos": g(m, "reshare_count"), "guardados": None,
                             "caption": g(m, "caption.text", "caption") if not isinstance(g(m, "caption"), dict) else g(m, "caption.text") or ""})
            log(f"  SC IG '{q}': {len(items)} (créditos restantes: {d.get('credits_remaining')})")
        except Exception as e:
            log(f"  SC IG '{q}': {e}")
            if re.search(r"HTTP (401|402|403)|credit", str(e), re.I): return vids, True
        try:
            if restantes is not None and restantes < SC_MIN:
                log("  SC: sin créditos; paso a la alternativa"); return vids, True
            d = sc_get("/v1/tiktok/search/keyword", {"query": q, "region": "ES"}); restantes = d.get("credits_remaining", restantes)
            items = d.get("search_item_list") or d.get("data") or d.get("aweme_list") or []
            for it in items:
                a = it.get("aweme_info", it); st = a.get("statistics", {})
                if a.get("is_ads") or a.get("is_paid_content"): continue  # anuncios fuera
                ts = a.get("create_time")
                vids.append({"plataforma": "tiktok", "fuente": f"busqueda: {q}", "cuenta": g(a, "author.unique_id") or "",
                             "seguidores": g(a, "author.follower_count"), "id": a.get("aweme_id"),
                             "url": f"https://www.tiktok.com/@{g(a, 'author.unique_id')}/{'photo' if a.get('image_post_info') else 'video'}/{a.get('aweme_id')}",
                             "fecha": fecha_iso(ts),
                             "tipo": "carrusel" if a.get("image_post_info") else "video", "duracion": (g(a, "video.duration") or 0) / 1000 or None,
                             "vistas": st.get("play_count"), "likes": st.get("digg_count"), "comentarios": st.get("comment_count"),
                             "compartidos": st.get("share_count"), "guardados": st.get("collect_count"), "caption": a.get("desc") or ""})
            log(f"  SC TT '{q}': {len(items)} (créditos restantes: {d.get('credits_remaining')})")
            if q == CFG["busquedas"][0]: log(f"    forma TT: {json.dumps(forma(d), ensure_ascii=False)[:1500]}")
        except Exception as e:
            log(f"  SC TT '{q}': {e}")
            if re.search(r"HTTP (401|402|403)|credit", str(e), re.I): return vids, True
    if restantes is not None and restantes < 20:
        log(f"  AVISO: quedan {restantes} créditos de ScrapeCreators (la semana que viene se usará Apify si hay APIFY_TOKEN)")
    return vids, False

# ---------------------------------------------------------------- Apify (relevo gratuito: ~5 $ de uso al mes, se renueva)
def apify(actor, inp):
    req = urllib.request.Request(
        f"https://api.apify.com/v2/acts/{actor}/run-sync-get-dataset-items?timeout=240",
        data=json.dumps(inp).encode(), method="POST",
        headers={"Content-Type": "application/json", "Authorization": f"Bearer {os.environ['APIFY_TOKEN']}"})
    try:
        with urllib.request.urlopen(req, timeout=300) as r:
            return json.load(r)
    except urllib.error.HTTPError as e:
        raise RuntimeError(f"HTTP {e.code}: {e.read().decode('utf-8', 'replace')[:200]}")

def apify_busquedas():
    """TikTok por palabra clave (clockworks/free-tiktok-scraper) e Instagram por hashtag (apify/instagram-hashtag-scraper).
    Solo lectura, sin cuentas ni cookies: una clave de API (secreto APIFY_TOKEN)."""
    vids = []
    try:
        items = apify("clockworks~free-tiktok-scraper", {"searchQueries": CFG["busquedas"], "resultsPerPage": 10,
                                                        "shouldDownloadVideos": False, "shouldDownloadCovers": False})
        log(f"  Apify TT: {len(items)}" + (f" · forma: {sorted(items[0])[:30]}" if items else ""))
        for a in items:
            if a.get("isAd") or a.get("isSponsored"): continue
            au = a.get("authorMeta") or {}
            vids.append({"plataforma": "tiktok", "fuente": f"busqueda: {a.get('searchQuery') or '?'}", "cuenta": au.get("name") or "",
                         "seguidores": au.get("fans"), "id": a.get("id"),
                         "url": a.get("webVideoUrl") or (f"https://www.tiktok.com/@{au.get('name')}/video/{a.get('id')}" if a.get("id") else None),
                         "fecha": fecha_iso(a.get("createTimeISO") or a.get("createTime")), "tipo": "video",
                         "duracion": (a.get("videoMeta") or {}).get("duration"), "vistas": a.get("playCount"),
                         "likes": a.get("diggCount"), "comentarios": a.get("commentCount"), "compartidos": a.get("shareCount"),
                         "guardados": a.get("collectCount"), "caption": a.get("text") or ""})
    except Exception as e:
        log(f"  Apify TT: {e}")
    try:
        items = apify("apify~instagram-hashtag-scraper", {"hashtags": CFG["hashtags"], "resultsType": "reels", "resultsLimit": 10})
        log(f"  Apify IG: {len(items)}" + (f" · forma: {sorted(items[0])[:30]}" if items else ""))
        for m in items:
            vids.append({"plataforma": "instagram", "fuente": f"busqueda: #{(m.get('inputUrl') or '').rstrip('/').split('/')[-1] or 'hashtag'}",
                         "cuenta": m.get("ownerUsername") or "", "seguidores": None, "id": m.get("id") or m.get("shortCode"),
                         "url": m.get("url"), "fecha": fecha_iso(m.get("timestamp")), "tipo": "reel", "duracion": m.get("videoDuration"),
                         "vistas": m.get("videoPlayCount") or m.get("videoViewCount"), "likes": m.get("likesCount"),
                         "comentarios": m.get("commentsCount"), "compartidos": None, "guardados": None, "caption": m.get("caption") or ""})
    except Exception as e:
        log(f"  Apify IG: {e}")
    return vids

# ---------------------------------------------------------------- análisis
MADRID = datetime.timezone(datetime.timedelta(hours=1))
TEMAS = {  # pilares de la marca (CLAUDE.md) → palabras clave (español e inglés)
    "Ahorro y hábitos": r"ahorr|hucha|gasto|presupuesto|50/30/20|reto|hábito|habito|fondo de emergencia|\bsav(e|ing)|budget|frugal|spending|emergency fund|habit",
    "Inversión": r"invert|inversi|indexad|etf|fondo|s&p|msci|bolsa|acciones|dividend|interés compuesto|interes compuesto|\binvest|index fund|stocks?\b|compound|roth|401k|\bira\b|portfolio",
    "Vivienda": r"hipotec|alquiler|vivienda|piso|casa|eur[ií]bor|entrada|mortgage|\brent\b|renting|house|home ?buy|down payment|real estate",
    "Deuda y crédito": r"deuda|préstamo|prestamo|crédito|credito|tarjeta|financia|\btae\b|\btin\b|\bdebt|loan|credit|\bapr\b|interest rate",
    "Mercados": r"mercado|nvidia|apple|tesla|bce|fed\b|tipos de interés|inflaci|ipc|recesi|market|recession|tariff|economy",
    "Finanzas personales": r"sueldo|nómina|nomina|salario|irpf|renta|hacienda|impuesto|declaraci|autónomo|autonomo|salary|paycheck|\btax|income|retire",
    "Cripto": r"bitcoin|btc|cripto|crypto|ethereum|eth\b|blockchain|memecoin",
    "Mitos y errores": r"mito|error|nadie te|no hagas|deja de|mentira|engaño|estafa|myth|mistake|\bscam|stop doing|never do|don'?t",
    "Negocio y emprender": r"negocio|emprend|ingresos pasivos|side hustle|vender|marca personal|business|passive income|entrepreneur",
}
def tema(c):
    c = c.lower()
    hits = [t for t, rx in TEMAS.items() if re.search(rx, c)]
    return hits[0] if hits else "Otros"

def gancho_tipo(h):
    l = h.lower().strip()
    if not l: return "sin texto"
    if "?" in l or l.startswith(("¿", "qué", "que ", "cómo", "como ", "cuánto", "cuanto", "por qué", "sabías", "how ", "what ", "why ", "did you know", "do you")): return "pregunta"
    if re.search(r"\d", l): return "cifra"
    if re.search(r"no hagas|error|deja de|nunca|nadie|mentira|cuidado|evita|mistake|stop |never|don'?t|nobody|avoid|warning", l): return "aviso/error"
    if re.search(r"así|asi |cómo |truco|paso|método|metodo|guía|guia|aprende|here'?s how|step|guide|hack|tip", l): return "cómo hacerlo"
    if re.search(r"parte \d|día \d|dia \d|reto|#\d", l): return "serie/reto"
    if re.search(r"\byo |\bmi |\bme |\bi |\bi'm|\bmy ", l): return "historia personal"
    return "afirmación"

EN = re.compile(r"\b(the|you|your|and|this|money|how|what|why|save|invest\w*|debt|salary|rich)\b", re.I)
ESP = re.compile(r"\b(el|la|los|las|que|tu|tus|para|con|dinero|ahorr\w*|sueldo|cómo|qué)\b", re.I)

def idioma(v):
    if v["cuenta"].lower() in {h.lower() for h in CFG.get("ingles", [])}: return "en"
    c = v["caption"] or ""
    return "en" if len(EN.findall(c)) > len(ESP.findall(c)) + 1 else "es"

def enrich(v):
    c = v["caption"] or ""
    v["idioma"] = idioma(v)
    lines = [x.strip() for x in c.splitlines() if x.strip()]
    v["gancho"] = (lines[0] if lines else "")[:180]
    v["hashtags"] = re.findall(r"#(\w+)", c.lower())
    v["len_caption"] = len(c); v["len_gancho"] = len(v["gancho"].split())
    v["tema"] = tema(c); v["gancho_tipo"] = gancho_tipo(v["gancho"])
    v["con_cifra"] = bool(re.search(r"\d", v["gancho"]))
    v["serie"] = bool(re.search(r"parte \d|día \d|dia \d|episodio|cap[ií]tulo|#\d|reto", c.lower()))
    v["cta_comenta"] = bool(re.search(r"comenta|escribe .* en coment|te lo (mando|envío|envio)", c.lower()))
    inter = sum(x or 0 for x in (v["likes"], v["comentarios"], v["compartidos"], v["guardados"]))
    v["interacciones"] = inter
    base = v["vistas"] or v["seguidores"]
    v["engagement"] = round(100 * inter / base, 3) if base else None
    if v["fecha"]:
        t = datetime.datetime.fromisoformat(v["fecha"].replace("Z", "+00:00").replace("+0000", "+00:00")).astimezone(MADRID)
        v["fecha"] = t.isoformat(); v["hora"] = t.hour; v["dia"] = ["lun", "mar", "mié", "jue", "vie", "sáb", "dom"][t.weekday()]
    else:
        v["hora"] = v["dia"] = None
    return v

def multiplicador(vids):
    por = collections.defaultdict(list)
    for v in vids:
        k = (v["plataforma"], v["cuenta"]); m = v["vistas"] if v["vistas"] is not None else v["interacciones"]
        if v["cuenta"] and m is not None: por[k].append(m)
    med = {k: statistics.median(x) for k, x in por.items() if len(x) >= 3}
    for v in vids:
        m = v["vistas"] if v["vistas"] is not None else v["interacciones"]
        k = (v["plataforma"], v["cuenta"])
        v["multiplicador"] = round(m / med[k], 2) if k in med and med[k] and m is not None else None

def conclusiones(vids):
    out = ["# Conclusiones automáticas del nicho", "", f"{len(vids)} vídeos/publicaciones analizados.", ""]
    def bloque(nombre, key):
        g = collections.defaultdict(list)
        for v in vids:
            if v.get("multiplicador") is not None and v.get(key) not in (None, ""): g[v[key]].append(v["multiplicador"])
        filas = sorted(((k, statistics.median(x), len(x)) for k, x in g.items() if len(x) >= 3), key=lambda r: -r[1])
        out.append(f"## {nombre} (mediana del multiplicador, n)")
        out.extend([f"- {k}: ×{m:.2f} (n={n})" for k, m, n in filas] or ["- (pocos datos)"])
        out.append("")
    for n, k in (("Tema", "tema"), ("Tipo de gancho", "gancho_tipo"), ("Plataforma", "plataforma"), ("Día", "dia"),
                 ("Serie", "serie"), ("CTA 'comenta'", "cta_comenta"), ("Gancho con cifra", "con_cifra")):
        bloque(n, k)
    top = sorted([v for v in vids if v.get("multiplicador")], key=lambda v: -v["multiplicador"])[:15]
    out.append("## Los 15 que más se salen de su cuenta")
    out += [f"- ×{v['multiplicador']} · {v['plataforma']} @{v['cuenta']} · {v['tema']} · {v['gancho'][:90]}" for v in top]
    return "\n".join(out) + "\n"

def main():
    OUT.mkdir(parents=True, exist_ok=True)
    vids, cuentas = [], []
    tok = os.environ.get("IG_TOKEN", "").strip()
    if tok:
        log("Instagram (API oficial)"); v, c = ig_cuentas(tok); vids += v; cuentas += c
        vids += ig_hashtags(tok)
    else:
        log("Sin IG_TOKEN: se salta Instagram oficial")
    log("TikTok (yt-dlp)"); v, c = tt_cuentas(); vids += v; cuentas += c
    # Búsqueda por palabra clave: ScrapeCreators mientras haya créditos → Apify (plan gratuito mensual) → nada.
    # NICHO_SIN_BUSQUEDAS=1 la salta (pruebas sin gastar créditos).
    agotado = True
    if os.environ.get("NICHO_SIN_BUSQUEDAS"):
        log("Búsquedas saltadas (NICHO_SIN_BUSQUEDAS)"); agotado = False
    elif os.environ.get("SCRAPECREATORS_API_KEY"):
        log("ScrapeCreators"); v, agotado = scrapecreators(); vids += v
    if agotado and not os.environ.get("NICHO_SIN_BUSQUEDAS"):
        if os.environ.get("APIFY_TOKEN"):
            log("Apify (relevo de ScrapeCreators)"); vids += apify_busquedas()
        else:
            log("Sin créditos de ScrapeCreators ni APIFY_TOKEN: solo cuentas seguidas (las descubiertas siguen leyéndose gratis)")
    seen, uniq = set(), []
    for v in vids:
        k = (v["plataforma"], v["id"])
        if v["id"] and k not in seen: seen.add(k); uniq.append(enrich(v))
    multiplicador(uniq)
    meta = {"generado": datetime.datetime.now(datetime.timezone.utc).isoformat(), "n": len(uniq), "log": LOG,
            "fuentes": sorted({v["fuente"].split(":")[0].split(" (")[0] for v in uniq})}
    (OUT / "nicho.json").write_text(json.dumps({"videos": uniq, "cuentas": cuentas, "meta": meta}, ensure_ascii=False))
    (OUT / "conclusiones.md").write_text(conclusiones(uniq))
    log(f"OK: {len(uniq)} vídeos, {len(cuentas)} cuentas → {OUT}")

if __name__ == "__main__":
    main()
