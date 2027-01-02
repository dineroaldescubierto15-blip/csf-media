#!/usr/bin/env python3
"""Lee las estadísticas de los Reels de @capital.sin.filtros (API oficial de Instagram) y las guarda en stats/.

Uso (lo ejecuta el workflow .github/workflows/stats-reels.yml cada día; también a mano):
  IG_TOKEN=... [IG_USER_ID=...] python3 tools/ig_stats.py [--dias 60]

- IG_TOKEN: token de acceso de larga duración de la cuenta (secreto de GitHub, NUNCA en el repo).
  · Token de "Instagram API con inicio de sesión de Instagram" (empieza por "IG..."): usa graph.instagram.com/me.
  · Token de "inicio de sesión de Facebook" (empieza por "EAA..."): usa graph.facebook.com/<IG_USER_ID>.
- Escribe reels.json (todas las métricas, por Reel) y resum.md (tabla) en $STATS_DIR. En el workflow es una carpeta
  temporal: los archivos se CIFRAN con tools/stats_crypto.py y solo se suben cifrados (el repo es público).
  Solo métricas agregadas de los vídeos: ni tokens ni datos de personas.
- Cruza cada vídeo con su slug comparando el caption con posts/<slug>/post.json, y calcula el % visto de media
  (tiempo medio de visualización ÷ duración del mp4).

Métricas (las que la API dé para cada Reel): views (reproducciones), reach (cuentas alcanzadas), ig_reels_avg_watch_time
(tiempo medio, ms), ig_reels_video_view_total_time (ms), likes, comments, shares (envíos), saved (guardados),
total_interactions, follows (seguidores ganados, si está disponible).
Cuenta ("cuenta" en reels.json): followers_count, follows_count, media_count y, por día (últimos 30), views, reach,
accounts_engaged, total_interactions, likes, comments, shares, saves, profile_views y nuevos seguidores / dejan de seguir.
"""
import json, os, re, sys, pathlib, subprocess, datetime, urllib.request, urllib.parse, urllib.error, concurrent.futures

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = pathlib.Path(os.environ.get("STATS_DIR") or (ROOT / "stats"))
VER = "v22.0"
METRICS = ["views", "reach", "ig_reels_avg_watch_time", "ig_reels_video_view_total_time", "likes", "comments",
           "shares", "saved", "total_interactions", "follows",
           # 17-12-2026 (panel de Pol): las que la API dé de estas se guardan; las que no, quedan en _errores
           "reels_skip_rate", "profile_visits", "profile_activity", "facebook_views", "crossposted_views"]

def get(url, params):
    q = urllib.parse.urlencode(params)
    try:
        with urllib.request.urlopen(f"{url}?{q}", timeout=60) as r:
            return json.load(r)
    except urllib.error.HTTPError as e:
        body = e.read().decode("utf-8", "replace")
        try:
            err = json.loads(body).get("error", {})
        except Exception:
            err = {"message": body[:300]}
        raise RuntimeError(f"HTTP {e.code}: {err.get('message')} (code {err.get('code')})")

def norm(s):
    s = re.sub(r"[^\w]+", " ", (s or "").lower()).strip()
    return s[:80]

def slugs_by_caption():
    m = {}
    for pj in ROOT.glob("posts/*/post.json"):
        if pj.parent.name.startswith("trial-"):  # los de prueba se reconocen por su id (trials/publicados.json); comparten caption con su original
            continue
        try:
            d = json.loads(pj.read_text(encoding="utf-8"))
        except Exception:
            continue
        if d.get("caption"):
            m[norm(d["caption"])] = pj.parent.name
    return m

def duration(slug):
    if not slug: return None   # 30-12-2026: un vídeo sin slug paraba toda la lectura
    f = ROOT / "posts" / slug / "reel.mp4"
    if not f.exists(): return None
    try:
        out = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(f)],
                             capture_output=True, text=True, timeout=30).stdout.strip()
        return float(out)
    except Exception:
        return None

