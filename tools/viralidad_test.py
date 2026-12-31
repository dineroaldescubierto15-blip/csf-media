#!/usr/bin/env python3
"""Test de potencial de viralidad de los Reels (24-12-2026, petición de Pol). Método, fuentes y validación: docs/test-viralidad.md

  python3 tools/viralidad_test.py puntuar <slug> [<slug>…]      juez a ciegas (Gemini, solo ve portada y guion) + índice 0-100 → viralidad/puntuaciones.json
  python3 tools/viralidad_test.py ranking <slug> […]            tabla ordenada de más a menos potencial
  python3 tools/viralidad_test.py validar <reels.json descifrado, FUERA del repo>   compara índice y resultado real (Spearman, aciertos)

El índice ordena, no promete reproducciones. Las métricas reales nunca se guardan en el repo (es público)."""
import datetime, glob, json, math, os, pathlib, random, re, sys, time
from concurrent.futures import ThreadPoolExecutor
ROOT = pathlib.Path(__file__).resolve().parent.parent; F = ROOT / "viralidad" / "puntuaciones.json"
CR = {"gancho_claro": "en 3 segundos se entiende de qué va y qué gano", "curiosidad": "abre una pregunta que obliga a seguir para saber la respuesta", "me_toca": "una persona cualquiera de España siente que habla de ella",
      "regla_accionable": "propone algo concreto que puedo empezar hoy, con una regla de una frase", "objeto_cotidiano": "se apoya en algo que todo el mundo tiene o hace (calendario, café, semana, pareja…)", "cifra_impacto": "hay una cifra que impresiona y se cree",
      "simplicidad": "se entiende a la primera sin saber de finanzas", "amplitud": "interesa a cualquier edad y sueldo, no a un nicho", "compartible": "me viene a la cabeza una persona concreta a la que enviárselo",
      "emocion": "provoca una emoción activa: asombro, ilusión, risa, indignación (no tristeza ni aburrimiento)", "guardable": "querré volver a él o usarlo más adelante", "sorpresa": "dice algo inesperado", "comentable": "dan ganas de contestar o etiquetar",
      "juego": "es un reto o un juego en el que quiero participar", "regalo": "promete algo gratis y útil al final"}
PROMPT = ("Eres un analista de vídeos cortos de Instagram en España. Puntúa cada vídeo de 0 a 10 en cada criterio usando TODO el rango (0 = nada, 5 = normal, 10 = excepcional). Sé duro y comparativo: la media de cada criterio debe rondar 5. "
          "No sabes qué resultado tuvieron. Criterios:\n" + "\n".join(f"- {k}: {v}" for k, v in CR.items()) + "\nDevuelve SOLO un JSON: lista de objetos {\"id\":n, criterio:número,…}.\n\n")
MODELOS = ["gemini-flash-lite-latest", "gemini-3.5-flash-lite"]  # cuota gratuita amplia; los grandes se reservan para revisar vídeos


def texto(slug):
    """Portada + guion, sin número de reto, serie ni fecha (el juez no debe reconocer el vídeo)."""
    f = glob.glob(str(ROOT / "generator/specs" / f"{slug}.json")) or sorted(glob.glob(str(ROOT / "generator/specs" / f"{slug.split('_')[0]}_*.json")))
    if not f: return None
    s = json.load(open(f[-1], encoding="utf-8"))["scenes"]; t = s[0].get("tarjeta"); t = t[0] if isinstance(t, list) else t
    p = " / ".join(str(v) for k, v in t.items() if k in ("titulo", "cifra", "sub")) if t else re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", s[0].get("html", "")))[:260]
    p = re.sub(r"N\.º \d+|EP\. \d+|RETOS DE AHORRO 2027|TU META EN 12 MESES|RETO EN PAREJA|RETO CON AMIGOS", "", p)
    return f"PORTADA: {p}\nGUION: " + " ".join(x.get("voz", "") for x in s)


def _pide(lote, modelo):
    import requests
    q = PROMPT + "\n\n".join(f"### id {i}\n{t}" for i, (_, t) in enumerate(lote))
    for _ in range(4):
        r = requests.post(f"https://generativelanguage.googleapis.com/v1beta/models/{modelo}:generateContent", headers={"x-goog-api-key": os.environ.get("GEMINI_API_KEY", "x")},
                          json={"contents": [{"parts": [{"text": q}]}], "generationConfig": {"temperature": .4, "responseMimeType": "application/json"}}, timeout=150)
        if r.status_code == 200:
            t = "".join(p.get("text", "") for p in r.json()["candidates"][0]["content"].get("parts", [])); out = []
            for m in re.findall(r"\{[^{}]*\}", t):
                try: x = json.loads(m); out.append((lote[int(x["id"])][0], {c: float(x[c]) for c in CR}))
                except Exception: pass
            if len(out) >= len(lote) - 1: return out
        time.sleep(15 if r.status_code == 429 else 3)
    return []


def juez(items, pasadas=3):
    """items = {slug: texto}. Varias pasadas en orden aleatorio, mezcladas con vídeos ya puntuados para mantener la escala."""
    trabajos, res = [], {}
    for z in range(pasadas):
        ks = list(items); random.Random(z).shuffle(ks); trabajos += [([(k, items[k]) for k in ks[i:i + 10]], MODELOS[z % 2]) for i in range(0, len(ks), 10)]
    with ThreadPoolExecutor(4) as ex:
        for o in ex.map(lambda a: _pide(*a), trabajos):
            for k, v in o: res.setdefault(k, []).append(v)
    return {k: {c: round(sum(v[c] for v in L) / len(L), 2) for c in CR} | {"lecturas": len(L)} for k, L in res.items()}


