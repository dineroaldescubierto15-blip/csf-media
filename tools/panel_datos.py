#!/usr/bin/env python3
"""Prepara los datos del panel de estadísticas de Pol (artifact "Estadístiques Capital Sin Filtros").

Uso: STATS_PRIV="$(cat <clave>)" python3 tools/panel_datos.py <carpeta_salida>   (carpeta FUERA del repo)

Descifra TODAS las versiones de stats/estadisticas.*.enc del historial de git (con tools/stats_crypto.py y la clave
privada del registro config-stats; nunca se guarda nada descifrado en el repo) y escribe tres JSON {rows, meta}:
  reels.json     un Reel por fila con sus métricas de la última lectura (y serie, franja, envíos y guardados por 1.000)
  historia.json  una fila por lectura: totales de todos los Reels (reproducciones, alcance, envíos...) y seguidores
  cuenta.json    una fila por día: métricas diarias de la cuenta (alcance, visitas al perfil, seguidores nuevos...)
Solo métricas agregadas de la propia cuenta. El panel es privado: solo lo ve quien Pol comparta.
"""
import json, os, sys, pathlib, subprocess, tempfile, datetime, re

ROOT = pathlib.Path(__file__).resolve().parent.parent
MADRID = datetime.timezone(datetime.timedelta(hours=1))  # diciembre-marzo (CET); basta para la franja

def git(*a, binary=False):
    return subprocess.run(["git", "-C", str(ROOT), *a], capture_output=True, check=True, text=not binary).stdout

def _descifra(enc, clau, priv):
    import tarfile
    with tempfile.TemporaryDirectory() as td:
        td = pathlib.Path(td)
        pk = td / "p.pem"; pk.write_text(priv); pk.chmod(0o600)
        (td / "s.enc").write_bytes(enc); (td / "c.enc").write_bytes(clau)
        run = lambda *a: subprocess.run(a, check=True, capture_output=True)
        run("openssl", "pkeyutl", "-decrypt", "-inkey", str(pk), "-pkeyopt", "rsa_padding_mode:oaep",
            "-pkeyopt", "rsa_oaep_md:sha256", "-in", str(td / "c.enc"), "-out", str(td / "k"))
        run("openssl", "enc", "-d", "-aes-256-cbc", "-pbkdf2", "-pass", f"file:{td / 'k'}", "-in", str(td / "s.enc"),
            "-out", str(td / "s.tar"))
        with tarfile.open(td / "s.tar") as t:
            f = t.extractfile("reels.json")
            return json.loads(f.read().decode("utf-8"))

def snapshots():
    priv = os.environ.get("STATS_PRIV", "")
    if "PRIVATE KEY" not in priv:
        sys.exit("Falta STATS_PRIV (clave privada del data store, registro config-stats).")
    commits = git("log", "--format=%H %cI", "--", "stats/estadisticas.tar.enc").split("\n")
    for line in reversed([c for c in commits if c.strip()]):
        h, at = line.split(" ", 1)
        try:
            d = _descifra(git("show", f"{h}:stats/estadisticas.tar.enc", binary=True),
                          git("show", f"{h}:stats/estadisticas.clau.enc", binary=True), priv)
        except Exception:
            continue
        yield h, at, d

def serie(slug, linea):
    t = f"{slug or ''} {linea or ''}".lower()
    if "reto" in t: return "Reto de ahorro"
    if "bitcoin" in t or "btc" in t: return "Bitcoin"
    if "mito" in t: return "Mito o realidad"
    return "Otros"

def franja(ts):
    d = datetime.datetime.strptime(ts, "%Y-%m-%dT%H:%M:%S%z").astimezone(MADRID)
    m = d.hour * 60 + d.minute
    # franjas: 13:30 · 17:00 · 20:30 hasta el 13-12-2026; 9:30 · 13:30 · 19:30 desde entonces
    franjas = [(9 * 60 + 30, "9:30"), (13 * 60 + 30, "13:30"), (17 * 60, "17:00"), (19 * 60 + 30, "19:30"), (20 * 60 + 30, "20:30")]
    nom = franjas[0][1]
    for ini, n in franjas:
        if m >= ini - 10:
            nom = n
    return nom, d

def per_mil(a, b):
    return round(1000 * (a or 0) / b, 1) if b else None

def main():
    dest = pathlib.Path(sys.argv[1]); dest.mkdir(parents=True, exist_ok=True)
    snaps = list(snapshots())
    if not snaps:
        sys.exit("No se ha podido descifrar ninguna lectura (¿falta STATS_PRIV?)")
    hist = []
    for h, at, d in snaps:
        rs = d.get("reels", []); cta = d.get("cuenta", {})
        hist.append({"lectura": at[:16].replace("T", " "), "reels": len(rs),
                     "reproducciones": sum(r.get("views") or 0 for r in rs),
                     "alcance": sum(r.get("reach") or 0 for r in rs),
                     "envios": sum(r.get("shares") or 0 for r in rs), "guardados": sum(r.get("saved") or 0 for r in rs),
                     "likes": sum(r.get("likes") or 0 for r in rs), "comentarios": sum(r.get("comments") or 0 for r in rs),
                     "seguidores": cta.get("followers_count")})
    last = snaps[-1][2]; leido = snaps[-1][1]
    reels = []
    for r in last.get("reels", []):
        fr, d = franja(r["fecha"])
        slug = r.get("slug") or ""
        if slug.startswith("trial-"):   # Reels de prueba: no se mezclan con las medias (docs/trial-reels.md)
            continue
        m = re.match(r"csf-(\d+)_(?:reel-)?(.*)", slug)
        reels.append({"reel": f"csf-{m.group(1)}" if m else "—", "tema": (r.get("primera_linea") or "")[:90],
                      "serie": serie(slug, r.get("primera_linea")), "publicado": d.strftime("%Y-%m-%d %H:%M"),
                      "dia": d.strftime("%Y-%m-%d"), "franja": fr,
                      "duracion_s": r.get("duracion_s"), "vista_media_s": r.get("media_vista_s"), "pct_visto": r.get("pct_visto"),
                      "reproducciones": r.get("views"), "alcance": r.get("reach"), "envios": r.get("shares"),
                      "guardados": r.get("saved"), "likes": r.get("likes"), "comentarios": r.get("comments"),
                      "envios_1000": per_mil(r.get("shares"), r.get("reach")),
                      "guardados_1000": per_mil(r.get("saved"), r.get("reach")), "enlace": r.get("permalink")})
    reels.sort(key=lambda x: x["publicado"])
    cta = last.get("cuenta", {})
    cuenta = [dict(f) for f in cta.get("diario", [])]
    meta_l = [{"label": "Lectura de la API de Instagram", "value": leido},
              {"label": "Origen", "value": "tools/ig_stats.py (workflow stats-reels.yml), descifrado con tools/panel_datos.py"}]
    if cta.get("followers_count") is not None:
        meta_l.append({"label": "Seguidores ahora", "value": str(cta["followers_count"])})
    if cta.get("_errores"):
        meta_l.append({"label": "Métricas de cuenta no disponibles", "value": "; ".join(f"{k}: {v}" for k, v in cta["_errores"].items())[:900]})
    for name, rows in (("reels.json", reels), ("historia.json", hist), ("cuenta.json", cuenta)):
        (dest / name).write_text(json.dumps({"rows": rows, "meta": meta_l}, ensure_ascii=False), encoding="utf-8")
    print(f"OK: {len(reels)} Reels, {len(hist)} lecturas, {len(cuenta)} días de cuenta -> {dest}  (última lectura {leido})")

if __name__ == "__main__":
    main()
