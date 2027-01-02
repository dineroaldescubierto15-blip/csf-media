#!/usr/bin/env python3
"""Ficha pública de vídeos de YouTube que envía Pol (2-1-2027): título y canal (oEmbed), miniatura y tres fotogramas públicos. Solo lectura; el resultado se guarda cifrado (vídeos de terceros).
  REF_DIR=… python3 tools/referencia_yt.py <id> [<id>…]   → REF_DIR/referencias.json, REF_DIR/img/<id>_*.jpg
Lo que se ve y se oye lo analiza Gemini aparte (docs/youtube.md)."""
import json, os, pathlib, re, sys, urllib.parse, urllib.request
D = pathlib.Path(os.environ["REF_DIR"]); (D / "img").mkdir(parents=True, exist_ok=True); F = {}
def baja(u, h={}):
    with urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0", **h}), timeout=60) as r: return r.read()
for v in sys.argv[1:]:
    if not re.fullmatch(r"[\w-]{11}", v): sys.exit("id no válido")
    try: F[v] = json.loads(baja("https://www.youtube.com/oembed?" + urllib.parse.urlencode({"url": "https://www.youtube.com/watch?v=" + v, "format": "json"})))
    except Exception as e: F[v] = {"error": f"{type(e).__name__} {getattr(e, 'code', '')}"}
    for n in ("maxresdefault", "hq1", "hq2", "hq3"):
        try: (D / "img" / f"{v}_{n}.jpg").write_bytes(baja(f"https://i.ytimg.com/vi/{v}/{n}.jpg"))
        except Exception: pass
    print(v, "ficha" if "error" not in F[v] else F[v]["error"], flush=True)
(D / "referencias.json").write_text(json.dumps(F, ensure_ascii=False, indent=1), encoding="utf-8")
