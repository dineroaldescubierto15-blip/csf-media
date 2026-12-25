#!/usr/bin/env python3
"""Portada propia de cada Reel (24-12-2026, petición de Pol): el feed enseña esta imagen, no un trozo del vídeo. Reglas: docs/portadas.md

  python3 tools/portada.py crear <slug> [<slug>…]     → posts/<slug>/portada.jpg (1080×1920; todo lo importante en el centro 1080×1440, lo que se ve en la cuadrícula)
  python3 tools/portada.py quitar <slug> [<slug>…]    → quita del vídeo la portada que se añadía al final (24-12-2026, descartado por Pol)

La portada NUNCA va dentro del vídeo (25-12-2026, Pol: los Reels son un bucle). Se envía a Instagram como imagen aparte (cover_url).
Textos: clave "portada" del spec o generator/portada/portadas.json; si no hay, se deduce de la escena 1."""
import html, json, os, pathlib, re, subprocess, sys
ROOT = pathlib.Path(__file__).resolve().parent.parent; G = ROOT / "generator"
TEMAS = {"oro": ("#F4C542", "#0A0A0A", "#0A0A0A", "#F4C542", "#0A0A0A", "#F4C542"), "negro": ("#0A0A0A", "#F5F5F2", "#F4C542", "#0A0A0A", "#F4C542", "#0A0A0A"),
         "claro": ("#E7E7E3", "#0A0A0A", "#0A0A0A", "#F4C542", "#0A0A0A", "#F4C542")}  # fondo, texto, caja de cifra, cifra, etiqueta, texto de etiqueta


def datos(slug):
    f = G / "specs" / f"{slug}.json"; s = json.loads(f.read_text(encoding="utf-8")) if f.exists() else {}
    d = dict(s.get("portada") or json.loads((G / "portada/portadas.json").read_text(encoding="utf-8")).get(slug) or {})
    if not d.get("titulo"):
        e = (s.get("scenes") or [{}])[0]; t = e.get("tarjeta"); t = (t[0] if isinstance(t, list) else t) or {}
        g = (s.get("plan") or {}).get("gancho") or e.get("texto") or slug; g = re.sub(r"\s*\([\d,/ ]+\)\s*$", "", g if isinstance(g, str) else str(g))
        c = t.get("cifra") or (re.findall(r"\d[\d.,]*\s?(?:€|%|\$)", html.unescape(re.sub(r"<[^>]+>", " ", e.get("html", "")))) or [""])[0]
        d = {"kicker": t.get("titulo", "Finanzas sin humo").capitalize(), "titulo": re.split(r"(?<=[.?!])\s", g)[0].rstrip("."), "cifra": c, "auto": True, **{k: v for k, v in d.items() if v}}
    k = d.get("kicker", "").lower()
    d.setdefault("tema", "oro" if "reto de ahorro" in k or "retos de ahorro" in k else "claro" if "pareja" in k or "amigos" in k else "negro")
    d.setdefault("pose", "sonrie"); d.setdefault("icono", "piggy-bank"); return d


def icono(n):
    for f in (ROOT / "node_modules/lucide-static/icons" / f"{n}.svg", G / "portada/iconos" / f"{n}.svg", G / "portada/iconos/piggy-bank.svg"):
        if f.exists(): return re.sub(r"<!--.*?-->|class=\"[^\"]*\"", "", f.read_text(), flags=re.S).replace('stroke-width="2"', 'stroke-width="2.1"')
    return ""


