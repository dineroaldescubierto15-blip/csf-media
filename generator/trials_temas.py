#!/usr/bin/env python3
"""Temas nuevos para los Reels de prueba (29-12-2026, Pol: que en un mismo día no se repita tipo). Dos familias con dos ganchos cada una:
  pareja → 5.000 € en 50 lunes, 50 € cada uno · lista → 4 retos para elegir (finde, lunes a viernes, calendario y fecha)
  python3 generator/trials_temas.py  → specs, posts/<slug>/caption.txt, respuestas/claves.json y trials_orden.json. Por qué estos dos: docs/trial-reels.md §6."""
import copy, json, pathlib
R = pathlib.Path(__file__).resolve().parent.parent; S = R / "generator/specs"; WEB = "https://dineroaldescubierto15-blip.github.io/csf-media/plantillas/"
P = lambda a, por, **k: {"accion": a, "por": por, **k}
E = lambda voz, texto, planos, tarjeta: dict(voz=voz, texto=texto, html="<div></div>", planos=planos, tarjeta=tarjeta)
C = lambda tit, c, sub, **k: dict(tipo="cifra", titulo=tit, cifra=c, sub=sub, **k)
GO = dict(en=-.5, sub_en=-.4)
TAB = lambda **k: dict(titol="50 LUNES", n=50, cols=10, doble=1, **k)
Q = lambda por, ev=None, **k: P("cuatro_retos", por, **({"evento": ev} if ev else {}), datos=k)

