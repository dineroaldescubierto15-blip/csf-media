#!/usr/bin/env python3
"""Historial de las estadísticas (17-12-2026, panel de Pol): descifra cada versión guardada en git de
stats/estadisticas.tar.enc (una por día o más) y junta, por Reel y por foto, las métricas en un solo JSON.
Así el panel enseña cómo creció cada vídeo (reproducciones, alcance, comentarios…) y la serie de seguidores.
  STATS_PRIV="$(cat clave.pem)" python3 tools/historial_stats.py <salida.json fuera del repo>
Nunca escribe nada descifrado dentro del repositorio (es público)."""
import json, os, sys, pathlib, subprocess, tempfile, tarfile

ROOT = pathlib.Path(__file__).resolve().parent.parent

def run(*a, **k):
    return subprocess.run(a, check=True, capture_output=True, **k)

def main(out):
    out = pathlib.Path(out).resolve()
    if ROOT in out.parents:
        sys.exit("La salida va fuera del repositorio.")
    priv = os.environ.get("STATS_PRIV", "")
    if "PRIVATE KEY" not in priv:
        sys.exit("Falta STATS_PRIV.")
    commits = run("git", "-C", str(ROOT), "log", "--format=%H %cI", "--", "stats/estadisticas.tar.enc",
                  text=True).stdout.split("\n")
    snaps, cuenta = [], {}
    with tempfile.TemporaryDirectory() as td:
        td = pathlib.Path(td); pk = td / "p.pem"; pk.write_text(priv); pk.chmod(0o600)
        for line in filter(None, commits):
            h, when = line.split(" ", 1)
            try:
                (td / "e").write_bytes(run("git", "-C", str(ROOT), "show", f"{h}:stats/estadisticas.tar.enc").stdout)
                (td / "c").write_bytes(run("git", "-C", str(ROOT), "show", f"{h}:stats/estadisticas.clau.enc").stdout)
                run("openssl", "pkeyutl", "-decrypt", "-inkey", str(pk), "-pkeyopt", "rsa_padding_mode:oaep",
                    "-pkeyopt", "rsa_oaep_md:sha256", "-in", str(td / "c"), "-out", str(td / "k"))
                run("openssl", "enc", "-d", "-aes-256-cbc", "-pbkdf2", "-pass", f"file:{td / 'k'}", "-in", str(td / "e"),
                    "-out", str(td / "t"))
                with tarfile.open(td / "t") as t:
                    d = json.load(t.extractfile("reels.json"))
            except Exception as e:
                print("salto", h[:8], str(e)[:80]); continue
            for r in d.get("reels", []):
                snaps.append({"foto": when, "slug": r.get("slug"), "ig_id": r.get("ig_id"), "permalink": r.get("permalink"),
                              **{k: r.get(k) for k in ("views", "reach", "likes", "comments", "shares", "saved",
                                                       "total_interactions", "ig_reels_avg_watch_time", "pct_visto")}})
            c = d.get("cuenta") or {}
            if c.get("followers_count") is not None:
                cuenta[when] = c.get("followers_count")
    out.write_text(json.dumps({"fotos": snaps, "seguidores": cuenta}, ensure_ascii=False), encoding="utf-8")
    print(f"OK: {len(snaps)} filas de {len(set(s['foto'] for s in snaps))} fotos -> {out}")

if __name__ == "__main__":
    main(sys.argv[1])
