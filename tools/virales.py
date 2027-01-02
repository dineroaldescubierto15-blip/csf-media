#!/usr/bin/env python3
"""Vídeos virales de cuentas pequeñas y panorama de YouTube (29-12-2026, petición de Pol). Solo lectura: no comenta, no sigue, no copia vídeos.

  NICHO_DIR=<temporal> python3 tools/virales.py buscar [créditos]     YouTube (yt-dlp, páginas públicas) y, si hay créditos de ScrapeCreators, TikTok -> nicho.json
  NICHO_DIR=<temporal> python3 tools/virales.py shorts                Shorts en español con más visualizaciones, con los suscriptores y la mediana de su canal
  REF_DIR=<temporal> python3 tools/virales.py analizar <url> [...]     baja cada vídeo a una carpeta temporal, mide forma, voz y transcripción y lo borra -> referencias.json, voces.json, hojas/
Lo ejecuta .github/workflows/virales.yml. Los datos de terceros se guardan CIFRADOS (stats/virales*.enc). Conclusiones (agregadas): docs/virales.md"""
import base64, json, os, pathlib, re, statistics as st, subprocess, sys, tempfile, urllib.parse
sys.path.insert(0, str(pathlib.Path(__file__).parent))

CORTOS = ["retos de ahorro", "reto 52 semanas ahorro", "cómo ahorrar dinero", "sobres de ahorro", "ahorrar en pareja", "método kakebo", "regla 50 30 20", "interés compuesto explicado", "finanzas personales España",
          "cuánto dinero deberías tener ahorrado", "ahorrar 1000 euros", "cómo invertir 100 euros al mes", "sueldo neto España", "dividir gastos pareja", "ahorrar para la entrada de un piso", "errores con el dinero", "gastos hormiga", "alquilar o comprar casa", "fondo de emergencia", "trucos para ahorrar en casa"]
LARGOS = ["cómo ahorrar dinero", "finanzas personales para principiantes", "cómo invertir desde cero España", "presupuesto mensual paso a paso", "interés compuesto", "independencia financiera España", "sobres de ahorro mensual", "alquilar o comprar vivienda España", "cómo organizar tu dinero", "economía explicada animación", "declaración de la renta explicada", "fondos indexados explicado"]
TT = ["ahorro 2027", "sobres de ahorro", "ahorrar para un piso", "regla del dinero", "organizar sueldo", "reto ahorro pareja", "cuanto ahorrar cada mes"]

# Segunda búsqueda (31-12-2026, Pol: «explora més la competència»): CSF_LOTE=2. Retos con objeto, rutinas de dinero y formatos largos que podríamos hacer con el personaje.
if os.environ.get("CSF_LOTE") == "2":
    CORTOS = ["reto ahorro calendario", "reto ahorro enero 2027", "ahorrar monedas reto", "reto ahorro niños hucha", "reto ahorro amigas", "ahorrar sin darte cuenta", "cómo ahorrar 5000 euros en un año", "cómo ahorrar con sueldo de 1200 euros", "trucos para gastar menos en el supermercado", "cuánto dinero gastamos sin darnos cuenta",
              "reglas del dinero que nadie te enseña", "hábitos de gente que ahorra", "dinero en pareja consejos", "cuánto cobra un", "gastos fijos mensuales", "propósitos dinero 2027", "saving challenge 2027", "100 envelope challenge", "money saving challenge no spend", "penny saving challenge"]
    LARGOS = ["cómo ahorrar 10000 euros en un año", "reto ahorro 2027", "plan de ahorro 2027", "presupuesto 2027", "cómo salir de deudas", "cuánto ahorrar según tu sueldo", "errores con el dinero a los 30", "vivir con el salario mínimo España", "qué hago con mi nómina", "finanzas en pareja", "comprar o alquilar 2027", "animated finance explained", "how to save money animated", "psicología del dinero resumen", "por qué no llegas a fin de mes"]
    TT = ["reto ahorro calendario", "ahorrar sueldo bajo", "ahorro niños hucha", "gastos en pareja", "saving challenge 2027"]

# lang=None: con la página en español, yt-dlp no lee las visualizaciones de los Shorts ni los suscriptores
def ytd(url, n, lang="es"):
    try: r = subprocess.run(["yt-dlp", "--flat-playlist", "-J", "--playlist-end", str(n), *(["--extractor-args", f"youtube:lang={lang}"] if lang else []), url], capture_output=True, text=True, timeout=120)
    except subprocess.TimeoutExpired: return {}
    try: return json.loads(r.stdout) or {}
    except ValueError: return {}