PAREJA = {
 1: dict(canvia="ganxo: «Son 5.000 euros en pareja. Solo con 50 casillas» · el tauler que s’omple", tipo="resultado primero", sitio=("cocina", "restaurante"),
         esc=E("Son cinco mil euros en pareja solo con cincuenta casillas.", "Son 5.000 euros en pareja solo con 50 casillas.", [P("tablero", "el tablero de los dos, llenándose", evento=2.2, datos=TAB(todas=1))], C("RETO EN PAREJA 2027", "5.000 €", "solo con 50 casillas", **GO)),
         portada=("En pareja", "5.000 €"), linea="Reto de ahorro en pareja: 5.000 € en 2027 con solo 50 casillas 💛"),
 2: dict(canvia="ganxo: «Tu pareja y tú podéis tener 5.000 euros antes de Navidad» · el pot dels dos", tipo="resultado con fecha", sitio=("salon", "cafeteria"),
         esc=E("Tu pareja y tú podéis tener cinco mil euros antes de Navidad.", "Tu pareja y tú podéis tener 5.000 euros antes de Navidad.", [P("abrazar_pot", "el bote de los dos, lleno", evento="5.000", entorno="salon"), P("tablero", "así: una casilla cada lunes", en="antes", evento="Navidad", datos=TAB(todas=1))], C("TU PAREJA Y TÚ", "5.000 €", "antes de Navidad", **GO)),
         portada=("Antes de Navidad", "5.000 €"), linea="Ahorrar en pareja: 5.000 € antes de Navidad si empezáis este enero 🎄"),
 # 29-12-2026 (tarea diaria): pareja y lista solo tenían 2 vídeos y el planning se quedaba sin ellos el 30-12; tres ganchos más de cada una.
 3: dict(canvia="ganxo: «Son 5.000 euros para vuestro viaje solo con 50 lunes» · el pot del viatge a l’aeroport", tipo="resultado con meta", sitio=("aeropuerto", "cafeteria"),
         esc=E("Son cinco mil euros para vuestro viaje solo con cincuenta lunes.", "Son 5.000 euros para vuestro viaje solo con 50 lunes.", [P("abrazar_pot", "el bote del viaje, lleno", evento="5.000", entorno="aeropuerto"), P("tablero", "así: una casilla cada lunes", en="solo", evento="lunes.", datos=TAB(todas=1))], C("VUESTRO VIAJE", "5.000 €", "solo con 50 lunes", **GO)),
         portada=("Vuestro viaje", "5.000 €"), linea="Ahorrar en pareja para un viaje: 5.000 € con solo 50 lunes ✈️"),
 4: dict(canvia="ganxo: «50 euros cada uno parece poco y en un año son 5.000 euros» · contrast poc/molt", tipo="contraste de dos datos", sitio=("habitacion", "supermercado"),
         esc=E("Cincuenta euros cada uno parece poco y en un año son cinco mil euros.", "50 euros cada uno parece poco y en un año son 5.000 euros.", [P("tablero", "una casilla parece poco; cincuenta, no", evento=2.4, datos=TAB(todas=1))], C("50 € CADA UNO", "5.000 €", "en un año, entre los dos", **GO)),
         portada=("50 € cada uno", "5.000 €"), linea="Ahorro en pareja: 50 € cada uno parece poco y en un año son 5.000 € 💛"),
 5: dict(canvia="ganxo: «¿Quién de los dos aguanta 50 lunes? Son 5.000 euros» · pregunta que assenyala la parella", tipo="pregunta que señala", sitio=("gimnasio", "salon"),
         esc=E("¿Quién de los dos aguanta cincuenta lunes? Son cinco mil euros.", "¿Quién de los dos aguanta 50 lunes? Son 5.000 euros.", [P("tablero", "cincuenta lunes, dos fichas por casilla", evento="5.000", datos=TAB(todas=1))], C("¿QUIÉN AGUANTA MÁS?", "5.000 €", "50 lunes en pareja", **GO)),
         portada=("¿Quién aguanta?", "5.000 €"), linea="Reto en pareja: ¿quién de los dos aguanta 50 lunes? Son 5.000 € 💪"),
}
def cuerpo_pareja(a, b):
    return [
     E("Es el reto de los lunes y al final tenéis el tablero gratis.", "Es el reto de los lunes y al final tenéis el tablero gratis.",
       [P("tablero", "un lunes, una casilla", evento="lunes", datos=TAB(tacha=[1, 2, 3])), P("saludar", "quedaos, hay regalo", en="final", entorno=a)], dict(tipo="regalo", titulo="TABLERO GRATIS", palabra="LUNES", en="final", palabra_en="gratis.")),
     E("Cada lunes los dos guardáis cincuenta euros y pintáis una casilla.", "Cada lunes los dos guardáis 50 euros y pintáis una casilla.",
       [P("tablero", "cincuenta de cada uno en la misma casilla", evento="50", datos=TAB(ya=[1, 2, 3], tacha=[4], euros="50 € + 50 €"))], dict(tipo="marcador", titulo="CADA LUNES", nombres=["Tú", "Tu pareja"], lineas=[["0 €", "0 €", "lunes"], ["50 €", "50 €", "50"]])),
     E("A mitad de año ya tenéis dos mil seiscientos euros.", "A mitad de año ya tenéis 2.600 euros.",
       [P("tablero", "medio tablero pintado en junio", evento="2.600", datos=TAB(todas=1, fins=26, euros="2.600 €"))], C("A FINALES DE JUNIO", "2.600 €", "26 lunes, entre los dos", en="2.600", sub_en="euros.")),
     E("¿Es mucho? Con veinticinco euros cada uno son dos mil quinientos.", "¿Es mucho? Con 25 euros cada uno son 2.500.",
       [P("encogerse", "si aprieta, a la mitad", entorno=b), P("dos_botes", "entero o a la mitad", en="25", evento="2.500.", datos=dict(a=["50 € cada uno", "5.000 €"], b=["25 € cada uno", "2.500 €"]))], dict(tipo="compara", titulo="A VUESTRO RITMO", a=["50 € cada uno", "5.000 €"], b=["25 € cada uno", "2.500 €"], en="Es", b_en="2.500.")),
     E("Y el trece de diciembre llegáis a los cinco mil euros.", "Y el 13 de diciembre llegáis a los 5.000 euros.",
       [P("celebrar", "el último lunes: tablero completo", evento="5.000", entorno=a)], C("LUNES 13 DE DICIEMBRE", "5.000 €", "2.500 € cada uno", en="13", sub_en="5.000")),
     E("Comenta lunes y te llega gratis. ¿Quién se va a olvidar primero?", "Comenta «LUNES» y te llega gratis. ¿Quién se va a olvidar primero?",
       [P("tablero", "el tablero vacío: os toca", evento="olvidar", datos=TAB())], dict(tipo="regalo", titulo="TABLERO GRATIS", palabra="LUNES", palabra_en="Comenta")),
    ]
