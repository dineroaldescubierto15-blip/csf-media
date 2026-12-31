#!/usr/bin/env python3
"""Planning de los Reels de prueba (29-12-2026, Pol: 5 al día, repartidos; los aprueba en el Studio). Guía: docs/trial-reels.md §5
  plan_trials.py planifica [--dias 7]         llena las franjas libres con los vídeos listos (mezcla familias; no mueve lo ya puesto)
  plan_trials.py estado '<json>'              guarda lo que Pol ha marcado en el Studio: {"a":[slugs aprobados],"r":[rechazados],"pausa":false,"pla":{"2026-12-30T09:00":"slug"}}
  plan_trials.py toca                         escribe el slug que toca publicar ahora (vacío si no toca nada). Lo usa publicar-trial.yml
Solo se publica lo aprobado. Si el de la franja no está aprobado, sale el siguiente aprobado; si no hay ninguno, nada. trials/plan.json: {pla, aprobados, rechazados, pausa}."""
import datetime, json, pathlib, re, sys
from zoneinfo import ZoneInfo
R = pathlib.Path(__file__).resolve().parent.parent; F = R / "trials/plan.json"; MAD = ZoneInfo("Europe/Madrid")
HORAS = ["09:00", "10:00", "11:15", "12:30", "14:00"]   # por la mañana, cada 1 h - 1 h 30 (Pol, 29-12-2026); los del feed salen a las 10:30, 13:30 y 19:30
SEP = 4   # días mínimos entre dos vídeos del mismo tema (30-12-2026, Pol: «tants dies seguits fent els mateixos… esperem uns dies a repetir»)
SEPF = {"ultima": 2}   # 31-12-2026: los 15 ganchos de csf-167 son una prueba de ganchos que pidió Pol; a uno cada 2 días se acaban en enero
RECUPERA = "18:00"   # hasta esta hora se recuperan las franjas perdidas del día
MARGEN = 55   # minutos: si GitHub llega tarde, aún sale en su franja
FAM = lambda s: re.sub(r"^trial-|-\d+$", "", s); OK = re.compile(r"trial-[a-z0-9-]{3,50}")