def sp(corto, orden=0):
    """Filtro de búsqueda de YouTube: este año, tipo vídeo, < 4 min (corto) o > 20 min no: 4-20 min (largo); orden 3 = visualizaciones."""
    f = bytes([8, 5, 16, 1, 24, 1 if corto else 3]); b = (bytes([8, orden]) if orden else b"") + bytes([18, len(f)]) + f
    return urllib.parse.quote(base64.b64encode(b).decode())

def fila(e, q, tipo):
    return {"plataforma": "youtube", "fuente": f"{tipo}: {q}", "cuenta": e.get("channel") or e.get("uploader"), "canal_id": e.get("channel_id") or e.get("uploader_id"), "id": e.get("id"), "url": e.get("url"), "titulo": e.get("title"),
            "duracion": e.get("duration"), "vistas": e.get("view_count"), "ts": e.get("timestamp"), "seguidores": e.get("channel_follower_count")}

def buscar(cred):
    OUT = pathlib.Path(os.environ["NICHO_DIR"]); OUT.mkdir(parents=True, exist_ok=True); V, vis = [], set()
    for tipo, qs in (("corto", CORTOS), ("largo", LARGOS)):
        for q in qs:
            n0 = len(V)
            for orden in (0, 3):
                d = ytd(f"https://www.youtube.com/results?search_query={urllib.parse.quote_plus(q)}&sp={sp(tipo == 'corto', orden)}", 40)
                for e in d.get("entries") or []:
                    if e and e.get("id") and e["id"] not in vis and e.get("view_count"): vis.add(e["id"]); V.append(fila(e, q, tipo))
            if tipo == "corto":
                for e in ytd(f"https://www.youtube.com/hashtag/{re.sub(r'[^a-z0-9ñ]', '', q.lower().translate(str.maketrans('áéíóú', 'aeiou')))}/shorts", 60, None).get("entries") or []:
                    if e and e.get("id") and e["id"] not in vis: vis.add(e["id"]); V.append(fila(e, q, "short"))
            print(f"YT {tipo} «{q}»: +{len(V) - n0}", flush=True)
    mejores = {}
    for v in sorted(V, key=lambda v: -(v["vistas"] or 0)):
        if v["canal_id"] and str(v["canal_id"]).startswith("UC"): mejores.setdefault(v["canal_id"], v)
    def canal(x):
        cid, v = x
        o = {"canal_id": cid, "cuenta": v["cuenta"]}
        for p in ("shorts", "videos"):
            d = ytd(f"https://www.youtube.com/channel/{cid}/{p}", 30, None); E = [e for e in d.get("entries") or [] if e]
            o["seguidores"] = o.get("seguidores") or d.get("channel_follower_count"); vs = [e["view_count"] for e in E if e.get("view_count") is not None]
            o[p] = {"n": len(vs), "mediana": st.median(vs) if vs else None, "max": max(vs) if vs else None, "top": [{"id": e["id"], "titulo": e.get("title"), "vistas": e.get("view_count"), "duracion": e.get("duration")} for e in sorted(E, key=lambda e: -(e.get("view_count") or 0))[:6]]}
        return o
    from concurrent.futures import ThreadPoolExecutor
    with ThreadPoolExecutor(8) as ex: C = list(ex.map(canal, list(mejores.items())[:260]))
    print("canales", len(C), "con seguidores", sum(bool(c.get("seguidores")) for c in C), flush=True)
    seg = {c["canal_id"]: c for c in C}
    for v in V: v["seguidores"] = v["seguidores"] or seg.get(v["canal_id"], {}).get("seguidores")
    T = []
    if cred and os.environ.get("SCRAPECREATORS_API_KEY"):
        import nicho as N
        for q in TT[:cred]:
            try: d = N.sc_get("/v1/tiktok/search/keyword", {"query": q, "region": "ES", "sort_by": "most-liked", "date_posted": "last-6-months"})
            except Exception as e: print("SC", str(e)[:120]); break
            for it in d.get("search_item_list") or []:
                a = it.get("aweme_info", it); s = a.get("statistics", {}); u = a.get("author") or {}
                if a.get("is_ads"): continue
                T.append({"plataforma": "tiktok", "fuente": q, "cuenta": u.get("unique_id"), "seguidores": u.get("follower_count"), "id": a.get("aweme_id"), "url": f"https://www.tiktok.com/@{u.get('unique_id')}/{'photo' if a.get('image_post_info') else 'video'}/{a.get('aweme_id')}",
                          "fecha": N.fecha_iso(a.get("create_time")), "duracion": ((a.get("video") or {}).get("duration") or 0) / 1000, "vistas": s.get("play_count"), "likes": s.get("digg_count"), "comentarios": s.get("comment_count"), "compartidos": s.get("share_count"), "guardados": s.get("collect_count"), "caption": a.get("desc") or "", "region": a.get("region")})
            print(f"SC TT «{q}»: quedan {d.get('credits_remaining')}", flush=True)
            if (d.get("credits_remaining") or 0) < 4: break
    (OUT / "nicho.json").write_text(json.dumps({"youtube": V, "canales": C, "tiktok": T}, ensure_ascii=False), encoding="utf-8"); print("YT", len(V), "TT", len(T))

