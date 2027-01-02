#!/usr/bin/env python3
"""Reel con el personaje CSF. Documentación y catálogo de acciones: docs/personaje.md

  python3 generator/personaje/render.py <spec.json> --sin-voz --frames 0,2.5,8   # fotogramas de prueba (voz estimada)
  python3 generator/personaje/render.py <spec.json> --sin-voz                    # vídeo mudo de prueba
  python3 generator/personaje/render.py <spec.json>                              # final: usa posts/<slug>/voz.wav (la deja reel.py)
  python3 generator/personaje/render.py <spec.json> --comprobar                  # solo valida el análisis del guion y el plan (1 s)
  opciones: --audio <archivo> (otra pista de voz) · --modelo base|small · --salida <carpeta de prueba>

NO sintetiza ni modifica la voz: la voz oficial la genera generator/reel.py (bloqueada) y aquí solo se lee.
"""
import difflib, functools, http.server, json, math, os, pathlib, re, subprocess, sys, tempfile, threading, unicodedata
import numpy as np
from concurrent.futures import ProcessPoolExecutor

AQUI = pathlib.Path(__file__).resolve().parent; ROOT = AQUI.parent.parent
FPS, SR = 30, 48000
ACC = ['abocar_pot', 'sorpresa_pot', 'abrir_brazos', 'caminar', 'sacar_hoja', 'detalle_hoja', 'senalar_tarjeta', 'dedo_arriba',
       'sacar_moneda', 'soltar_moneda', 'cartera', 'soltar_monedas', 'cara', 'celebrar', 'abrazar_pot', 'final_pot']
# duración de la coreografía e instante clave (s desde el inicio de la acción)
DUR_ACC = dict(zip(ACC, [1.2, .88, 1.28, 99, 1.66, 1.0, 1.62, 1.3, 1.08, .87, 1.35, 1.45, 1.05, 1.68, 1.67, 2.4]))
CLAVE = {'sorpresa_pot': .18, 'sacar_hoja': .73, 'sacar_moneda': .52, 'soltar_moneda': .27, 'soltar_monedas': .28, 'celebrar': .08}
# acciones, entornos, calles… añadidos en acciones.js y entornos.js: se leen de allí, no hay que repetirlos aquí
_A, _E, _P = ((AQUI / f).read_text(encoding="utf-8") for f in ("acciones.js", "entornos.js", "planos.js"))
SOLO = set(re.findall(r"^ (\w+):\{dur:[\d.]+,clave:[\d.]+,solo", _P, re.M))   # planos sin personaje
for _n, _d, _k in re.findall(r"^ (\w+):\{dur:([\d.]+),clave:([\d.]+)", _A + "\n" + _P, re.M): ACC.append(_n); DUR_ACC[_n] = float(_d); CLAVE[_n] = float(_k)
_claves = lambda n: set(re.findall(r"^ (\w+)(?::\{|\()", _E.split(f"const {n}={{")[1].split("\n};")[0], re.M))
ENTORNOS, CALLES, OBJETOS = _claves("ENTORNOS"), _claves("CALLES"), _claves("OBJETOS")
DESTINOS, LLEVA = {"edificio", "tienda", "casa"}, {"maletin", "bolsa", "nada"}; CATALOGO = {"entorno": ENTORNOS, "calle": CALLES, "destino": DESTINOS, "lleva": LLEVA}
EXTERIOR = {"caminar", "sacar_hoja", "detalle_hoja"}
TARJ = {'cifra', 'dias', 'regalo', 'calendario', 'lista', 'compara'} | set(re.findall(r"^ (\w+)\(k,t,u\)", (AQUI / "tarjetas.js").read_text(encoding="utf-8"), re.M)); EXPR = {'sorpresa', 'duda', 'complice', 'alegria', 'serio', 'preocupado', 'neutra'}


def norm(w):
    return re.sub(r"[^a-z0-9ñ]", "", "".join(c for c in unicodedata.normalize("NFD", w.lower()) if not unicodedata.combining(c) or c == "\u0303"))


def silabas(w):
    return max(1, len(re.findall(r"[aeiou]+", norm(w)))) if not re.search(r"\d", w) else max(2, 2 * len(re.sub(r"\D", "", w)))


def reparte(ws, a, b):
    s = [silabas(w) for w in ws]; t, o = a, []
    for x in s:
        d = (b - a) * x / sum(s); o.append((t, t + d)); t += d
    return o


def alinea(ws, ref):
    """Da a cada palabra de ws un (inicio, fin) usando ref = [(inicio, fin, palabra)]: ancla las iguales y reparte por sílabas el resto."""
    A, B = [norm(w) for w in ws], [norm(r[2]) for r in ref]; out = [None] * len(ws)
    i = j = 0
    for m in difflib.SequenceMatcher(None, A, B, autojunk=False).get_matching_blocks():
        if m.a > i:
            if m.b > j: a, b = ref[j][0], ref[m.b - 1][1]
            else: a = ref[j - 1][1] if j else ref[0][0]; b = ref[m.b][0] if m.b < len(ref) else ref[-1][1]
            if b - a < .05 * (m.a - i): b = a + .05 * (m.a - i)
            out[i:m.a] = reparte(ws[i:m.a], a, b)
        for k in range(m.size): out[m.a + k] = ref[m.b + k][:2]
        i, j = m.a + m.size, m.b + m.size
    return out


