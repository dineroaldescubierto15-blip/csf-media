#!/usr/bin/env python3
"""¿Este Reel enviará SU regalo? (29-12-2026, Pol: «comprova sempre això abans d'enviar un reel a pendents»). Varios Reels comparten palabra (CALENDARIO):
el regalo se elige por el vídeo, y el vídeo se reconoce por el principio del caption. Guía: docs/respuestas.md

  python3 tools/comprobar_regalo.py <slug> [<slug>…]   sale con error si algo no cuadra
  python3 tools/comprobar_regalo.py --todos       todos los que tienen regalo (los publicados antiguos con número o con SOBRES/MESES salen con error: ya no se cambian)
send_review.py lo ejecuta y no envía el Reel si falla; plan_trials.py no pone en el planning un Reel de prueba que falle."""
import json, pathlib, re, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import dm_boton as B, responder_comentarios as R
RT = R.ROOT; PL = RT / "docs" / "plantillas"; J = lambda p: json.loads(p.read_text(encoding="utf-8"))
NUM = "CERO UNO UN DOS TRES CUATRO CINCO SEIS SIETE OCHO NUEVE DIEZ ONCE DOCE TRECE CATORCE QUINCE VEINTE VEINTIUNO TREINTA CIEN MIL".split()
DEFECTO = {("casillas.html", "colchon")}   # versión que la página abre cuando no reconoce otra: correcta
FALLAN = {"MESES", "SOBRES", "BOTON"}   # a solas, Instagram no entrega estos comentarios
mayus = lambda s: re.sub(r"[^A-Z0-9 ]", "", R.norm(s).upper()).strip()
regalo = lambda c: (c.get("web"), c.get("recurso"))

def comprueba(slug, claves=None, caption=None):
    """Devuelve (errores, avisos)."""
    claves = claves or J(RT / "respuestas" / "claves.json"); K = claves["reels"]; c = K.get(slug); e, a = [], []
    cap = caption if caption is not None else J(RT / "posts" / slug / "post.json")["caption"]
    pide = re.search(r"📩\s*Comenta\s+«?([^\s«».,(]+)", cap)
    if not c: return ([f"el caption pide comentar «{pide[1]}» y el Reel no está en respuestas/claves.json: nadie recibiría nada"] if pide else []), a
    # 1. el vídeo se reconoce por el principio del caption
    k = R.caption_key(cap)
    if len(k) < 15: e.append("la primera línea del caption es demasiado corta para reconocer el vídeo")
    for pj in RT.glob("posts/*/post.json"):
        o = pj.parent.name
        if o == slug: continue
        try: ko = R.caption_key(J(pj).get("caption"))
        except ValueError: continue
        if ko != k: continue
        if o in K and regalo(K[o]) == regalo(c): a.append(f"empieza igual que {o}, pero el regalo es el mismo")
        elif o not in K: a.append(f"empieza igual que {o}, que no tiene regalo: se enviará el de este")
        else: e.append(f"su caption empieza igual que el de {o}: el sistema los confundiría. Cambia la primera línea")
    # 2. la palabra: la misma en claves.json, caption y vídeo, y nunca un número
    p = mayus(c.get("palabra"))
    if re.search(r"\d", p) or p in NUM: e.append(f"la palabra es un número ({c.get('palabra')})")
    if p in FALLAN: e.append(f"«{p}» a solas no nos llega: usa una palabra comprobada (docs/respuestas.md)")
    if pide and mayus(pide[1]) != p: e.append(f"el caption pide «{pide[1]}» y en claves.json es «{c['palabra']}»")
    if not pide: a.append("el caption no lleva la línea «📩 Comenta PALABRA…»")
    sp = RT / "generator" / "specs" / f"{slug}.json"
    if sp.exists():
        for i, s in enumerate(J(sp).get("scenes", [])):
            T = s.get("tarjeta") or []
            for t in (T if isinstance(T, list) else [T]):
                if t.get("tipo") == "regalo" and t.get("palabra") and not c.get("opciones") and mayus(t["palabra"]) != p: e.append(f"en el vídeo (escena {i + 1}) pide «{t['palabra']}» y en claves.json es «{c['palabra']}»")
    for w, s in (c.get("opciones") or {}).items():   # varios regalos para elegir: cada nombre, en el caption y con su Reel
        if s not in K or not K[s].get("web"): e.append(f"la opción «{w}» no tiene plantilla")
        if mayus(w) not in mayus(cap.split("📩")[-1]): e.append(f"la opción «{w}» no está en el caption")
        if re.search(r"\d", w) or mayus(w) in NUM or mayus(w) in FALLAN: e.append(f"la opción «{w}» es una palabra que no nos llega")
    # 3. el regalo existe, con su versión
    if not c.get("web") and not c.get("recurso"): e.append("no tiene regalo asignado (web o recurso)")
    m = re.search(r"/plantillas/([\w-]+\.html)(?:\?v=([\w-]+))?", c.get("web") or "")
    if c.get("web") and not m: a.append(f"el regalo es una web de fuera de plantillas: {c['web']}")
    if m:
        f = PL / m[1]
        if not f.exists(): e.append(f"no existe docs/plantillas/{m[1]}")
        elif m[2] and (m[1], m[2]) not in DEFECTO and not re.search(rf"""(?:[{{,\s]{re.escape(m[2])}\s*:|["']{re.escape(m[2])}["'])""", f.read_text(encoding="utf-8")): e.append(f"{m[1]} no tiene la versión «{m[2]}»: abriría otra plantilla")
    if c.get("recurso") and not (RT / c["recurso"]).exists(): e.append(f"no existe {c['recurso']}")
    # 4. mensaje con botón: la plantilla se busca por el nombre del regalo
    try: nombre = R.titulo(c)
    except KeyError: nombre = ""; e.append("falta «regalo» o «reto»: el mensaje no sabría qué nombrar")
    if nombre:
        otros = [s for s, o in K.items() if s != slug and (o.get("regalo") or o.get("reto")) and R.titulo(o) == nombre and o.get("web") and c.get("web") and o["web"] != c["web"]]
        if otros: (e if c.get("boton") else a).append(f"el regalo se llama igual que el de {otros[0]} y es otro")
        if c.get("boton"):
            g = B.por_boton(claves).get(B.texto(c).lower())   # el texto del botón dice qué plantilla es
            if not g or g.get("web") != c.get("web"): e.append(f"otro regalo usa el mismo botón «{B.texto(c)}»: pon un «boton_texto» propio en claves.json")
            if len(B.texto(c)) > 20: e.append("el texto del botón pasa de 20 caracteres")
    return e, a

if __name__ == "__main__":
    if len(sys.argv) < 2: sys.exit(__doc__)
    C = J(RT / "respuestas" / "claves.json"); L = [s for s in C["reels"] if (RT / "posts" / s / "post.json").exists()] if sys.argv[1] == "--todos" else sys.argv[1:]; mal = 0
    for s in L:
        e, a = comprueba(s, C); mal += bool(e)
        if e or len(sys.argv) > 1 and sys.argv[1] != "--todos": print(f"{'MAL' if e else 'Regalo OK'} · {s}" + "".join(f"\n   - {x}" for x in e) + "".join(f"\n   · aviso: {x}" for x in a))
    print(f"{len(L)} revisados, {mal} con errores"); sys.exit(1 if mal else 0)