def pagina(url):
    """ytInitialData de una página pública (yt-dlp ya no lee las visualizaciones de los Shorts en las listas)."""
    import urllib.request
    rq = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/130 Safari/537.36", "Accept-Language": "en-US,en;q=0.9", "Cookie": "SOCS=CAI"})
    try: h = urllib.request.urlopen(rq, timeout=40).read().decode("utf-8", "ignore")
    except Exception as e: return {"_e": str(e)[:80]}
    m = re.search(r"ytInitialData\s*=\s*(\{.*?\});\s*</script>", h, re.S)
    try: return json.loads(m[1]) if m else {"_e": "sin datos"}
    except ValueError: return {"_e": "json"}

def busca(o, k):
    if isinstance(o, dict):
        for a, b in o.items():
            if a == k: yield b
            else: yield from busca(b, k)
    elif isinstance(o, list):
        for b in o: yield from busca(b, k)

def num(t):
    m = re.search(r"([\d.,]+)\s*(K|M|B|thousand|million|billion)?", t or ""); 
    if not m: return None
    u = {"K": 1e3, "thousand": 1e3, "M": 1e6, "million": 1e6, "B": 1e9, "billion": 1e9}.get(m[2] or "", 1); x = m[1].replace(",", "")
    try: return round(float(x) * u)
    except ValueError: return None

def lockups(d):
    out = {}
    for l in busca(d, "shortsLockupViewModel"):
        t = json.dumps(l, ensure_ascii=False); i = re.search(r'"videoId": "([\w-]{11})"', t) or re.search(r"/vi/([\w-]{11})/", t); v = num((re.search(r'"([\d.,]+[KMB]?) views"', t) or [None, None])[1])
        if i and v is not None: out[i[1]] = {"id": i[1], "titulo": (l.get("accessibilityText") or ((l.get("overlayMetadata") or {}).get("primaryText") or {}).get("content") or "")[:140], "vistas": v}
    return list(out.values())

def shorts():
    """Shorts en español con más visualizaciones y el tamaño real de su canal."""
    import urllib.request
    from concurrent.futures import ThreadPoolExecutor as TP
    OUT = pathlib.Path(os.environ["NICHO_DIR"]); OUT.mkdir(parents=True, exist_ok=True); X = {}
    us = [(q, f"https://www.youtube.com/results?search_query={urllib.parse.quote_plus(q)}{e}&hl=en&gl=ES") for q in CORTOS + TT + ["trucos psicológicos dinero", "curiosidades del dinero", "timos y estafas dinero", "billete de 50 euros", "pobre vs rico hábitos", "mismo sueldo distinto ahorro", "cuánto cuesta en realidad", "por qué gastas más", "supermercado te hace gastar", "cuánto gana un", "qué pasa si guardas 1 euro cada día", "precio 9,99"] for e in ("", "&sp=EgIQCQ%3D%3D")] + [(q, f"https://www.youtube.com/hashtag/{re.sub(r'[^a-z0-9]', '', q.lower().translate(str.maketrans('áéíóúñ', 'aeioun')))}/shorts?hl=en&gl=ES") for q in CORTOS + ["ahorro", "dinero", "finanzas", "economia", "educacionfinancieraparatodos", "dineroinfo", "psicologiadeldinero", "habitosfinancieros", "ahorrar", "presupuesto", "sabiasque", "finanzaspersonales", "retodeahorro", "ahorrodinero", "educacionfinanciera"]]
    with TP(6) as ex: R0 = list(ex.map(lambda z: pagina(z[1]), us))
    for (q, u), d in zip(us, R0):
        L = lockups(d)
        for v in L: X.setdefault(v["id"], {**v, "fuente": q})
        if d.get("_e"): print(q, d["_e"])
    V = sorted(X.values(), key=lambda v: -v["vistas"]); print("shorts", len(V), flush=True)
    if not V:   # la página ha cambiado de forma: enseña dónde están las visualizaciones para ajustar lockups()
        for d in (R0[0], R0[-1]): t = json.dumps(d); print(len(t), sorted({k for k in re.findall(r'"(\w*(?:hort|ockup|reel)\w*)":', t)})[:40]); [print("  ", t[max(0, m.start() - 700):m.end() + 150]) for m in list(re.finditer(r"[\d.]+[KM] views", t))[:2]]
        return
    def autor(v):
        try: a = json.load(urllib.request.urlopen(f"https://www.youtube.com/oembed?url=https://www.youtube.com/shorts/{v['id']}&format=json", timeout=20)); return {**v, "cuenta": a.get("author_name"), "canal": a.get("author_url"), "titulo": a.get("title") or v["titulo"]}
        except Exception: return v
    with TP(8) as ex: V = list(ex.map(autor, [v for v in V if v["vistas"] >= 20000][:500]))
    cs = list(dict.fromkeys(v["canal"] for v in V if v.get("canal")))
    def canal(u):
        d = pagina(u + "/shorts?hl=en"); L = lockups(d); t = json.dumps(d.get("header") or {}); m = re.search(r"([\d.,]+\s?(?:K|M|B|thousand|million)?) subscribers", t); vs = [x["vistas"] for x in L]
        return u, {"seguidores": num(m[1]) if m else None, "n": len(vs), "mediana": st.median(vs) if vs else None, "top": sorted(L, key=lambda x: -x["vistas"])[:8]}
    with TP(8) as ex: C = dict(ex.map(canal, cs))
    print("canales", len(C), "con subs", sum(bool(c["seguidores"]) for c in C.values()))
    (OUT / "nicho.json").write_text(json.dumps({"shorts": V, "canales": C}, ensure_ascii=False), encoding="utf-8")

