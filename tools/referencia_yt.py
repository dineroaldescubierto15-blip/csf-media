#!/usr/bin/env python3
"""Ficha pública de vídeos de YouTube que envía Pol (2-1-2027): título, visitas, fecha, canal (ScrapeCreators), miniatura y fotogramas públicos. Solo lectura; el resultado se guarda cifrado (vídeos de terceros).
  REF_DIR=… python3 tools/referencia_yt.py <id> [<id>…]   → REF_DIR/fichas.json, REF_DIR/img/<id>_*.jpg
Lo que se ve y se oye lo analiza Gemini aparte (docs/youtube.md)."""
import json, os, pathlib, re, subprocess, sys, urllib.parse, urllib.request
D = pathlib.Path(os.environ["REF_DIR"]); (D / "img").mkdir(parents=True, exist_ok=True); K = os.environ.get("SCRAPECREATORS_API_KEY", ""); F = {}
def baja(u, h={}):
    with urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0", **h}), timeout=60) as r: return r.read()
for v in sys.argv[1:]:
    if not re.fullmatch(r"[\w-]{11}", v): sys.exit("id no válido")
    try: F[v] = json.loads(baja("https://api.scrapecreators.com/v1/youtube/video?" + urllib.parse.urlencode({"url": "https://www.youtube.com/watch?v=" + v}), {"x-api-key": K}))
    except Exception as e: F[v] = {"error": f"{type(e).__name__} {getattr(e, 'code', '')}"}
    for n in ("maxresdefault", "hq1", "hq2", "hq3"):
        try: (D / "img" / f"{v}_{n}.jpg").write_bytes(baja(f"https://i.ytimg.com/vi/{v}/{n}.jpg"))
        except Exception: pass
    r = subprocess.run(["yt-dlp", "-q", "--no-playlist", "-f", "sb0", "-o", str(D / "img" / f"{v}_sb.%(ext)s"), "https://www.youtube.com/watch?v=" + v], capture_output=True, text=True, timeout=180)   # tira pública de miniaturas; si YouTube no la da, se sigue sin ella
    print(v, "ficha" if "error" not in F[v] else F[v]["error"], "tira" if not r.returncode else "sin tira: " + r.stderr.strip()[-110:], flush=True)
(D / "fichas.json").write_text(json.dumps(F, ensure_ascii=False, indent=1), encoding="utf-8")
