#!/usr/bin/env python3
"""Versiones casi iguales de un Reel que ya funciona, para Reels de prueba (28-12-2026, petición de Pol). Guía: docs/trial-reels.md §2
  python3 generator/trials.py      → escribe generator/specs/trial-cinco-01…10.json y trial-calendario-01…10.json, sus captions en posts/<slug>/caption.txt y respuestas/claves.json
Regla: misma estructura, mismas cifras y mismo orden. Cambian 2-4 detalles: color, una ilustración, un gesto y, en algunas, UNA frase."""
import copy, json, pathlib, re
R = pathlib.Path(__file__).resolve().parent.parent; S = R / "generator/specs"
base5 = json.loads((S / "csf-165_reel-reto-cinco-1230.json").read_text(encoding="utf-8")); base94 = json.loads((S / "csf-94_reel-reto-calendario-5738.json").read_text(encoding="utf-8"))
P = lambda a, por, **k: {"accion": a, "por": por, **k}
POLO = {"azul": dict(shirt="#dbe7f3", shirtS="#b3c8dd", shirtL="#4c6480"), "salvia": dict(shirt="#dfe9dc", shirtS="#b9cbb5", shirtL="#54694f"), "crema": dict(shirt="#f6ecd6", shirtS="#dccba6", shirtL="#7b6a45"), "rosa": dict(shirt="#f3e0dc", shirtS="#d9b9b2", shirtL="#7c5650"),
        "gris": dict(shirt="#e3e6e9", shirtS="#bcc3ca", shirtL="#4f5962"), "lila": dict(shirt="#e7e2f1", shirtS="#c4bbd8", shirtL="#5c5375"), "marino": dict(shirt="#3f5877", shirtS="#2d4360", shirtL="#16263a"), "verde": dict(shirt="#4f7a66", shirtS="#3a5f4e", shirtL="#1d372b")}
DIAS = [5, 10, 15, 20, 25, 30]


def cinco():
    b = copy.deepcopy(base5); b.pop("portada", None); sc = b["scenes"]
    for i in (1, 6): sc[i]["tarjeta"]["palabra"] = "CALENDARIO"      # nunca un número (29-12-2026, docs/respuestas.md)
    sc[6]["texto"] = "Comenta «CALENDARIO» y te llega la plantilla gratis."; sc[6]["voz"] = "Comenta calendario y te llega la plantilla gratis."
    def v(n, dif, polo=None, tarjeta=None, fons=None, seed=0, **c):
        d = copy.deepcopy(b); d["slug"] = f"trial-cinco-{n:02d}"; d["trial"] = "csf-165"; d["music_seed"] = 165 + seed; look = {}
        if polo: look["color"] = POLO[polo]
        if tarjeta: look["tarjeta"] = tarjeta
        if fons: look["fons"] = fons
        d["personaje"]["look"] = look; d["personaje"].update(c.pop("pers", {}))
        for i, f in c.items(): f(d["scenes"][int(i[1:])])
        d["plan"] = {"trial": "Reel de prueba: versión casi igual de csf-165", "cambia": dif, "gancho": d["scenes"][0]["voz"]}
        d["portada"] = base5["portada"]; return d, dif
    def pon(i, *pl): return lambda s: s["planos"].__setitem__(slice(i, i + 1), list(pl))
    def frase(voz, texto, *f): return lambda s: (s.update(voz=voz, texto=texto), [x(s) for x in f])
    def calle(c): return lambda s: s["planos"][0].update(calle=c)
    return [
     v(1, "polo azul claro · la nevera con el calendario en lugar del móvil", "azul", s2=pon(0, P("nevera", "los seis días, rodeados en el calendario de la nevera", evento="acaban", datos={"dias": DIAS}))),
     v(2, "polo verde salvia · notas adhesivas con los seis días · parque", "salvia", seed=1, s1=calle("parque"), s2=pon(0, P("notas", "un día, una nota", evento="acaban", datos={"dias": DIAS}))),
     v(3, "tarjeta azul noche · hucha de cerdito el día 5", None, "#10202e", seed=2, s3=lambda s: s["planos"].__setitem__(slice(0, 2), [P("hucha", "el día cinco, cinco monedas a la hucha", en="El", evento="euros", datos={"n": 5, "euros": "+5 €", "txt": "5"})])),
     v(4, "polo crema · en la habitación · la agenda suma el mes", "crema", seed=3, pers={"entorno": "habitacion"}, s4=pon(0, P("agenda", "apunta los seis días y suma el mes", evento="105", datos={"dias": DIAS, "euros": "105 €"}))),
     v(5, "luz más cálida · los montones de monedas suman el mes · ciudad", None, None, "sepia(.16) saturate(1.08)", seed=4, s1=calle("ciudad"), s4=pon(0, P("pilas", "seis montones, uno por día", evento="105", datos={"dias": DIAS, "euros": "105 €"}))),
     v(6, "polo gris · el bote entero y el bote a la mitad", "gris", seed=5, s5=pon(1, P("dos_botes", "entero o a la mitad", en="Hazlo", evento="615", datos={"a": ["Entero", "1.230 €"], "b": ["A la mitad", "615 €"]}))),
     v(7, "polo lila · se encoge de hombros · una frase: «Se llama el reto del cinco»", "lila", seed=6, s1=frase("Se llama el reto del cinco. Al final, la plantilla gratis para hacerlo.", "Se llama el reto del cinco. Al final, la plantilla gratis para hacerlo."), s5=pon(0, P("encogerse", "¿te parece mucho?"))),
     v(8, "polo azul marino · una frase: «Son 1.230 euros»", "marino", seed=7, s0=frase("Son mil doscientos treinta euros. Solo seis días al mes.", "Son 1.230 euros. Solo 6 días al mes."), s2=pon(0, P("mirar_objeto", "la hoja con los seis días", evento="acaban", objeto={"tipo": "papel", "titulo": "6 DÍAS", "cifra": "5 y 0"}))),
     v(9, "polo rosa palo · habitación · una frase al final: «Escribe 5»", "rosa", seed=8, pers={"entorno": "habitacion"}, s6=frase("Escribe cinco y te llega la plantilla gratis.", "Escribe «5» y te llega la plantilla gratis.", lambda s: s["tarjeta"].update(palabra_en="Escribe")), s4=pon(1, P("calendario_pared", "doce meses como este", en="12", evento="2027", datos={"mes": 1, "marca": DIAS, "gris": 1}))),
     v(10, "polo verde · luz más fresca · una frase: «¿Es mucho?»", "verde", None, "saturate(.86) brightness(1.03)", seed=9, s5=frase("¿Es mucho? Hazlo a la mitad y son seiscientos quince.", "¿Es mucho? Hazlo a la mitad y son 615."), s3=lambda s: s["planos"].__setitem__(slice(2, 4), [P("hucha", "el día treinta, a la hucha", en="día#2", evento="euros#2", datos={"n": 8, "euros": "+30 €", "txt": "30", "color": "#f0c9a0", "sombra": "#dba876"})])),
    ]


