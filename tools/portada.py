#!/usr/bin/env python3
"""Portada propia de cada Reel (24-12-2026, petición de Pol): el feed enseña esta imagen, no un trozo del vídeo. Reglas: docs/portadas.md

  python3 tools/portada.py crear <slug> [<slug>…]     → posts/<slug>/portada.jpg (1080×1920; todo lo importante en el centro 1080×1440, lo que se ve en la cuadrícula)
  python3 tools/portada.py aplicar <slug> [<slug>…]   → la añade como último instante del vídeo (4 fotogramas) y escribe posts/<slug>/portada.json con «portada_ms»

El módulo de Make para Reels no admite una imagen de portada (solo el milisegundo de un fotograma): por eso va al final del vídeo y el registro
del data store lleva `portada_ms`. Textos: clave "portada" del spec o generator/portada/portadas.json; si no hay, se deduce de la escena 1."""
import html, json, os, pathlib, re, subprocess, sys
ROOT = pathlib.Path(__file__).resolve().parent.parent; G = ROOT / "generator"; COLA = .134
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
.i{{position:absolute;left:96px;top:850px;width:220px;height:220px;border-radius:50%;background:{ca};display:grid;place-items:center;box-shadow:0 14px 40px rgba(0,0,0,.28)}}.i svg{{width:124px;height:124px;color:{ci}}}</style>
<div class=k><span>{html.escape(d.get("kicker", ""))}</span></div><h1>{html.escape(re.sub(r" (?=[%€$])", chr(160), d["titulo"]))}</h1>
<img class=n src="file://{G}/portada/noi/{d["pose"]}.webp"><div class=i>{icono(d["icono"])}</div>{f'<div class=c><b>{html.escape(cif)}</b></div>' if cif else ''}"""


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


def aplicar(slugs):
    for s in slugs:
        o = ROOT / "posts" / s; v, j, im = o / "reel.mp4", o / "portada.json", o / "portada.jpg"
        if not v.exists() or not im.exists(): sys.exit(f"{s}: falta reel.mp4 o portada.jpg")
        d = dur(v); a = json.loads(j.read_text()) if j.exists() else {}
        if a.get("con_portada") and abs(a["con_portada"] - d) < .08: d = a["video"]  # ya la llevaba: se cambia por la nueva
        d = round(d, 3); t = o / ".p.mp4"; T = round(d + COLA, 3)
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(v), "-loop", "1", "-framerate", "30", "-t", str(COLA), "-i", str(im), "-filter_complex",
                        f"[0:v]trim=0:{d},setpts=PTS-STARTPTS,fps=30,format=yuv420p,setsar=1[a];[1:v]scale=1080:1920,format=yuv420p,setsar=1[b];[a][b]concat=n=2:v=1[v];[0:a]atrim=0:{d},apad=whole_dur={T}[s]", "-map", "[v]", "-map", "[s]",
                        "-c:v", "libx264", "-crf", "17", "-preset", "veryfast", "-maxrate", f"{min(8000, int(17e6 * 8 / T / 1000) - 160)}k", "-bufsize", "4M", "-force_key_frames", f"{d}", "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709",
                        "-c:a", "aac", "-b:a", "160k", "-t", str(T), "-movflags", "+faststart", str(t)], check=True)
        t.replace(v); ms = int(d * 1000 + COLA * 450); (o / "cover.jpg").write_bytes(im.read_bytes())
        j.write_text(json.dumps({"video": d, "con_portada": round(dur(v), 3), "portada_ms": ms})); print(f"{s}: portada en {ms} ms ({d:.1f} s de vídeo)")


if __name__ == "__main__":
    a = sys.argv[1:]
    if len(a) < 2 or a[0] not in ("crear", "aplicar"): sys.exit(__doc__)
    {"crear": crear, "aplicar": aplicar}[a[0]](a[1:])
