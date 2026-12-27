#!/usr/bin/env python3
"""Visualizaciones de nuestros vídeos en TikTok (27-12-2026): lee el perfil PÚBLICO con yt-dlp (sin sesión, solo lectura).
  NICHO_DIR=<temporal> python3 tools/tiktok_stats.py [usuario]   → $NICHO_DIR/nicho.json (se cifra: CSF_CRYPTO_NOMBRE=tiktok)
En el registro (público) solo salen cuántos vídeos se han leído."""
import datetime, json, os, pathlib, subprocess, sys
u = sys.argv[1] if len(sys.argv) > 1 else "capital.sin.filtros"
r = subprocess.run(["yt-dlp", "--flat-playlist", "-J", f"https://www.tiktok.com/@{u}"], capture_output=True, text=True, timeout=240)
d = json.loads(r.stdout or "{}"); V = [{"id": e.get("id"), "fecha": datetime.datetime.fromtimestamp(e["timestamp"], datetime.timezone.utc).isoformat() if e.get("timestamp") else None, "dur": e.get("duration"), "vistas": e.get("view_count"),
      "likes": e.get("like_count"), "comentarios": e.get("comment_count"), "compartidos": e.get("repost_count"), "guardados": e.get("save_count"), "caption": (e.get("description") or e.get("title") or "")[:160]} for e in d.get("entries") or []]
o = pathlib.Path(os.environ["NICHO_DIR"]); o.mkdir(parents=True, exist_ok=True); (o / "nicho.json").write_text(json.dumps({"usuario": u, "leido": datetime.datetime.now(datetime.timezone.utc).isoformat(), "videos": V}, ensure_ascii=False))
print("vídeos leídos:", len(V)); print((r.stderr or "")[-300:]) if not V else None
sys.exit(0 if V else 1)
