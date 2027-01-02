#!/usr/bin/env python3
"""Visitas y clics de la web de enlaces y de las plantillas (2-1-2027, petición de Pol). Guía: docs/clics.md
  NICHO_DIR=<temporal> python3 tools/clics.py leer        (en clics.yml) baja los totales de D1 → nicho.json, que se cifra como stats/clics.*.enc
  python3 tools/clics.py ver <nicho.json> [días]          tabla para el análisis diario: visitas, cuántas la usan y clics"""
import collections, datetime, json, os, pathlib, sys

def leer():
    import desplegar_progreso as P
    db = next(x for x in P.api("GET", f"/d1/database?name={P.N}") if x["name"] == P.N); r = P.api("POST", f"/d1/database/{db['uuid']}/query", {"sql": "SELECT dia,id,n FROM clics ORDER BY dia,id"})
    F = r[0]["results"]; o = pathlib.Path(os.environ["NICHO_DIR"]); o.mkdir(parents=True, exist_ok=True); (o / "nicho.json").write_text(json.dumps({"leido": datetime.datetime.now(datetime.timezone.utc).isoformat(), "clics": F})); print("filas:", len(F))

def ver(f, dias=7):
    D = json.loads(pathlib.Path(f).read_text()); desde = (datetime.date.today() - datetime.timedelta(days=dias)).isoformat(); T = collections.Counter()
    for x in D["clics"]:
        if x["dia"] >= desde: T[x["id"]] += x["n"]
    pag = sorted({k.split(".", 1)[1] for k in T if k[:2] == "v."}, key=lambda p: -T["v." + p]); print("página | abierta | la usan | %")
    for p in pag: print(p, "|", T["v." + p], "|", T["u." + p], "|", f"{100 * T['u.' + p] / T['v.' + p]:.0f} %")
    print("\nclics"); [print(k[2:], "|", n) for k, n in T.most_common() if k[:2] == "c."]
    for v in "ab":
        n = T[f"v.index-{v}"]; c = sum(m for k, m in T.items() if k.startswith(f"c.index-{v}.") and k.split(".")[2] in ("trade", "myinvestor")); print(f"\nOrden {v} ({'cuentas primero' if v == 'a' else 'retos primero'}): {n} visitas, {c} clics en cuentas" + (f" = {100 * c / n:.1f} %" if n else ""), end="")
    print()

if __name__ == "__main__":
    if sys.argv[1:2] == ["leer"]: leer()
    elif sys.argv[1:2] == ["ver"]: ver(sys.argv[2], int(sys.argv[3]) if len(sys.argv) > 3 else 7)
    else: sys.exit(__doc__)
