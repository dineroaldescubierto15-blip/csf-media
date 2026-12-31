#!/usr/bin/env python3
"""El reto de la última cifra (csf-167) con 15 ganchos, para Reels de prueba (31-12-2026, Pol: «fes 15 versions… amb 15 ganxos diferents, canvia només el ganxo o algunes coses mínimes»).
  python3 generator/trials_ultima.py  → generator/specs/trial-ultima-01…15.json, posts/<slug>/caption.txt, respuestas/claves.json y trials_orden.json
Desde la escena 2 es el mismo Reel: solo cambian el color del polo y tres frases con fecha fija («el quince de agosto», «hasta diciembre»), para que valgan se publiquen cuando se publiquen.
Comparar por reels_skip_rate con csf-167; con menos de ~300 reproducciones no se decide nada. Guía: docs/trial-reels.md §8."""
import copy, datetime as D, json, pathlib
from trials import POLO
R = pathlib.Path(__file__).resolve().parent.parent; S = R / "generator/specs"; ORI = "csf-167_reel-reto-ultima-cifra-1000"
base = json.loads((S / f"{ORI}.json").read_text(encoding="utf-8"))
P = lambda a, por, ev=None, en=None, **k: {"accion": a, "por": por, **({"evento": ev} if ev is not None else {}), **({"en": en} if en is not None else {}), **k}
M = lambda sub, cifra="1.000 €", tit="RETOS DE AHORRO 2027 · N.º 27", **k: dict(tipo="mes", titulo=tit, cifra=cifra, modo="ultima", sub=sub, subz=36, **k)
CAL = lambda por, ev=None, en=None, **k: P("calendario_pared", por, ev, en, datos={"mes": 1, "xifra": "ultima", **k})
BOTE = [P("abocar_pot", "el bote se vacía: los 1.000 € primero"), P("sorpresa_pot", "¿y solo con esto?")]
bote = lambda en: [BOTE[0], {**BOTE[1], "en": en}]

# ---- cuentas (2027): ninguna cifra sale de memoria
dias = [D.date(2027, 1, 1) + D.timedelta(i) for i in range(700)]; ult = [d.day % 10 for d in dias]
assert sum(ult[:365]) == 1618 and sum(d.day % 10 for d in dias[:31]) == 136 and max(ult) == 9
def dias_hasta(i, meta=1000):
    n = 0
    while meta > 0: meta -= ult[i + n]; n += 1
    return n
assert all(220 <= dias_hasta(i) <= 230 for i in range(59)) and all(sum(ult[i:i + 365]) == 1618 for i in range(59))   # 7 meses y medio y 1.618 € al año, empiece cuando empiece (hasta el 28-2)

