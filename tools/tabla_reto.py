#!/usr/bin/env python3
"""Tabla imprimible de un reto de ahorro (PNG 1080x1920 + PDF) para enviar por mensaje privado a quien escriba "RETO".

Uso: python3 tools/tabla_reto.py <reto.json>   → posts/recursos/<id>.png y .pdf

reto.json:
  {"id": "reto-pagate-primero-2027", "titulo": "Págate a ti primero:", "total": "1.440 €",
   "sub": "El día que cobras, aparta el 10 %. Marca la casilla al hacerlo.",
   "modo": "filas",                       # "filas": [n, etiqueta, cantidad, acumulado] en 1 o 2 columnas
   "filas": [[1, "enero", "120 €", "120 €"], ...],
   "truco": "Programa una <b>transferencia automática</b> el día de cobro."}
  Opcional: "cabecera": ["Mes", "Este mes", "Acumulado"]; una celda "_" sale como hueco para rellenar a mano.
  o bien "modo": "rejilla", "casillas": ["1 €", "2 €", ...], "columnas": 10   (una casilla por sobre/día)
Diseño: tema claro v3-A por defecto ("tema": "oscuro" para el de antes); dorado #F4C542, Inter. Renderiza con Playwright (Chromium preinstalado).
"""
import json, sys, pathlib, html

ROOT = pathlib.Path(__file__).resolve().parent.parent

CSS = """
*{box-sizing:border-box;margin:0;padding:0} body{width:1080px;height:1920px;background:#0A0A0A;color:#F5F5F2;
font-family:Inter,sans-serif;padding:70px 64px;display:flex;flex-direction:column}
.tag{display:inline-block;background:#F4C542;color:#0A0A0A;font:600 30px 'DejaVu Sans Mono',monospace;padding:6px 14px;border-radius:6px;align-self:flex-start}
h1{font-weight:900;font-size:86px;letter-spacing:-3px;line-height:1;margin-top:26px} .g{color:#F4C542}
.sub{color:#B9B9B4;font-size:32px;margin:20px 0 26px;line-height:1.3}
.cols{display:flex;gap:36px;flex:1} .col{flex:1}
.row{display:flex;align-items:center;gap:14px;font-size:30px;padding:8px 0;border-bottom:1px solid #222}
.cb{width:28px;height:28px;border:3px solid #F4C542;border-radius:5px;flex:none}
.n{width:44px} .lab{flex:1;color:#B9B9B4} .q{font-weight:800;width:150px;text-align:right;white-space:nowrap} .ac{color:#F4C542;font-weight:700;width:170px;text-align:right;white-space:nowrap}
.grid{display:grid;gap:10px;flex:1;align-content:start}
.cell{border:3px solid #333;border-radius:10px;display:flex;align-items:center;justify-content:center;font-weight:800;font-size:26px;aspect-ratio:1}
.cell b{color:#F4C542;font-weight:800}
.hd{font-size:22px;color:#8a8a86;border-bottom:2px solid #333}.hd .q,.hd .ac{color:#8a8a86;font-weight:600}
.blank{display:inline-block;border-bottom:2px solid #666;width:110px;height:1.1em}
.truco{font-size:34px;line-height:1.35;margin-top:26px} .truco b{color:#F4C542}
.pie{display:flex;justify-content:space-between;color:#777;font-size:22px;margin-top:30px}
"""

# Tema claro v3-A (decisión de Pol, 12/13-12-2026): fondo #E7E7E3, tabla en tarjeta negra, dorado solo en las cifras.
CSS_CAL = """
h1{font-size:68px} .sub{font-size:27px;margin:14px 0 18px}
.cal{display:grid;grid-template-columns:repeat(3,1fr);gap:16px;flex:1}
.mes{background:#111110;border-radius:22px;padding:14px 14px 10px;color:#F5F5F2;display:flex;flex-direction:column}
.mt{font-weight:800;font-size:26px;text-transform:capitalize;margin-bottom:6px}
.ds,.dd{display:grid;grid-template-columns:repeat(7,1fr);gap:3px;text-align:center}
.ds span{font-size:15px;color:#8a8a86;font-weight:600}
.dd b,.dd i{height:33px;display:flex;align-items:center;justify-content:center;font-size:18px;font-weight:700;border:2px solid #3a3a37;border-radius:7px;font-style:normal}
.dd i{border:0}
.tt{display:flex;justify-content:space-between;align-items:baseline;margin-top:auto;padding-top:8px;font-size:19px}
.tt span{color:#F4C542;font-weight:800} .tt em{font-style:normal;color:#B9B9B4;font-size:16px}
.truco{font-size:28px;margin-top:18px} .pie{margin-top:16px}
"""