def lee_audio(p):
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", str(p), "-f", "f32le", "-ac", "1", "-ar", str(SR), "-"], capture_output=True, check=True)
    return np.frombuffer(r.stdout, np.float32).copy()


def transcribe(x, modelo):
    from faster_whisper import WhisperModel
    y = np.interp(np.arange(0, len(x), SR / 16000), np.arange(len(x)), x).astype(np.float32)
    seg, _ = WhisperModel(modelo, device="cpu", compute_type="int8").transcribe(y, language="es", word_timestamps=True)
    ws = [(w.start, w.end, w.word.strip()) for s in seg for w in s.words]
    if not ws: sys.exit("No se ha oído ninguna palabra en la voz.")
    return ws


def tiempos(scenes, audio, modelo):
    """(palabras de la voz, palabras del texto por escena, fin de la voz)"""
    voz = [sc["voz"].split() for sc in scenes]
    if audio is None:                      # estimación: 5,8 sílabas/s y 0,45 s entre escenas (como reel.py con "ritmo")
        T, t = [], .2
        for ws in voz:
            d = sum(silabas(w) for w in ws) / 5.8; T += reparte(ws, t, t + d); t += d + .45
    else: T = alinea([w for ws in voz for w in ws], transcribe(audio, modelo))
    pal, txt, i = [], [], 0
    for sc, ws in zip(scenes, voz):
        p = [[round(a, 3), round(b, 3), w] for (a, b), w in zip(T[i:i + len(ws)], ws)]; i += len(ws); pal += p
        tk = re.sub(r"\s+([€%$]\S*)", "\u00a0\\1", sc.get("texto", sc["voz"])).split(" "); txt.append([[round(a, 3), round(b, 3), w] for (a, b), w in zip(alinea(tk, p), tk)])
    return pal, txt, pal[-1][1]


def frases(txt):
    out = []
    for tk in txt:
        cur = []
        for k, (a, b, w) in enumerate(tk):
            cur.append([a, w]); resto = len(tk) - k - 1
            if re.search(r"[.!?…:]$", w) or (len(cur) >= 3 and re.search(r"[,;]$", w)) or (sum(len(x[1]) + 1 for x in cur) > 27 and resto > 1): out.append(cur); cur = []
        if cur: out.append(cur)
    return out