# n: (voz, texto, planos, tarjeta, portada (título, cifra), polo, cambia (catalán), primera línea del caption)
H = {
 1: ("Son mil euros si cada día guardas solo la última cifra.", "Son 1.000 euros si cada día guardas solo la última cifra.", bote("cada"), M("cada día, solo la última cifra"), ("Cada día, una cifra", "1.000 €"), "azul",
     "ganxo: «Son 1.000 euros si cada dia guardes només l'última xifra» (gairebé l'original)", "1.000 € guardando cada día solo la última cifra del día 📅"),
 2: ("Tapa el primer número del día y guarda el que queda. Son mil euros.", "Tapa el primer número del día y guarda el que queda. Son 1.000 euros.", [CAL("se apaga el primer número y queda el último", "guarda", tacha=[13, 18, 27], gris=1), P("celebrar", "y con eso, mil euros", en="Son", evento="euros.", entorno="cocina")],
     M("tapa el primero, guarda el último"), ("Tapa el primer número", "1.000 €"), "salvia", "ganxo: «Tapa el primer número del dia i guarda el que queda» · el calendari obre", "Tapa el primer número del día y guarda el otro: 1.000 € 📅"),
 3: ("Mira qué día es hoy. El último número son los euros que guardas.", "Mira qué día es hoy. El último número son los euros que guardas.", [CAL("el día de hoy y su última cifra", "último", tacha=[17], gris=1, euros="7 €")], M("mira qué día es hoy"), ("¿Qué día es hoy?", "1.000 €"), "marino",
     "ganxo: «Mira quin dia és avui»", "Mira qué día es hoy: su última cifra es lo que ahorras. 1.000 € 📅"),
 4: ("Si nunca has llegado a ahorrar mil euros prueba con la última cifra del día.", "Si nunca has llegado a ahorrar 1.000 euros prueba con la última cifra del día.", [P("encogerse", "nunca lo he conseguido", entorno="habitacion"), CAL("prueba con esto", "cifra", en="prueba", tacha=[3, 14, 26], gris=1)],
     M("si nunca has llegado, prueba esto"), ("¿Nunca has llegado?", "1.000 €"), "crema", "ganxo: «Si mai has arribat a estalviar 1.000 euros…»", "¿Nunca has ahorrado 1.000 €? Prueba con la última cifra del día 📅"),
 5: ("¿No consigues ahorrar mil euros? Igual es que guardas demasiado de golpe.", "¿No consigues ahorrar 1.000 euros? Igual es que guardas demasiado de golpe.", [P("negar", "no hay manera", entorno="oficina"), P("hucha", "demasiado de golpe: la hucha no aguanta", "demasiado", en="Igual", datos={"n": 10, "euros": "+200 €", "txt": "¿?"})],
     M("sin guardar mucho de golpe"), ("¿No lo consigues?", "1.000 €"), "gris", "ganxo: «No aconsegueixes estalviar 1.000 euros? Potser guardes massa de cop»", "¿No consigues ahorrar 1.000 €? Igual guardas demasiado de golpe 📅"),
 6: ("Tres días al mes no guardas nada y aun así llegas a mil euros.", "3 días al mes no guardas nada y aun así llegas a 1.000 euros.", [CAL("el 10, el 20 y el 30, libres", "nada", tacha=[10, 20, 30], gris=1, euros="0 €"), P("celebrar", "y aun así llegas", en="aun", evento="1.000", entorno="cocina")],
     M("los días 10, 20 y 30, nada"), ("3 días sin guardar", "1.000 €"), "lila", "ganxo: «Tres dies al mes no guardes res i així i tot arribes a 1.000 euros»", "3 días al mes no guardas nada y aun así llegas a 1.000 € 📅"),
 7: ("Si mañana se rompe la lavadora ¿tienes mil euros guardados?", "Si mañana se rompe la lavadora ¿tienes 1.000 euros guardados?", [P("lavadora", "se rompe la lavadora", 9)], M("para cuando se rompa algo"), ("¿Y si se rompe?", "1.000 €"), "rosa",
     "ganxo: «Si demà s'espatlla la rentadora, tens 1.000 euros guardats?» · obre la rentadora", "¿Tienes 1.000 € si se rompe la lavadora? Así se juntan 📅"),
 8: ("Un colchón de mil euros cabe en el calendario de tu cocina.", "Un colchón de 1.000 euros cabe en el calendario de tu cocina.", [P("nevera", "el calendario de la cocina, con los días marcados", "calendario", datos={"mes": 1, "dias": [4, 9, 13, 18, 22, 27], "euros": "1.000 €"})], M("cabe en tu calendario"), ("Cabe en tu cocina", "1.000 €"), "verde",
     "ganxo: «Un coixí de 1.000 euros cap al calendari de la cuina» · la nevera", "Un colchón de 1.000 € cabe en el calendario de tu cocina 📅"),
 9: ("El día uno guardas un euro y el día once guardas otro. Al final son mil euros.", "El día 1 guardas 1 euro y el día 11 guardas otro. Al final son 1.000 euros.", [CAL("día 1 y día 11: un euro cada uno", "otro.", tacha=[1, 11], gris=1, euros="+1 €"), P("sorpresa_pot", "¿mil euros?", en="Al")],
     M("el 1, un euro · el 11, otro"), ("El 1 y el 11, 1 €", "1.000 €"), "azul", "ganxo: «El dia 1 guardes 1 euro i el dia 11 un altre»", "El día 1 guardas 1 €, el 11 otro… y al final son 1.000 € 📅"),
 10: ("Mándale esto a quien diga que no puede ahorrar mil euros.", "Mándale esto a quien diga que no puede ahorrar 1.000 euros.", [P("mirar_movil", "se lo envías a esa persona", "esto", entorno="cafeteria", objeto=dict(tipo="movil", titulo="PARA TI|MIRA ESTO", cifra="1.000 €"))], M("para quien dice que no puede"), ("Mándaselo", "1.000 €"), None,
     "ganxo: «Envia això a qui digui que no pot estalviar 1.000 euros» · demana compartir", "Para quien dice que no puede ahorrar: 1.000 € con el calendario 📅"),
 11: ("¿Mil seiscientos euros en un año sin que te des cuenta?", "¿1.600 euros en 1 año sin que te des cuenta?", [BOTE[0], {**BOTE[1], "en": "sin"}], M("solo la última cifra del día", "1.618 €"), ("Sin darte cuenta", "1.618 €"), "salvia",
     "ganxo: «1.600 euros en un any sense que te n'adonis?» · la xifra gran primer", "1.618 € en un año guardando solo la última cifra del día 📅"),
 12: ("Es el reto del calendario pero en versión fácil. Son mil euros.", "Es el reto del calendario pero en versión fácil. Son 1.000 euros.", [CAL("el calendario, solo con la última cifra", "fácil.", tacha=[12, 19, 25, 31], gris=1), P("abrazar_pot", "mil euros", en="Son", entorno="cocina")], M("el del calendario, en fácil"), ("Versión fácil", "1.000 €"), "marino",
     "ganxo: «És el repte del calendari en versió fàcil»", "Reto del calendario en versión fácil: 1.000 € con la última cifra 📅"),
 13: ("¿Qué día del mes te sale gratis ahorrar? El diez no guardas nada.", "¿Qué día del mes te sale gratis ahorrar? El 10 no guardas nada.", [P("pensar", "¿qué día será?", entorno="biblioteca"), CAL("el diez, cero", "nada.", en="El", tacha=[10], gris=1, euros="0 €")], M("el día 10, nada"), ("El día 10, nada", "1.000 €"), "crema",
     "ganxo: «Quin dia del mes et surt gratis estalviar?» · endevinalla", "El día 10 no guardas nada: el reto de ahorro de 1.000 € 📅"),
 14: ("Dame siete meses y medio y tienes mil euros guardados.", "Dame 7 meses y medio y tienes 1.000 euros guardados.", [P("saldo", "de cero a mil, poco a poco", "1.000", datos=dict(de=450, a=1000, base=1000))], M("en 7 meses y medio"), ("7 meses y medio", "1.000 €"), "gris",
     "ganxo: «Dona'm 7 mesos i mig i tens 1.000 euros» · el termini primer", "1.000 € en 7 meses y medio: el reto de la última cifra 📅"),
 15: ("Guardas ocho euros el día ocho y ocho euros el dieciocho. Y juntas mil euros.", "Guardas 8 euros el día 8 y 8 euros el 18. Y juntas 1.000 euros.", [CAL("el 8, el 18 y el 28: ocho euros", "18.", tacha=[8, 18, 28], gris=1, euros="8 €"), P("aplaudir", "y juntas mil", en="Y", entorno="cocina")], M("el 8, el 18 y el 28: 8 €"), ("El 8, el 18 y el 28", "1.000 €"), "lila",
     "ganxo: «Guardes 8 euros el dia 8 i 8 més el 18»", "El 8, 8 €. El 18, otros 8 €. Así se juntan 1.000 € 📅"),
}
ORDEN = [2, 6, 10, 3, 7, 11, 5, 8, 14, 4, 15, 13, 12, 9, 1]   # de más distinto del original a más parecido