def calendario():
    def v(n, dif, seed=0, sub=(), css="", **c):
        d = copy.deepcopy(base94); d["slug"] = f"trial-calendario-{n:02d}"; d["trial"] = "csf-94"; d["music_seed"] = 94 + seed; sc = d["scenes"]
        for i, a, z in sub:
            assert a in sc[i]["html"], (n, i, a); sc[i]["html"] = sc[i]["html"].replace(a, z)
        for i, f in c.items(): f(sc[int(i[1:])])
        if css: sc[0]["html"] = f"<style>{css}</style>" + sc[0]["html"]
        d["plan"] = {**base94["plan"], "trial": "Reel de prueba: versión casi igual de csf-94", "cambia": dif}; d["portada"] = dict(kicker="RETOS DE AHORRO 2027 · N.º 9", titulo="Solo el calendario", cifra="5.738 €", icono="calendar-days", pose="complice", tema="oro"); return d, dif
    fondo = lambda c, g="rgba(244,197,66,.22)": f".scene:has(.fondo.claro){{background:radial-gradient(ellipse 900px 700px at 50% 30%,{g},transparent 70%),{c}!important}}.fondo.claro{{background:{c}!important}}"
    dias = lambda *q: [(0, f'background:#F4C542;color:#0A0A0A">{x}<', f'background:#1E1E1C;color:#CFCFCA">{x}<') for x in (1, 13, 31)] + [(0, f'background:#1E1E1C;color:#CFCFCA">{x}<', f'background:#F4C542;color:#0A0A0A">{x}<') for x in q]
    ic = lambda n: (1, "lucide:calendar-days", f"lucide:{n}")
    def frase(voz, texto): return lambda s: s.update(voz=voz, texto=texto)
    return [
     v(1, "fondo más cálido · icono nuevo del calendario", 0, [ic("calendar-check"), (0, "calendario_2027.app", "mi_calendario.app")], fondo("#ECE5D8")),
     v(2, "fondo gris azulado · otros días marcados en la portada", 1, [*dias(7, 14, 21), ic("calendar-range")], fondo("#E1E7EA")),
     v(3, "icono y entradas distintas · etiqueta «UNA REGLA»", 2, [ic("calendar-heart"), (2, "LA REGLA: EL NÚMERO DEL DÍA", "UNA REGLA: EL NÚMERO DEL DÍA"), (2, 'data-in="0.9" data-a="up"', 'data-in="0.9" data-a="zoom"')]),
     v(4, "fondo verde muy claro · barras de los meses con remate redondo", 3, [(4, "border-radius:10px;background:linear-gradient(180deg,#F4C542,#C99A1E)", "border-radius:22px;background:linear-gradient(180deg,#FFD968,#D9A623)")], fondo("#E3E9E0")),
     v(5, "otros días marcados · ventana «hucha_2027» · etiqueta del mes distinta", 4, [*dias(5, 15, 25), (4, "ahorro_2027", "hucha_2027"), (3, "UN MES DE 31 DÍAS", "ENERO, POR EJEMPLO")]),
     v(6, "fondo cálido · una frase: «Se llama el reto del calendario»", 5, [ic("calendar-plus")], fondo("#EFE8DC"), s1=frase("Se llama el reto del calendario. Al final, la plantilla gratis para hacerlo.", "Se llama el reto del calendario. Al final, la plantilla gratis para hacerlo.")),
     v(7, "una frase: «¿Es mucho?» · etiqueta «MITAD DE DINERO, MISMO HÁBITO»", 6, [(5, "¿Mucho?", "¿Es mucho?"), (5, "EL MISMO RETO, LA MITAD DE ESFUERZO", "MITAD DE DINERO, MISMO HÁBITO")], s5=frase("¿Es mucho? Hazlo a la mitad: dos mil ochocientos sesenta y nueve.", "¿Es mucho? Hazlo a la mitad: 2.869.")),
     v(8, "fondo lila muy claro · una frase al final: «Escribe calendario»", 7, [(6, "COMENTA «CALENDARIO»", "ESCRIBE «CALENDARIO»")], fondo("#E8E4EC"), s6=frase("Escribe calendario y te llega la plantilla gratis.", "Escribe CALENDARIO y te llega la plantilla gratis.")),
     v(9, "otros días marcados · una frase: «Cada día guardas su número»", 8, [*dias(10, 20, 30), (2, "enero 2027", "la_regla")], s2=frase("La regla: cada día guardas su número. Día uno, un euro. Día trece, trece euros.", "La regla: cada día guardas su número. Día 1, 1 euro. Día 13, 13 euros.")),
     v(10, "fondo rosado muy claro · icono y ventana distintos", 9, [ic("calendar-clock"), (0, "calendario_2027.app", "reto_2027.app"), (3, "calculadora", "la_cuenta")], fondo("#EEE4E0")),
    ]


