#!/usr/bin/env python3
"""Datos del "Panell CSF" (17-12-2026, petición de Pol): prepara los archivos que lee el panel (artefacto de tipo Data,
https://claude.ai/artifact/A2eTxURH6V4eBKvp1Xyr8c). Lee las estadísticas DESCIFRADAS (fuera del repo), el historial
(tools/historial_stats.py), la cola del data store y la información de cada Reel del repositorio (spec, claves).
Escribe en <salida> (fuera del repo, nunca se sube a GitHub: el repo es público):
  reels.json        una fila por Reel publicado: métricas, ratios por 1.000 cuentas, % visto, gancho, regalo, franja…
  historial.json    una fila por Reel y foto (cómo crecen las reproducciones, el alcance, los comentarios…)
  cuenta.json       una fila por día: reproducciones, alcance, visitas al perfil, seguidores nuevos…
  seguidores.json   una fila por foto: seguidores totales
  cola.json         Reels pendientes y aprobados, en orden de publicación
  audiencia.json    edad, sexo, ciudad, país y horas de conexión (si la API lo da)
  miniaturas.txt    csf-NN que aún no tienen miniatura en el panel (panel/miniaturas.json)
  python3 tools/panel_csf.py <reels.json descifrado> <historial.json> <cola.json> <salida>"""
import json, re, sys, pathlib, datetime, statistics
from zoneinfo import ZoneInfo

ROOT = pathlib.Path(__file__).resolve().parent.parent
MAD = ZoneInfo("Europe/Madrid")
DIAS = ["dilluns", "dimarts", "dimecres", "dijous", "divendres", "dissabte", "diumenge"]

def num(slug):
    m = re.match(r"(csf-\d+)", slug or "")
    return m.group(1) if m else None

def pilar(slug, titulo):
    for s in ((slug or "")[7:], (titulo or "").split("\n")[0].lower()):   # primero el slug; si no, la primera línea
        p = _pilar(s)
        if p:
            return p
    return "Altres"

def _pilar(s):
    for k, p in (("reto", "Retos d'estalvi"), ("bitcoin", "Cripto"), ("cripto", "Cripto"), ("mito", "Mites"),
                 ("hipoteca", "Habitatge"), ("alquiler", "Habitatge"), ("piso", "Habitatge"), ("euribor", "Habitatge"),
                 ("invert", "Inversió"), ("indexad", "Inversió"), ("nvidia", "Mercats"), ("bolsa", "Mercats"),
                 ("buffett", "Mercats"), ("prestamo", "Deute"), ("tarjeta", "Deute"), ("revolving", "Deute"),
                 ("sueldo", "Finances personals"), ("salario", "Finances personals"), ("irpf", "Finances personals"), ("nomina", "Finances personals"),
                 ("emergencia", "Estalvi i hàbits"), ("comision", "Inversió"), ("fondo", "Inversió"), ("regla-del-72", "Inversió"), ("chiringuito", "Mites"),
                 ("loteria", "Mites"), ("black-friday", "Mites"), ("tin-vs-tae", "Deute"), ("emancipacion", "Habitatge"),
                 ("ipc", "Actualitat"), ("inflacion", "Actualitat"), ("mil-euros-parados", "Actualitat"),
                 ("navidad", "Estalvi i hàbits"), ("regla-50", "Estalvi i hàbits"), ("suscripciones", "Estalvi i hàbits"),
                 ("menu-del-dia", "Estalvi i hàbits"), ("coche", "Estalvi i hàbits"), ("perro", "Estalvi i hàbits"),
                 ("movil", "Estalvi i hàbits"), ("vuelo", "Finances personals")):
        if k in s:
            return p
    return None

def spec_info(slug):
    f = ROOT / "generator" / "specs" / f"{slug}.json"
    if not slug or not f.exists():
        return {}
    try:
        s = json.loads(f.read_text(encoding="utf-8"))
    except Exception:
        return {}
    sc = s.get("scenes", [])
    return {"gancho": (sc[0].get("texto") or sc[0].get("voz")) if sc else None, "escenas": len(sc),
            "estilo": s.get("estilo") or "v2", "palabras": sum(len((x.get("voz") or "").split()) for x in sc),
            "experimentos": ",".join((s.get("plan") or {}).get("experimentos") or []) or None}

