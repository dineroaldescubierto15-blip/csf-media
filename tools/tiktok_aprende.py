#!/usr/bin/env python3
"""Qué funciona en nuestro TikTok y qué toca publicar (30-12-2026, Pol: «3 al dia… ves estudiant què funciona i què no i ves adaptant»; docs/tiktok.md §Adaptación).
  python3 tools/tiktok_aprende.py <tiktok descifrado>/nicho.json [--ordena]
Compara, por grupos y con ≥ 40 h de vida: propio o copia de Instagram, tema, duración y cierre. Cifra que manda: visualizaciones a su edad ÷ mediana de los 10 anteriores; después, compartidos y guardados por 1.000.
Con --ordena reordena tiktok/cola.json: primero los temas que ganan, sin repetir tema seguido. Solo reordena lo que ya está en la cola: los vídeos nuevos se añaden a mano tras revisarlos.
Imprime grupos con n; con menos de 5 por grupo es una pista, no una conclusión. Los datos por vídeo no se guardan en el repo (es público)."""
import datetime as D, json, pathlib, re, statistics as S, sys
R = pathlib.Path(__file__).resolve().parent.parent; Q = R / "tiktok/cola.json"
TEMAS = {"pareja": r"pareja|a medias", "reglas": r"reglas|truco|arreglos", "sueldo y sobres": r"sueldo|sobres|horas de", "reto numerado": r"reto|semanas|calendario|casillas", "piso": r"piso|alquiler|hipoteca", "rico o pobre": r"parece rico|rico", "precio y compras": r"cuesta|19,99|9,99|compras?\b"}
tema = lambda t: next((k for k, r in TEMAS.items() if re.search(r, t, re.I)), "otros")
plano = lambda t: re.sub(r"\W+", "", (t or "").lower())[:45]

def filas(f):
    prop = {plano(p.read_text(encoding="utf-8")): p.parent.name for g in ("curt-*", "yt-*") for p in R.glob(f"posts/{g}/tiktok.txt")}; ahora = D.datetime.now(D.timezone.utc); L = []
    for v in json.loads(pathlib.Path(f).read_text(encoding="utf-8"))["videos"]:
        x = v["fecha"]; x = D.datetime.fromtimestamp(x, D.timezone.utc) if isinstance(x, (int, float)) else D.datetime.fromisoformat(str(x).replace("Z", "+00:00")); x = x if x.tzinfo else x.replace(tzinfo=D.timezone.utc)
        c = v.get("caption") or ""; L.append({**v, "t": x, "h": (ahora - x).total_seconds() / 3600, "slug": prop.get(plano(c)), "tema": tema(c.split("\n")[0]), "vistas": v.get("vistas") or 0})
    L.sort(key=lambda v: v["t"])
    for i, v in enumerate(L):
        a = [w["vistas"] for w in L[max(0, i - 10):i] if w["h"] >= 40]; v["x"] = v["vistas"] / S.median(a) if len(a) >= 4 and S.median(a) else None
    return L

def grupos(L, clave):
    G = {}
    for v in L:
        if v["h"] >= 40: G.setdefault(clave(v), []).append(v)
    out = []
    for k, g in G.items():
        k1000 = lambda c: round(S.median(1000 * (v.get(c) or 0) / v["vistas"] for v in g if v["vistas"]), 1) if any(v["vistas"] for v in g) else 0; xs = [v["x"] for v in g if v["x"]]
        out.append((k, len(g), int(S.median(v["vistas"] for v in g)), round(S.median(xs), 2) if xs else None, k1000("compartidos"), k1000("guardados"), k1000("comentarios"), k1000("likes")))
    return sorted(out, key=lambda r: -(r[3] or 0))

def main():
    L = filas(sys.argv[1]); print(f"{len(L)} vídeos · {sum(v['h'] >= 40 for v in L)} con ≥ 40 h · propios: {sum(bool(v['slug']) for v in L)}")
    for n, k in (("Origen", lambda v: "éxito de Instagram" if (v["slug"] or "").startswith("yt-") else "propio" if v["slug"] else "copia de Instagram"), ("Tema", lambda v: v["tema"]), ("Duración", lambda v: "≥ 45 s" if (v.get("dur") or 0) >= 45 else "30-45 s" if (v.get("dur") or 0) >= 30 else "< 30 s"), ("Semana", lambda v: v["t"].strftime("%G-S%V"))):
        print(f"\n## {n}\ngrupo | n | mediana | × lo normal | comp/1000 | guard/1000 | coment/1000 | likes/1000"); [print(" | ".join(str(c) for c in r) + ("" if r[1] >= 5 else "  (pocos)")) for r in grupos(L, k)]
    if "--ordena" in sys.argv:
        J = json.loads(Q.read_text(encoding="utf-8")); hechos = json.loads((R / "tiktok/publicados.json").read_text(encoding="utf-8"))["publicados"]; pend = [s for s in J["cola"] if s not in hechos]
        T = {s: tema((R / "posts" / s / "tiktok.txt").read_text(encoding="utf-8").split("\n")[0]) for s in pend}; fza = {r[0]: r[3] or 1 for r in grupos([v for v in L if v["slug"]], lambda v: v["tema"]) if r[1] >= 2}
        out, ult = [], None
        while pend:
            c = [s for s in pend if T[s] != ult] or pend; s = max(c, key=lambda s: (fza.get(T[s], 1), -pend.index(s))); out.append(s); pend.remove(s); ult = T[s]
        J["cola"] = out; Q.write_text(json.dumps(J, ensure_ascii=False, indent=1) + "\n", encoding="utf-8"); print("\nCola:", " → ".join(out))

if __name__ == "__main__":
    if len(sys.argv) < 2: sys.exit(__doc__)
    main()
