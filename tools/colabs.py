#!/usr/bin/env python3
"""Candidatas a colaboración (Collab) para @capital.sin.filtros: cuentas PEQUEÑAS de finanzas en español.
Solo lectura y datos públicos: no comenta, no sigue, no escribe a nadie (el contacto lo hace Pol a mano).
  1. Busca Reels por palabra clave en ScrapeCreators (1 crédito por búsqueda) y junta sus autores.
  2. Para cada autor nuevo, la API oficial (business_discovery): seguidores, bio, actividad y likes de sus Reels.
  3. Filtra: 300-30.000 seguidores, en español, con un Reel en los últimos 30 días.
  4. Mide la cara en su Reel más reciente (OpenCV, tools/formato.py): sin cara = mismo formato que nosotros.
  COLABS_DIR=<carpeta> python3 tools/colabs.py "consulta 1" "consulta 2" ...   → <carpeta>/colabs.json
"""
import json, os, sys, tempfile, datetime, statistics, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
import nicho, formato

OUT = pathlib.Path(os.environ.get("COLABS_DIR", "colabs_out")); OUT.mkdir(parents=True, exist_ok=True)
QS = sys.argv[1:] or ["finanzas personales", "ahorrar dinero", "educacion financiera", "consejos de dinero", "reto de ahorro"]
conocidas = {h.lower() for k in ("instagram", "ingles", "descartadas") for h in nicho.CFG.get(k, [])} | {"capital.sin.filtros"}

autores = {}
for q in QS:
    try:
        d = nicho.sc_get("/v2/instagram/reels/search", {"query": q})
    except Exception as e:
        print("SC", q, e); continue
    print(f"SC '{q}': {len(d.get('reels') or d.get('items') or d.get('data') or [])} reels · créditos {d.get('credits_remaining')}")
    for it in d.get("reels") or d.get("items") or d.get("data") or []:
        m = it.get("media", it) if isinstance(it, dict) else {}
        u = nicho.g(m, "user.username", "owner.username")
        if u and u.lower() not in conocidas:
            autores.setdefault(u, {"consultas": set()})["consultas"].add(q)
print(len(autores), "autores nuevos")

tok = os.environ["IG_TOKEN"]; hoy = datetime.datetime.now(datetime.timezone.utc)
filas = []
for u, info in autores.items():
    f = (f"business_discovery.username({u}){{username,name,biography,followers_count,media_count,"
         f"media.limit(15){{media_product_type,timestamp,like_count,comments_count,caption,media_url,permalink}}}}")
    try:
        b = nicho.http(f"https://graph.facebook.com/{nicho.VER}/{nicho.UID}", {"fields": f, "access_token": tok})["business_discovery"]
    except Exception as e:
        print("  sin datos (cuenta personal o privada):", u); continue
    seg = b.get("followers_count") or 0
    media = b.get("media", {}).get("data", [])
    reels = [m for m in media if m.get("media_product_type") == "REELS"]
    if not (300 <= seg <= 30000) or not reels: continue
    ult = max(datetime.datetime.strptime(m["timestamp"], "%Y-%m-%dT%H:%M:%S%z") for m in reels)
    texto = " ".join([b.get("biography") or ""] + [m.get("caption") or "" for m in reels[:5]])
    lang = nicho.idioma({"cuenta": u, "caption": texto})
    if lang != "es" or (hoy - ult).days > 30: continue
    likes = statistics.median([(m.get("like_count") or 0) + (m.get("comments_count") or 0) for m in reels])
    cara = None
    with tempfile.TemporaryDirectory() as td:
        v = formato.bajar({"media_url": reels[0].get("media_url", ""), "url": reels[0].get("permalink")}, td)
        if v:
            try:
                dur = formato.duracion(v); cara = formato.visual(v, dur).get("cara_pct") if dur else None
            except Exception as e:
                print("  formato", u, e)
    filas.append({"cuenta": u, "nombre": b.get("name"), "bio": (b.get("biography") or "")[:200], "seguidores": seg,
                  "publicaciones": b.get("media_count"), "reels_30d": sum((hoy - datetime.datetime.strptime(m["timestamp"], "%Y-%m-%dT%H:%M:%S%z")).days <= 30 for m in reels),
                  "interacciones_mediana": likes, "ratio_interaccion": round(likes / seg * 100, 2),
                  "cara_pct": cara, "ultimo_reel": reels[0].get("permalink"), "consultas": sorted(info["consultas"])})
    print(f"  ✓ @{u}: {seg} seg · {likes} int · cara {cara}")
filas.sort(key=lambda r: ((r["cara_pct"] or 0) > 20, -r["ratio_interaccion"]))
(OUT / "colabs.json").write_text(json.dumps(filas, ensure_ascii=False, indent=1))
print("OK", len(filas), "candidatas")
