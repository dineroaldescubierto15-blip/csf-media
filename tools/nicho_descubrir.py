#!/usr/bin/env python3
"""Añade a nicho/cuentas.json las cuentas que destacan en las búsquedas por palabra clave, para seguir leyéndolas gratis.

Uso (workflow nicho.yml, después de tools/nicho.py): python3 tools/nicho_descubrir.py <carpeta con nicho.json>
Criterio: resultado de búsqueda con ≥ 100.000 vistas (TikTok) o ≥ 1.000 likes (Instagram), texto en español
(heurística), cuenta que no esté ya en la lista ni descartada. Máximo 3 nuevas por plataforma y semana y 45 en total por
plataforma. Las cuentas de Instagram que no sean profesionales las saltará la API oficial (lo dice el log).
"""
import json, re, sys, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
CFG_P = ROOT / "nicho" / "cuentas.json"
ES = re.compile(r"\b(el|la|los|las|de|que|tu|tus|para|con|dinero|ahorr\w*|sueldo|euros?|€)\b", re.I)

def main():
    d = json.loads((pathlib.Path(sys.argv[1]) / "nicho.json").read_text())
    cfg = json.loads(CFG_P.read_text())
    descartadas = set(cfg.get("descartadas", []))
    nuevas = {"tiktok": [], "instagram": []}
    cands = {}
    for v in d["videos"]:
        if not v["fuente"].startswith("busqueda") or not v.get("cuenta"): continue
        p, c = v["plataforma"], v["cuenta"].lower()
        fuerte = (v.get("vistas") or 0) >= 100_000 if p == "tiktok" else ((v.get("vistas") or 0) >= 50_000 or (v.get("likes") or 0) >= 1000)
        if fuerte and len(ES.findall(v.get("caption") or "")) >= 2:
            cands[(p, c)] = max(cands.get((p, c), 0), v.get("vistas") or v.get("likes") or 0)
    for (p, c), _ in sorted(cands.items(), key=lambda kv: -kv[1]):
        lista = cfg[p]
        if c in lista or c in descartadas or len(nuevas[p]) >= 3 or len(lista) >= 45: continue
        lista.append(c); nuevas[p].append(c)
    CFG_P.write_text(json.dumps(cfg, ensure_ascii=False, indent=2) + "\n")
    print("Cuentas nuevas:", json.dumps(nuevas, ensure_ascii=False))

if __name__ == "__main__":
    main()
