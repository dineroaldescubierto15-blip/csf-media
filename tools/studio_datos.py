#!/usr/bin/env python3
"""Dades del "CSF Studio" (20-12-2026, petició de Pol): el tauler de treball amb l'aspecte del "Content Hub" dels seus
vídeos de referència. Junta en UN sol studio.json (i les miniatures) tot el que mostra el tauler:
  reels publicats amb mètriques, cua (pendents i aprovats amb la franja prevista), compte, seguidors, audiència,
  historial, anàlisi del dia, nínxol (el 10 % que més destaca), competència, idees, experiments, sèries, reptes,
  regals, ganxos i el "cervell" de la marca.
Les dades desxifrades NO es pugen mai al repo: la sortida va fora (el tauler és un artifact privat de Pol).
  python3 tools/studio_datos.py <sortida de panel_csf.py + panel_analisis.py> <carpeta del nínxol desxifrat> <sortida>
"""
import json, re, sys, pathlib, statistics as st, datetime, subprocess
from zoneinfo import ZoneInfo

ROOT = pathlib.Path(__file__).resolve().parent.parent
MAD = ZoneInfo("Europe/Madrid")
FRANJAS = [(10, 30), (13, 30), (19, 30)]
# Comptes de finances personals en espanyol (els de notícies, política o història queden a "Tots")
ES = {"metododinero", "mispropiasfinanzas", "franromerooriginal", "proyectostriunfadores", "dmj_finance",
      "invertirjoven", "finect", "pitu.tax", "economipedia", "kevin_vidaenequilibrio", "andresgarzam", "br.entrenadorfinanciero",
      "conceptodinero", "angiecoachdeahorro", "unatipamas___", "yhorbrancervantesdezaaa"}

def J(p, d=None):
    try:
        return json.loads(pathlib.Path(p).read_text(encoding="utf-8"))
    except Exception:
        return d

def num(slug):
    m = re.match(r"(csf-\d+)", slug or "")
    return m.group(1) if m else (slug or "")

def serie(slug, cap):
    t = (cap or "")
    m = re.search(r"(Retos de ahorro 2027|Errores con el dinero|Top 5|Te deben dinero|25 años del euro|¿A o B\?|Hacienda te devuelve|"
                  r"Adivina la cifra|Paradojas del dinero|Parecer rico vs ser rico|Tu sueldo al desnudo|Historias de dinero)[^\n]*?N\.º\s*(\d+)", t)
    if m:
        return m.group(1), int(m.group(2))
    if "reto" in (slug or ""):
        return "Retos de ahorro 2027", None
    if "bitcoin" in (slug or ""):
        return "Bitcoin", None
    if "mito" in (slug or ""):
        return "Mito o realidad", None
    return None, None

def miniatura(slug, out):
    """Miniatura del tauler (22-12-2026, Pol: «assegura't sempre que surten les miniatures»): el fotograma de 2,5 s del
    reel.mp4 (la mateixa portada que posa Make a Instagram) o, si no hi ha vídeo, cover.jpg. Es refà si el vídeo o la
    portada són més nous que la miniatura (abans es quedava la versió antiga o sortia en negre)."""
    d = ROOT / "posts" / slug
    mp4, cov = d / "reel.mp4", d / "cover.jpg"
    por = d / "portada.jpg"  # portada pròpia (docs/portadas.md): és la que es veu al feed
    src = por if por.exists() else mp4 if mp4.exists() else cov if cov.exists() else None
    if not src:
        FALTEN.append(slug); return ""
    dst = out / "thumbs" / f"{num(slug)}.jpg"
    if not dst.exists() or dst.stat().st_mtime < src.stat().st_mtime or dst.stat().st_size < 2000:
        dst.parent.mkdir(parents=True, exist_ok=True)
        pre = ["-ss", "2.5"] if src == mp4 else []
        subprocess.run(["ffmpeg", "-loglevel", "error", "-y", *pre, "-i", str(src), "-frames:v", "1",
                        "-vf", "scale=216:384", "-q:v", "5", str(dst)])
        if (not dst.exists() or dst.stat().st_size < 2000) and src == mp4 and cov.exists():
            subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", str(cov), "-vf", "scale=216:384", "-q:v", "5", str(dst)])
    if not dst.exists() or dst.stat().st_size < 2000:
        FALTEN.append(slug); return ""
    return f"thumbs/{num(slug)}.jpg"