CSS_CLARO = """
body{background:#E7E7E3;color:#0A0A0A}
.tag{background:#0A0A0A;color:#F4C542}
h1 .g{color:#0A0A0A;display:inline-block;background:#0A0A0A;color:#F4C542;padding:4px 22px 10px;border-radius:22px;margin-top:10px}
.sub{color:#4A4A47}
.cols{background:#111110;border-radius:34px;padding:18px 34px;box-shadow:0 24px 60px rgba(10,10,10,.28);color:#F5F5F2;flex:0 0 auto}
.row{border-bottom:1px solid #262624} .lab{color:#B9B9B4} .hd{border-bottom:2px solid #333} .hd .q,.hd .ac{color:#8a8a86}
.grid .cell{border-color:#0A0A0A;background:#111110;color:#F5F5F2}
.truco{margin-top:auto;color:#0A0A0A} .truco b{color:#0A0A0A;background:#F4C542;padding:0 8px;border-radius:6px}
.pie{color:#5A5A57}
.cols.dos{padding:10px 20px;gap:24px} .cols.dos .row{font-size:27px;padding:5px 0} body:has(.cols.dos) h1{font-size:70px} body:has(.cols.dos) .sub{margin:14px 0 18px} body:has(.cols.dos) .truco{font-size:28px;margin-top:18px} .cols.dos .lab{white-space:nowrap}
.cols.dos .n{width:40px} .cols.dos .q{width:84px} .cols.dos .ac{width:108px}
"""

def cel(v):
    return "<span class='blank'></span>" if v == "_" else html.escape(str(v))

def build(cfg):
    out = [f"<div class='tag'>RETOS DE AHORRO 2027</div><h1>{html.escape(cfg['titulo'])}<br><span class='g'>{html.escape(cfg['total'])}</span></h1>",
           f"<div class='sub'>{html.escape(cfg.get('sub', ''))}</div>"]
    if cfg.get("modo", "filas") == "filas":
        filas = cfg["filas"]; dos = len(filas) > 26
        mitad = (len(filas) + 1) // 2 if dos else len(filas)
        cols = [filas[:mitad], filas[mitad:]] if dos else [filas]
        out.append(f"<div class='cols{' dos' if dos else ''}'>")
        cab = cfg.get("cabecera")
        for c in cols:
            head = (f"<div class='row hd'><div class='cb' style='visibility:hidden'></div><div class='n'></div><div class='lab'>{html.escape(cab[0])}</div>"
                    f"<div class='q'>{html.escape(cab[1])}</div><div class='ac'>{html.escape(cab[2])}</div></div>") if cab else ""
            out.append("<div class='col'>" + head + "".join(
                f"<div class='row'><div class='cb'></div><div class='n'>{f[0]}</div><div class='lab'>{html.escape(str(f[1]))}</div>"
                f"<div class='q'>{cel(f[2])}</div><div class='ac'>{cel(f[3])}</div></div>" for f in c) + "</div>")
        out.append("</div>")
    elif cfg.get("modo") == "calendario":
        import calendar as _c
        anyo, ac, meses = int(cfg.get("anyo", 2027)), 0, []
        nombres = ["enero","febrero","marzo","abril","mayo","junio","julio","agosto","septiembre","octubre","noviembre","diciembre"]
        for mi in range(1, 13):
            pri, n = _c.monthrange(anyo, mi)  # pri: 0 = lunes
            tot = n * (n + 1) // 2; ac += tot
            celdas = "".join("<i></i>" for _ in range(pri)) + "".join(f"<b>{d}</b>" for d in range(1, n + 1))
            meses.append(f"<div class='mes'><div class='mt'>{nombres[mi-1]}</div><div class='ds'>{''.join(f'<span>{x}</span>' for x in 'LMXJVSD')}</div>"
                         f"<div class='dd'>{celdas}</div><div class='tt'><span>{tot:,} €</span><em>llevas {ac:,} €</em></div></div>".replace(",", "."))
        out.append("<div class='cal'>" + "".join(meses) + "</div>")
    else:
        n = int(cfg.get("columnas", 10))
        out.append(f"<div class='grid' style='grid-template-columns:repeat({n},1fr)'>" +
                   "".join(f"<div class='cell'>{html.escape(str(x))}</div>" for x in cfg["casillas"]) + "</div>")
    out.append(f"<div class='truco'>{cfg.get('truco', '')}</div>")
    out.append("<div class='pie'><span>@capital.sin.filtros</span><span>Contenido informativo, no es asesoramiento financiero.</span></div>")
    css = CSS + (CSS_CLARO if cfg.get("tema", "claro") == "claro" else "") + (CSS_CAL if cfg.get("modo") == "calendario" else "")
    return f"<!doctype html><html><head><meta charset='utf-8'><style>{css}</style></head><body>{''.join(out)}</body></html>"

def main():
    cfg = json.loads(pathlib.Path(sys.argv[1]).read_text(encoding="utf-8"))
    dest = ROOT / "posts" / "recursos"; dest.mkdir(parents=True, exist_ok=True)
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page(viewport={"width": 1080, "height": 1920})
        pg.set_content(build(cfg)); pg.wait_for_timeout(300)
        pg.screenshot(path=str(dest / f"{cfg['id']}.png"))
        pg.pdf(path=str(dest / f"{cfg['id']}.pdf"), width="1080px", height="1920px", print_background=True)
        b.close()
    print(f"OK posts/recursos/{cfg['id']}.png y .pdf")

if __name__ == "__main__":
    main()