def analisis(spec):
    """El guion se analiza antes de animar (petición de Pol, 23-12-2026): sin análisis no hay vídeo. Ver docs/personaje.md §1."""
    P, sc, err = spec["personaje"], spec["scenes"], []; A = P.get("analisis") or {}
    # Palabra para comentar: nunca un número, ni en letras ni en cifras (29-12-2026, Pol: la gente escribe «Cinco» y ese comentario no llega a la API; docs/respuestas.md)
    NUM = "CERO UNO UN DOS TRES CUATRO CINCO SEIS SIETE OCHO NUEVE DIEZ ONCE DOCE TRECE CATORCE QUINCE VEINTE TREINTA CIEN MIL".split()
    for i, s in enumerate(sc):
        T = s.get("tarjeta") or []
        for t in (T if isinstance(T, list) else [T]):
            if str(t.get("palabra", "")).strip("«».").upper() in NUM or (t.get("tipo") == "regalo" and re.search(r"\d", str(t.get("palabra", "")))): err.append(f"escena {i + 1}: «Comenta {t['palabra']}» es un número y muchos comentarios no llegan; usa una palabra probada (CALENDARIO, FECHA, LUNES, EDAD…)")
    for k in ("idea", "entornos", "nuevo"):
        if len(str(A.get(k, ""))) < 12: err.append(f"falta personaje.analisis.{k}")
    for i, s in enumerate(sc):
        if not s.get("planos"): err.append(f"escena {i + 1}: sin «planos»")
        for p in s.get("planos") or []:
            if len(p.get("por", "")) < 8: err.append(f"escena {i + 1}, «{p.get('accion')}»: falta «por» (qué dice la voz y por qué esta acción lo cuenta)")
            for k, v in CATALOGO.items():
                x = p.get(k, s.get(k, P.get(k)))
                if x is not None and x not in v: err.append(f"escena {i + 1}: {k} «{x}» no existe ({', '.join(sorted(v))}); créalo en entornos.js")
            o = p.get("objeto"); o = o.get("tipo") if isinstance(o, dict) else o
            if o is not None and o not in OBJETOS: err.append(f"escena {i + 1}: objeto «{o}» no existe ({', '.join(sorted(OBJETOS))}); créalo en entornos.js")
            if p.get("accion") == "mirar_objeto" and not o: err.append(f"escena {i + 1}: «mirar_objeto» necesita «objeto»")
    sec = lambda e: [p.get("accion") for s in e["scenes"] for p in s.get("planos") or []]; num = lambda f: int((re.match(r"csf-(\d+)", f.name) or [0, 0])[1])
    yo = num(pathlib.Path(spec["slug"])); ant = [] if spec.get("trial") else sorted((f for f in (ROOT / "generator/specs").glob("csf-*.json") if (not yo or num(f) < yo) and '"personaje"' in f.read_text(encoding="utf-8")), key=num)[-3:]
    for f in ant:
        e = json.loads(f.read_text(encoding="utf-8")); q = difflib.SequenceMatcher(None, sec(spec), sec(e), autojunk=False).ratio() if e.get("personaje") else 0
        if q > .7: err.append(f"la secuencia de acciones se parece demasiado a {f.stem} ({q:.0%}): varíala")
    usados = {p.get("entorno", s.get("entorno", P.get("entorno", "habitacion"))) if p.get("accion") not in EXTERIOR else "calle" for s in sc for p in s.get("planos") or []}
    print(f"Análisis: {A.get('idea', '')}\nEntornos: {', '.join(sorted(usados))} · nuevo: {A.get('nuevo', '')}")
    if yo >= 168:                          # variedad (Pol, 25-12-2026): nada de repetir siempre los mismos gestos y sitios
        S = sec(spec); vistos = {}; suyos = [p for x in sc for p in x.get("planos") or [] if p.get("accion") not in SOLO]
        for x in ("caminar", "senalar_tarjeta", "dedo_arriba", "mirar_objeto", "cara", "abrir_brazos", "senalar_abajo"): vistos[x] = S.count(x)
        if sum(vistos.values()) > max(3, len(S) // 4): err.append(f"demasiados gestos gastados ({', '.join(k for k, v in vistos.items() if v)}): máximo {max(3, len(S) // 4)}; usa planos sin personaje o crea una acción")
        if any(v > 1 for v in vistos.values()): err.append("un gesto gastado sale más de una vez: " + ", ".join(k for k, v in vistos.items() if v > 1))
        if sum(a in SOLO for a in S) < len(S) * .3: err.append(f"menos del 30 % de planos sin personaje ({', '.join(sorted(SOLO))}): crea el del objeto de este guion en planos.js")
        sitios = lambda e: {p.get("entorno", x.get("entorno", e["personaje"].get("entorno", "habitacion"))) if p.get("accion") not in EXTERIOR else "calle" for x in e["scenes"] for p in x.get("planos") or [] if p.get("accion") not in SOLO}
        ult = [json.loads(f.read_text(encoding="utf-8")) for f in ant[-2:]]; rep = set.union(set(), *(sitios(e) for e in ult if e.get("personaje"))); usados = sitios(spec)
        if usados and len(usados & rep) > len(usados) / 2: err.append(f"sitios repetidos de los 2 últimos Reels: {', '.join(sorted(usados & rep))}; cambia al menos la mitad")
    if len(usados) < 2 and yo < 168: print("AVISO: todo pasa en el mismo sitio; ¿el guion no pide otro entorno?")
    if err: sys.exit("Falta analizar el guion:\n - " + "\n - ".join(err))


def plan(spec, audio, modelo):
    analisis(spec)
    sc = spec["scenes"]; P = spec["personaje"]; pal, txt, fin = tiempos(sc, audio, modelo); planos, tarj, errores = [], [], []
    ini = [0 if i == 0 else round(max(txt[i - 1][-1][1] + .02, tk[0][0] - .1), 3) for i, tk in enumerate(txt)]

    def cuando(i, v):                      # número = segundos desde el inicio de la escena; texto = palabra ("euros" o "euros#2")
        if v is None: return None
        if isinstance(v, (int, float)): return round(ini[i] + v, 3)
        w, _, n = v.partition("#"); c = [t for t in txt[i] if norm(t[2].split("\u00a0")[0]) == norm(w)]
        if len(c) < int(n or 1): errores.append(f"escena {i + 1}: la palabra «{v}» no está en el texto"); return ini[i]
        return c[int(n or 1) - 1][0]
    for i, s in enumerate(sc):
        for k, p in enumerate(s.get("planos") or []):
            if p.get("accion") not in ACC: errores.append(f"escena {i + 1}: acción desconocida «{p.get('accion')}»"); continue
            if p.get("expresion") and p["expresion"] not in EXPR: errores.append(f"escena {i + 1}: expresión desconocida «{p['expresion']}»")
            q = {"accion": p["accion"], "t": ini[i] if k == 0 and p.get("en") is None else cuando(i, p.get("en", 0))}
            if p.get("evento") is not None: q["evento"] = cuando(i, p["evento"])
            for a, b in (("etiqueta", "etiqueta"), ("z", "z"), ("x", "x"), ("rotulo", "rotulo"), ("pila", "pila"), ("expresion", "expr"), ("objeto", "objeto"), ("letrero", "letrero"), ("a", "va"), ("b", "vb"), ("cifra", "cifra"), ("jugada", "jugada"), ("datos", "datos")):
                if p.get(a) is not None: q[b] = p[a]
            if (p.get("datos") or {}).get("en"): q["datos"] = {**p["datos"], "te": [round(cuando(i, w) - q["t"], 3) for w in p["datos"]["en"]]}   # varias palabras clave en un plano
            if (p.get("datos") or {}).get("sfx"): q["sfx"] = [[n, q.get("evento", q["t"]) + d, v] if isinstance(d, (int, float)) else [n, cuando(i, d), v] for n, d, v in p["datos"]["sfx"]]   # [sonido, segundos desde «evento» o palabra, volumen]
            if (p.get("datos") or {}).get("cam"): q["datos"] = {**q["datos"], "cam": [[0 if d == 0 else round(cuando(i, d) - q["t"], 3), *r] for d, *r in p["datos"]["cam"]]}   # encuadres: [palabra, zoom, x, y]
            if p.get("expresion_en") is not None: q["exprEn"] = cuando(i, p["expresion_en"]) - q["t"]
            for a in CATALOGO:
                x = p.get(a, s.get(a, P.get(a)))
                if x is not None: q[a] = x
            if s.get("letrero") and "letrero" not in q: q["letrero"] = s["letrero"]
            planos.append(q)
        for c in ([s["tarjeta"]] if isinstance(s.get("tarjeta"), dict) else s.get("tarjeta") or []):
            if c.get("tipo") not in TARJ: errores.append(f"escena {i + 1}: tarjeta desconocida «{c.get('tipo')}»"); continue
            d = {k: v for k, v in c.items() if k not in ("desde", "en", "sub_en", "palabra_en", "b_en", "total_en", "resaltar", "lineas")}
            d["t"] = ini[i] if c.get("desde") is None else cuando(i, c["desde"])
            for a, b in (("en", "en"), ("sub_en", "subEn"), ("palabra_en", "palabraEn"), ("b_en", "bEn"), ("total_en", "totalEn")):
                if c.get(a) is not None: d[b] = cuando(i, c[a])
            if d["tipo"] == "cifra" and tarj and d.get("en", 0) > d["t"] + .1: d["t"] = round(d["en"] - .05, 3)   # la tarjeta entra con su cifra, nunca vacía
            if c.get("resaltar"): d["resaltar"] = [[x, cuando(i, y)] for x, y in c["resaltar"]]
            if c.get("lineas"): d["lineas"] = [[l[0], l[1] if len(l) > 1 else "", cuando(i, l[2])] if len(l) > 2 else [l[0], l[1] if len(l) > 1 else ""] for l in c["lineas"]]
            tarj.append(d)
    if not planos: errores.append("el spec no tiene «planos»")
    if not tarj or tarj[0]["t"] > 0: errores.append("la escena 1 necesita una «tarjeta» desde el segundo 0 (portada)")
    if errores: sys.exit("Spec del personaje incorrecto:\n - " + "\n - ".join(errores))
    planos.sort(key=lambda p: p["t"]); planos[0]["t"] = 0
    if P.get("bucle", True) and not (planos[0]["accion"] == "abocar_pot" and planos[-1]["accion"] == "final_pot"):
        print("AVISO: para un bucle sin corte el Reel debe empezar con «abocar_pot» y acabar con «final_pot»")
    bucle = P.get("bucle", True) and planos[0]["accion"] == "abocar_pot" and planos[-1]["accion"] == "final_pot"
    dur = math.ceil((fin + (2.4 if bucle else 1.1)) * FPS) / FPS
    for a, b in zip(planos, planos[1:] + [{"t": dur}]):
        d = b["t"] - a["t"]
        if d < .5: print(f"AVISO: plano «{a['accion']}» muy corto ({d:.2f} s)")
        elif a["accion"] != "caminar" and d > DUR_ACC[a["accion"]] + 1.6 and a["accion"] != "final_pot": print(f"AVISO: plano «{a['accion']}» de {d:.1f} s: la acción dura {DUR_ACC[a['accion']]} s y después solo habla; mejor partirlo")
        if a["accion"] == "caminar" and d > 3.6: print(f"AVISO: {d:.1f} s caminando es mucho")
    n = int(fin * 60) + 12
    if audio is None: env = [.7 if any(a <= i / 60 < b for a, b, _ in pal) else 0 for i in range(n)]
    else:
        f = np.fft.rfft(audio); fr = np.fft.rfftfreq(len(audio), 1 / SR); f[(fr < 180) | (fr > 3200)] = 0; x = np.fft.irfft(f, len(audio)); h = SR // 60
        e = np.array([np.sqrt((x[max(0, i * h - h):i * h + h] ** 2).mean() + 1e-12) if i * h < len(x) else 0 for i in range(n)])
        e = np.convolve(e, np.hanning(5) / np.hanning(5).sum(), "same"); env = [round(float(v), 2) for v in np.clip(e / np.percentile(e, 88), 0, 1.15) ** .75]
    # parpadeo: cada 2-3,6 s, mejor en un cambio de plano
    r = np.random.default_rng(len(pal)); parp, t = [], .75
    while t < dur - 1.8:
        c = [p["t"] + .3 for p in planos if abs(p["t"] + .3 - t) < .5]; parp.append(round(c[0] if c else t, 2)); t = parp[-1] + r.uniform(2, 3.6)
    return {"dur": dur, "finvoz": round(fin, 3), "palabras": pal, "subs": frases(txt), "env": env, "planos": planos, "tarjetas": sorted(tarj, key=lambda c: c["t"]), "parpadeos": parp,
            "barra": [round(x, 3) for x in [*ini, fin]] if P.get("barra") else None, "pot": P.get("pot", 6), "bucle": bucle, "rotulo": P.get("rotulo", "OFICINA"), "entorno": P.get("entorno", "habitacion"), "bote": P.get("bote"), "look": P.get("look") or {}, "inicis": [round(x, 3) for x in ini], "guino": round(fin + .3, 2) if P.get("guino", True) else None, "aviso": P.get("aviso", True),
            "llarg": {"capitols": [[c, ini[i]] for c, i in P["llarg"]["capitols"]], "historia": P["llarg"].get("historia")} if P.get("llarg") else None}


# ------------------------------------------------------------------ dibujo
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass


def abre(pl, p):
    srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(Q, directory=str(AQUI))); threading.Thread(target=srv.serve_forever, daemon=True).start()
    exe = "/opt/pw-browsers/chromium"; b = p.chromium.launch(**({"executable_path": exe} if os.path.isfile(exe) else {})); pg = b.new_page(viewport={"width": 1080, "height": 1920}); err = []
    pg.on("pageerror", lambda e: err.append(str(e))); pg.add_init_script("window.PLAN=" + json.dumps(pl)); pg.goto(f"http://127.0.0.1:{srv.server_port}/escena.html")
    try: pg.wait_for_function("window.ok", timeout=30000)
    except Exception: sys.exit("La escena no carga: " + "; ".join(err))
    pg.wait_for_function("window.PHlista", timeout=8000) if any(q.get("accion") == "pissarra" for q in pl.get("planos", [])) else None
    if (pl.get("llarg") or {}).get("historia"): pg.add_script_tag(url="historia.js"); pg.add_script_tag(url=f"historias/{pl['llarg']['historia']}.js"); pg.wait_for_function("window.drawLL", timeout=8000)   # historia animada propia (docs/youtube.md §7)
    elif pl.get("llarg"): pg.add_script_tag(url="llarg.js"); pg.wait_for_function("window.drawLL", timeout=8000)   # formato horizontal para YouTube
    if err: sys.exit("Error en la escena: " + "; ".join(err))
    return b, pg