MALAS = {}   # métrica -> error: si falla en un Reel por no existir, no se vuelve a pedir (antes: ~15 llamadas por Reel)

def insights(base, mid, tok):
    got = {}
    pedir = [m for m in METRICS if m not in MALAS]
    try:
        d = get(f"{base}/{mid}/insights", {"metric": ",".join(pedir), "access_token": tok})
        for it in d.get("data", []):
            v = it.get("values", [{}])[0].get("value") if it.get("values") else it.get("total_value", {}).get("value")
            got[it["name"]] = v
        return got
    except RuntimeError:
        pass
    errs = {}
    for m in pedir:  # alguna métrica no está disponible: se piden de una en una
        try:
            d = get(f"{base}/{mid}/insights", {"metric": m, "access_token": tok})
            for it in d.get("data", []):
                got[it["name"]] = it.get("values", [{}])[0].get("value") if it.get("values") else it.get("total_value", {}).get("value")
        except RuntimeError as e:
            errs[m] = str(e)[:200]
            if "metric" in str(e).lower() or "(code 100)" in str(e):
                MALAS[m] = str(e)[:200]
    if errs and not got:
        print(f"  aviso: sin estadísticas para {mid}: {next(iter(errs.values()))}")
    if errs:
        got["_errores"] = errs
    return got

CUENTA_DIA = ["views", "reach", "accounts_engaged", "total_interactions", "likes", "comments", "shares", "saves",
              "profile_views", "follows_and_unfollows", "website_clicks", "profile_links_taps", "replies"]

def audiencia(base, me, tok):
    """Público (17-12-2026, panel de Pol): edad, sexo, ciudad y país de seguidores y de cuentas que interactúan,
    y a qué hora están conectados los seguidores. La API lo da a partir de ~100 seguidores; si no, queda el error."""
    out, errs = {}, {}
    for met in ("follower_demographics", "engaged_audience_demographics", "reached_audience_demographics"):
        for br in ("age", "gender", "city", "country"):
            prm = {"metric": met, "period": "lifetime", "metric_type": "total_value", "breakdown": br, "access_token": tok}
            if met != "follower_demographics":
                prm["timeframe"] = "this_month"
            try:
                d = get(f"{base}/{me}/insights", prm)
                res = []
                for it in d.get("data", []):
                    for b in it.get("total_value", {}).get("breakdowns", []):
                        for r in b.get("results", []):
                            res.append({"valor": (r.get("dimension_values") or [""])[0], "n": r.get("value")})
                out.setdefault(met, {})[br] = res
            except RuntimeError as e:
                errs[f"{met}/{br}"] = str(e)[:160]
    try:
        d = get(f"{base}/{me}/insights", {"metric": "online_followers", "period": "lifetime", "access_token": tok})
        out["online_followers"] = (d.get("data") or [{}])[0].get("values", [{}])[-1].get("value")
    except RuntimeError as e:
        errs["online_followers"] = str(e)[:160]
    if errs:
        out["_errores"] = errs
    return out

