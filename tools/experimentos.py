#!/usr/bin/env python3
"""Cruza las estadísticas de los Reels con sus specs para medir si los cambios que aplicamos funcionan.

Uso: python3 tools/experimentos.py <reels.json descifrado (tools/panel_datos.py)> <carpeta de salida FUERA del repo>

Escribe en la salida (para el panel "Radar del nínxol CSF", ver docs/nicho.md):
  reels_exp.json    un Reel por fila: métricas + atributos del spec (tipo de gancho, CTA, duración, fin de semana,
                    experimentos en los que participa según plan.experimentos)
  experimentos.json las definiciones de nicho/experimentos.json en filas (el panel calcula el resultado)
  ideas.json        el banco de ideas de nicho/ideas.json en filas
  conclusiones.json las conclusiones de nicho/conclusiones.json en filas
Un experimento compara el grupo que tiene el atributo (o la etiqueta) con el resto de Reels publicados desde su
`inicio`; también muestra la misma comparación con los Reels de antes (observacional).
"""
import json, re, sys, pathlib, datetime

ROOT = pathlib.Path(__file__).resolve().parent.parent
NUM = r"\d|\b(uno|una|dos|tres|cuatro|cinco|seis|siete|ocho|nueve|diez|once|doce|quince|veinte|treinta|cuarenta|cincuenta|sesenta|setenta|ochenta|noventa|cien|ciento|doscient|trescient|quinient|mil|millones|millón|por ciento)\b"

def gancho_tipo(h, tags, plan_tipo=None):
    l = (h or "").lower().strip()
    if "E5" in tags: return "caso"
    if plan_tipo: return plan_tipo   # plan.ganxo_tipus del spec (20-12-2026, docs/ganchos.md §7)
    if not l: return "sin texto"
    if "?" in l or l.startswith(("¿", "qué", "cómo", "cuánto", "por qué", "sabías")): return "pregunta"
    if re.search(NUM, l): return "cifra"
    if re.search(r"mito|no hagas|error|deja de|nunca|nadie|mentira|cuidado|evita", l): return "aviso/error"
    return "afirmación"

def cta_tipo(c):
    l = (c or "").lower()
    if re.search(r"\bcomenta|en (los )?comentarios|dime", l): return "comenta"
    if re.search(r"envía|envia|comparte|manda", l): return "envía"
    if re.search(r"guárda|guarda", l): return "guarda"
    if re.search(r"sigue|seguir", l): return "sigue"
    return "otra"

def spec_de(reel):
    m = sorted(ROOT.glob(f"generator/specs/{reel}_*.json"))
    return json.loads(m[0].read_text()) if m else {}

def main():
    src, out = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2])
    out.mkdir(parents=True, exist_ok=True)
    rows = json.loads(src.read_text())["rows"]
    res = []
    for r in rows:
        p = spec_de(r["reel"]).get("plan", {})
        tags = [t for t in (p.get("experimentos") or []) if isinstance(t, str)]
        d = datetime.date.fromisoformat(r["dia"]) if r.get("dia") else None
        dur = r.get("duracion_s")
        res.append({**r, "gancho_tipo": gancho_tipo(p.get("gancho"), tags, p.get("ganxo_tipus")), "marc": p.get("marc"), "cta_tipo": cta_tipo(p.get("cta")),
                    "tramo": None if not dur else "<20 s" if dur < 20 else "20-35 s" if dur <= 35 else ">35 s",
                    "finde": None if not d else ("sí" if d.weekday() >= 5 else "no"),
                    "experimentos": ",".join(tags), "gancho": (p.get("gancho") or "")[:160]})
    code = pathlib.Path(__file__).read_text()
    meta = [{"label": "experimentos.py", "value": code, "type": "code", "lang": "python"},
            {"label": "Input", "value": "reels.json (tools/panel_datos.py) + generator/specs/<reel>_*.json"}]
    (out / "reels_exp.json").write_text(json.dumps({"rows": res, "meta": meta}, ensure_ascii=False))
    for name in ("experimentos", "ideas", "conclusiones"):
        d = json.loads((ROOT / "nicho" / f"{name}.json").read_text())
        (out / f"{name}.json").write_text(json.dumps({"rows": d["rows"], "meta": [{"label": "Origen", "value": f"nicho/{name}.json"}]}, ensure_ascii=False))
    print(f"OK: {len(res)} Reels → {out}")

if __name__ == "__main__":
    main()
