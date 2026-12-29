#!/usr/bin/env python3
"""Miniatura horizontal (1280×720) para YouTube: python3 tools/miniatura_yt.py <slug>. Lee posts/<slug>/youtube.json → "miniatura": {"titulo": 2-4 palabras, "cifra", "tachada": 1, "pose"}. Deja posts/<slug>/miniatura.jpg.
La esquina inferior derecha queda libre: ahí pone YouTube la duración."""
import html, json, pathlib, sys
from playwright.sync_api import sync_playwright
R = pathlib.Path(__file__).resolve().parent.parent
for s in sys.argv[1:]:
    d = json.loads((R / "posts" / s / "youtube.json").read_text(encoding="utf-8"))["miniatura"]; e = html.escape
    t = f"""<style>@font-face{{font-family:I;src:url(file://{R}/generator/personaje/Inter-700.woff2)}}*{{box-sizing:border-box;margin:0}}body{{width:1280px;height:720px;background:#F4C542;font-family:I;overflow:hidden;position:relative;color:#0A0A0A}}
.n{{position:absolute;right:-190px;bottom:-190px;height:900px}}.t{{position:absolute;left:56px;top:64px;width:760px;font-size:{d.get('tam', 118)}px;line-height:1.02;letter-spacing:-4px}}.c{{position:absolute;left:56px;bottom:72px;background:#0A0A0A;color:#F4C542;border-radius:34px;padding:14px 44px 20px;font-size:150px;letter-spacing:-5px;transform:rotate(-2deg)}}
.c.x:after{{content:'';position:absolute;left:4%;right:4%;top:52%;height:18px;background:#d2553f;transform:rotate(-6deg);border-radius:9px}}.m{{position:absolute;left:58px;top:22px;font-size:26px;letter-spacing:2px}}</style>
<img class=n src="file://{R}/generator/portada/noi/{d.get('pose', 'sorpresa')}.webp"><div class=m>CSF</div><div class=t>{e(d['titulo'])}</div><div class="c{' x' if d.get('tachada') else ''}">{e(d['cifra'])}</div>"""
    f = R / "posts" / s / "_m.html"; f.write_text(t, encoding="utf-8")
    with sync_playwright() as p:
        b = p.chromium.launch(); g = b.new_page(viewport={"width": 1280, "height": 720}); g.goto(f"file://{f}"); g.wait_for_timeout(300); g.screenshot(path=str(R / "posts" / s / "miniatura.jpg"), type="jpeg", quality=92); b.close()
    f.unlink(); print("OK", s)