def cuenta(base, me, tok, dias=60):
    """Datos de la cuenta: seguidores ahora (followers_count) y métricas diarias de los últimos `dias` días
    (total_value por día; follows_and_unfollows con desglose seguir/dejar de seguir). Lo que la API no dé, en _errores."""
    out = {"_errores": {}}
    try:
        u = get(f"{base}/{me}", {"fields": "followers_count,follows_count,media_count", "access_token": tok})
        out.update({k: u.get(k) for k in ("followers_count", "follows_count", "media_count")})
    except RuntimeError as e:
        out["_errores"]["perfil"] = str(e)[:200]
    hoy = datetime.datetime.now(datetime.timezone.utc).replace(hour=0, minute=0, second=0, microsecond=0)
    def un_dia(i):
        a = hoy - datetime.timedelta(days=i); b = a + datetime.timedelta(days=1)
        fila = {"dia": a.strftime("%Y-%m-%d")}
        for m in CUENTA_DIA:
            prm = {"metric": m, "period": "day", "metric_type": "total_value", "since": int(a.timestamp()),
                   "until": int(b.timestamp()), "access_token": tok}
            if m == "follows_and_unfollows":
                prm["breakdown"] = "follow_type"
            try:
                d = get(f"{base}/{me}/insights", prm)
                for it in d.get("data", []):
                    tv = it.get("total_value", {})
                    if m == "follows_and_unfollows":
                        for br in tv.get("breakdowns", []):
                            for r in br.get("results", []):
                                k = (r.get("dimension_values") or [""])[0].lower()
                                fila["nuevos_seguidores" if "non" not in k and "un" not in k and "follower" in k else
                                     "dejan_de_seguir" if ("non" in k or "un" in k) else k] = r.get("value")
                    else:
                        fila[m] = tv.get("value")
            except RuntimeError as e:
                out["_errores"].setdefault(m, str(e)[:200])
        return fila
    # 17-12-2026: 60 días x 13 métricas son ~800 llamadas; en paralelo para no pasar el tiempo del workflow
    with concurrent.futures.ThreadPoolExecutor(8) as ex:
        out["diario"] = list(ex.map(un_dia, range(dias, 0, -1)))
    try:
        out["audiencia"] = audiencia(base, me, tok)
    except Exception as e:
        out["_errores"]["audiencia"] = str(e)[:200]
    if not out["_errores"]:
        out.pop("_errores")
    return out

