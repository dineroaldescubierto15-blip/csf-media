#!/usr/bin/env python3
"""Radar de retos (27-12-2026): busca por palabra clave los retos de ahorro que más se ven y deja los enlaces de los mejores para analizar su forma.
  SCRAPECREATORS_API_KEY=… NICHO_DIR=<temporal> python3 tools/radar_retos.py "reto de ahorro 2027|ahorrar en pareja" <n enlaces>
2 créditos por búsqueda (Instagram y TikTok). Solo lectura. Salida: $NICHO_DIR/nicho.json (se cifra) y $NICHO_DIR/urls.txt (no se imprime)."""
import json, sys, nicho as N
N.CFG["busquedas"] = [q.strip() for q in sys.argv[1].split("|") if q.strip()]
v, _ = N.scrapecreators(); vistos, L = set(), []
for x in v:
    if x.get("id") in vistos: continue
    vistos.add(x.get("id")); L.append(x)
N.OUT.mkdir(parents=True, exist_ok=True)
(N.OUT / "nicho.json").write_text(json.dumps({"videos": L}, ensure_ascii=False))
rel = [x for x in L if x.get("vistas") and x.get("url") and x.get("tipo") != "carrusel" and (x.get("duracion") or 30) <= 95 and any(p in (x.get("caption") or "").lower() for p in ("reto", "ahorr", "sobres", "saving"))]
rel.sort(key=lambda x: -x["vistas"])
(N.OUT / "urls.txt").write_text(" ".join(x["url"] for x in rel[:int(sys.argv[2])]))
print("vídeos:", len(L), "· elegidos:", min(len(rel), int(sys.argv[2])))
