#!/usr/bin/env python3
"""Versiones de los Reels de más de 5.000 reproducciones que cambian SOLO el punto donde se va la gente (1-1-2027, petición de Pol).
  python3 generator/trials_corba.py  → generator/specs/trial-*.json, posts/<slug>/caption.txt, respuestas/claves.json y trials_orden.json
Cada versión cambia una cosa y el resto es el original, para que la comparación diga algo. Guía y resultados: docs/trial-reels.md §10."""
import copy, json, pathlib, re, shutil
R = pathlib.Path(__file__).resolve().parent.parent; S = R / "generator/specs"; L = lambda s: json.loads((S / f"{s}.json").read_text(encoding="utf-8"))
C165, C118 = "csf-165_reel-reto-cinco-1230", "csf-118_reel-reto-laborables-4077"
C152, C208 = "csf-152_reel-reto-domingos-libres-4897", "csf-208_reel-12-retos-un-ano-999"
AVISO = "AL FINAL, LA PLANTILLA GRATIS"

def quita(sc, i):
    """Quita la escena i; en las escenas de interfaz renumera TL(n)."""
    del sc[i]
    for e in sc[i:]: e["html"] = re.sub(r"TL\((\d+)\)", lambda m: f"TL({int(m[1]) - 1})", e["html"])

def cinco(tram):
    d = L("trial-cinco-09"); sc = d["scenes"]; sc[0].update(voz=L("trial-cinco-08")["scenes"][0]["voz"], texto=L("trial-cinco-08")["scenes"][0]["texto"])
    if tram == "inici":                                   # s 3-8: sin paseo ni tarjeta de plantilla; la regla entra detrás de la cifra
        quita(sc, 1); sc[2]["tarjeta"]["titulo"] = AVISO
    else:                                                 # s 23-33: la mitad y la palabra, en una sola escena
        quita(sc, 5); z = sc[5]; z.update(voz="Comenta calendario y te llega gratis la plantilla entera o a la mitad.", texto="Comenta CALENDARIO y te llega gratis la plantilla entera o a la mitad.")
        z["tarjeta"] = {"tipo": "regalo", "palabra": "CALENDARIO", "palabra_en": "Comenta", "titulo": "ENTERA O A LA MITAD"}
    return d
def ultima():
    d = L("trial-ultima-01"); o = L("csf-167_reel-reto-ultima-cifra-1000"); d["scenes"][0] = o["scenes"][0]; d["portada"] = o["portada"]; d["personaje"]["look"] = {}; d["personaje"]["bucle"] = True
    quita(d["scenes"], 1); d["scenes"][1]["tarjeta"]["sub"] = "al final, la plantilla gratis"; return d
def calendario():
    d = L("trial-calendario-07"); d["scenes"][0].update(voz="Son casi seis mil euros. Solo mirando el calendario.", texto="Son casi 6.000 euros. Solo mirando el calendario.")
    h = d["scenes"][1]["html"]; n = h.replace(' data-in="0" data-a="pop" data-sfx="pop"', "", 1).replace(' data-in="0.3" data-a="up"', "", 1); assert n != h; d["scenes"][1]["html"] = n; return d   # el título, ya puesto en el corte: antes quedaba la pantalla vacía en el s 3,7
def laborables():
    d = L(C118); sc = d["scenes"]; sc[0].update(voz="Son cuatro mil setentaisiete euros. Solo de lunes a viernes.", texto="Son 4.077 euros. Solo de lunes a viernes.")
    quita(sc, 1); assert "EN EUROS, A LA HUCHA" in sc[1]["html"]; sc[1]["html"] = sc[1]["html"].replace("EN EUROS, A LA HUCHA", AVISO)
    for a, b in (('data-in="0.2" data-a="up"', 'data-in="0" data-a="up"'), ('data-in="0.8" data-a="pop"', 'data-in="0.1" data-a="pop"'), ('data-in="1.2" data-a="pop"', 'data-in="0.15" data-a="pop"')):   # la regla, a la vista desde el corte: justo ahí se va la gente
        assert a in sc[1]["html"], a; sc[1]["html"] = sc[1]["html"].replace(a, b)
    d["portada"] = {"kicker": "RETOS DE AHORRO 2027 · N.º 17", "titulo": "De lunes a viernes", "cifra": "4.077 €", "icono": "briefcase", "pose": "senala", "tema": "oro"}; return d
def lista():
    d = L("trial-lista-01"); e = d["scenes"][0]; e.update(voz="Son cuatro retos. ¿Con cuál te quedas?", texto="Son 4 retos. ¿Con cuál te quedas?"); e["tarjeta"]["sub"] = "uno llega a más de 8.000 €"; e["planos"][0]["evento"] = 0.6; return d