def main():
    tok = os.environ.get("IG_TOKEN", "").strip()
    if not tok:
        sys.exit("Falta IG_TOKEN (secreto de GitHub). Ver docs/estadisticas.md.")
    dias = int(sys.argv[sys.argv.index("--dias") + 1]) if "--dias" in sys.argv else 120
    # Cuenta de @capital.sin.filtros (ya figura en CLAUDE.md; IG_USER_ID solo la sustituye si hiciera falta)
    uid = os.environ.get("IG_USER_ID", "").strip() or "17841428832055293"
    cands = [(f"https://graph.instagram.com/{VER}", "me"), (f"https://graph.facebook.com/{VER}", uid),
             (f"https://graph.instagram.com/{VER}", uid)]
    if not tok.startswith("IG"):
        cands = cands[1:] + cands[:1]
    errs = []
    for base, me in cands:
        try:
            get(f"{base}/{me}", {"fields": "id,username", "access_token": tok})
            break
        except RuntimeError as e:
            errs.append(f"{base.split('/')[2]}/{me}: {e}")
    else:
        sys.exit("El token no funciona con ninguna API de Instagram:\n  " + "\n  ".join(errs))
    kind = "IG" if tok.startswith("IG") else "EAA" if tok.startswith("EAA") else "otro"
    print(f"API: {base} ({me}); tipo de token: {kind}")
    for pb in (f"https://graph.facebook.com/{VER}", f"https://graph.instagram.com/{VER}"):  # diagnóstico: permisos concedidos
        try:
            pr = get(f"{pb}/me/permissions", {"access_token": tok})
            print(f"  permisos ({pb.split('/')[2]}):", ", ".join(f"{x.get('permission')}={x.get('status')}" for x in pr.get("data", [])))
        except RuntimeError as e:
            print(f"  permisos ({pb.split('/')[2]}): no disponible ({e})")
    desde = datetime.datetime.now(datetime.timezone.utc) - datetime.timedelta(days=dias)
    caps = slugs_by_caption()
    rows, url, params = [], f"{base}/{me}/media", {
        "fields": "id,caption,media_type,media_product_type,permalink,timestamp,like_count,comments_count,thumbnail_url",
        "limit": 50, "access_token": tok}
    vistos, tf = set(), ROOT / "trials" / "publicados.json"  # Reels de prueba: puede que no salgan en la lista de la cuenta; se leen por su id
    PT = json.loads(tf.read_text(encoding="utf-8"))["publicados"] if tf.exists() else {}; por_id = {x["media_id"]: s for s, x in PT.items()}
    primera = {norm(json.loads(q.read_text(encoding="utf-8")).get("caption", "").split("\n")[0]): q.parent.name for q in ROOT.glob("posts/*/post.json") if not q.parent.name.startswith("trial-")}   # si el texto se corrigió después de publicar, vale la primera línea
    trials = [x["media_id"] for x in (json.loads(tf.read_text(encoding="utf-8"))["publicados"] if tf.exists() else {}).values()]
    while url:
        if url == "trials":
            d = {"data": []}
            for i in trials:
                if i not in vistos:
                    try: d["data"].append(get(f"{base}/{i}", {"fields": "id,caption,media_type,media_product_type,permalink,timestamp,like_count,comments_count", "access_token": tok}))
                    except RuntimeError as e: print(f"  Reel de prueba {i}: no disponible ({e})")
        else:
            d = get(url, params) if params else json.load(urllib.request.urlopen(url, timeout=60))
        params = None
        vistos.update(m["id"] for m in d.get("data", []))
        stop = False
        for m in d.get("data", []):
            ts = datetime.datetime.strptime(m["timestamp"], "%Y-%m-%dT%H:%M:%S%z")
            if ts < desde:
                stop = True; break
            if m.get("media_product_type") != "REELS" and m.get("media_type") != "VIDEO":
                continue
            slug = por_id.get(m["id"]) or caps.get(norm(m.get("caption"))) or primera.get(norm((m.get("caption") or "").split("\n")[0]) or "-")
            ins = insights(base, m["id"], tok)
            dur = duration(slug)
            avg = (ins.get("ig_reels_avg_watch_time") or 0) / 1000
            reach = ins.get("reach") or 0
            rows.append({"slug": slug, "fecha": m["timestamp"], "permalink": m.get("permalink"), "ig_id": m["id"],
                         "primera_linea": (m.get("caption") or "").split("\n")[0][:120],
                         "duracion_s": round(dur, 1) if dur else None, "media_vista_s": round(avg, 1),
                         "pct_visto": round(100 * avg / dur) if dur and avg else None,
                         "envios_por_1000_alcance": round(1000 * (ins.get("shares") or 0) / reach, 1) if reach else None,
                         **ins})
        sig = None if stop else d.get("paging", {}).get("next")
        url = sig or ("trials" if trials and url != "trials" else None)
    OUT.mkdir(exist_ok=True)
    now = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    try:
        cta = cuenta(base, me, tok)
        print(f"Cuenta: {cta.get('followers_count')} seguidores; errores: {list(cta.get('_errores', {}))}")
    except Exception as e:
        cta = {"_errores": {"cuenta": str(e)[:200]}}
    (OUT / "reels.json").write_text(json.dumps({"actualizado": now, "cuenta": cta, "reels": rows}, ensure_ascii=False, indent=1), encoding="utf-8")
    lines = [f"# Estadísticas de los Reels (actualizado {now})", "",
             "| Fecha | Reel | Dura | Vista media | % visto | Reprod. | Alcance | Envíos | Guard. | Likes | Coment. | Seguid. |",
             "|---|---|---|---|---|---|---|---|---|---|---|---|"]
    for r in rows:
        name = r["slug"] or r["primera_linea"][:40]
        lines.append(f"| {r['fecha'][:10]} | {name} | {r['duracion_s'] or '–'} s | {r['media_vista_s']} s | "
                     f"{str(r['pct_visto']) + ' %' if r['pct_visto'] is not None else '–'} | {r.get('views', '–')} | "
                     f"{r.get('reach', '–')} | {r.get('shares', '–')} | {r.get('saved', '–')} | {r.get('likes', '–')} | "
                     f"{r.get('comments', '–')} | {r.get('follows', '–')} |")
    if rows:
        best = max(rows, key=lambda r: (r["pct_visto"] or 0))
        lines += ["", f"Más visto en proporción: **{best['slug'] or best['primera_linea'][:40]}** ({best['pct_visto']} % de media)."]
    (OUT / "resum.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"OK: {len(rows)} Reels -> {OUT}/reels.json y resum.md")

if __name__ == "__main__":
    main()