CAP_PAREJA = """Cada lunes guardáis 50 € cada uno y pintáis una casilla: 100 € entre los dos. Con 50 lunes son 5.000 €, 2.500 € por cabeza.

Si empezáis el 4 de enero, a finales de junio lleváis 2.600 € y el 13 de diciembre pintáis la última.

¿50 € es mucho? Con 25 € cada uno son 2.500 €. ¿Un lunes no podéis? La casilla os espera. Es ahorro, no inversión: no da rentabilidad.

📩 Comenta LUNES y te llega el tablero gratis por mensaje privado.

Etiqueta a tu pareja: ¿quién se va a olvidar primero? 👇

#retodeahorro #ahorroenpareja #ahorro2027 #finanzaspersonales

Cálculo propio: 50 lunes × (50 € + 50 €) = 5.000 €; de enero a junio de 2027 hay 26 lunes.
Contenido informativo, no es asesoramiento financiero.
"""

LISTA = {
 1: dict(canvia="ganxo: «4 retos de ahorro y uno llega a más de 8.000 euros. ¿Con cuál te quedas?» · les quatre fitxes", tipo="lista para elegir",
         esc=E("Cuatro retos de ahorro y uno llega a más de ocho mil euros. ¿Con cuál te quedas?", "4 retos de ahorro y uno llega a más de 8.000 euros. ¿Con cuál te quedas?", [Q("las cuatro fichas: hay que elegir", 1.0)], C("¿CON CUÁL TE QUEDAS?", "4 retos", "la plantilla, gratis al final", **GO)),
         portada=("¿Con cuál te quedas?", "4 retos"), linea="4 retos de ahorro para 2027: ¿con cuál te quedas? 📌"),
 2: dict(canvia="ganxo: «Uno de estos retos te da más de 1.600 euros y otro más de 8.000» · les xifres primer", tipo="contraste de cifras",
         esc=E("Uno de estos retos te da mil seiscientos euros y otro más de ocho mil. ¿Cuál harías tú?", "Uno de estos retos te da 1.600 euros y otro más de 8.000. ¿Cuál harías tú?", [Q("uno de los cuatro da poco", 1.0, foco=0), Q("y otro, cinco veces más", "8.000.", foco=3)], dict(tipo="compara", titulo="4 RETOS PARA 2027", a=["El más suave", "1.661 €"], b=["El más duro", "8.120 €"], en=-.5, b_en="otro")),
         portada=("De 1.661 € a 8.120 €", "4 retos"), linea="De 1.661 € a 8.120 €: 4 retos de ahorro para 2027, del más suave al más duro 📈"),
 3: dict(canvia="ganxo: «Son 8.120 euros solo con la fecha y hay 3 retos más fáciles» · el més dur primer", tipo="resultado primero",
         esc=E("Son ocho mil cientoveinte euros solo con la fecha y hay tres retos más fáciles.", "Son 8.120 euros solo con la fecha y hay 3 retos más fáciles.", [Q("la más dura primero", 1.0, foco=3), Q("y tres más suaves", "fáciles.", todas=1)], C("SOLO CON LA FECHA", "8.120 €", "y 3 retos más fáciles", **GO)),
         portada=("Y 3 más fáciles", "8.120 €"), linea="8.120 € solo con la fecha: 4 retos de ahorro para 2027 y 3 son más fáciles 📅"),
 4: dict(canvia="ganxo: «Con la misma regla puedes juntar 1.600 euros o más de 8.000 euros» · una regla, quatre xifres", tipo="contraste de dos datos",
         esc=E("Con la misma regla puedes juntar mil seiscientos euros o más de ocho mil euros.", "Con la misma regla puedes juntar 1.600 euros o más de 8.000 euros.", [Q("la misma regla, cuatro cifras", 1.0, foco=0), Q("de la más suave a la más dura", "8.000", foco=3)], dict(tipo="compara", titulo="LA MISMA REGLA", a=["Solo el finde", "1.661 €"], b=["Cada día + mes", "8.120 €"], en=-.5, b_en="8.000")),
         portada=("La misma regla", "4 retos"), linea="4 retos de ahorro con la misma regla: de 1.661 € a 8.120 € en 2027 📌"),
 5: dict(canvia="ganxo: «Elige uno de estos 4 retos y tendrás al menos 1.600 euros» · tria i guanya", tipo="elección con resultado",
         esc=E("Elige uno de estos cuatro retos y tendrás al menos mil seiscientos euros.", "Elige uno de estos 4 retos y tendrás al menos 1.600 euros.", [Q("las cuatro fichas: elige una", 1.0, todas=1)], C("ELIGE UNO", "4 retos", "desde 1.661 € hasta 8.120 €", **GO)),
         portada=("Elige uno", "4 retos"), linea="Elige tu reto de ahorro para 2027: 4 opciones, de 1.661 € a 8.120 € 🎯"),
}
CUERPO_LISTA = [
     E("En el del finde guardas el número del día solo sábado y domingo. Son mil seiscientossesentaiún euros.", "En el del finde guardas el número del día solo sábado y domingo. Son 1.661 euros.",
       [Q("los fines de semana del mes, uno a uno", "1.661", foco=0)], C("1 · FINDE", "1.661 €", "solo sábados y domingos", en="1.661", sub_en="sábado")),
     E("El de lunes a viernes es al revés y el finde descansas. Son cuatro mil setentaisiete euros.", "El de lunes a viernes es al revés y el finde descansas. Son 4.077 euros.",
       [Q("de lunes a viernes; el finde, libre", "4.077", foco=1, vistos=1)], C("2 · LUNES A VIERNES", "4.077 €", "el finde descansas", en="4.077", sub_en="descansas.")),
     E("En el del calendario no paras ningún día. Son cinco mil setecientostreintaiocho euros.", "En el del calendario no paras ningún día. Son 5.738 euros.",
       [Q("el mes entero", "5.738", foco=2, vistos=2)], C("3 · CALENDARIO", "5.738 €", "el número del día, cada día", en="5.738", sub_en="día.")),
     E("Y el más duro es el de la fecha porque sumas el día y el mes. Son ocho mil cientoveinte euros.", "Y el más duro es el de la fecha porque sumas el día y el mes. Son 8.120 euros.",
       [Q("quince de marzo: quince más tres", "8.120", foco=3, vistos=3)], C("4 · FECHA", "8.120 €", "15 de marzo: 15 + 3 = 18 €", en="8.120", sub_en="sumas")),
     E("Todos se pueden hacer a la mitad.", "Todos se pueden hacer a la mitad.",
       [P("dos_botes", "entero o a la mitad", evento="mitad.", datos=dict(a=["Entero", "5.738 €"], b=["A la mitad", "2.869 €"]))], dict(tipo="compara", titulo="¿MUCHO? A LA MITAD", a=["Calendario", "5.738 €"], b=["A la mitad", "2.869 €"], en="Todos", b_en="mitad.")),
     E("Comenta el nombre del tuyo y te llega su plantilla gratis.", "Comenta el nombre del tuyo y te llega su plantilla gratis.",
       [Q("elige: las cuatro a la vista", "plantilla", todas=1)], dict(tipo="regalo", titulo="PLANTILLA GRATIS", frase="Comenta el tuyo", palabra="EL TUYO", palabra_en="Comenta")),
]
CAP_LISTA = """1. FINDE: sábados y domingos guardas el número del día. 1.661 €.
2. LUNES: lo mismo, pero de lunes a viernes. 4.077 €.
3. CALENDARIO: el número del día, todos los días. 5.738 €.
4. FECHA: sumas el día y el mes (15 de marzo, 18 €). 8.120 €.

¿Mucho? Los cuatro se pueden hacer a la mitad. Elige el que puedas acabar, no el que más suma. Es ahorro, no inversión: no da rentabilidad.

📩 Comenta FINDE, LUNES, CALENDARIO o FECHA y te llega gratis su plantilla por mensaje privado.

¿Con cuál te quedas? 👇

#retodeahorro #ahorro2027 #ahorrardinero #finanzaspersonales

Cálculo propio con el calendario de 2027.
Contenido informativo, no es asesoramiento financiero.
"""

