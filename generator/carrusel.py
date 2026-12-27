#!/usr/bin/env python3
"""Carruseles con el personaje (24-12-2026): misma familia visual que las portadas de los Reels. Reglas: docs/carruseles.md

  python3 generator/carrusel.py generator/specs/<slug>.json      → posts/<slug>/01.jpg… (1080×1350) y generator/.preview.png

Spec: {"slug","carrusel":true,"slides":[…]}. Tipos ("t"):
  portada  kicker, titulo, cifra?, pose, icono, tema            (igual que la portada de un Reel)
  lista    kicker?, titulo, filas:[[icono|n, texto, extra?]…], nota?
  tabla    kicker?, titulo, cab:[…], filas:[[…]…], marca?:n (columna en dorado), nota?
  dato     kicker?, titulo?, cifra, texto, icono?, nota?
  contra   kicker?, titulo, a:[etiqueta, cifra, texto], b:[…], nota?
  mes      titulo, dias (1-31), primer (0=lunes), valores?:"n"|"mitad"|"suma:<mes>"|"pares", total, nota?
  cierre   titulo, texto, accion, pose
Historias destacadas: "formato":"historia" en la raíz → destacadas/<slug>/NN.jpg (1080×1920; arriba 250 px y abajo 340 px los tapa Instagram).
Comunes: "tema": oro | negro | claro. "nota" = fuente o cálculo, en pequeño."""
import html, json, os, pathlib, re, sys
G = pathlib.Path(__file__).resolve().parent; ROOT = G.parent; sys.path.insert(0, str(ROOT / "tools"))
from portada import icono
T = {"oro": dict(f="#F4C542", l="#FFDC73", t="#0A0A0A", s="#4b3a05", c="#0A0A0A", ct="#F5F5F2", ac="#F4C542", k="#0A0A0A", kt="#F4C542"), "negro": dict(f="#0A0A0A", l="#1f1f1c", t="#F5F5F2", s="#B9B9B2", c="#1b1b19", ct="#F5F5F2", ac="#F4C542", k="#F4C542", kt="#0A0A0A"),
     "claro": dict(f="#E7E7E3", l="#FAFAF8", t="#0A0A0A", s="#55554f", c="#0A0A0A", ct="#F5F5F2", ac="#F4C542", k="#0A0A0A", kt="#F4C542")}
