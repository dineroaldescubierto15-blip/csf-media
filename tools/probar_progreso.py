#!/usr/bin/env python3
"""Prueba real del progreso en el enlace: abre las plantillas publicadas en dos navegadores distintos (Chromium y WebKit de iPhone), marca, comprueba que el otro lo ve y borra el tablero. Lo lanza probar-progreso.yml."""
import secrets, sys
from playwright.sync_api import sync_playwright
B = "https://dineroaldescubierto15-blip.github.io/csf-media/plantillas/"; mal = []
def ok(n, c, x=""): print("OK " if c else "MAL", n, x); c or mal.append(n)
hs = lambda g: sorted(g.evaluate("Object.keys(st.hechos)"))
def abre(ctx, u): g = ctx.new_page(); g.on("pageerror", lambda e: mal.append(str(e)) or print("ERR", e)); g.on("dialog", lambda d: d.accept()); g.goto(B + u, wait_until="load"); g.wait_for_timeout(2500); return g
def marca(g, k): g.evaluate("k=>{const x=document.querySelector(`[data-k='${k}']`);x.closest('details').open=true;x.click()}", k); g.wait_for_timeout(2500)
with sync_playwright() as p:
    cr, wk = p.chromium.launch(), p.webkit.launch(); iph = p.devices["iPhone 14"]
    for pag in ("calendario.html?", "calendario-versiones.html?v=cinco&"):
        print("==", pag); u = f"{pag}t={secrets.token_urlsafe(12)}"
        a = abre(cr.new_context(viewport={"width": 390, "height": 800}), u); marca(a, "0-5"); marca(a, "0-10")
        ok("guardado", "Guardado" in a.inner_text("#enlace [role=status] >> nth=0"))
        b = abre(wk.new_context(**iph), u + "&j=1"); ok("el iPhone ve lo mismo", hs(b) == ["0-10", "0-5"], hs(b))
        marca(b, "1-5"); a.reload(); a.wait_for_timeout(2500); ok("y lo que marca llega al otro", hs(a) == ["0-10", "0-5", "1-5"], hs(a))
        c = abre(wk.new_context(**iph), pag.rstrip("?&")); marca(c, "4-5"); ok("sin enlace se crea uno", "t=" in c.url)
        for g in (a, c): g.click("text=Borrar este tablero"); g.wait_for_timeout(2000)
        ok("se borra", hs(abre(cr.new_context(), u)) == [])
sys.exit("Fallos: " + "; ".join(mal) if mal else 0)