CUERPO = """El día 13, 3 €. El 27, 7 €. Los días 10, 20 y 30, nada. Nunca guardas más de 9 € en un día.

Empieces el día que empieces, en unos siete meses y medio llegas a 1.000 €: tu colchón para cuando se rompa algo. En un año entero, 1.618 €. A la mitad, 809 €.

Es ahorro, no inversión: no da rentabilidad.

¿Qué cifra te toca hoy?

📩 Comenta CIFRA y te llega la plantilla gratis por mensaje privado.
Guárdalo y sigue la cuenta: un reto nuevo cada día.

#retodeahorro #ahorro2027 #fondodeemergencia #finanzaspersonales

Cálculo propio con el calendario de 2027.

Contenido informativo, no es asesoramiento financiero.
"""

def main():
    q = R / "respuestas/claves.json"; J = json.loads(q.read_text(encoding="utf-8")); K = J["reels"]; o = R / "generator/trials_orden.json"; O = json.loads(o.read_text(encoding="utf-8")); O["ultima"] = ORDEN
    for n, (voz, texto, planos, tarj, (t, c), polo, canvia, linea) in H.items():
        slug = f"trial-ultima-{n:02d}"; d = copy.deepcopy(base); sc = d["scenes"]; d.update(slug=slug, trial="csf-167", music_seed=767 + n)
        sc[0].update(voz=voz, texto=texto, planos=copy.deepcopy(planos), tarjeta=tarj)
        sc[4].update(voz="Un mes de treintaiún días suma cientotreintaiséis euros.", texto="Un mes de 31 días suma 136 euros.")
        s = sc[5]; s.update(voz="En siete meses y medio ya tienes mil euros. Se rompe la lavadora, y no pasa nada.", texto="En 7 meses y medio ya tienes 1.000 euros. Se rompe la lavadora, y no pasa nada.")
        s["planos"] = [P("sacar_moneda", "día a día, pocos euros", "medio" if n == 10 else "meses"), *s["planos"][1:]]; s["planos"][1]["en"] = "ya"
        s["tarjeta"] = dict(tipo="cifra", titulo="EN 7 MESES Y MEDIO", cifra="1.000 €", sub="empieces el día que empieces", en="1.000", sub_en="euros.")
        sc[6].update(voz="¿Y si sigues un año entero? Son mil seiscientosdieciocho euros.", texto="¿Y si sigues 1 año entero? Son 1.618 euros."); sc[6]["tarjeta"].update(titulo="EN UN AÑO")
        P0 = d["personaje"]; P0["look"] = {"color": POLO[polo]} if polo else {}; P0["bucle"] = planos[0]["accion"] == "abocar_pot"
        d["portada"].update(titulo=t, cifra=c)
        d["plan"].update(trial="Reel de prueba: csf-167 con otro gancho", cambia=canvia, gancho=texto, ganchos=[texto], experimentos=[])
        (S / f"{slug}.json").write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8"); f = R / "posts" / slug; f.mkdir(parents=True, exist_ok=True)
        (f / "caption.txt").write_text(linea + "\n\n" + CUERPO, encoding="utf-8")
        x = copy.deepcopy(K[ORI]); x.pop("boton", None); K[slug] = x; O["canvia"][slug] = canvia
    q.write_text(json.dumps(J, ensure_ascii=False, indent=1), encoding="utf-8"); o.write_text(json.dumps(O, ensure_ascii=False, indent=1), encoding="utf-8")

if __name__ == "__main__": main()