CSS = """*{margin:0;box-sizing:border-box}body{font-family:Inter,sans-serif;background:#555}.s{width:1080px;height:1350px;position:relative;overflow:hidden;color:var(--t);background:radial-gradient(circle at 50% 40%,var(--l),var(--f) 70%);padding:84px 72px 120px;display:flex;flex-direction:column}
.k{align-self:flex-start;background:var(--k);color:var(--kt);font-weight:800;font-size:30px;padding:12px 26px;border-radius:99px;margin-bottom:30px}h2{font-size:78px;line-height:1.03;letter-spacing:-.045em;font-weight:900;text-wrap:balance}
.cu{flex:1;display:flex;flex-direction:column;justify-content:center;gap:18px;margin:26px 0}.fi{display:flex;align-items:center;gap:26px;background:var(--c);color:var(--ct);border-radius:30px;padding:0 32px;flex:1;max-height:156px;font-size:39px;line-height:1.16;font-weight:700;letter-spacing:-.02em}
.fi .i{flex:none;width:74px;height:74px;border-radius:50%;background:var(--ac);color:#0A0A0A;display:grid;place-items:center;font-weight:900;font-size:38px}.fi .i svg{width:42px;height:42px}.fi .x{flex:1}.fi .x small{display:block;font-size:28px;font-weight:500;color:#C9C9C2;letter-spacing:-.01em;margin-top:5px}.fi .e{color:var(--ac);font-weight:900;font-size:46px;white-space:nowrap}
table{width:100%;border-collapse:separate;border-spacing:0;background:var(--c);color:var(--ct);border-radius:34px;overflow:hidden;font-weight:700}th{font-size:28px;color:#C9C9C2;font-weight:600;padding:22px 12px 12px;text-align:right}td{text-align:right;border-top:2px solid rgba(255,255,255,.1);padding:0 12px;white-space:nowrap;font-variant-numeric:tabular-nums;letter-spacing:-.02em}th:first-child,td:first-child{text-align:left;padding-left:36px}th:last-child,td:last-child{padding-right:36px}.m{color:var(--ac);font-weight:900}
.n{font-size:25px;line-height:1.35;color:var(--s)}.pie{position:absolute;left:72px;right:72px;bottom:46px;display:flex;justify-content:space-between;align-items:center;font-weight:800;font-size:27px}.d{display:flex;gap:9px}.d i{width:11px;height:11px;border-radius:9px;background:currentColor;opacity:.25}.d i.o{width:34px;opacity:1}
.big{font-weight:900;letter-spacing:-.055em;line-height:.95;align-self:flex-start;background:var(--c);color:var(--ac);padding:34px 48px 44px;border-radius:44px;transform:rotate(-1.5deg);white-space:nowrap}.tx{font-size:46px;line-height:1.28;font-weight:600;letter-spacing:-.02em;margin-top:22px}.tx b{font-weight:900}
.vs{display:grid;grid-template-columns:1fr 1fr;gap:22px}.vs>div{background:var(--c);color:var(--ct);border-radius:34px;padding:44px 34px;min-height:520px;display:flex;flex-direction:column}.vs em{font-style:normal;font-weight:700;font-size:34px;color:#C9C9C2}.vs strong{font-weight:900;letter-spacing:-.05em;margin:18px 0 26px;white-space:nowrap}.vs p{font-size:36px;line-height:1.3;font-weight:600}.vs .g strong{color:var(--ac)}
.cal{display:grid;grid-template-columns:repeat(7,1fr);gap:12px}.cal span{aspect-ratio:1/.92;border-radius:18px;background:var(--c);color:var(--ct);display:grid;place-items:center;font-weight:800;font-size:40px;letter-spacing:-.03em}.cal .h{aspect-ratio:auto;background:none;color:var(--s);font-size:26px;padding:4px}.cal .v{background:none}.cal .y{background:var(--ac);color:#0A0A0A}.tot{display:flex;justify-content:space-between;align-items:center;background:var(--c);color:var(--ct);border-radius:30px;padding:24px 36px;font-weight:700;font-size:38px}.tot b{color:var(--ac);font-weight:900;font-size:64px;letter-spacing:-.04em}
.pt{text-align:center;align-items:center;padding-top:76px}.pt h2{letter-spacing:-.045em}.noi{position:absolute;left:50%;transform:translateX(-50%);width:1400px;top:330px}.pt .pie{left:0;right:0;bottom:0;height:100px;padding:0 72px;background:var(--k);color:var(--kt)}.tres .fi{max-height:210px;font-size:46px}.tres .fi small{font-size:32px}.tres .fi .i{width:88px;height:88px;font-size:46px}.tres .fi .i svg{width:50px;height:50px}.pc{position:absolute;left:0;right:0;bottom:120px;text-align:center}.pc b{display:inline-block;background:var(--c);color:var(--ac);font-weight:900;letter-spacing:-.05em;line-height:1;padding:30px 50px 38px;border-radius:42px;transform:rotate(-2deg);white-space:nowrap;box-shadow:0 18px 50px rgba(0,0,0,.35)}
.pi{position:absolute;left:84px;top:600px;width:200px;height:200px;border-radius:50%;background:var(--c);color:var(--ac);display:grid;place-items:center}.pi svg{width:112px;height:112px}.negro .pc b,.negro .pi{background:#F4C542;color:#0A0A0A}.av{font-size:23px;font-weight:600;opacity:.75}"""
HIS = """.s{height:1920px;padding:270px 72px 380px}.cu{gap:22px}.fi{max-height:200px}.tres .fi{max-height:240px}.pie{bottom:auto;top:200px}.pie span:first-child{opacity:.8}.pt{padding-top:270px}.po .pie{display:none}.ci .pie{left:50%;right:auto;top:1630px;height:56px;transform:translateX(-50%);border-radius:99px;padding:0 30px;white-space:nowrap}
.po .noi,.ci .noi{top:575px!important;width:1500px!important}.po .pc,.ci .pc{bottom:auto!important;top:1385px}.po .pc b{font-size:min(var(--fz),150px)}.pi{top:850px}.vs>div{min-height:560px}.tx{font-size:52px}.n{font-size:28px}"""
e = lambda x: re.sub(r" (?=[%€])", "\u00a0", html.escape(str(x))).replace("**", "")
def fz(t, a, w, mx): return min(mx, int(w / (max(len(t), 1) * a)))
def ico(x): return html.escape(x) if re.fullmatch(r"[\d€%.]{1,3}", str(x)) else icono(x)