def cuadro(pg, t):
    import base64
    if pg.evaluate("!!PLAN.llarg"): return base64.b64decode(pg.evaluate("t=>drawLL(t)", t))
    return base64.b64decode(pg.evaluate("t=>{draw(t);return document.getElementById('c').toDataURL('image/jpeg',.95).split(',')[1]}", t))


def tramo(a):
    pl, i, z, out = a
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        b, pg = abre(pl, p); ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "image2pipe", "-c:v", "mjpeg", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "17",
                                                    "-maxrate", "9M", "-bufsize", "18M", "-pix_fmt", "yuv420p", str(out)], stdin=subprocess.PIPE)
        for f in range(i, z): ff.stdin.write(cuadro(pg, f / FPS))
        ff.stdin.close(); b.close()
        if ff.wait(): raise RuntimeError("ffmpeg")
    return out


FISICA = """()=>{drawHead=()=>{};const O=drawArm;let rec;const N=Math.round(DUR*30),bad=[],salt=[];let prev,pp;drawArm=(c,S,j,e,q)=>{rec[q.shade]=[j,e];return O(c,S,j,e,q)};
for(let f=0;f<=N;f++){const t=f/30;rec={};ARMLOG=[];draw(t);const cut=PLS.some(p=>t-p.a>=-.001&&t-p.a<.07);
 if(LAY){const{jc,jr}=LAY,ins=(x,y,m)=>{const X=SX+x*SS-jc.x,Y=SY+y*SS-jc.y,u=X*Math.cos(jr)+Y*Math.sin(jr),v=-X*Math.sin(jr)+Y*Math.cos(jr);return Math.abs(u)<JW/2+8+m&&v<JH/2+m&&v>-JH/2-10-m},L=ARMLOG.find(a=>a.k<0);if(L&&L.pts.some(q=>q[2]<=.345&&ins(q[0],q[1],q[3]*SS-4)))bad.push(t.toFixed(2))}
 if(prev&&pp&&!cut&&!(PLS[PI].si===13))for(const k of[-1,1])for(const n of[0,1])if(rec[k]&&prev[k]&&pp[k]){const a=rec[k][n],b=prev[k][n],d=pp[k][n],q=Math.hypot(a.x-2*b.x+d.x,a.y-2*b.y+d.y);if(q>150)salt.push(t.toFixed(2)+(n?' mano ':' codo ')+(k<0?'izq':'der'))}
 pp=cut?null:prev;prev=rec}return{bad,salt,n:N}}"""


