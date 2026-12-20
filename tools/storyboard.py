#!/usr/bin/env python3
"""Storyboard de un Reel: comprueba que lo que se VE va ligado a lo que se DICE (petición de Pol, 09-12-2026).

Uso: python3 tools/storyboard.py generator/specs/<slug>.json

Flujo que acompaña (docs/reels.md, fase 3b): 1) guion escrito → 2) análisis del guion (plan.guion_analisis: por escena,
la idea, la palabra o cifra clave y el visual que la enseña) → 3) visuales → 4) esta revisión → 5) dicción.

Para cada escena estima los tiempos con la voz (5,8 sílabas/s, como reel.py --sin-voz) y avisa si:
  1. Falta su entrada en plan.guion_analisis (campos: escena, idea, clave, visual, texto_pantalla).
  2. Una cifra que se dice no sale en pantalla (en el html, un data-to de "wheel" o un gráfico).
  3. La palabra o cifra clave del análisis aparece en pantalla más de 1 s DESPUÉS de decirse (o no aparece).
  4. Pasan más de 1,8 s sin un cambio visible (cada data-in cuenta como cambio; el inicio de escena también).
  5. La escena tiene menos de 3 elementos visuales (texto grande, icono, gráfico, foto, vídeo 3D, chip, titular).
  6. Dos escenas seguidas usan el mismo tipo de plano principal (foto / gráfico / icono); el 3D con tomas distintas vale.
  (Las animaciones GSAP de TL(i) también cuentan como cambio visible.)
Termina con "Storyboard OK" o con la lista de avisos. La escena 1 no lleva data-in (gancho completo en el fotograma 0).
"""
import json, re, sys, pathlib
from html.parser import HTMLParser

VOID = {"br", "img", "hr", "input", "meta", "link", "source"}

def syl(w):
    return max(1, len(re.findall(r"[aeiouáéíóúü]+", w.lower())))

def digits(s):
    return re.sub(r"[^\d]", "", s)

class Els(HTMLParser):
    """Recoge cada elemento con su data-in heredado y su texto, y los componentes (data-chart, data-video...)."""
    def __init__(self):
        super().__init__(); self.stack = []; self.items = []; self.kinds = []
    def handle_starttag(self, tag, attrs):
        a = dict(attrs); parent_in = self.stack[-1]["in"] if self.stack else 0.0
        t_in = float(a["data-in"]) if a.get("data-in") not in (None, "") else parent_in
        node = {"tag": tag, "in": t_in, "text": "", "own_in": "data-in" in a, "directo": "",
                "carta": "data-win" in a or any(c in a.get("class", "").split() for c in ("v3c", "v3phone", "v3chip", "v3big"))}
        extra = ""
        if a.get("data-a") == "wheel": extra = (a.get("data-pre", "") + a.get("data-to", "") + a.get("data-suf", ""))
        for k in ("data-chart", "data-news", "data-photo", "data-video"):
            if k in a:
                self.kinds.append(k[5:])
                try:
                    cfg = json.loads(a[k]); t_in = float(cfg.get("in", t_in)); node["in"] = t_in
                    extra += " " + " ".join(str(x) for x in cfg.get("data", [])) + " " + str(cfg.get("titular", ""))
                except Exception:
                    pass
        if "data-icon" in a: self.kinds.append("icono")
        cls = a.get("class", "")
        if any(c in cls.split() for c in ("big2", "condensed", "tag", "v3big", "v3chip", "dark")) or tag in ("h1", "h2"): self.kinds.append("texto")
        # estilo v3-A: piezas de interfaz (ventana, tarjeta, móvil, barra, interruptor, tabla) cuentan como apoyo visual
        if "data-win" in a or any(c in cls.split() for c in ("v3c", "v3phone", "v3bar", "tg", "v3row", "v3mono", "bub")): self.kinds.append("interfaz")
        if tag in ("img", "svg"): self.kinds.append("imagen")
        node["text"] = extra
        self.items.append(node)
        if tag not in VOID: self.stack.append(node)
    def handle_endtag(self, tag):
        if self.stack and tag not in VOID: self.stack.pop()
    def handle_data(self, data):
        for n in self.stack: n["text"] += data
        if self.stack: self.stack[-1]["directo"] += data