CAP5 = ["Reto de ahorro 2027: guarda solo 6 días al mes y junta 1.230 €.", "1.230 € en 2027 guardando 6 días al mes: el reto de ahorro del cinco.", "Ahorrar 1.230 € en 2027 con solo 6 días al mes: reto del 5.", "Reto del 5: ahorra 1.230 € en 2027 y olvídate el resto del mes.", "¿Ahorrar todos los días? No: 6 al mes y son 1.230 € en 2027.",
        "Reto de ahorro fácil para 2027: 6 días al mes, 1.230 €.", "Solo los días que acaban en 5 o en 0: 1.230 € ahorrados en 2027.", "El reto de ahorro de los 6 días: 1.230 € en 2027.", "6 alarmas al mes y 1.230 € ahorrados en 2027: el reto del 5.", "Cómo ahorrar 1.230 € en 2027 guardando 6 días al mes."]
CAP94 = ["Reto de ahorro 2027: mira el calendario y junta 5.738 €.", "5.738 € en 2027 guardando el número del día: el reto del calendario.", "Ahorrar con el calendario: 5.738 € en 2027, día a día.", "El reto del calendario: guarda el número del día y suma 5.738 €.", "¿Qué día es hoy? Eso es lo que guardas: 5.738 € en 2027.",
         "Reto de ahorro con una regla de una frase: 5.738 € en 2027.", "El día 1, 1 €. El 31, 31 €. En todo 2027, 5.738 €.", "Cómo ahorrar 5.738 € en 2027 solo con el calendario.", "Tu calendario de 2027 vale 5.738 €: el reto de ahorro.", "Calendario de ahorro 2027: 5.738 € guardando el número del día."]


def main():
    q = R / "respuestas/claves.json"; J = json.loads(q.read_text(encoding="utf-8")); K = J["reels"]; o5 = next(k for k in K if k.startswith("csf-165")); o94 = next(k for k in K if k.startswith("csf-94"))
    for lista, caps, orig in ((cinco(), CAP5, o5), (calendario(), CAP94, o94)):
        cuerpo = json.loads((R / "posts" / orig / "post.json").read_text(encoding="utf-8"))["caption"].split("\n\n", 1)[1]
        cuerpo = cuerpo.replace("Comenta CINCO y", "Comenta CALENDARIO y").replace("Guárdalo para empezar el 1 de enero y sigue", "Guárdalo y sigue")
        for (d, dif), cap in zip(lista, caps):
            (S / f"{d['slug']}.json").write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8"); c = R / "posts" / d["slug"]; c.mkdir(parents=True, exist_ok=True)
            (c / "caption.txt").write_text(cap + "\n\n" + cuerpo + "\n", encoding="utf-8")
            x = {**K[orig]}; x.pop("boton", None); x["todos"] = True
            if orig == o5: x["palabra"] = "CALENDARIO"; x["alias"] = sorted({*x.get("alias", []), "CINCO", "5"})
            K[d["slug"]] = x; print(d["slug"], "·", dif)
    q.write_text(json.dumps(J, ensure_ascii=False, indent=1), encoding="utf-8")


if __name__ == "__main__": main()