def revisa(pl):
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        b, pg = abre(pl, p); r = pg.evaluate(FISICA); b.close()
    print(f"Física: {r['n']} fotogramas · brazo que atraviesa el bote: {len(r['bad'])} {r['bad'][:6]} · saltos de brazo: {len(r['salt'])} {r['salt'][:6]}")
    return not r["bad"] and not r["salt"]


# ------------------------------------------------------------------ sonido
def sonido(pl, voz, spec, out):
    N = int(pl["dur"] * SR); D = pl["dur"]; mix = np.zeros((N, 2)); S = {}
    def carga(n):
        if n not in S:
            r = subprocess.run(["ffmpeg", "-v", "error", "-i", str(ROOT / f"generator/sfx/{n}.wav"), "-f", "f32le", "-ac", "2", "-ar", str(SR), "-"], capture_output=True, check=True); x = np.frombuffer(r.stdout, np.float32).reshape(-1, 2).copy(); S[n] = x / max(1e-9, np.abs(x).max())
        return S[n]
    cues = []
    def pon(n, t, g, rate=1., mx=None):
        x = carga(n) if isinstance(n, str) else n
        if rate != 1: i = np.arange(0, len(x) - 1, rate); x = np.stack([np.interp(i, np.arange(len(x)), x[:, c]) for c in (0, 1)], 1)
        if mx: x = x[:int(mx * SR)].copy(); q = min(len(x), int(.05 * SR)); x[-q:] *= np.linspace(1, 0, q)[:, None]
        if pl["bucle"]: t %= D
        a = int(t * SR); i = a + np.arange(len(x))
        if pl["bucle"]: i %= N
        else: x = x[i < N]; i = i[i < N]
        np.add.at(mix, i, x * g); cues.append({"t": round(t, 3), "s": n if isinstance(n, str) else "golpe", "v": g})
    def golpe(g, lo, seed, d=.11):
        r = np.random.default_rng(seed); n = int(d * SR); t = np.arange(n) / SR; y = np.sin(2 * np.pi * (lo * t + 18 * np.exp(-t * 60) / 60)) * np.exp(-t * 38) + np.convolve(r.normal(size=n), np.ones(9) / 9, "same") * np.exp(-t * 55) * .55
        y *= np.minimum(1, t / .002); return np.stack([y, y], 1) * g
    r = np.random.default_rng(4); fines = [p["t"] for p in pl["planos"][1:]] + [D]
    for p, z in zip(pl["planos"], fines):
        a, n = p["t"], p["accion"]; ev = p.get("evento", a + CLAVE.get(n, 0))
        if n == "abocar_pot" and a == 0:
            for i in range(0, 48, 2):
                t = -.78 + i * .056 + .42
                if t >= 0 or pl["bucle"]: pon("coin", t, .10 + .05 * r.random(), r.uniform(.9, 1.5), .35)
        elif n == "caminar":
            for k in range(0, 14):
                t = a - .45 + 1.1 * (.5 * k - .02)
                if a + .03 < t < z - .03: pon(golpe(.3, 78 if k % 2 else 86, k), t, 1)
        elif n == "sacar_hoja": pon("paper", a + .2, .35)
        elif n == "detalle_hoja": pon("swipe", a, .12)
        elif n == "sacar_moneda": pon("coin", ev - .08, .16, 1.25, .4)
        elif n == "soltar_moneda": pon("coin", ev + .24, .42)
        elif n == "cartera": pon("coin", min(z - .1, a + .9), .16, 1.2, .4)
        elif n == "soltar_monedas":
            for i in range(0, 16, 2):
                if ev + i * .07 + .24 < z + .2: pon("coin", ev + i * .07 + .24, .22, r.uniform(.9, 1.35), .4)
        elif n == "celebrar": pon("swoosh", ev - .03, .25); pon("cash", ev, .18); pon(golpe(.5, 62, 9, .18), ev + .56, 1)
        elif n == "mirar_objeto": pon("paper", ev - .05, .22)
        elif n == "pagar": pon("ding", ev + .06, .22)
        elif n == "portatil":
            for k in range(9): pon("tick", a + .08 + k * .1 + .03 * r.random(), .12, r.uniform(.9, 1.15), .12) if a + .1 + k * .1 < ev else None
        elif n == "bateria": pon("tick", ev, .3); pon("coin", ev + .06, .3) if (p.get("datos") or {}).get("euros") else None
        elif n == "mesilla": pon("ding", ev, .12)
        elif n == "apagado": pon("click" if (ROOT / "generator/sfx/click.wav").exists() else "tick", ev, .3, .7)
        elif n == "columnas":
            for i in range(12): pon("coin", ev - 1.4 + i * .125, .16, r.uniform(.9, 1.35), .35)
        elif n == "usb":
            k = (p.get("datos") or {}).get("usados", 8); [pon("tick", a + max(.5, ev - a) * (i + .5) / k, .26, .8) for i in range(k)]
        elif n == "papel_vuela": pon("paper", ev, .4); pon("swoosh", ev + .1, .16)
        elif n == "btc_quietos": pon("aire", a, .14) if (ROOT / "generator/sfx/aire.wav").exists() else None
        elif n == "correo": [pon("type" if False else "tick", a + i * .09, .1, r.uniform(.9, 1.2), .1) for i in range(int(max(.6, ev - a) / .09))]
        elif n == "registro": pon("coin", ev, .3); pon("swoosh", ev + .05, .16)
        elif n == "contrato_paga": pon("click", ev, .3)
        elif n == "moneda_doble": pon("coin", a + .42, .36); pon("coin", ev + .38, .4, 1.2)
        elif n == "carrera": pon("ding", ev, .16)
        elif n == "pissarra":
            D_ = p.get("datos") or {}; m = max(0, (D_.get("fins") if D_.get("fins") is not None else len(D_.get("f") or [])) - (D_.get("ya") or 0)); [pon("scratch", a + max(.5, ev - a) * i / max(1, m), .1, r.uniform(1.1, 1.4), .12) for i in range(m)]
        elif n == "tres_pots": [pon("coin", a + .1 + .16 * i, .16, .95 + .15 * i, .3) for i in range(3)]; pon("coin", ev, .26, 1.3)
        elif n == "corba": pon("swipe", ev - .5, .2, .8); pon("click", ev, .3, .7)
        elif n == "torres": [pon("coin", a + max(.6, ev - a) * i / 8, .14, r.uniform(.9, 1.3), .3) for i in range(8)]
        elif n == "reloj_deuda": [pon("tick", a + max(.6, ev - a) * i / 10, .22, 1, .1) for i in range(10)]
        elif n == "carta": pon("paper", a, .2); pon("click", ev + .4, .4, .7)
        elif n == "saldo": pon("swipe", ev - .4, .24)
        elif n == "cuenta_atras": [pon("tick", a + max(.6, ev - a) * i / 2, .5, .7) for i in range(3)]
        elif n == "donativo": pon("swoosh", ev, .18); pon("coin", ev + .4, .3)
        elif n == "coche_menos": pon("swoosh", ev, .26, .8)
        elif n == "folleto": pon("paper", a, .2); pon("ding", ev, .14)
        elif n in ("datafono", "compra"): pon("ding", ev, .3, 1.5, .3); pon("coin", ev + .24, .24, 1.1, .4)
        elif n == "semaforo": pon("click", ev, .34); pon("coin", ev + .1, .26) if (p.get("datos") or {}).get("euros") and (p.get("datos") or {}).get("luz") != "verde" else None
        elif n == "dia_rojos":
            K = (p.get("datos") or {}).get("luces", "RVRR"); [pon("coin" if l == "R" else "tick", a + max(.7, ev - a) * (i + .6) / len(K), .24, r.uniform(.95, 1.25), .4) for i, l in enumerate(K)]
        elif n == "autoescuela": pon("swoosh", a, .14); pon("ding", ev, .12, .8)
        elif n == "cartera_cero": pon("swipe", ev - .5, .3); pon("coin", ev + .12, .28)
        elif n == "kit_cero": [pon("pop", a + max(.6, ev - a) * k, .24, 1 + .1 * i) for i, k in enumerate((.02, .4, .78))]
        elif n == "mes_cero": [pon("tick", a + max(.7, ev - a) * d / 32, .16, .9 + d / 60, .1) for d in range(1, 32, 2)]
        elif n == "puerta": pon("click", ev - .05, .4, .8); pon("swoosh", ev, .16, .8)
        elif n == "arbol": pon("ding", ev, .2, 1.2)
        elif n == "panel":
            for i in range(5): pon("tick", a + (ev - a) * (.12 + .22 * i) - .1, .3, .8); pon("tick", a + (ev - a) * (.12 + .22 * i), .22, 1.1)
        elif n == "bote_playa": pon("cash", ev, .16)
        elif n == "termometro": pon("swoosh", a, .1); pon("coin", ev + .06, .32) if (p.get("datos") or {}).get("euros") else None
        elif n == "semana_grados": [pon("coin", a + max(.8, ev - a) * .3 * i + .05, .24, 1 + .12 * i, .4) for i in range(3)]; pon("ding", ev, .14)
        elif n == "movil_tiempo": pon("pop", ev, .22)
        elif n == "casillas":
            D_ = p.get("datos") or {}; m = 12 if D_.get("todas") else max(1, len(D_.get("tacha") or [1])); [pon("scratch", a + max(.7, ev - a) * (i / (m - 1) if m > 1 else 1), .12 if m > 6 else .3, r.uniform(1.1, 1.5), .22) for i in range(m)]; pon("coin", ev + .1, .28) if D_.get("euros") else None
        elif n == "hora": pon("tick", ev - .5, .3, .9); pon("ding", ev, .26)
        elif n == "tarta": pon("swoosh", ev - .3, .12, 1.2); pon("pop", ev + .1, .26)
        elif n == "escala_edad":
            D_ = p.get("datos") or {}; L_ = D_.get("te") or ([] if D_.get("ya") else [.1]); [pon("coin", a + x, .28, 1 + .1 * i, .35) for i, x in enumerate(L_)]
            if not D_.get("ya"): [pon("tick", a + (L_[-1] if L_ else 0) + .35 + (max(.7, ev - a) - (L_[-1] if L_ else 0) - .35) * i / 5, .2, 1 + .07 * i) for i in range(1, 6)]
            if D_.get("pin"): [pon("pop", a + (k + 1) / 1.7, .14, 1.1) for k in range(int((z - a) * 1.7))]
        elif n == "resta_edad":
            D_ = p.get("datos") or {}; T_ = D_.get("te") or [.7, 1.4, 2.1]; [pon("tick", a + k / 6, .16, 1.1) for k in range(int(T_[0] * 6))] if D_.get("gira") else None
            pon("pop", a + T_[0], .26); pon("pop", a + T_[1], .26, 1.1); pon("ding", a + T_[2], .24)
        elif n == "moneda2": pon("coin", ev + .34, .36)
        elif n in ("ventanas", "cajas", "muntanya", "anys", "tablero", "calendario_pared", "raya4", "etiquetas", "tele"):
            D_ = p.get("datos") or {}; m = 12 if D_.get("todas") or D_.get("hasta") else max(1, len(D_.get("tacha") or [1])); [pon("paper" if D_.get("sobre") and m == 1 else "scratch" if m < 7 else "tick", a + max(.7, ev - a) * (i / (m - 1) if m > 1 else 1), .13 if m > 6 else .28, r.uniform(1.0, 1.4), .22) for i in range(m)]; pon("coin", ev + .1, .28) if D_.get("euros") else None
        elif n in ("hucha", "notas", "nevera", "agenda", "pilas", "dos_botes"):
            D_ = p.get("datos") or {}; m = len(D_.get("dias") or [1] * (D_.get("n") or 3)); s_ = {"hucha": "coin", "notas": "pop", "nevera": "scratch", "agenda": "scratch", "pilas": "coin", "dos_botes": "coin"}[n]
            if n == "dos_botes": pon("coin", a + .1, .2); pon("coin", ev, .3)
            else: [pon(s_, a + max(.7, ev - a) * (i + .5) / m, .2 if m > 3 else .3, r.uniform(1.0, 1.25), .3) for i in range(m)]
            if D_.get("euros"): pon("pop", ev + .05, .24)
        elif n == "sobres4": pon("paper", ev - .3, .26); pon("cash", ev, .2)
        elif n == "xat":
            m = len((p.get("datos") or {}).get("m") or [1]); [pon("pop", a + (max(.6, ev - a) * i / (m - 1) if m > 1 else max(.6, ev - a)), .26, 1 + .08 * (i % 2), .15) for i in range(m)]
        elif n == "lavadora": pon("rumble" if (ROOT / "generator/sfx/rumble.wav").exists() else "aire", a, .18, 1, max(.4, ev - a)); pon(golpe(.6, 70, 5, .16), ev + .1, 1); pon("cash", ev + .15, .14)
        elif n == "matricula": pon("swoosh", a, .2, .8); pon("pop", ev, .26); pon("coin", ev + .14, .3) if (p.get("datos") or {}).get("euros") else None
        elif n == "placas": [pon("swipe", a + max(.8, ev - a) * .85 * i / 5, .16, 1 + .05 * i) for i in range(5)]; pon("coin", ev, .34)
        elif n == "plano_piso": [pon("pop", a + max(.6, ev - a) * i / 9, .12, .9 + .06 * i, .2) for i in range(10)]; pon("coin", ev + .08, .28) if (p.get("datos") or {}).get("euros") else None
        elif n == "escena": [pon(s_, t_, v_) for s_, t_, v_ in p.get("sfx", []) if (ROOT / f"generator/sfx/{s_}.wav").exists()]
        elif n == "abrazar_pot": pon("coin", a, .14, .8, .4)
    if pl["guino"]: pon("ding", pl["guino"] + .05, .14)
    for e in spec["personaje"].get("sfx", []): pon(e["s"], e["t"], e.get("v", .3))
    with tempfile.TemporaryDirectory() as td:
        td = pathlib.Path(td); (td / "s.raw").write_bytes(mix.astype(np.float32).tobytes()); subprocess.run([sys.executable, str(ROOT / "generator/music.py"), str(D), str(td / "m.wav"), "--seed", str(spec.get("music_seed", 1))], check=True, stdout=subprocess.DEVNULL)
        inp = ["-f", "f32le", "-ac", "2", "-ar", str(SR), "-i", str(td / "s.raw"), "-i", str(td / "m.wav")]; ch = "[0:a]volume=1[s];[1:a]volume=0.2[m];"; mx = "[s][m]"
        if voz is not None:
            v = voz / max(1e-9, np.abs(voz).max()) * .9; (td / "v.raw").write_bytes(v.astype(np.float32).tobytes()); inp += ["-f", "f32le", "-ac", "1", "-ar", str(SR), "-i", str(td / "v.raw")]; ch += "[2:a]aformat=channel_layouts=stereo[v];"; mx += "[v]"
        ch += f"{mx}amix=inputs={mx.count('[')}:duration=first:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11[a]"
        subprocess.run(["ffmpeg", "-v", "error", "-y", *inp, "-filter_complex", ch, "-map", "[a]", "-t", str(D), "-ar", str(SR), str(out)], check=True)
    return cues