def tipo_principal(kinds):
    for k, nombre in (("video", "3D/vídeo"), ("photo", "foto"), ("chart", "gráfico"), ("news", "titular"), ("interfaz", "interfaz"), ("icono", "icono")):
        if k in kinds: return nombre
    return "texto"

def main():
    spec = json.loads(pathlib.Path(sys.argv[1]).read_text(encoding="utf-8"))
    tail = 0.25 if spec.get("ritmo") else 0.5
    ana = {a.get("escena"): a for a in spec.get("plan", {}).get("guion_analisis", [])}
    avisos = []; t0 = 0.0; prev_tipo = None
    plan = spec.get("plan", {})
    if not plan.get("ganxo_tipus") or not plan.get("marc"):
        avisos.append("Falta plan.ganxo_tipus (resultado, contraste, dato, pregunta-paradoja, caso, A/B, error+arreglo, reto) o plan.marc (ganancia/pérdida/neutro): docs/ganchos.md §7.")
    if not ana: avisos.append("Falta plan.guion_analisis: analiza el guion (idea, clave, visual y texto en pantalla por escena) ANTES de diseñar los visuales.")
    for i, sc in enumerate(spec["scenes"], 1):
        voz = sc.get("voz", ""); texto = sc.get("texto", voz); ultima = i == len(spec["scenes"])
        words = voz.split(); total_syl = sum(syl(w) for w in words) or 1
        dur = total_syl / 5.8 + 0.2 + tail
        p = Els(); p.feed(sc.get("html", ""))
        items = [n for n in p.items if n["text"].strip() or n["tag"] in ("i",)]
        shown = " ".join(n["text"] for n in p.items)
        # 1. análisis
        a = ana.get(i)
        if ana and not a: avisos.append(f"Escena {i}: falta en plan.guion_analisis.")
        # 2. cifras dichas que no se ven
        for num in re.findall(r"\d[\d.,]*", texto):
            d = digits(num)
            if d and d not in digits(shown) and not any(digits(x) == d for x in re.findall(r"\d[\d.,]*", shown)):
                avisos.append(f"Escena {i}: la cifra «{num}» se dice pero no sale en pantalla.")
        # 3. la clave aparece a tiempo
        if a and a.get("clave"):
            clave = str(a["clave"]); dclave = digits(clave)
            # momento en que se dice (proporción de sílabas hasta la primera palabra de la clave)
            k0 = clave.split()[0].lower().strip("¿?¡!.,:;«»\"")
            said = None; acc = 0
            tw = texto.split()
            for w in tw:
                ww = w.lower().strip("¿?¡!.,:;«»\"")
                if ww == k0 or (dclave and digits(ww) and digits(ww) in dclave):
                    said = acc / max(1, sum(syl(x) for x in tw)) * (dur - 0.2 - tail); break
                acc += syl(w)
            cands = [n for n in p.items if (dclave and dclave in digits(n["text"])) or (not dclave and clave.lower() in n["text"].lower())]
            if not cands:
                avisos.append(f"Escena {i}: la clave «{clave}» no sale en pantalla.")
            elif said is not None:
                t_show = min(n["in"] for n in cands)
                if t_show > said + 1.0:
                    avisos.append(f"Escena {i}: la clave «{clave}» se dice hacia {said:.1f} s y aparece a {t_show:.1f} s (adelántala).")
        # 4. cambios visibles
        tl = [float(x) for x in re.findall(r"tl\.(?:to|from|fromTo|set)\([^;]*?,\s*([\d.]+)\s*\)", sc.get("html", ""))]
        ins = sorted({0.0} | {round(n["in"], 2) for n in p.items if n["own_in"] and n["in"] < dur} | {t for t in tl if t < dur})
        ins.append(dur)
        gap = max(b - a_ for a_, b in zip(ins, ins[1:]))
        if gap > 1.85 and i > 1 and not ultima:
            avisos.append(f"Escena {i}: {gap:.1f} s sin un cambio visible (máx. 1,8 s): añade un elemento, un subrayado o un movimiento.")
        if i == 1 and any(n["own_in"] for n in p.items):
            avisos.append("Escena 1: lleva data-in; el gancho tiene que estar completo en el fotograma 0.")
        # Fórmula csf-94 (17-12-2026, docs/formula-calendario.md): la palabra de la curiosidad antes de ~2,5 s
        if i == 1:
            if total_syl > 18:
                avisos.append(f"Escena 1: {total_syl} sílabas; el gancho entero (cifra + la frase que da curiosidad) en ≤ 18 (≈ 2,5 s).")
            if re.search(r"dos mil veinti", voz.lower()):
                avisos.append("Escena 1: quita el año de la voz del gancho (retrasa la curiosidad ~1 s; ya sale en pantalla).")
            # Ganchos (20-12-2026, docs/ganchos.md): concreto, sin relleno, sin mayúsculas gritadas
            if re.search(r"\b(hola|hoy te (explico|cuento|enseño)|mira esto|tienes que ver esto|en este v[ií]deo)\b", voz.lower()):
                avisos.append("Escena 1: quita el relleno («hoy te explico», «mira esto»…): empieza por el resultado o el dato.")
            if not re.search(r"\d", texto + " " + shown) and not re.search(r"\b(error|por qu[eé]|cu[aá]nto|qui[eé]n)\b", voz.lower()):
                avisos.append("Escena 1: sin cifra ni dato concreto. Retos: «CIFRA €. Solo + acción»; resto: dos datos que chocan (docs/ganchos.md §1).")
            v0 = voz.lower().lstrip("¿¡ ")
            if re.match(r"(mito\b|nunca\b|sab[ií]as que)", v0):
                avisos.append("Escena 1: no abras con «Mito:», «Nunca…» ni «¿Sabías que…?» (rinden peor en nuestros datos): abre con el dato que lo desmonta (docs/ganchos.md §1.6-7).")
            if re.match(r"(tienes|eres|cobras|vives|pagas)\b[^?]*\?", v0):
                avisos.append("Escena 1: pregunta que filtra («¿Tienes…?»): usa una situación concreta («Si cobras 1.500 €…») o una paradoja (docs/ganchos.md §1.6).")
            if len([w for w in re.findall(r"[A-ZÁÉÍÓÚÑ]{4,}", texto)]) >= 2:
                avisos.append("Escena 1: texto en MAYÚSCULAS; en tipo frase con UNA palabra destacada en dorado (docs/ganchos.md §2).")
        if ultima:
            pide = [k for k, rx in (("comenta", r"\bcomenta\b"), ("envíaselo", r"env[ií]a(selo|lo)"), ("sigue", r"\bsigue (la cuenta|para)"), ("guárdalo", r"\bgu[aá]rda(lo|te)\b")) if re.search(rx, voz.lower())]
            if len(pide) > 1:
                avisos.append(f"Cierre: {len(pide)} peticiones en la voz ({', '.join(pide)}). Una sola en la voz («Comenta PALABRA…»); las demás, en el caption (docs/ganchos.md §4).")
        # Nunca pantalla vacía al empezar una escena (hueco de ~0,3 s en csf-94 y csf-104 hacia el segundo 4,5)
        if i > 1:
            fijo = [n for n in p.items if n["in"] <= 0.15 and n["tag"] != "script" and (len(n["directo"].strip()) >= 4 or n["carta"])]
            if not fijo:
                avisos.append(f"Escena {i}: al empezar solo hay iconos o nada: deja la frase o la tarjeta principal SIN data-in "
                              "(visible desde el fotograma 0) o anímala con un movimiento que no la oculte.")
        # 5. riqueza visual
        nvis = len(set(p.kinds)) + max(0, len([k for k in p.kinds if k == "texto"]) - 1)
        if nvis < 3 and not ultima:
            avisos.append(f"Escena {i}: solo {nvis} elemento(s) visual(es); pon al menos 3 (cifra grande + icono/gráfico/foto/3D + chip).")
        # 6. tipo de plano
        tp = tipo_principal(p.kinds)
        if tp == prev_tipo and tp not in ("texto", "3D/vídeo", "interfaz") and not ultima:
            avisos.append(f"Escena {i}: mismo tipo de plano que la anterior ({tp}).")
        prev_tipo = tp
        print(f"{i:>2} {t0:5.1f}-{t0 + dur:5.1f} s  {tp:<9} cambios cada ≤{gap:.1f} s  | {texto[:70]}")
        t0 += dur
    print(f"Total estimado: {t0:.1f} s")
    for a_ in avisos: print("AVISO:", a_)
    print("Storyboard OK" if not avisos else f"{len(avisos)} avisos")
    sys.exit(1 if avisos else 0)

if __name__ == "__main__":
    main()