def rasgos(t):
    """Rasgos objetivos del guion, sin opinión."""
    port, g = t.lower().split("guion: "); port = port.replace("portada: ", "")
    reto = bool(re.search(r"es el reto|reto de|del reto|el reto|es el duelo|las reglas\. ", g)); regla = "la regla: " in g
    cal = bool(re.search(r"mirando el (calendario|mes)|número del (día|mes)|lunes a viernes|los (findes|domingos)|sumando la fecha|mirando la fecha|días pares|medio calendario|calendario al revés|(primera|última) cifra del día|cifra más alta del día|días (que )?acaban? en|mes más corto|un día sí y otro no", g))
    tab = bool(re.search(r"número del día|sobres numerados|casillas|del uno al (cien|cuarenta|cincuenta)", g)) and not re.search(r"día más el mes|sumas? las cifras", g)  # tablero numerado: el número que ves son los euros (docs/formula-exitos.md, 27-12-2026)
    n = [float(x.replace(".", "").replace(",", ".")) for x in re.findall(r"(\d{1,3}(?:\.\d{3})+|\d+(?:,\d+)?) ?€", port)]
    return {"reto": reto, "regla": regla, "calendario": cal and (reto or regla), "tablero": tab and (reto or regla), "cifra": max(n) if n else 0}


def indice(j, r):
    """0-100. Pesos: lo que separa nuestros Reels manda (formato y calendario); la literatura solo desempata."""
    reto = r["reto"] or (r["regla"] and j["juego"] >= 6) or (j["juego"] >= 7 and j["regla_accionable"] >= 7); mec = 1. if reto else .5 * (j["regla_accionable"] + j["juego"]) / 20
    p = {"mecanica": 45 * mec, "objeto": 15 * (1 if r["calendario"] or r.get("tablero") else (.6 if reto else .4) * j["objeto_cotidiano"] / 10),
         "cifra": 10 * min(1, max(0, math.log10(max(r["cifra"], 1)) - 2) / 1.75) * (1 if reto else .6), "hazlo_tu": 15 * (j["regla_accionable"] + j["juego"] + j["simplicidad"] + j["guardable"]) / 40,
         "gancho": 10 * (j["gancho_claro"] + j["curiosidad"]) / 20, "social": 5 * (j["compartible"] + j["comentable"] + j["emocion"] + j["regalo"]) / 40}
    p = {k: round(v, 1) for k, v in p.items()}; return round(sum(p.values()), 1), p


def nivel(x): return "Muy alto" if x >= 85 else "Alto" if x >= 72 else "Medio" if x >= 50 else "Bajo" if x >= 35 else "Muy bajo"


def lee(): return json.loads(F.read_text(encoding="utf-8")) if F.exists() else {"nota": "Índice de potencial (0-100). Predicción fechada ANTES de publicar: docs/test-viralidad.md", "reels": {}}


def puntuar(slugs, juicios=None):
    d = lee(); it = {s: texto(s) for s in slugs}; it = {k: v for k, v in it.items() if v}; j = juicios or juez(it)
    for s in it:
        if s not in j: print("sin puntuar:", s); continue
        r = rasgos(it[s]); x, p = indice(j[s], r); d["reels"][s] = {"indice": x, "nivel": nivel(x), "partes": p, "rasgos": r, "juez": j[s], "fecha": datetime.date.today().isoformat()}
    F.parent.mkdir(exist_ok=True); F.write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8"); return d


def spearman(a, b):
    def rk(v):
        o = sorted(range(len(v)), key=lambda i: v[i]); r = [0.] * len(v); i = 0
        while i < len(o):
            k = i
            while k + 1 < len(o) and v[o[k + 1]] == v[o[i]]: k += 1
            for q in range(i, k + 1): r[o[q]] = (i + k) / 2
            i = k + 1
        return r
    x, y = rk(a), rk(b); mx, my = sum(x) / len(x), sum(y) / len(y); c = sum((p - mx) * (q - my) for p, q in zip(x, y)); return c / math.sqrt(sum((p - mx) ** 2 for p in x) * sum((q - my) ** 2 for q in y))


def validar(fich):
    R = json.load(open(fich, encoding="utf-8")); R = R.get("rows", R); d = lee()["reels"]; por = {k.split("_")[0]: v for k, v in d.items()}
    L = [(por[r["reel"]]["indice"], r["alcance"], r["reel"], por[r["reel"]]["fecha"] <= r["publicado"][:10]) for r in R if r["reel"] in por]
    for nom, S in (("todos", L), ("puntuados antes de publicar (la prueba de verdad)", [x for x in L if x[3]])):
        if len(S) < 5: print(f"{nom}: {len(S)} Reels, aún pocos"); continue
        k = max(3, len(S) // 10); top = {x[2] for x in sorted(S, reverse=True)[:k]}; real = {x[2] for x in sorted(S, key=lambda x: -x[1])[:k]}
        print(f"{nom}: {len(S)} Reels · Spearman {spearman([x[0] for x in S], [x[1] for x in S]):.2f} · aciertos en el top {k}: {len(top & real)}/{k}")


if __name__ == "__main__":
    a = sys.argv[1:]
    if not a: sys.exit(__doc__)
    if a[0] == "puntuar": puntuar(a[1:])
    if a[0] == "validar": validar(a[1])
    if a[0] in ("puntuar", "ranking"):
        d = lee()["reels"]
        for i, (k, v) in enumerate(sorted(((k, v) for k, v in d.items() if len(a) < 2 or k in a[1:]), key=lambda x: -x[1]["indice"]), 1): print(f"{i:3d}  {v['indice']:5.1f}  {v['nivel']:9s} {k}")
