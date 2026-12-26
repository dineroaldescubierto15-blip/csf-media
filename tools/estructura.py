#!/usr/bin/env python3
"""Análisis de la ESTRUCTURA de un guion, sin nota de viralidad (26-12-2026, Pol: «no vull que canviïs el número perquè sí»). Base: docs/estructura.md

  python3 tools/estructura.py <guiones.json> [<guiones antiguos.json>]     {"id": ["escena 1", "escena 2", …]}
Un juez (Gemini, sin saber cuál es nuevo) dice: tipo de comienzo, si el hueco sigue abierto y en qué escena se paga. Con dos archivos, además compara cada pareja a ciegas (orden al azar, 6 votos)."""
import collections, json, random, re, sys, time
from concurrent.futures import ThreadPoolExecutor
import requests
MOD = ["gemini-flash-lite-latest", "gemini-3.5-flash-lite"]


def pide(q, m, t=.3):
    for _ in range(6):
        r = requests.post(f"https://generativelanguage.googleapis.com/v1beta/models/{m}:generateContent", headers={"x-goog-api-key": "x"}, json={"contents": [{"parts": [{"text": q}]}], "generationConfig": {"temperature": t, "responseMimeType": "application/json"}}, timeout=60)
        if r.status_code == 200:
            try: return json.loads(r.json()["candidates"][0]["content"]["parts"][0]["text"])
            except Exception: pass
        time.sleep(5)
    return None


def analiza(k, S):
    q = ("Analiza el guion de este vídeo corto, escena a escena. Devuelve SOLO JSON {\"tipo\":…,\"pregunta\":…,\"escena_respuesta\":n,\"picos\":n}. tipo del comienzo: \"aviso\" (advierte de un error, pérdida o peligro), \"historia\" (algo concreto que le pasa a alguien o algo, con un hueco), \"equivalencia\" (algo cotidiano convertido en su coste u otra medida), "
         "\"reto\" (pone a prueba a quien mira), \"dato\" o \"concepto\". pregunta: la duda principal que abre el comienzo (≤ 12 palabras, o \"ninguna\"). escena_respuesta: número de escena donde esa duda queda resuelta (1 = ya en la primera). picos: cuántas escenas traen una sorpresa o un dato que cambia lo que creías.\n\n" + "\n".join(f"{i + 1}. {s}" for i, s in enumerate(S)))
    v = [x for x in (pide(q, MOD[z % 2]) for z in range(3)) if isinstance(x, dict)]
    if not v: return k, None
    med = lambda c: sorted(float(x.get(c) or 0) for x in v)[len(v) // 2]; pal = [len(s.split()) for s in S]; e = int(med("escena_respuesta"))
    return k, {"tipo": collections.Counter(x["tipo"] for x in v).most_common(1)[0][0], "pregunta": v[0].get("pregunta"), "respuesta_%": round(100 * sum(pal[:max(0, e - 1)]) / sum(pal)), "picos": int(med("picos")), "palabras": sum(pal)}


def duelo(a, b, z):
    s = random.Random(z); g = s.random() < .5; x, y = (a, b) if g else (b, a)
    q = ("Eres una persona de 25 años en España pasando Reels. Te salen estos dos vídeos sobre dinero. Lee cada uno al ritmo de la voz e imagina en qué segundo pasarías al siguiente. Devuelve SOLO JSON {\"seg_1\":n,\"seg_2\":n,\"me_quedo\":1|2,\"envio\":1|2|0}: segundos que aguantas en cada uno (cada frase dura ~3 s), en cuál te quedas más y cuál enviarías a alguien.\n\nVÍDEO 1:\n" + " ".join(x) + "\n\nVÍDEO 2:\n" + " ".join(y))
    r = pide(q, MOD[z % 2], .8)
    if not isinstance(r, dict): return None
    n = 1 if g else 2; return r.get("me_quedo") == n, r.get("envio") == n


if __name__ == "__main__":
    N = json.load(open(sys.argv[1], encoding="utf-8")); V = json.load(open(sys.argv[2], encoding="utf-8")) if len(sys.argv) > 2 else {}
    with ThreadPoolExecutor(6) as ex:
        n = dict(ex.map(lambda k: analiza(k, N[k]), N)); v = dict(ex.map(lambda k: analiza(k, V[k]), V))
        for k in N:
            if k in V: print(f"{k} antes {v[k]}")
            print(f"{k} ahora {n[k]}")
        for k in N:
            if k in V: R = [r for r in ex.map(lambda z: duelo(N[k], V[k], z), range(6)) if r]; print(f"{k} a ciegas: se quedan con el nuevo {sum(r[0] for r in R)}/{len(R)} · enviarían el nuevo {sum(r[1] for r in R)}/{len(R)}")