def slide(s, i, n):
    t = T[s.get("tema") or ("negro" if i % 2 else "claro")]; tn = s.get("tema") or ("negro" if i % 2 else "claro"); v = "".join(f"--{k}:{x};" for k, x in t.items()); k = f'<div class=k>{e(s["kicker"])}</div>' if s.get("kicker") else ""; nota = f'<div class=n>{e(s["nota"])}</div>' if s.get("nota") else ""
    L = len(s.get("titulo", "")); h = f'<h2 style="font-size:{92 if L < 26 else 78 if L < 46 else 66}px">{e(s["titulo"])}</h2>' if s.get("titulo") else ""; ty = s["t"]; ex = ""
    if ty == "portada":
        c = s.get("cifra", ""); ex = " pt po"; sz = min(122 if L <= 22 else 104 if L <= 34 else 90, int(900 / (max(map(len, s["titulo"].split())) * .6)))
        b = f'{k.replace("class=k", "class=k style=align-self:center;margin-bottom:22px")}<h2 style="font-size:{sz}px">{e(s["titulo"])}</h2><img class=noi src="file://{G}/portada/noi/{s.get("pose", "sonrie")}.webp"><div class=pi>{icono(s.get("icono", "piggy-bank"))}</div>' + (f'<div class=pc><b style="--fz:{fz(c, .6, 830, 180)}px;font-size:var(--fz)">{e(c)}</b></div>' if c else "")
    elif ty == "cierre":
        ex = " pt ci"; b = f'<h2 style="font-size:86px">{e(s["titulo"])}</h2><div class=tx style="font-size:42px;max-width:880px;margin-top:20px">{e(s["texto"])}</div><img class=noi style="top:262px;width:1560px" src="file://{G}/portada/noi/{s.get("pose", "senala")}.webp"><div class=pc style="bottom:170px"><b style="font-size:{fz(s["accion"], .58, 860, 92)}px">{e(s["accion"])}</b></div>'
    elif ty == "lista":
        b = k + h + f"<div class='cu{' tres' if len(s['filas']) < 4 else ''}'>" + "".join(f'<div class=fi><div class=i>{ico(f[0])}</div><div class=x>{e(f[1].split("|")[0])}{"<small>" + e(f[1].split("|")[1]) + "</small>" if "|" in f[1] else ""}</div>{f"<div class=e>{e(f[2])}</div>" if len(f) > 2 else ""}</div>' for f in s["filas"]) + "</div>" + nota
    elif ty == "tabla":
        m = s.get("marca", len(s["cab"]) - 1); hr = min(92, int((800 - 60) / len(s["filas"]))); fs = min(46, int(hr * .5))
        b = k + h + f'<div class=cu><table style="font-size:{fs}px"><tr>' + "".join(f"<th>{e(x)}</th>" for x in s["cab"]) + "</tr>" + "".join(f'<tr style="height:{hr}px">' + "".join(f'<td{" class=m" if j == m else ""}>{e(x)}</td>' for j, x in enumerate(f)) + "</tr>" for f in s["filas"]) + "</table></div>" + nota
    elif ty == "dato":
        b = k + h + f'<div class=cu><div class=big style="font-size:{fz(s["cifra"], .6, 830, 230)}px">{e(s["cifra"])}</div><div class=tx>{re.sub(r"[*][*](.+?)[*][*]", r"<b>\1</b>", re.sub(r" (?=[%€])", chr(160), html.escape(s["texto"])))}</div></div>' + nota
    elif ty == "contra":
        q = lambda z, g: f'<div class="{g}"><em>{e(z[0])}</em><strong style="font-size:{fz(z[1], .6, 380, 104)}px">{e(z[1])}</strong><p>{e(z[2])}</p></div>'
        b = k + h + f'<div class=cu><div class=vs>{q(s["a"], "")}{q(s["b"], "g")}</div></div>' + nota
    elif ty == "mes":
        r, pr = s.get("valores", "n"), s.get("primer", 0); val = lambda d: str(d) if r in ("n", "pares") else (f"{d / 2:.2f}".rstrip("0").rstrip(".").replace(".", ",")) if r == "mitad" else str(sum(map(int, f"{d}{r.split(':')[1]}")))
        b = k + h + '<div class=cu><div class=cal>' + "".join(f"<span class=h>{x}</span>" for x in "LMXJVSD") + "<span class=v></span>" * pr + "".join(f'<span{" class=y" if (r == "pares" and d % 2 == 0) or d in s.get("marca", []) else ""}>{val(d)}</span>' for d in range(1, s["dias"] + 1)) + f'</div></div><div class=tot><span>{e(s["total"][0])}</span><b>{e(s["total"][1])}</b></div><div style="height:16px"></div>' + nota
    pie = '<div class=pie><span>@capital.sin.filtros</span><div class=d>' + "".join(f'<i{" class=o" if j == i else ""}></i>' for j in range(n)) + "</div>" + ("<span>Desliza →</span>" if ty == "portada" else "") + "</div>" if ty != "cierre" else '<div class=pie style="justify-content:center"><span class=av>Contenido informativo, no es asesoramiento financiero.</span></div>'
    return f'<div class="s {tn}{ex}" id=s{i} style="{v}">{b}{pie}</div>'