def main(reels_f, hist_f, cola_f, out):
    out = pathlib.Path(out).resolve()
    if ROOT in out.parents:
        sys.exit("La salida va fuera del repositorio.")
    out.mkdir(parents=True, exist_ok=True)
    data = json.loads(pathlib.Path(reels_f).read_text(encoding="utf-8"))
    hist = json.loads(pathlib.Path(hist_f).read_text(encoding="utf-8"))
    claves = json.loads((ROOT / "respuestas" / "claves.json").read_text(encoding="utf-8")).get("reels", {})
    mf = ROOT / "panel" / "miniaturas.json"   # csf-NN -> /_blob/... (miniaturas ya subidas al panel)
    minis = json.loads(mf.read_text(encoding="utf-8")) if mf.exists() else {}
    tiktok = {}
    tf = ROOT / "tiktok" / "publicados.json"
    if tf.exists():
        tiktok = json.loads(tf.read_text(encoding="utf-8")).get("publicados", {})
    ahora = datetime.datetime.now(datetime.timezone.utc)
    # historial por Reel: reproducciones a ~24 h y ~72 h de publicarse (de las fotos guardadas)
    por_reel = {}
    for h in hist.get("fotos", []):
        if h.get("slug"):
            por_reel.setdefault(h["slug"], []).append(h)
    filas, necesita, trials = [], set(), []
    for r in data.get("reels", []):
        slug = r.get("slug")
        if (slug or "").startswith("trial-"):   # Reels de prueba: aparte, para no falsear medianas (docs/trial-reels.md)
            trials.append({"slug": slug, "publicado": r["fecha"], "permalink": r.get("permalink"), "views": r.get("views"), "reach": r.get("reach"),
                           "media_vista_s": r.get("media_vista_s"), "pct_visto": r.get("pct_visto"), "skip_rate": r.get("reels_skip_rate"),
                           "comments": r.get("comments"), "shares": r.get("shares"), "saved": r.get("saved"), "follows": r.get("follows")})
            continue
        ts = datetime.datetime.fromisoformat(r["fecha"].replace("+0000", "+00:00"))
        loc = ts.astimezone(MAD)
        reach = r.get("reach") or 0
        per = lambda k: round(1000 * (r.get(k) or 0) / reach, 1) if reach else None
        cfg = claves.get(slug or "", {})
        info = spec_info(slug)
        edad_h = (ahora - ts).total_seconds() / 3600

        def a_las(horas):
            best = None
            for h in por_reel.get(slug, []):
                t = datetime.datetime.fromisoformat(h["foto"])
                d = (t - ts).total_seconds() / 3600
                if d <= horas + 6 and (best is None or d > best[0]):
                    best = (d, h.get("views"))
            return best[1] if best and best[0] >= horas * 0.5 else None

        n = num(slug) or (r.get("ig_id") or "")[-6:]
        if num(slug):
            necesita.add(num(slug))
        filas.append({
            "id": n, "slug": slug or "", "titulo": r.get("primera_linea") or "",
            "publicado": r["fecha"], "dia": loc.strftime("%Y-%m-%d"), "hora": loc.strftime("%H:%M"),
            "franja": "9:30" if loc.hour < 11 else "13:30" if loc.hour < 16 else "17:00" if loc.hour < 18 else "19:30",
            "dia_semana": DIAS[loc.weekday()], "edad_h": round(edad_h, 1),
            "tipo": "Repte" if "reto" in (slug or "") else "Altres", "pilar": pilar(slug, r.get("primera_linea")),
            "duracion_s": r.get("duracion_s"), "media_vista_s": r.get("media_vista_s"), "pct_visto": r.get("pct_visto"),
            "views": r.get("views"), "reach": r.get("reach"), "likes": r.get("likes"), "comments": r.get("comments"),
            "shares": r.get("shares"), "saved": r.get("saved"), "interacciones": r.get("total_interactions"),
            "skip_rate": r.get("reels_skip_rate"), "visitas_perfil": r.get("profile_visits"), "follows": r.get("follows"),
            "views_por_cuenta": round(r["views"] / reach, 2) if reach and r.get("views") else None,
            "likes_1000": per("likes"), "comments_1000": per("comments"), "shares_1000": per("shares"),
            "saved_1000": per("saved"), "follows_1000": per("follows"), "interacc_pct": round(100 * (r.get("total_interactions") or 0) / reach, 1) if reach else None,
            "views_24h": a_las(24), "views_72h": a_las(72),
            "palabra": cfg.get("palabra"), "regalo": cfg.get("regalo") or (f"Plantilla del {cfg['reto']}" if cfg.get("reto") else None),
            "gancho": info.get("gancho"), "escenas": info.get("escenas"), "palabras": info.get("palabras"),
            "estilo": info.get("estilo"), "experimentos": info.get("experimentos"),
            "tiktok": "sí" if slug in tiktok else "no", "permalink": r.get("permalink"), "miniatura": minis.get(n, ""),
        })
    filas.sort(key=lambda f: f["publicado"], reverse=True)
    (out / "reels.json").write_text(json.dumps(filas, ensure_ascii=False), encoding="utf-8")
    (out / "trials.json").write_text(json.dumps(trials, ensure_ascii=False), encoding="utf-8")

    hrows = [{"foto": h["foto"], "id": num(h.get("slug")) or "", "views": h.get("views"), "reach": h.get("reach"),
              "likes": h.get("likes"), "comments": h.get("comments"), "shares": h.get("shares"), "saved": h.get("saved")}
             for h in hist.get("fotos", []) if num(h.get("slug")) and h.get("views") is not None]
    hrows.sort(key=lambda x: (x["id"], x["foto"]))
    (out / "historial.json").write_text(json.dumps(hrows, ensure_ascii=False), encoding="utf-8")

    c = data.get("cuenta") or {}
    cuenta = []
    for d in c.get("diario", []):
        cuenta.append({"dia": d["dia"], **{k: d.get(k) for k in ("views", "reach", "accounts_engaged", "total_interactions",
                       "likes", "comments", "shares", "saves", "profile_views", "website_clicks", "profile_links_taps",
                       "nuevos_seguidores", "dejan_de_seguir")}})
    (out / "cuenta.json").write_text(json.dumps(cuenta, ensure_ascii=False), encoding="utf-8")

    seg = [{"foto": k, "seguidores": v} for k, v in sorted(hist.get("seguidores", {}).items())]
    if c.get("followers_count") is not None:
        seg.append({"foto": data.get("actualizado", ""), "seguidores": c["followers_count"]})
    seen, seg2 = set(), []
    for s in seg:   # una foto por día (la última)
        k = s["foto"][:10]
        seg2 = [x for x in seg2 if x["foto"][:10] != k] + [s]
    (out / "seguidores.json").write_text(json.dumps(seg2, ensure_ascii=False), encoding="utf-8")

    cola = json.loads(pathlib.Path(cola_f).read_text(encoding="utf-8"))
    pend = []
    for x in cola:
        if x.get("estado") not in ("pendiente", "aprobado") or x.get("publicado_en"):
            continue
        slug = x.get("slug") or x["key"]
        pj = ROOT / "posts" / slug / "post.json"
        if not pj.exists():
            continue
        p = json.loads(pj.read_text(encoding="utf-8"))
        if not p.get("video_url"):
            continue   # carruseles antiguos: no se publican mientras dure "solo Reels"
        n = num(slug)
        necesita.add(n)
        pend.append({"id": n, "slug": slug, "estado": x["estado"], "prioridad": x.get("prioridad") or 0,
                     "fecha": x.get("fecha") or "", "titulo": (p.get("caption") or "").split("\n")[0][:140],
                     "tipo": "Repte" if "reto" in slug else "Altres", "pilar": pilar(slug, p.get("caption")),
                     "palabra": claves.get(slug, {}).get("palabra"), "miniatura": minis.get(n, "")})
    ap = sorted([p for p in pend if p["estado"] == "aprobado"], key=lambda p: (-p["prioridad"], p["fecha"]))
    for i, p in enumerate(ap, 1):
        p["orden"] = i
    pe = sorted([p for p in pend if p["estado"] == "pendiente"], key=lambda p: p["fecha"], reverse=True)
    (out / "cola.json").write_text(json.dumps(ap + pe, ensure_ascii=False), encoding="utf-8")

    aud = []
    a = c.get("audiencia") or {}
    for met, brs in a.items():
        if met in ("_errores", "online_followers"):
            continue
        for br, res in (brs or {}).items():
            for it in res:
                aud.append({"metrica": met, "desglose": br, "valor": it.get("valor"), "n": it.get("n")})
    for hora, v in sorted(((a.get("online_followers") or {}) if isinstance(a.get("online_followers"), dict) else {}).items(),
                          key=lambda kv: int(kv[0])):
        aud.append({"metrica": "online_followers", "desglose": "hora", "valor": str(hora), "n": v})
    (out / "audiencia.json").write_text(json.dumps(aud, ensure_ascii=False), encoding="utf-8")
    (out / "miniaturas.txt").write_text("\n".join(sorted(x for x in necesita if x and x not in minis)) + "\n")
    print(f"OK: {len(filas)} Reels, {len(hrows)} fotos, {len(cuenta)} días, {len(ap)} aprobados + {len(pe)} pendientes, "
          f"{len(aud)} filas de audiencia (errores: {list((a.get('_errores') or {}).keys())[:4]})")

if __name__ == "__main__":
    main(*sys.argv[1:5])