FIN_L = ["finanzas personales animación", "historia del dinero explicada", "por qué nadie puede comprar una vivienda", "economía explicada con dibujos", "cómo funciona el dinero animado", "la empresa que quebró historia", "por qué todo está tan caro", "invertir 100 euros al mes", "interés compuesto explicado animación", "errores con el dinero", "cuánto dinero tener ahorrado según tu edad", "alquilar o comprar", "psicología del dinero", "cómo ser rico lento", "trampa de la clase media", "stick figure finance", "finance animation explained", "money explained animation 2026", "middle class trap animated", "why you are still poor animated", "economics explained story", "index funds animated", "how the rich animated", "cuentas remuneradas 2027", "fondos indexados desde cero 2027"]
FIN_S = ["finanzas", "ahorro", "dinero", "inversion", "educacionfinanciera", "finanzaspersonales", "economia", "interescompuesto", "ahorrar", "fondosindexados", "habitosfinancieros", "personalfinance", "moneytips", "financialeducation", "investing"]

def finanzas():
    """Canales PEQUEÑOS de finanzas con largos o Shorts muy por encima de lo normal (2-1-2027, Pol): títulos, suscriptores y si el canal tiene también los largos de donde saldrían los recortes."""
    from concurrent.futures import ThreadPoolExecutor as TP
    OUT = pathlib.Path(os.environ["NICHO_DIR"]); OUT.mkdir(parents=True, exist_ok=True); L, S = {}, {}
    def larga(z):
        q, d, o = z; f = bytes([8, 5, 16, 1, 24, d]); b = (bytes([8, o]) if o else b"") + bytes([18, len(f)]) + f
        return q, ytd(f"https://www.youtube.com/results?search_query={urllib.parse.quote_plus(q)}&sp={urllib.parse.quote(base64.b64encode(b).decode())}", 50, None)
    with TP(6) as ex:
        for q, d in ex.map(larga, [(q, d, o) for q in FIN_L for d in (3, 2) for o in (0, 3)]):
            for e in d.get("entries") or []:
                if e and e.get("id") and e.get("view_count") and (e.get("duration") or 0) >= 240: L.setdefault(e["id"], fila(e, q, "largo"))
    print("largos", len(L), flush=True)
    us = [(t, f"https://www.youtube.com/hashtag/{t}/shorts?hl=en&gl=ES") for t in FIN_S] + [(q, f"https://www.youtube.com/results?search_query={urllib.parse.quote_plus(q)}&sp=EgIQCQ%3D%3D&hl=en&gl=ES") for q in FIN_L + CORTOS]
    with TP(6) as ex:
        for (q, u), d in zip(us, ex.map(lambda z: pagina(z[1]), us)):
            for v in lockups(d): S.setdefault(v["id"], {**v, "fuente": q})
    print("shorts", len(S), flush=True)
    import urllib.request
    def autor(v):
        try: a = json.load(urllib.request.urlopen(f"https://www.youtube.com/oembed?url=https://www.youtube.com/shorts/{v['id']}&format=json", timeout=20)); return {**v, "cuenta": a.get("author_name"), "canal": a.get("author_url")}
        except Exception: return v
    with TP(8) as ex: SS = list(ex.map(autor, [v for v in sorted(S.values(), key=lambda v: -v["vistas"]) if v["vistas"] >= 10000][:700]))
    cs = dict.fromkeys(v["canal"] for v in SS if v.get("canal"))
    for v in sorted(L.values(), key=lambda v: -v["vistas"]):
        if str(v["canal_id"]).startswith("UC") and v["vistas"] >= 5000: cs.setdefault("https://www.youtube.com/channel/" + v["canal_id"])
    def canal(u):
        d = pagina(u + "/shorts?hl=en"); sh = lockups(d); t = json.dumps(d.get("header") or {}); m = re.search(r"([\d.,]+\s?(?:K|M|B|thousand|million)?) subscribers", t); nv = re.search(r"([\d.,]+[KM]?) videos", t)
        la = [e for e in ytd(u + "/videos", 40, None).get("entries") or [] if e]; vs = [x["vistas"] for x in sh]; vl = [e["view_count"] for e in la if e.get("view_count") is not None]
        return u, {"id": ((d.get("metadata") or {}).get("channelMetadataRenderer") or {}).get("externalId"), "cuenta": ((d.get("metadata") or {}).get("channelMetadataRenderer") or {}).get("title"), "seguidores": num(m[1]) if m else None, "n_videos": nv[1] if nv else None,
                   "shorts": {"n": len(vs), "mediana": st.median(vs) if vs else None, "lista": sorted(sh, key=lambda x: -x["vistas"])[:15]},
                   "largos": {"n": len(vl), "mediana": st.median(vl) if vl else None, "lista": [{"id": e["id"], "titulo": e.get("title"), "vistas": e.get("view_count"), "duracion": e.get("duration")} for e in sorted(la, key=lambda e: -(e.get("view_count") or 0))[:15]]}}
    with TP(8) as ex: C = dict(ex.map(canal, list(cs)[:700]))
    print("canales", len(C), "con subs", sum(bool(c["seguidores"]) for c in C.values()), flush=True)
    (OUT / "nicho.json").write_text(json.dumps({"largos": list(L.values()), "shorts": SS, "canales": C}, ensure_ascii=False), encoding="utf-8")


