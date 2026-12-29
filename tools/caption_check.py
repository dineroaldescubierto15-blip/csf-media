#!/usr/bin/env python3
"""Revisa el caption como lo ve la gente (29-12-2026; dos ideas de un vídeo que envió Pol, hechas aquí sin instalar nada de terceros):
  1) qué se lee antes de «… más»: la primera línea debe decir el tema y la cifra en ~55 caracteres (visor de Reels) y cerrarse antes de ~125;
  2) texto con olor a robot: caracteres invisibles, rayas largas, frases hechas y adornos.
  python3 tools/caption_check.py <slug|archivo.txt> […]   ·   --pendientes  (Reels de prueba sin publicar y los de la lista que se pase)
Los ERRORES se arreglan antes de enviar (send_review.py los bloquea); los avisos son para mirarlos. Los cortes son aproximados: Instagram no publica la cifra."""
import json, pathlib, re, sys
R = pathlib.Path(__file__).resolve().parent.parent
FRASES = ["en el mundo actual", "en la era", "hoy en día", "sumérgete", "adéntrate", "descubre cómo", "desbloquea", "lleva tus finanzas al siguiente nivel", "al siguiente nivel", "no te lo pierdas", "la clave está en", "no es magia",
          "es importante destacar", "cabe destacar", "en conclusión", "en resumen", "sin más preámbulos", "prepárate para", "marca la diferencia", "potencia tu", "transforma tu", "el secreto", "tu futuro yo te lo agradecerá", "¿sabías que", "imagina que"]
INVIS = "\u200b\u200c\u2060\ufeff\u00ad\u200e\u200f\u202a\u202b\u202c\u202d\u202e"   # el U+200D y el U+FE0F forman parte de algunos emojis
EMOJI = re.compile(r"[\U0001F1E6-\U0001FAFF\u2600-\u27BF\u2B00-\u2BFF\u23E9-\u23FA]")

def revisa(cap):
    e, a = [], []; l1 = cap.strip().split("\n")[0].strip(); corto = l1[:55]
    if any(c in INVIS for c in cap): e.append("tiene caracteres invisibles")
    if "—" in cap: e.append("tiene rayas largas «—»: usa coma, punto o dos puntos")
    if len(cap) > 2200: e.append(f"pasa de 2.200 caracteres ({len(cap)})")
    b = cap.lower(); e += [f"frase hecha: «{f}»" for f in FRASES if f in b]
    if len(l1) > 125: e.append(f"la primera línea se corta ({len(l1)} caracteres)")
    if not re.search(r"\d", l1) and "?" not in l1: a.append("la primera línea no lleva cifra ni pregunta")
    elif re.search(r"\d", l1) and not re.search(r"\d", corto): a.append("la cifra queda detrás del corte de ~55 caracteres")
    if len(re.findall(r"#\w+", cap)) > 5: a.append("más de 5 hashtags")
    if len(EMOJI.findall(cap)) > 5: a.append(f"{len(EMOJI.findall(cap))} emojis")
    if cap.count("!") > 3: a.append("demasiadas exclamaciones")
    if not cap.rstrip().endswith("Contenido informativo, no es asesoramiento financiero."): e.append("falta la última línea fija del aviso legal")
    return corto + ("…" if len(l1) > 55 else ""), e, a

if __name__ == "__main__":
    L = sys.argv[1:]
    if not L: sys.exit(__doc__)
    if "--pendientes" in L:
        ya = json.loads((R / "trials/publicados.json").read_text())["publicados"]; L = [x for x in L if x != "--pendientes"] + sorted(p.parent.name for p in R.glob("posts/trial-*/caption.txt") if p.parent.name not in ya)
    mal = 0
    for x in L:
        f = pathlib.Path(x) if x.endswith(".txt") else R / "posts" / x / "post.json"
        if not f.exists(): f = R / "posts" / x / "caption.txt"
        t = f.read_text(encoding="utf-8"); v, e, a = revisa(json.loads(t)["caption"] if f.suffix == ".json" else t); mal += bool(e)
        print(f"{'MAL' if e else 'OK '} {x[:34]:34} │ {v}" + "".join(f"\n      ✗ {k}" for k in e) + "".join(f"\n      · {k}" for k in a))
    print(f"{len(L)} revisados, {mal} con errores"); sys.exit(1 if mal else 0)