def domingos():
    d = L(C152); sc = d["scenes"]; quita(sc, 1); sc[0]["voz"] = sc[0]["voz"].replace("ochocientos noventaisiete", "ochocientosnoventaisiete"); sc[1]["tarjeta"]["sub"] = AVISO.lower(); d.setdefault("portada", {"kicker": "RETOS DE AHORRO 2027 · N.º 25", "titulo": "Domingos libres", "cifra": "4.897 €", "icono": "calendar-off", "pose": "alegria", "tema": "oro"}); return d
def doce():
    d = L(C208); sc = d["scenes"]; quita(sc, 1); sc[0].update(voz="Son novecientosnoventainueve euros. Con un reto cada mes.", texto="Son 999 euros. Con 1 reto cada mes."); sc[0]["tarjeta"]["sub"] = "uno por mes · calendario gratis al final"; return d
def calendario2():
    d = L("trial-calendario-07"); sc = d["scenes"]; quita(sc, 1); h = sc[1]["html"]; n = h.replace('data-in="0.9" data-a="up"', 'data-in="0" data-a="up"', 1); assert n != h; sc[1]["html"] = n   # el calendario, a la vista desde el corte
    return d
def laborables2():
    d = laborables(); quita(d["scenes"], 4); return d     # además, fuera «¿y si le sumas el finde?», que va detrás del total

# slug: (spec, original, clave de respuestas, caption de, qué cambia (catalán))
V = {
 "trial-cinco-11": (lambda: cinco("inici"), C165, "trial-cinco-09", "trial-cinco-09", "punt de fuga dels segons 3-8: fora el passeig i la targeta de la plantilla; la regla entra just després de la xifra"),
 "trial-cinco-12": (lambda: cinco("final"), C165, "trial-cinco-09", "trial-cinco-09", "punt de fuga del segon 23 al final: «a la meitat» i la paraula, en una sola escena curta"),
 "trial-ultima-16": (ultima, "csf-167", "trial-ultima-01", "trial-ultima-01", "punt de fuga dels segons 3-8: fora el passeig; de la xifra a la regla sense pausa"),
 "trial-calendario-23": (calendario, "csf-94", "trial-calendario-07", "trial-calendario-07", "els 3 primers segons: «Són gairebé 6.000 euros» en lloc de la xifra llarga"),
 "trial-laborables-01": (laborables, "csf-118", C118, C118, "punt de fuga dels segons 3-8: fora l'escena del títol; la regla entra just després de la xifra"),
 "trial-lista-06": (lista, "trial-lista-01", "trial-lista-01", "trial-lista-01", "els 3 primers segons: «Són 4 reptes. Amb quin et quedes?», la pregunta arriba abans"),
 # segunda tanda, con las ocho curvas delante (1-1-2027)
 "trial-domingos-01": (domingos, "csf-152", C152, C152, "punt de fuga dels segons 5-10: fora el passeig i la promesa; la regla entra just després de la xifra"),
 "trial-doce-01": (doce, "csf-208", C208, C208, "els 13 primers segons: inici més curt i fora la presentació; els mesos comencen al segon 4"),
 "trial-calendario-24": (calendario2, "csf-94", "trial-calendario-07", "trial-calendario-07", "punt de fuga dels segons 4-9: fora l'escena del títol; el calendari entra just després de la xifra"),
 "trial-laborables-02": (laborables2, "csf-118", C118, C118, "fora l'escena del títol i el tros del cap de setmana que venia després del total"),
}
def main():
    q = R / "respuestas/claves.json"; J = json.loads(q.read_text(encoding="utf-8")); K = J["reels"]; o = R / "generator/trials_orden.json"; O = json.loads(o.read_text(encoding="utf-8"))
    for i, (slug, (f, ori, clave, cap, canvia)) in enumerate(V.items()):
        d = f(); g = d["scenes"][0]["texto"]; d.update(slug=slug, trial=ori, music_seed=900 + i)
        d["plan"].update(trial="Reel de prueba: mismo Reel, otro punto de fuga", cambia=canvia, gancho=g, ganchos=[g], experimentos=[])
        (S / f"{slug}.json").write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")
        p = R / "posts" / slug; p.mkdir(parents=True, exist_ok=True); (p / "caption.txt").write_text(json.loads((R / "posts" / cap / "post.json").read_text(encoding="utf-8"))["caption"].strip() + "\n", encoding="utf-8")
        if (a := R / "posts" / {"csf-118": C118}.get(ori, clave) / "assets").is_dir(): shutil.copytree(a, p / "assets", dirs_exist_ok=True)
        x = copy.deepcopy(K[clave]); x.pop("boton", None); K[slug] = x; O["canvia"][slug] = canvia
        t, n = slug[6:].rsplit("-", 1); O[t] = [int(n)] + [k for k in O.get(t, []) if k != int(n)] if slug != "trial-cinco-12" else [11, 12] + [k for k in O[t] if k not in (11, 12)]
    q.write_text(json.dumps(J, ensure_ascii=False, indent=1), encoding="utf-8"); o.write_text(json.dumps(O, ensure_ascii=False, indent=1), encoding="utf-8")
if __name__ == "__main__": main()