def analizar(urls):
    import formato, fraseo, referencia as R
    R.OUT = OUT = pathlib.Path(os.environ["REF_DIR"]); (OUT / "hojas").mkdir(parents=True, exist_ok=True); res, voz = [], []
    for i, u in enumerate(urls, 1):
        if not re.match(r"https://(www\.)?(tiktok\.com|youtube\.com|instagram\.com)/", u): continue
        try:
            with tempfile.TemporaryDirectory() as td:
                f = R.bajar(u, td)
                if not f: res.append({"n": i, "url": u, "error": "no se pudo bajar"}); print(i, "no se pudo bajar", flush=True); continue
                m = formato.medir(f); R.hoja(f, m["duracion"], str(OUT / "hojas" / f"{i}.jpg")); c = formato.cortes(f)
                R.detalle(f, c, str(OUT / "hojas" / f"{i}_animacion.jpg"))
                try: z = fraseo.medir(f)
                except Exception as e: z = {"error": str(e)[:100]}
                voz.append({"n": i, "url": u, **z}); res.append({"n": i, "url": u, **m, "cortes_t": [round(x, 1) for x in c], "paleta": R.paleta(f, m["duracion"]), "transcripcion": R.transcripcion(f)})
                print(i, m["duracion"], "s", m["cortes"], "cortes", m.get("palabras_s"), "pal/s", z.get("error") or "voz medida", flush=True)
        except Exception as e: res.append({"n": i, "url": u, "error": str(e)[:150]}); print(i, "error", str(e)[:150], flush=True)
    (OUT / "referencias.json").write_text(json.dumps(res, ensure_ascii=False), encoding="utf-8"); (OUT / "voces.json").write_text(json.dumps(voz, ensure_ascii=False), encoding="utf-8")

if __name__ == "__main__":
    a = sys.argv[1:]
    if a[:1] == ["buscar"]: buscar(int(a[1]) if len(a) > 1 else 0)
    elif a[:1] == ["shorts"]: shorts()
    elif a[:1] == ["finanzas"]: finanzas()
    elif a[:1] == ["analizar"]: analizar(a[1:])
    else: sys.exit(__doc__)