def main():
    q = R / "respuestas/claves.json"; J = json.loads(q.read_text(encoding="utf-8")); K = J["reels"]; o = R / "generator/trials_orden.json"; O = json.loads(o.read_text(encoding="utf-8")); sl = lambda k: next(s for s in K if s.startswith(k))
    for fam, G in (("pareja", PAREJA), ("lista", LISTA)):
        for n, g in G.items():
            slug = f"trial-{fam}-{n:02d}"; t, c = g["portada"]; par = fam == "pareja"
            d = {"slug": slug, "trial": "nuevo", "voice": "csf", "music_seed": (560 if par else 580) + n,
                 "portada": dict(kicker="RETO EN PAREJA" if par else "RETOS DE AHORRO 2027", tema="claro" if par else "oro", titulo=t, cifra=c, icono="heart" if par else "list-checks", pose="complice" if par else "sorpresa"),
                 "personaje": {"bucle": False, "lleva": "nada", "bote": "JUNTOS" if par else "2027", "entorno": g["sitio"][0] if par else "cafeteria",
                               "analisis": {"idea": "Cada lunes, 50 € cada uno y una casilla pintada: 50 lunes, 5.000 € entre los dos." if par else "Cuatro retos con la misma idea (el número del día), de menos a más; quien mira elige uno y recibe su plantilla.",
                                            "entornos": "El tablero de los dos a pantalla completa; el personaje, para el regalo, la duda y la meta." if par else "Las cuatro fichas a pantalla completa; sin personaje: manda la comparación.",
                                            "nuevo": "nada, porque «tablero» ya admite dos fichas por casilla" if par else "Plano nuevo «cuatro_retos» (cuatro fichas con su mes y su cifra)"}},
                 "plan": {"trial": "Reel de prueba: tema nuevo, 2 ganchos", "cambia": g["canvia"], "gancho": g["esc"]["texto"], "ganxo_tipus": g["tipo"], "bucle": "la cifra se promete en la portada y se paga en diciembre" if par else "las cifras se destapan una a una y la mayor es la última", "visual": "tablero de pareja" if par else "cuatro fichas"},
                 "scenes": [copy.deepcopy(g["esc"]), *copy.deepcopy(cuerpo_pareja(*g["sitio"]) if par else CUERPO_LISTA)]}
            (S / f"{slug}.json").write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8"); f = R / "posts" / slug; f.mkdir(parents=True, exist_ok=True); (f / "caption.txt").write_text(g["linea"] + "\n\n" + (CAP_PAREJA if par else CAP_LISTA), encoding="utf-8")
            K[slug] = {"palabra": "LUNES", "regalo": "el tablero de los 50 lunes en pareja", "todos": True, "web": WEB + "casillas.html?v=lunes50", "web_desc": "Cada lunes pintáis una casilla: suma sola y guarda vuestro progreso"} if par else \
                      {"palabra": "FINDE", "regalo": "las plantillas de los 4 retos", "todos": True, "web": "https://dineroaldescubierto15-blip.github.io/csf-media/", "web_desc": "Elige la tuya: finde, lunes a viernes, calendario o fecha",
                       "opciones": {"FINDE": sl("csf-104"), "LUNES": sl("csf-118"), "CALENDARIO": sl("csf-94"), "FECHA": sl("csf-107")}}
            O["canvia"][slug] = g["canvia"]
        O[fam] = sorted(G)
    q.write_text(json.dumps(J, ensure_ascii=False, indent=1), encoding="utf-8"); o.write_text(json.dumps(O, ensure_ascii=False, indent=1), encoding="utf-8")

if __name__ == "__main__": main()