def pagina(d):
    fo, tx, ca, ci, et, ett = TEMAS[d["tema"]]; n = max(len(p) for p in d["titulo"].split()); L = len(d["titulo"])
    ft = min(150 if L <= 18 else 128 if L <= 26 else 112, int(860 / (n * .6))); cif = d.get("cifra", ""); fc = min(196, int(850 / (max(len(cif), 1) * .6)))
    luz = {"oro": "#FFDC73", "negro": "#242420", "claro": "#FFFFFF"}[d["tema"]]
    return f"""<!doctype html><meta charset=utf-8><style>*{{margin:0;box-sizing:border-box}}body{{width:1080px;height:1920px;position:relative;overflow:hidden;font-family:Inter,sans-serif;color:{tx};background:radial-gradient(circle at 50% 66%,{luz} 0,{fo} 52%)}}
.k{{position:absolute;top:292px;left:0;right:0;text-align:center}}.k span{{display:inline-block;background:{et};color:{ett};font-weight:800;font-size:38px;letter-spacing:.02em;padding:16px 34px;border-radius:99px}}
h1{{position:absolute;top:396px;left:70px;right:70px;text-align:center;font-size:{ft}px;line-height:1.02;font-weight:900;letter-spacing:-.045em;text-wrap:balance}}
.n{{position:absolute;left:50%;top:575px;width:1500px;transform:translateX(-50%) }}
.c{{position:absolute;left:0;right:0;top:1382px;text-align:center}}.c b{{display:inline-block;background:{ca};color:{ci};font-weight:900;font-size:{fc}px;line-height:1;letter-spacing:-.05em;padding:34px 52px 40px;border-radius:44px;white-space:nowrap;box-shadow:0 18px 50px rgba(0,0,0,.35);transform:rotate(-2deg)}}
.m{{position:absolute;right:96px;top:850px;width:190px;height:190px;border-radius:50%;background:{ca};color:{ci};display:grid;place-items:center;font-weight:900;font-size:74px;letter-spacing:-.05em;box-shadow:0 14px 40px rgba(0,0,0,.28)}}.m:after{{content:"";position:absolute;inset:11px;border:5px solid {ci};border-radius:50%}}
.i{{position:absolute;left:96px;top:850px;width:220px;height:220px;border-radius:50%;background:{ca};display:grid;place-items:center;box-shadow:0 14px 40px rgba(0,0,0,.28)}}.i svg{{width:124px;height:124px;color:{ci}}}</style>
<div class=k><span>{html.escape(d.get("kicker", ""))}</span></div><h1>{html.escape(re.sub(r" (?=[%€$])", chr(160), d["titulo"]))}</h1>
<img class=n src="file://{G}/portada/noi/{d["pose"]}.webp"><div class=i>{icono(d["icono"])}</div><div class=m>CSF</div>{f'<div class=c><b>{html.escape(cif)}</b></div>' if cif else ''}"""


def crear(slugs):
    from playwright.sync_api import sync_playwright
    exe = "/opt/pw-browsers/chromium"; tmp = G / ".portada.html"
    with sync_playwright() as p:
        b = p.chromium.launch(**({"executable_path": exe} if os.path.isfile(exe) else {})); pg = b.new_page(viewport={"width": 1080, "height": 1920})
        for s in slugs:
            d = datos(s); tmp.write_text(pagina(d), encoding="utf-8"); pg.goto(tmp.as_uri()); pg.evaluate("document.fonts.ready")
            alto = pg.evaluate("document.querySelector('h1').getBoundingClientRect().bottom")
            o = ROOT / "posts" / s; o.mkdir(parents=True, exist_ok=True); pg.screenshot(path=str(o / "portada.jpg"), type="jpeg", quality=92)
            print(f"{s}: portada{' (AUTOMÁTICA: escribe los textos en el spec)' if d.get('auto') else ''}" + (f" · AVISO: el título baja hasta {alto:.0f} px y tapa la cara" if alto > 800 else ""))
        b.close()
    tmp.unlink(missing_ok=True)


def dur(f, st="v:0"):
    return float(subprocess.run(["ffprobe", "-v", "error", "-select_streams", st, "-show_entries", "stream=duration", "-of", "csv=p=0", str(f)], capture_output=True, text=True, check=True).stdout.strip().rstrip(","))


def quitar(slugs):
    """Deshace la prueba del 24-12 (portada al final del vídeo): corta esos fotogramas sin volver a comprimir. El vídeo es un bucle limpio."""
    for s in slugs:
        o = ROOT / "posts" / s; v, j = o / "reel.mp4", o / "portada.json"
        if not j.exists(): continue
        d = json.loads(j.read_text())["video"]; t = o / ".p.mp4"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(v), "-frames:v", str(round(d * 30)), "-t", f"{d:.3f}", "-c", "copy", "-movflags", "+faststart", str(t)], check=True)
        if abs(dur(t) - d) > .04: x = dur(t); t.unlink(); sys.exit(f"{s}: el corte no cuadra ({x} y no {d} s)")
        t.replace(v); j.unlink(); print(f"{s}: vídeo sin portada, {dur(v):.2f} s")


if __name__ == "__main__":
    a = sys.argv[1:]
    if len(a) < 2 or a[0] not in ("crear", "quitar"): sys.exit(__doc__)
    {"crear": crear, "quitar": quitar}[a[0]](a[1:])