FALTEN = []

def franjas(desde, n):
    out, d = [], desde.astimezone(MAD)
    dia = d.date()
    while len(out) < n:
        for h, m in FRANJAS:
            t = datetime.datetime(dia.year, dia.month, dia.day, h, m, tzinfo=MAD)
            if t > d and len(out) < n:
                out.append(t)
        dia += datetime.timedelta(days=1)
    return out

def main(raw, nicho_dir, out):
    raw, out = pathlib.Path(raw), pathlib.Path(out).resolve()
    if ROOT in out.parents:
        sys.exit("La sortida va fora del repositori.")
    out.mkdir(parents=True, exist_ok=True)
    ahora = datetime.datetime.now(datetime.timezone.utc)
    claves = (J(ROOT / "respuestas" / "claves.json", {}) or {}).get("reels", {})
    reels = J(raw / "reels.json", [])
    posts = {}
    for p in (ROOT / "posts").glob("csf-*/post.json"):
        posts[p.parent.name] = J(p, {})
    for r in reels:
        cap = (posts.get(r["slug"]) or {}).get("caption", "")
        s, n = serie(r["slug"], cap)
        r.update({"serie": s, "episodi": n, "thumb": miniatura(r["slug"], out) if r.get("slug") else ""})
    # Cua: pendents i aprovats, amb el text complet i la franja prevista dels aprovats
    cola = J(raw / "cola.json", [])
    for c in cola:
        p = posts.get(c["slug"]) or {}
        cap = p.get("caption", "")
        s, n = serie(c["slug"], cap)
        k = claves.get(c["slug"], {})
        c.update({"caption": cap, "video_url": p.get("video_url", ""), "thumb": miniatura(c["slug"], out), "serie": s, "episodi": n,
                  "regalo": k.get("regalo") or (f"Plantilla del {k['reto']}" if k.get("reto") else None), "web": k.get("web")})
    ap = [c for c in cola if c["estado"] == "aprobado"]
    for c, t in zip(ap, franjas(ahora, len(ap))):
        c["sale"] = t.isoformat()
    # Nínxol: el 10 % de cada compte que més es surt de la seva mediana
    ni = J(pathlib.Path(nicho_dir) / "nicho.json", {}) or {}
    V = ni.get("videos", [])
    def score(v):
        return (v.get("vistas") if v["plataforma"] == "tiktok" else (v.get("likes") or 0) + 3 * (v.get("comentarios") or 0)) or 0
    por = {}
    for v in V:
        if v.get("fuente") == "cuenta":
            por.setdefault((v["plataforma"], v["cuenta"]), []).append(v)
    top, comp = [], []
    segs = {(c["plataforma"], c["cuenta"]): c for c in ni.get("cuentas", [])}
    for (pl, cu), vs in por.items():
        vs = [v for v in vs if score(v) > 0]
        if len(vs) < 8:
            continue
        m = st.median([score(v) for v in vs])
        for v in vs:
            v["mult"] = round(score(v) / m, 1) if m else 0
        vs.sort(key=lambda v: -v["mult"])
        k = max(1, round(len(vs) * 0.1))
        fechas = sorted(v["fecha"][:10] for v in vs if v.get("fecha"))
        semanas = max(1, (datetime.date.fromisoformat(fechas[-1]) - datetime.date.fromisoformat(fechas[0])).days / 7) if fechas else 1
        info = segs.get((pl, cu), {})
        comp.append({"cuenta": cu, "plataforma": pl, "nombre": info.get("nombre") or cu, "seguidores": info.get("seguidores") or vs[0].get("seguidores"),
                     "es": cu in ES, "posts": len(vs), "por_semana": round(len(vs) / semanas, 1),
                     "med_likes": st.median([v.get("likes") or 0 for v in vs]), "med_coment": st.median([v.get("comentarios") or 0 for v in vs]),
                     "med_vistas": st.median([v["vistas"] for v in vs if v.get("vistas")]) if any(v.get("vistas") for v in vs) else None,
                     "url": f"https://www.instagram.com/{cu}/" if pl == "instagram" else f"https://www.tiktok.com/@{cu}",
                     "top": [{"url": v["url"], "mult": v["mult"], "caption": (v.get("caption") or "")[:160]} for v in vs[:3]]})
        for v in vs[:k]:
            top.append({"cuenta": cu, "plataforma": pl, "es": cu in ES, "mult": v["mult"], "vistas": v.get("vistas"), "likes": v.get("likes"),
                        "comentarios": v.get("comentarios"), "fecha": (v.get("fecha") or "")[:10], "url": v["url"],
                        "caption": (v.get("caption") or "").replace("\n", " ")[:220], "duracion": v.get("duracion")})
    busqueda = sorted([{"cuenta": v["cuenta"], "plataforma": v["plataforma"], "busqueda": v["fuente"].replace("busqueda: ", ""),
                        "vistas": v.get("vistas"), "likes": v.get("likes"), "comentarios": v.get("comentarios"), "url": v["url"],
                        "caption": (v.get("caption") or "").replace("\n", " ")[:220]}
                       for v in V if v.get("fuente", "").startswith("busqueda") and v.get("vistas")], key=lambda x: -x["vistas"])[:40]
    top.sort(key=lambda x: (not x["es"], -x["mult"]))
    comp.sort(key=lambda x: (not x["es"], -(x["seguidores"] or 0)))
    # Ganxos: escena 1 de cada Reel publicat
    ganchos = []
    for r in reels:
        sp = J(ROOT / "generator" / "specs" / f"{r['slug']}.json", {}) or {}
        sc = sp.get("scenes") or []
        if sc:
            ganchos.append({"id": r["id"], "slug": r["slug"], "gancho": sc[0].get("texto") or sc[0].get("voz"), "views": r.get("views"),
                            "pct_visto": r.get("pct_visto"), "skip_rate": r.get("skip_rate"), "comments": r.get("comments"),
                            "serie": r.get("serie"), "thumb": r.get("thumb")})
    # Sèries (docs/series.md) i registre d'episodis
    series, eps = [], []
    for line in (ROOT / "docs" / "series.md").read_text(encoding="utf-8").splitlines():
        m = re.match(r"\|\s*(\d+)\s*\|\s*\*\*(.+?)\*\*[^|]*\|(.+?)\|(.+?)\|(.+?)\|\s*$", line)
        if m:
            series.append({"n": int(m.group(1)), "nom": m.group(2).strip(), "gancho": m.group(3).strip(), "estructura": m.group(4).strip(), "regalo": m.group(5).strip()})
        m = re.match(r"\|\s*([^|*#][^|]+?)\s*\|\s*(\d+)\s*\|\s*(csf-\d+)\s*\|\s*(.+?)\s*\|\s*$", line)
        if m:
            eps.append({"serie": m.group(1), "n": int(m.group(2)), "id": m.group(3), "tema": m.group(4)})
    retos = []
    for line in (ROOT / "docs" / "retos.md").read_text(encoding="utf-8").splitlines():
        m = re.match(r"\|\s*(\d+)\s*\|\s*(csf-\d+)[^|]*\|\s*(.+?)\s*\|\s*(.+?)\s*\|\s*$", line)
        if m:
            retos.append({"n": int(m.group(1)), "id": m.group(2), "reto": m.group(3), "tabla": m.group(4)})
    regalos = [{"id": num(s), "slug": s, "palabra": k.get("palabra"), "regalo": k.get("regalo") or k.get("reto"), "web": k.get("web"),
                "recurso": k.get("recurso")} for s, k in claves.items() if k.get("palabra")]
    regalos.sort(key=lambda x: int(re.sub(r"\D", "", x["id"]) or 0), reverse=True)
    # Test de viralitat (docs/test-viralidad.md), carrusels i destacades: miniatures incloses
    vir = {k: {x: v.get(x) for x in ("indice", "nivel", "partes", "fecha")} for k, v in (J(ROOT / "viralidad" / "puntuaciones.json", {}) or {}).get("reels", {}).items()}
    def mini(src, rel, w):
        d = out / rel; d.parent.mkdir(parents=True, exist_ok=True)
        subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", str(src), "-vf", f"scale={w}:-2", "-q:v", "5", str(d)], check=True); return rel
    def tira(fs, rel, h):  # totes les imatges en una de sola (menys fitxers per publicar)
        from PIL import Image
        ims = [Image.open(f).convert("RGBA") for f in fs]; ims = [i.resize((round(i.width * h / i.height), h), 1) for i in ims]
        t = Image.new("RGBA", (sum(i.width + 14 for i in ims) - 14, h)); x = 0
        for i in ims: t.paste(i, (x, 0)); x += i.width + 14
        d = out / rel; d.parent.mkdir(parents=True, exist_ok=True); t.save(d, quality=82, method=4); return {"tira": rel, "n": len(ims)}
    est = {c["slug"]: c for c in J(raw / "carruseles.json", [])}
    carr = [{"id": num(x), "slug": x, "estado": c.get("estado"), "prioridad": c.get("prioridad") or 0, "caption": posts.get(x, {}).get("caption", ""),
             **tira(sorted((ROOT / "posts" / x).glob("[0-9][0-9].jpg")), f"car/{num(x)}.webp", 520)} for x, c in sorted(est.items(), key=lambda t: -int(re.sub(r"\D", "", num(t[0])) or 0))]
    dest = [{"id": d.name, "nom": d.name[2:].replace("-", " ").capitalize().replace("aqui", "aquí"), "portada": mini(ROOT / "destacadas/portadas" / f"{d.name}.jpg", f"des/{d.name}.jpg", 200),
             **tira(sorted(d.glob("[0-9][0-9].jpg")), f"des/{d.name}.webp", 640)} for d in sorted((ROOT / "destacadas").glob("[0-9]-*"))]
    # Reels de prova (posts/trial-<família>-NN): una sola imatge per família amb totes les portades en fila
    tst, trials = {t["slug"]: t for t in J(raw / "trials.json", []) or []}, []
    for fam in sorted({x.name.rsplit("-", 1)[0] for x in (ROOT / "posts").glob("trial-*-[0-9][0-9]") if (x / "reel.mp4").exists() and (x / "post.json").exists()}):
        ds = [x for x in sorted((ROOT / "posts").glob(f"{fam}-[0-9][0-9]")) if (x / "reel.mp4").exists() and (x / "post.json").exists()]
        fr = []
        for x in ds:
            t = out / f".{x.name}.jpg"
            subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-ss", "2.5", "-i", str(x / "reel.mp4"), "-frames:v", "1", "-vf", "scale=270:480", str(t)], check=True); fr.append(t)
        from PIL import Image
        im = Image.new("RGB", (270 * len(fr), 480))
        for i, t in enumerate(fr): im.paste(Image.open(t), (270 * i, 0)); t.unlink()
        rel = f"tri/{fam}.webp"; (out / "tri").mkdir(exist_ok=True); im.save(out / rel, quality=82, method=4)
        for i, x in enumerate(ds):
            sp = J(ROOT / "generator/specs" / f"{x.name}.json", {}); p = J(x / "post.json", {})
            trials.append({"slug": x.name, "familia": fam[6:], "n": int(x.name[-2:]), "base": sp.get("trial"), "cambia": sp.get("plan", {}).get("cambia", ""),
                           "gancho": sp.get("plan", {}).get("gancho", ""), "caption": p.get("caption", ""), "video_url": p.get("video_url", ""),
                           "tira": rel, "pos": i, "de": len(ds), "stats": tst.get(x.name)})
            oj = J(ROOT / "generator" / "trials_orden.json", {}) or {}; od = oj.get(fam[6:], []); trials[-1]["cambia"] = oj.get("canvia", {}).get(x.name) or trials[-1]["cambia"]; t = trials[-1]; t["ordre"] = od.index(t["n"]) + 1 if t["n"] in od else 50 + t["n"]   # de més a menys diferent de l'original
    pub = (J(ROOT / "trials/publicados.json", {}) or {}).get("publicados", {}); plan = J(ROOT / "trials/plan.json", {}) or {}   # planning dels Reels de prova (tools/plan_trials.py)
    # Vídeo lleuger de cada Reel de prova, per mirar-lo dins del Studio (prv/<slug>.mp4: publica'ls sempre amb la pàgina)
    (out / "prv").mkdir(exist_ok=True)
    def prv(s):
        a, b = ROOT / "posts" / s / "reel.mp4", out / "prv" / f"{s}.mp4"
        if not b.exists() or b.stat().st_mtime < a.stat().st_mtime:
            subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", str(a), "-vf", "scale=432:768", "-c:v", "libx264", "-preset", "veryfast", "-crf", "30", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "64k", "-ac", "1", "-movflags", "+faststart", str(b)], check=True)
    import concurrent.futures
    with concurrent.futures.ThreadPoolExecutor(3) as ex: list(ex.map(prv, [t["slug"] for t in trials]))
    for t in trials:
        t["prv"] = f"prv/{t['slug']}.mp4"
        if t["slug"] in pub: t["pub"] = {k: pub[t["slug"]].get(k) for k in ("fecha", "permalink", "franja")}
    cuenta = J(raw / "cuenta.json", [])
    seguidores = J(raw / "seguidores.json", [])
    data = {
        "actualizado": ahora.isoformat(), "seguidores": (seguidores[-1]["seguidores"] if seguidores else None),
        "reels": reels, "cola": cola, "cuenta": cuenta, "seguidores_hist": seguidores, "audiencia": J(raw / "audiencia.json", []),
        "historial": [{"id": h["id"], "foto": h["foto"], "views": h["views"]} for h in J(raw / "historial.json", [])],
        "analisis": J(raw / "analisis.json", []), "nicho_top": top[:80], "nicho_busqueda": busqueda, "competencia": comp,
        "ideas": (J(ROOT / "nicho" / "ideas.json", {}) or {}).get("rows", []),
        "experimentos": (J(ROOT / "nicho" / "experimentos.json", {}) or {}).get("rows", []),
        "conclusiones": (J(ROOT / "nicho" / "conclusiones.json", {}) or {}).get("rows", []),
        "series": series, "episodios": eps, "retos": retos, "regalos": regalos, "ganchos": ganchos,
        "viralidad": vir, "carruseles": carr, "destacadas": dest, "trials": trials, "trials_pla": plan, "recom": (J(ROOT / "panel" / "recomanacions.json", {}) or {}).get("reels", {}), "millores": J(ROOT / "panel" / "millores.json", {}),
        "nicho_fecha": (ni.get("meta") or {}).get("generado", "")[:10],
    }
    (out / "studio.json").write_text(json.dumps(data, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    print(f"OK: {len(reels)} reels, {len(cola)} a la cua ({len(ap)} aprovats), {len(top)} destacats del nínxol, {len(comp)} comptes, "
          f"{len(data['ideas'])} idees, {len(series)} sèries, {len(regalos)} regals, {len(list((out / 'thumbs').glob('*.jpg')))} miniatures")
    import studio_xarxes; studio_xarxes.main(out, raw / "tiktok.json", raw / "clics.json")   # pestanyes TikTok, YouTube i Clics (2-1-2027)
    if FALTEN:  # el tauler no pot sortir amb miniatures en negre (Pol, 22-12-2026)
        print("ERROR: falten miniatures de:", ", ".join(sorted(set(FALTEN))), "(cal reel.mp4 o cover.jpg)")
        sys.exit(2)

if __name__ == "__main__":
    main(*sys.argv[1:4])