def main():
    f = pathlib.Path(sys.argv[1]); sp = json.loads(f.read_text(encoding="utf-8")); S = sp["slides"]; hi = sp.get("formato") == "historia"; Hh = 1920 if hi else 1350
    o = ROOT / "destacadas" / sp["slug"] if hi else ROOT / "posts" / sp["slug"]; o.mkdir(parents=True, exist_ok=True)
    if not 2 <= len(S) <= 10: sys.exit("Un carrusel necesita entre 2 y 10 slides.")
    for x in o.glob("[0-9][0-9].jpg"): x.unlink()
    h = G / f".car_{sp['slug']}.html"; h.write_text(f"<!doctype html><meta charset=utf-8><style>{CSS}{HIS if hi else ''}{'.d{display:none!important}' if sp.get('sueltas') else ''}</style>" + "".join(slide(s, i, len(S)) for i, s in enumerate(S)), encoding="utf-8")
    from playwright.sync_api import sync_playwright
    from PIL import Image
    exe = "/opt/pw-browsers/chromium"
    with sync_playwright() as p:
        b = p.chromium.launch(**({"executable_path": exe} if os.path.isfile(exe) else {})); pg = b.new_page(viewport={"width": 1080, "height": Hh}); pg.goto(h.as_uri()); pg.evaluate("document.fonts.ready")
        for a in pg.evaluate("[...document.querySelectorAll('.s')].flatMap(s=>{const p=s.querySelector('.pie').getBoundingClientRect(),R=s.getBoundingClientRect();return [...s.querySelectorAll('.n,.cu,.fi,.fi .x,table,h2,.tot,.cal,.vs>div')].filter(x=>{const r=x.getBoundingClientRect();return r.bottom>(R.height>1500?R.top+1560:p.top+2)&&!s.classList.contains('pt')||r.right>R.right-40||x.scrollWidth>x.clientWidth+2||(x.matches('.fi')&&x.scrollHeight>x.clientHeight+2)}).map(x=>s.id+' '+x.className+' '+x.tagName+': '+x.textContent.slice(0,50))})"): print("  AVISO, no cabe:", a)
        for i in range(len(S)): pg.locator(f"#s{i}").screenshot(path=str(o / f"{i + 1:02d}.jpg"), type="jpeg", quality=92)
        b.close()
    h.unlink(); W = Image.new("RGB", (min(5, len(S)) * 368, -(-len(S) // 5) * (648 if hi else 458)), "#888")
    for i in range(len(S)): W.paste(Image.open(o / f"{i + 1:02d}.jpg").resize((360, 640 if hi else 450)), (i % 5 * 368, i // 5 * (648 if hi else 458)))
    W.save(sys.argv[2] if len(sys.argv) > 2 else G / ".preview.png"); print(f"OK {o.relative_to(ROOT)}: {len(S)} slides")


if __name__ == "__main__": main()