def main():
    a = sys.argv[1:]; op = lambda k, d=None: a[a.index(k) + 1] if k in a else d
    spec = json.loads(pathlib.Path(a[0]).read_text(encoding="utf-8")); slug = spec["slug"]; post = ROOT / "posts" / slug
    if "--comprobar" in a: plan(spec, None, None); print("Guion analizado y plan correcto"); return
    sal = pathlib.Path(op("--salida")) if op("--salida") else (post if "--sin-voz" not in a else ROOT / "generator" / ".personaje"); sal.mkdir(parents=True, exist_ok=True)
    f = op("--audio") or (None if "--sin-voz" in a else post / "voz.wav")
    if f is not None and not pathlib.Path(f).exists(): sys.exit(f"No encuentro la voz {f}: ejecuta antes generator/reel.py con CSF_VOZ_LIMPIA=1 (o usa --sin-voz)")
    voz = lee_audio(f) if f is not None else None; pl = plan(spec, voz, op("--modelo", "small"))
    print(f"Plan: {pl['dur']:.1f} s, {len(pl['planos'])} planos, bucle {'sí' if pl['bucle'] else 'no'}"); [print(f"  {p['t']:6.2f}  {p['accion']}" + (f" (clave {p['evento']:.2f})" if 'evento' in p else "")) for p in pl["planos"]]
    (sal / "plan.json").write_text(json.dumps(pl, ensure_ascii=False)) if sal != post else None
    from playwright.sync_api import sync_playwright
    if "--frames" in a:
        with sync_playwright() as p:
            b, pg = abre(pl, p)
            for t in op("--frames").split(","): (sal / f"f_{t}.jpg").write_bytes(cuadro(pg, float(t)))
            b.close()
        print(f"Fotogramas en {sal}"); return
    ok = revisa(pl); n = round(pl["dur"] * FPS); W = min(4, os.cpu_count() or 2); td = pathlib.Path(tempfile.mkdtemp())
    with ProcessPoolExecutor(W) as ex: partes = list(ex.map(tramo, [(pl, i * n // W, (i + 1) * n // W, td / f"p{i}.mp4") for i in range(W)]))
    (td / "l.txt").write_text("".join(f"file '{p}'\n" for p in partes)); cues = sonido(pl, voz, spec, td / "a.wav")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", str(td / "l.txt"), "-i", str(td / "a.wav"), "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "160k", "-t", str(pl["dur"]), "-movflags", "+faststart", str(sal / "reel.mp4")], check=True)
    (sal / "sfx_cues.json").write_text(json.dumps(cues, ensure_ascii=False, indent=1))
    with sync_playwright() as p: b, pg = abre(pl, p); (sal / "cover.jpg").write_bytes(cuadro(pg, min(2.5, pl["dur"] / 2))); b.close()
    print(f"OK {sal / 'reel.mp4'} ({pl['dur']:.1f} s)" + ("" if ok else " · REVISA los avisos de física")); sys.exit(0 if ok else 3)


if __name__ == "__main__": main()
