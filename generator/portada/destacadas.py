#!/usr/bin/env python3
"""Portadas de las historias destacadas → destacadas/portadas/<n>-<nombre>.jpg (1080×1920; Instagram recorta el círculo del centro)."""
import os, pathlib, sys
G = pathlib.Path(__file__).resolve().parent; ROOT = G.parent.parent; sys.path.insert(0, str(ROOT / "tools"))
from portada import icono
T = [("1-empieza-aqui", None), ("2-retos", "calendar-days"), ("3-plantillas", "gift"), ("4-metas", "target"), ("5-en-pareja", "heart"), ("6-errores", "triangle-alert"), ("7-fuentes", "book-open")]
from playwright.sync_api import sync_playwright
o = ROOT / "destacadas/portadas"; o.mkdir(parents=True, exist_ok=True); exe = "/opt/pw-browsers/chromium"; h = G / ".d.html"
with sync_playwright() as p:
    b = p.chromium.launch(**({"executable_path": exe} if os.path.isfile(exe) else {})); pg = b.new_page(viewport={"width": 1080, "height": 1920})
    for n, i in T:
        c = f'<img src="file://{G}/noi/sonrie.webp" style="position:absolute;width:1900px;left:50%;top:330px;transform:translateX(-50%)">' if not i else f'<div style="position:absolute;left:310px;top:730px;width:460px;height:460px">{icono(i)}</div>'
        h.write_text(f'<!doctype html><meta charset=utf-8><style>*{{margin:0}}body{{width:1080px;height:1920px;overflow:hidden;position:relative;background:radial-gradient(circle at 50% 50%,#FFDC73,#F4C542 62%)}}svg{{width:460px;height:460px;color:#0A0A0A;stroke-width:2}}</style>{c}', encoding="utf-8")
        pg.goto(h.as_uri()); pg.screenshot(path=str(o / f"{n}.jpg"), type="jpeg", quality=93)
    b.close()
h.unlink(); print("OK", len(T), "portadas")