def lee(p, d): return json.loads(p.read_text(encoding="utf-8")) if p.exists() else d
def carga(): return {"pla": {}, "aprobados": [], "rechazados": [], "pausa": False, **lee(F, {})}
def guarda(P): P["pla"] = dict(sorted(P["pla"].items())); F.write_text(json.dumps(P, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
def publicados(): return lee(R / "trials/publicados.json", {"publicados": {}})["publicados"]
def listos(): return [x.parent.name for x in sorted((R / "posts").glob("trial-*/post.json"))]   # post.json = renderizado y revisado
def franjas(d0, n): return [f"{d0 + datetime.timedelta(i)}T{h}" for i in range(n) for h in HORAS]

def planifica(dias=7, ahora=None):
    P, ya, ahora = carga(), publicados(), ahora or datetime.datetime.now(MAD); O = lee(R / "generator/trials_orden.json", {})
    P["pla"] = {k: s for k, s in P["pla"].items() if s not in P["rechazados"] and (s not in ya or k < f"{ahora:%Y-%m-%dT%H:%M}")}
    orden = lambda s: (O.get(FAM(s), []).index(int(s[-2:])) if s[-2:].isdigit() and int(s[-2:]) in O.get(FAM(s), []) else 99)
    malos = set()
    if (R / "docs/plantillas").exists() and (R / "respuestas/claves.json").exists():   # en los workflows con copia parcial no se puede comprobar
        import comprobar_regalo
        for s in listos():
            if s not in ya and (e := comprobar_regalo.comprueba(s)[0]): malos.add(s); print(f"FUERA DEL PLANNING {s}: " + "; ".join(e))
        P["pla"] = {k: s for k, s in P["pla"].items() if s not in malos}
    puestos = set(P["pla"].values()); colas = {}
    for s in sorted((x for x in listos() if x not in ya and x not in malos and x not in P["rechazados"] and x not in puestos), key=orden): colas.setdefault(FAM(s), []).append(s)
    for k in franjas(ahora.date(), dias):
        if k in P["pla"] or k < f"{ahora:%Y-%m-%dT%H:%M}" or not colas: continue
        dia = [FAM(s) for q, s in P["pla"].items() if q[:10] == k[:10]]; antes = [FAM(P["pla"][q]) for q in sorted(P["pla"]) if q < k][-1:]
        # 29-12-2026 (Pol): en un mismo día no se repite tipo; si no hay cinco tipos con vídeos, la franja queda vacía hasta que haya versiones nuevas
        d = datetime.date.fromisoformat(k[:10]); usos = [(FAM(x), q[:10]) for q, x in P["pla"].items() if q >= f"{ahora:%Y-%m-%dT%H:%M}"] + [(FAM(x), v["fecha"][:10]) for x, v in ya.items()]
        cand = [f for f in colas if f not in dia and all(g != f or abs((d - datetime.date.fromisoformat(z)).days) >= SEPF.get(f, SEP) for g, z in usos)]
        if not cand: continue
        f = min(cand, key=lambda f: (f in antes, -len(colas[f]))); P["pla"][k] = colas[f].pop(0)
        if not colas[f]: del colas[f]
    guarda(P); return P

def estado(j):
    d = json.loads(j); P = carga(); hay = set(listos())
    for c, k in (("a", "aprobados"), ("r", "rechazados")):
        if isinstance(d.get(c), list): P[k] = [s for s in dict.fromkeys(d[c]) if isinstance(s, str) and OK.fullmatch(s) and s in hay]
    P["aprobados"] = [s for s in P["aprobados"] if s not in P["rechazados"]]
    if isinstance(d.get("pausa"), bool): P["pausa"] = d["pausa"]
    for k, s in (d.get("pla") or {}).items():
        if re.fullmatch(r"20\d\d-\d\d-\d\dT\d\d:\d\d", k) and k[11:] in HORAS and s in hay:
            otro = next((q for q, x in P["pla"].items() if x == s), None)
            if otro and otro != k: P["pla"].pop(otro); P["pla"].update({otro: P["pla"][k]} if k in P["pla"] else {})
            P["pla"][k] = s
    guarda(P); planifica(); print(f"Aprobados: {len(P['aprobados'])} · rechazados: {len(P['rechazados'])} · pausa: {P['pausa']}")

def perdidas(P, ya, ahora):
    """Franjas de hoy ya pasadas con un aprobado que no salió (31-12-2026: tres rechazadas por el límite de uso de Instagram)."""
    hechas = {x.get("franja") for x in ya.values()}; lim = f"{ahora - datetime.timedelta(minutes=MARGEN):%Y-%m-%dT%H:%M}"
    return [k for k in sorted(P["pla"]) if k[:10] == f"{ahora:%Y-%m-%d}" and k < lim and k not in hechas and P["pla"][k] in P["aprobados"] and P["pla"][k] not in ya and P["pla"][k] not in P["rechazados"]]

def quedan_hoy(ahora=None):
    """Aprobados de hoy sin publicar, entre las 8:00 y RECUPERA: mientras haya, el contestador deja libre parte del límite de Instagram."""
    P, ya, ahora = carga(), publicados(), ahora or datetime.datetime.now(MAD)
    if P["pausa"] or not "08:00" <= f"{ahora:%H:%M}" <= RECUPERA: return 0
    return sum(k[:10] == f"{ahora:%Y-%m-%d}" and s in P["aprobados"] and s not in ya and s not in P["rechazados"] for k, s in P["pla"].items())

def toca(ahora=None):
    P, ya, ahora = carga(), publicados(), ahora or datetime.datetime.now(MAD)
    if P["pausa"]: return ""
    k = next((f"{ahora:%Y-%m-%d}T{h}" for h in HORAS if 0 <= (ahora - ahora.replace(hour=int(h[:2]), minute=int(h[3:]), second=0, microsecond=0)).total_seconds() < MARGEN * 60), None)
    hechas = [datetime.datetime.fromisoformat(x["fecha"]) for x in ya.values()]
    if any((ahora - h).total_seconds() < 45 * 60 for h in hechas): return ""   # nunca dos seguidos
    bien = lambda s: s in P["aprobados"] and s not in ya and s not in P["rechazados"]
    perd = perdidas(P, ya, ahora)
    if not k or any(x.get("franja") == k for x in ya.values()):   # sin franja abierta: se recupera una perdida, si no hay otra franja en 20 min
        cerca = any(0 < (int(h[:2]) * 60 + int(h[3:])) - (ahora.hour * 60 + ahora.minute) < 20 for h in HORAS)
        return f"{P['pla'][perd[0]]} {perd[0]}" if perd and not cerca and f"{ahora:%H:%M}" <= RECUPERA else ""
    if bien(P["pla"].get(k)): return f"{P['pla'][k]} {k}"
    if perd: return f"{P['pla'][perd[0]]} {perd[0]}"
    s = next((P["pla"][q] for q in sorted(P["pla"]) if q > k and bien(P["pla"][q])), None) or next((s for s in P["aprobados"] if bien(s)), None)
    return f"{s} {k}" if s else ""

if __name__ == "__main__":
    a = sys.argv[1:]
    if a[:1] == ["planifica"]: P = planifica(int(a[a.index("--dias") + 1]) if "--dias" in a else 7); print("\n".join(f"{k}  {s}{'  ✓' if s in P['aprobados'] else ''}" for k, s in P["pla"].items()))
    elif a[:1] == ["estado"]: estado(a[1])
    elif a[:1] == ["toca"]: print(toca())
    else: sys.exit(__doc__)
