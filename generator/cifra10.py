#!/usr/bin/env python3
"""Diez Reels para el perfil con la misma tipología que csf-167 (31-12-2026, Pol: «10 versions utilitzant la mateixa tipologia de reel però adaptant-ho d'altres maneres»). Prueba E23.
  python3 generator/cifra10.py [slug…]  → specs, captions, respuestas/claves.json y panel/recomanacions.json. Las cifras se comprueban aquí.
Lo que se conserva del original: «Son X euros + una regla de una frase», el tablero en pantalla desde el fotograma 0, nunca más de N euros al día, una sorpresa («¿y el día…?»), la suma de un mes, un hito y el total. Lo que cambia es la regla."""
import datetime as D, json, pathlib, re, sys
R = pathlib.Path(__file__).resolve().parent.parent; sys.path.insert(0, str(R / "generator"))
from trials_nous import P, E, C, V, G, GO, WEB
Y = [D.date(2027, 1, 1) + D.timedelta(i) for i in range(365)]; tot = lambda f, m=None: sum(f(d) for d in Y if m is None or d.month == m)
prim, ult, alta = (lambda d: int(str(d.day)[0])), (lambda d: d.day % 10), (lambda d: max(map(int, str(d.day)))); par = lambda d: d.day * (d.day % 2 == 0); lab = lambda d: d.day % 10 * (d.weekday() < 5); cinc = lambda d: d.day * (d.day % 10 == 5)
def hasta(f, meta): return [next(n for n in range(1, 700) if sum(f(D.date(2027, 1, 1) + D.timedelta(i + k)) for k in range(n)) >= meta) for i in (0, 10, 20, 31)]
assert (tot(prim), tot(prim, 1), sum(range(1, 10)), 81 - 45) == (952, 81, 45, 36) and tot(par) == 2850 and tot(par, 1) == 240 and all(120 <= n <= 140 for n in hasta(par, 1000)) and len([d for d in Y if d.month == 1 and d.day % 2]) == 16
assert tot(ult) * 2 == 3236 and tot(ult, 1) * 2 == 272 and all(224 <= n <= 230 for n in hasta(ult, 1000)) and tot(alta) == 1713 and tot(alta, 1) == 145 and all(210 <= n <= 217 for n in hasta(alta, 1000))
assert tot(lab) == 1167 and all(305 <= n <= 320 for n in hasta(lab, 1000)) and len([d for d in Y if d.weekday() < 5]) == 261 and tot(cinc) == 540 and tot(cinc, 1) == 45 and tot(ult) == 1618 and round(1618 * 4.1 / 1000, 1) == 6.6
assert 5 * 52 * 4.5 == 1170 and 4 * 52 * 4.5 == 936 and sum(range(1, 29)) == 406 and sum(range(1, 15)) == 105 and sum(range(15, 29)) == 301 and sum(range(22, 29)) == 175
CAL = lambda por, ev=None, en=None, **k: P("calendario_pared", por, ev, en, datos=dict(mes=1, **k)); X = lambda q, por, ev=None, en=None, **k: CAL(por, ev, en, xifra=q, gris=1, **k)
M = lambda n, c, modo, sub, **k: dict(tipo="mes", titulo=f"RETOS DE AHORRO 2027 · N.º {n}", cifra=c, modo=modo, sub=sub, subz=36, **k)
U = lambda tit, *l, **k: dict(tipo="ultima", titulo=tit, lineas=[list(x) for x in l], **k)
FIN = "\n\nEs ahorro, no inversión: no da rentabilidad.\nContenido informativo, no es asesoramiento financiero.\n"
CV = "calendario-versiones.html?v="

T = {
"csf-210_reel-reto-primera-cifra-952": dict(n=66, t="La primera cifra", c="952 €", ic="calendar-1", pose="sorpresa", pal="CIFRA", bote="2027", ent="lavanderia", idea="Cada día guardas la primera cifra del día: el 13, 1 €; el 27, 2 €. Pasado el día 9, nunca más de 3 €.",
 reg=dict(reto="Reto de la primera cifra", web=CV + "primera"), rec=dict(g="calendari", per="La germana de l'última xifra: a partir del dia 10 només costa 1, 2 o 3 euros."), e=[
  E("Son novecientoscincuentaidós euros guardando solo la primera cifra del día.", "Son 952 euros guardando solo la primera cifra del día.", [X("primera", "se apaga la segunda cifra y queda la primera", "primera", tacha=[13, 18, 27]), P("celebrar", "y salen novecientos cincuenta y dos", en="primera", entorno="lavanderia")], M(66, "952 €", "primera", "solo la primera cifra del día")),
  E("Es el reto de la primera cifra y al final tienes la plantilla gratis.", None, [X("primera", "del diez al treinta y uno: uno, dos o tres", "cifra", hasta=31, desde=10), P("susurrar", "hay regalo al final", en="final", entorno="lavanderia")], G("PLANTILLA GRATIS", "CIFRA", "gratis.", en="final")),
  E("Miras qué día es y guardas el primer número. El trece es un euro y el veintisiete son dos.", "Miras qué día es y guardas el primer número. El 13 es 1 euro y el 27 son 2.", [P("mirar_movil", "¿qué día es hoy?", "día", entorno="cafeteria", objeto=dict(tipo="movil", titulo="HOY ES|DÍA", cifra="13")), P("hucha", "día 27, dos monedas", "2.", en="27", datos=dict(n=2, euros="2 €", txt="27"))], U("GUARDAS LA PRIMERA CIFRA", ("13", "1 €"), ("27", "2 €", "27"), qual="primera")),
  E("¿Dónde está la trampa? En los nueve primeros días que son los más caros.", "¿Dónde está la trampa? En los 9 primeros días que son los más caros.", [P("pensar", "¿dónde está la trampa?", "trampa?", entorno="biblioteca"), CAL("del uno al nueve, el número entero", "caros.", en="9", hasta=9, gris=1, euros="45 €")], C("DEL 1 AL 9", "45 €", "justo cuando has cobrado", en="9", sub_en="caros.")),
  E("Son cuarentaicinco euros recién cobrado y solo treintaiséis para el resto del mes.", "Son 45 euros recién cobrado y solo 36 para el resto del mes.", [P("torres", "el principio y el resto del mes", "36", datos=dict(titulo="UN MES DE 31 DÍAS", a=["Del 1 al 9", "45 €", 45], b=["Del 10 al 31", "36 €", 36]))], V("UN MES DE 31 DÍAS", ["Del 1 al 9", "45 €"], ["Del 10 al 31", "36 €"], en="45", b_en="36")),
  E("Desde el día diez nunca pasas de tres euros. A final de mes casi no lo notas.", "Desde el día 10 nunca pasas de 3 euros. A final de mes casi no lo notas.", [P("hucha", "tres, lo máximo", "3", datos=dict(n=3, euros="3 €", txt="31")), P("encogerse", "ni se nota", en="casi", entorno="supermercado")], C("DESDE EL DÍA 10", "3 €", "como mucho", en="3", sub_en="notas.")),
  E("Y si lo haces todo el año son novecientoscincuentaidós euros.", "Y si lo haces todo el año son 952 euros.", [P("saldo", "de enero a diciembre", "952", datos=dict(de=81, a=952, base=952))], C("EN UN AÑO", "952 €", "81 € los meses de 31 días", en="952", sub_en="euros.")),
  E("Comenta cifra y te llega gratis. ¿Qué cifra te toca hoy?", "Comenta «CIFRA» y te llega gratis. ¿Qué cifra te toca hoy?", [X("primera", "el mes por estrenar", "cifra"), P("senalar_abajo", "dilo en los comentarios", en="Qué", entorno="biblioteca")], G("PLANTILLA GRATIS", "CIFRA", "Comenta"))],
 cap="""Reto de ahorro de la primera cifra: 952 € en un año 🔢

El día 13, 1 €. El 27, 2 €. Del 1 al 9, el número entero.

Los nueve primeros días son 45 €, recién cobrado. El resto del mes, solo 36 €. Por eso a final de mes casi no se nota.

📩 Comenta CIFRA y te llega la plantilla gratis por mensaje privado.

¿Qué cifra te toca hoy? 👇

#retodeahorro #ahorro2027 #ahorrardinero #finanzaspersonales

Cálculo propio con el calendario de 2027."""),

"csf-211_reel-reto-dias-pares-2850": dict(n=67, t="Solo los días pares", c="2.850 €", ic="calendar-check-2", pose="complice", pal="CALENDARIO", bote="2027", ent="cafeteria", idea="Solo los días pares, el número del día: el 2, 2 €; el 28, 28 €. Los impares, libres.",
 reg=dict(reto="Reto de los días pares", web=CV + "pares"), rec=dict(g="calendari", per="El calendari amb un dia de descans entremig: xifra alta i regla d'una frase."), e=[
  E("Son dos mil ochocientoscincuenta euros guardando un día sí y otro no.", "Son 2.850 euros guardando un día sí y otro no.", [CAL("uno sí, uno no", "sí", tacha=[2, 4, 6, 8, 10, 12, 14, 16], gris=1), P("celebrar", "y salen casi tres mil", en="otro", entorno="cafeteria")], M(67, "2.850 €", "pares", "solo los días pares")),
  E("Es el reto de los días pares y al final tienes la plantilla gratis.", "Es el reto de los días pares y al final tienes la plantilla gratis.", [P("carta", "la regla, escrita a mano", "pares", datos=dict(titulo="LA REGLA", lineas=["Los días pares", "guardo", "su número"], sello="Y YA ESTÁ")), P("saludar", "quédate, hay regalo", en="final", entorno="cafeteria")], G("PLANTILLA GRATIS", "CALENDARIO", "gratis.", en="final")),
  E("Los días pares guardas su número. El dos son dos euros y el veintiocho son bastantes más.", "Los días pares guardas su número. El 2 son 2 euros y el 28 son bastantes más.", [P("hucha", "día 2, dos monedas", "2#2", datos=dict(n=2, euros="2 €", txt="2")), P("hucha", "día 28, la hucha llena", "28", en="28", datos=dict(n=9, euros="28 €", txt="28", color="#f0c9a0", sombra="#dba876"))], V("LA REGLA", ["Día 2", "2 €"], ["Día 28", "28 €"], en="2#2", b_en="28")),
  E("¿Y los impares? Nada. Descansas dieciséis días de enero.", "¿Y los impares? Nada. Descansas 16 días de enero.", [P("encogerse", "hoy no toca", "Nada.", entorno="habitacion"), CAL("los impares, libres", "16", en="Descansas", marca=[1, 3, 5, 7, 9, 11, 13, 15, 17, 19, 21, 23, 25, 27, 29, 31], gris=1, euros="0 €")], C("LOS DÍAS IMPARES", "0 €", "16 días libres en enero", en="Nada.", sub_en="enero.")),
  E("Un mes normal son doscientoscuarenta euros. A los cuatro meses y medio ya pasas de mil euros.", "Un mes normal son 240 euros. A los 4 meses y medio ya pasas de 1.000 euros.", [P("agenda", "un mes apuntado", "240", datos=dict(titulo="UN MES", dias=[4, 8, 12, 16, 20, 24, 28], euros="240 €")), P("aplaudir", "los primeros mil", en="4", entorno="gimnasio")], V("LO QUE SUMA", ["Un mes", "240 €"], ["4 meses y medio", "+1.000 €"], en="240", b_en="1.000")),
  E("¿Es mucho para ti? A la mitad son mil cuatrocientosveinticinco euros.", "¿Es mucho para ti? A la mitad son 1.425 euros.", [P("dos_botes", "entero o a la mitad", "1.425", datos=dict(a=["Entero", "2.850 €"], b=["A la mitad", "1.425 €"]))], V("A TU RITMO", ["Entero", "2.850 €"], ["A la mitad", "1.425 €"], en="Es", b_en="1.425")),
  E("¿Y si alguien hace los impares? Ya tenéis el calendario entero.", None, [P("mirar_movil", "se lo envía a alguien", "alguien", entorno="salon", objeto=dict(tipo="movil", titulo="TÚ LOS|IMPARES", cifra="¿VALE?"))], V("ENTRE DOS", ["Tú", "Pares"], ["Tu pareja", "Impares"], en="alguien", b_en="impares?")),
  E("Comenta calendario y te llega gratis. ¿Hoy te toca guardar o descansar?", "Comenta «CALENDARIO» y te llega gratis. ¿Hoy te toca guardar o descansar?", [CAL("¿hoy toca?", "gratis.", gris=1, marca=[2, 4, 6, 8, 10, 12, 14, 16, 18, 20, 22, 24, 26, 28, 30]), P("senalar_abajo", "cuéntalo abajo", en="Hoy", entorno="habitacion")], G("PLANTILLA GRATIS", "CALENDARIO", "Comenta"))],
 cap="""Reto de ahorro de los días pares: 2.850 € en 2027 guardando un día sí y otro no 📅

El día 2, 2 €. El 14, 14 €. El 28, 28 €. Los impares, nada.

Un mes normal son 240 €. En cuatro meses y medio pasas de 1.000 €. ¿Es mucho? A la mitad, 1.425 €.

📩 Comenta CALENDARIO y te llega la plantilla gratis por mensaje privado.

¿Hoy te toca guardar o descansar? 👇

#retodeahorro #ahorro2027 #calendariodeahorro #finanzaspersonales

Cálculo propio con el calendario de 2027."""),

"csf-212_reel-reto-cuenta-acaba-en-cero-1170": dict(n=68, t="Que acabe en cero", c="1.170 €", ic="landmark", pose="complice", pal="CIFRA", bote="2027", ent="banco", idea="Cada noche miras el saldo y apartas la última cifra: 847 € → 7 €. La cuenta acaba siempre en cero.",
 reg=dict(reto="Reto de la cuenta en cero", web="contador.html?v=saldo"), rec=dict(g="accio", per="L'última xifra, però del saldo del banc: serveix qualsevol dia de l'any."), e=[
  E("Mira tu cuenta esta noche y guarda solo la última cifra.", "Mira tu cuenta esta noche y guarda solo la última cifra.", [P("saldo_movil", "847 euros: sobran siete", "última", datos=dict(v=847))], U("SALDO DE HOY: 847 €", ("47", "7 €"), sub="la última cifra, al bote", et="SALDO")),
  E("Es el reto de la cuenta en cero y al final tienes el contador gratis.", "Es el reto de la cuenta en 0 y al final tienes el contador gratis.", [P("mirar_movil", "el saldo acaba en cero", "0", entorno="banco", objeto=dict(tipo="movil", titulo="TU SALDO|ACABA EN", cifra="0"))], G("CONTADOR GRATIS", "CIFRA", "gratis.", en="final")),
  E("Si tienes ochocientoscuarentaisiete apartas siete euros. Si tienes quinientostreintaidós apartas dos.", "Si tienes 847 apartas 7 euros. Si tienes 532 apartas 2.", [P("hucha", "siete monedas", "7", datos=dict(n=7, euros="7 €", txt="847")), P("hucha", "dos monedas", "2.", en="532", datos=dict(n=2, euros="2 €", txt="532", color="#bfd3c1", sombra="#9db8a1"))], U("GUARDAS LA ÚLTIMA CIFRA", ("47", "7 €"), ("32", "2 €", "532"), et="SALDO")),
  E("¿Y si ya acaba en cero? Ese día no guardas nada.", "¿Y si ya acaba en 0? Ese día no guardas nada.", [P("pensar", "¿y si ya acaba en cero?", "0?", entorno="cocina"), P("encogerse", "nada que hacer", "nada.", en="Ese", entorno="cocina")], U("¿Y SI ACABA EN CERO?", ("50", "¿?"), ("50", "0 €", "Ese"), et="SALDO")),
  E("Nunca son más de nueve euros y no te cambia la vida.", "Nunca son más de 9 euros y no te cambia la vida.", [P("hucha", "lo máximo de una noche", "9", datos=dict(n=8, euros="9 €", txt="849"))], C("LO MÁXIMO EN UNA NOCHE", "9 €", "de media, 4,50 €", en="9", sub_en="vida.")),
  E("Cinco noches por semana son unos mil cientosetenta euros al año.", "5 noches por semana son unos 1.170 euros al año.", [P("calendario_pared", "cinco noches por semana", "semana", datos=dict(mes=1, tacha=[4, 5, 6, 7, 8], gris=1)), P("abrazar_pot", "mil ciento setenta de media", en="1.170", entorno="salon")], C("EN UN AÑO, DE MEDIA", "1.170 €", "4,50 € × 260 noches", en="1.170", sub_en="año.")),
  E("Se tarda diez segundos. Una transferencia a otra cuenta y a dormir.", "Se tarda 10 segundos. Una transferencia a otra cuenta y a dormir.", [P("mirar_movil", "la transferencia, y a dormir", "transferencia", entorno="habitacion", objeto=dict(tipo="movil", titulo="TRASPASO|HECHO", cifra="7 €"))], C("CADA NOCHE", "10 segundos", "a otra cuenta", en="10", sub_en="dormir.")),
  E("Comenta cifra y te llega gratis. ¿En qué número acaba hoy tu cuenta?", "Comenta «CIFRA» y te llega gratis. ¿En qué número acaba hoy tu cuenta?", [P("senalar_abajo", "dilo abajo", entorno="oficina"), P("saldo_movil", "¿en qué acaba la tuya?", "número", en="En", datos=dict(v="¿?", txt="TU SALDO"))], G("CONTADOR GRATIS", "CIFRA", "Comenta"))],
 cap="""Reto de ahorro: esta noche guarda la última cifra de tu cuenta 🏦

¿Tienes 847 €? Apartas 7 € a otra cuenta. ¿532 €? Apartas 2 €. ¿Acaba en 0? Hoy, nada.

Nunca son más de 9 €. Si tu saldo se mueve cinco días por semana, de media son unos 1.170 € al año (4,50 € × 260 noches). Lo tuyo depende de tus movimientos.

📩 Comenta CIFRA y te llega el contador gratis por mensaje privado.

¿En qué número acaba hoy tu cuenta? 👇 (solo el último número)

#retodeahorro #ahorrardinero #ahorro2027 #finanzaspersonales

Cálculo propio: la media de las cifras del 0 al 9 es 4,5."""),

"csf-213_reel-reto-ultima-cifra-pareja-3236": dict(n=69, t="La última cifra, entre dos", c="3.236 €", ic="users", pose="complice", pal="CIFRA", bote="JUNTOS", ent="piso_vacio", tema="claro", idea="Los dos guardáis cada día la última cifra del día: nunca más de 9 € cada uno y 3.236 € entre los dos en un año.",
 reg=dict(reto="Reto de la última cifra en pareja", web=CV + "ultima2"), rec=dict(g="parella", per="La regla que ha petat, en parella: demana enviar-ho a l'altre."), e=[
  E("Entre los dos son tres mil doscientostreintaiséis euros con la última cifra del día.", "Entre los 2 son 3.236 euros con la última cifra del día.", [X("ultima", "la última cifra, por dos", "última", tacha=[4, 13, 27]), P("abrazar_pot", "el bote de los dos", en="última", entorno="piso_vacio")], M(69, "3.236 €", "ultima", "los dos, la última cifra del día")),
  E("Es el reto de la cifra en pareja y al final tenéis el tablero gratis.", "Es el reto de la cifra en pareja y al final tenéis el tablero gratis.", [P("torres", "lo mismo cada uno", "pareja", datos=dict(titulo="LO MÁXIMO EN UN DÍA", a=["Tú", "9 €", 9], b=["Tu pareja", "9 €", 9])), P("susurrar", "hay tablero", en="final", entorno="piso_vacio")], G("TABLERO GRATIS", "CIFRA", "gratis.", en="final")),
  E("Miráis qué día es. El trece ponéis tres euros cada uno y el veintisiete ponéis siete.", "Miráis qué día es. El 13 ponéis 3 euros cada uno y el 27 ponéis 7.", [P("dos_botes", "tres y tres", "3", datos=dict(a=["Tú", "3 €"], b=["Tu pareja", "3 €"])), P("hucha", "siete y siete, a la misma hucha", "7.", en="27", datos=dict(n=9, euros="7 + 7 €", txt="27"))], U("CADA UNO, LA ÚLTIMA CIFRA", ("13", "3 €"), ("27", "7 €", "27"))),
  E("¿Y si uno se olvida? Ese día paga los dos.", "¿Y si uno se olvida? Ese día paga los 2.", [P("xat", "te toca a ti", "olvida?", datos=dict(nom="Mi amor 💛", m=[["ell", "¿Has puesto los 7 € de hoy?"], ["jo", "Ups… 😅"], ["ell", "¡Pues pones los dos!"]]))], C("¿UNO SE OLVIDA?", "Paga los dos", "la norma del juego", en="olvida?", sub_en="2.")),
  E("En un mes juntáis doscientossetentaidós euros casi sin hablar del tema.", "En un mes juntáis 272 euros casi sin hablar del tema.", [CAL("un mes entero de los dos", "272", xifra="ultima", hasta=31, euros="272 €")], C("UN MES DE 31 DÍAS", "272 €", "136 € cada uno", en="272", sub_en="tema.")),
  E("A los siete meses y medio ya son dos mil euros. Un viaje sin tocar la cuenta.", "A los 7 meses y medio ya son 2.000 euros. Un viaje sin tocar la cuenta.", [P("bote_playa", "el viaje de los dos", "viaje", datos=dict(cartel="2.000 €", bote="VIAJE"))], C("EN 7 MESES Y MEDIO", "2.000 €", "entre los dos", en="2.000", sub_en="cuenta.")),
  E("Y al año son mil seiscientosdieciocho euros cada uno.", "Y al año son 1.618 euros cada uno.", [P("dos_botes", "los dos botes llenos", "1.618", datos=dict(a=["Tú", "1.618 €"], b=["Tu pareja", "1.618 €"]))], V("EN UN AÑO", ["Tú", "1.618 €"], ["Tu pareja", "1.618 €"], en="1.618", b_en="uno.")),
  E("Comenta cifra y te llega gratis. ¿Quién de los dos se olvidaría antes?", "Comenta «CIFRA» y te llega gratis. ¿Quién de los 2 se olvidaría antes?", [P("senalar_abajo", "dilo abajo", entorno="cocina"), P("balanza", "¿tú o tu pareja?", "olvidaría", en="Quién", entorno="cocina", a=["Tú", "¿?"], b=["Tu pareja", "¿?"])], G("TABLERO GRATIS", "CIFRA", "Comenta"))],
 cap="""Reto de ahorro en pareja: 3.236 € en un año con la última cifra del día 💛

El 13, 3 € cada uno. El 27, 7 € cada uno. Los días 10, 20 y 30, nada. Nunca más de 9 € por persona.

Un mes de 31 días son 272 € entre los dos. En siete meses y medio, 2.000 €. En un año, 1.618 € cada uno.

La norma: si uno se olvida, ese día paga los dos.

📩 Comenta CIFRA y te llega el tablero gratis por mensaje privado.

Envíaselo a tu pareja. ¿Quién se olvidaría antes? 👇

#ahorroenpareja #retodeahorro #ahorro2027 #finanzaspersonales

Cálculo propio con el calendario de 2027."""),

"csf-214_reel-reto-cifra-mas-alta-1713": dict(n=70, t="La cifra más alta", c="1.713 €", ic="arrow-up-1-0", pose="sorpresa", pal="CIFRA", bote="VIAJE", ent="aeropuerto", idea="Cada día guardas la cifra más alta del día: el 13, 3 €; el 27, 7 €; el 20, 2 €. Mil euros en siete meses.",
 reg=dict(reto="Reto de la cifra más alta", web=CV + "alta"), rec=dict(g="calendari", millor=["2027-01-04", "2027-01-20"], per="Mil euros en set mesos: si comença al gener, arriba a les vacances."), e=[
  E("Son mil euros para el verano mirando la cifra más alta del día.", "Son 1.000 euros para el verano mirando la cifra más alta del día.", [X("max", "la más alta de cada día", "alta", tacha=[9, 13, 27, 20]), P("celebrar", "mil para el verano", en="alta", entorno="aeropuerto")], M(70, "1.000 €", "max", "la cifra más alta de cada día")),
  E("Es el reto de la cifra más alta y al final tienes la plantilla gratis.", "Es el reto de la cifra más alta y al final tienes la plantilla gratis.", [P("hucha", "nueve, lo máximo", "alta", datos=dict(n=8, euros="9 €", txt="29")), P("saludar", "hay regalo", en="final", entorno="aeropuerto")], G("PLANTILLA GRATIS", "CIFRA", "gratis.", en="final")),
  E("Miras los dos números del día y guardas el mayor. El trece son tres euros y el treintaiuno también.", "Miras los 2 números del día y guardas el mayor. El 13 son 3 euros y el 31 también.", [X("max", "trece y treinta y uno: gana el tres", "mayor.", tacha=[13, 31]), P("sacar_moneda", "tres euros", "3", en="13", entorno="tienda_ropa")], U("GUARDAS LA MÁS ALTA", ("13", "3 €"), ("31", "3 €", "31"), qual="max")),
  E("¿Y el veinte? Dos euros. Aquí no hay ningún día gratis.", "¿Y el 20? 2 euros. Aquí no hay ningún día gratis.", [P("pensar", "¿y el veinte?", "20?", entorno="tienda_ropa"), P("negar", "ninguno gratis", "ningún", en="Aquí", entorno="tienda_ropa")], U("¿Y EL DÍA 20?", ("20", "¿?"), ("20", "2 €", "2"), qual="max")),
  E("Por eso va más rápido. Un mes son cientocuarentaicinco euros.", "Por eso va más rápido. Un mes son 145 euros.", [CAL("un mes entero", "145", xifra="max", hasta=31, euros="145 €")], C("UN MES DE 31 DÍAS", "145 €", "menos de 5 € al día", en="145", sub_en="euros.")),
  E("En siete meses llegas a mil euros y las vacaciones ya no van a la tarjeta.", "En 7 meses llegas a 1.000 euros y las vacaciones ya no van a la tarjeta.", [P("bote_playa", "el bote del viaje", "vacaciones", datos=dict(cartel="1.000 €", bote="VIAJE"))], C("EN 7 MESES", "1.000 €", "empieces cuando empieces", en="1.000", sub_en="tarjeta.")),
  E("¿Y si sigues el año entero? Son mil setecientostrece euros.", "¿Y si sigues el año entero? Son 1.713 euros.", [P("saldo", "del verano a fin de año", "1.713", datos=dict(de=1000, a=1713, base=1713))], C("EN UN AÑO", "1.713 €", "a la mitad, 856,50 €", en="1.713", sub_en="euros.")),
  E("Comenta cifra y te llega gratis. ¿Adónde irías con mil euros?", "Comenta «CIFRA» y te llega gratis. ¿Adónde irías con 1.000 euros?", [P("aplaudir", "¡a por ello!", entorno="aeropuerto"), P("bote_playa", "¿adónde irías?", "irías", en="Adónde", datos=dict(cartel="¿ADÓNDE?", bote="VIAJE"))], G("PLANTILLA GRATIS", "CIFRA", "Comenta"))],
 cap="""Reto de ahorro para el verano: 1.000 € en 7 meses con la cifra más alta del día ☀️

El 13, 3 €. El 20, 2 €. El 27, 7 €. Nunca más de 9 €.

Un mes de 31 días son 145 €. En siete meses llegas a 1.000 € y en un año, a 1.713 €. ¿Es mucho? A la mitad, 856,50 €.

📩 Comenta CIFRA y te llega la plantilla gratis por mensaje privado.

¿Adónde irías con 1.000 €? 👇

#retodeahorro #ahorrarparaviajar #vacaciones2027 #finanzaspersonales

Cálculo propio con el calendario de 2027."""),

"csf-215_reel-reto-ultima-cifra-laborables-1167": dict(n=71, t="De lunes a viernes", c="1.167 €", ic="briefcase", pose="complice", pal="LUNES", bote="2027", ent="oficina", idea="La última cifra del día, solo de lunes a viernes: 1.167 € en 2027 y los fines de semana, libres.",
 reg=dict(reto="Reto de la última cifra de lunes a viernes", web=CV + "ultimalv"), rec=dict(g="calendari", per="L'última xifra amb els caps de setmana lliures: la versió més fàcil."), e=[
  E("Son mil cientosesentaisiete euros y los fines de semana no guardas nada.", "Son 1.167 euros y los fines de semana no guardas nada.", [CAL("de lunes a viernes, y el finde libre", "semana", xifra="ultima", gris=1, tacha=[4, 5, 6, 7, 8, 11, 12, 13, 14, 15]), P("aplaudir", "el finde es tuyo", en="no", entorno="oficina")], M(71, "1.167 €", "laborables", "de lunes a viernes, la última cifra")),
  E("Es el reto del finde libre y al final tienes la plantilla gratis.", "Es el reto del finde libre y al final tienes la plantilla gratis.", [P("agenda", "la semana laboral, apuntada", "finde", datos=dict(titulo="ENERO", dias=[4, 5, 6, 7, 8], euros="30 €")), P("susurrar", "hay regalo", en="final", entorno="oficina")], G("PLANTILLA GRATIS", "LUNES", "gratis.", en="final")),
  E("De lunes a viernes miras qué día es y guardas el último número. El catorce son cuatro euros.", "De lunes a viernes miras qué día es y guardas el último número. El 14 son 4 euros.", [P("portatil", "miras la fecha en el trabajo", "día", entorno="oficina"), P("hucha", "jueves catorce, cuatro monedas", "4", en="14", datos=dict(n=4, euros="4 €", txt="14"))], U("GUARDAS LA ÚLTIMA CIFRA", ("14", "4 €"))),
  E("¿Y el sábado dieciséis? Nada. Ni el domingo tampoco.", "¿Y el sábado 16? Nada. Ni el domingo tampoco.", [P("encogerse", "es sábado", "Nada.", entorno="cafeteria"), CAL("sábados y domingos, fuera", "domingo", en="Ni", marca=[2, 3, 9, 10, 16, 17, 23, 24, 30, 31], gris=1, euros="0 €")], C("SÁBADO Y DOMINGO", "0 €", "descansas", en="Nada.", sub_en="tampoco.")),
  E("Cada mes son unos cien euros y ningún día pasas de nueve.", "Cada mes son unos 100 euros y ningún día pasas de 9.", [P("pilas", "un mes, unos cien", "100", datos=dict(dias=[4, 7, 12, 18, 21, 27], euros="± 100 €"))], C("CADA MES", "± 100 €", "máximo 9 € en un día", en="100", sub_en="9.")),
  E("En diez meses y medio tienes mil euros y te sobra para los regalos de Navidad.", "En 10 meses y medio tienes 1.000 euros y te sobra para los regalos de Navidad.", [P("arbol", "Navidad ya pagada", "Navidad.", datos=dict(cartel="1.000 €"))], C("EN 10 MESES Y MEDIO", "1.000 €", "empieces cuando empieces", en="1.000", sub_en="Navidad.")),
  E("Truco. Haz la transferencia al abrir el ordenador y no se te olvida.", None, [P("dedo_arriba", "el truco", "transferencia", entorno="oficina")], C("EL TRUCO", "Al empezar", "antes del primer café", en="abrir", sub_en="olvida.")),
  E("Comenta lunes y te llega gratis. ¿A qué hora te acordarías tú?", "Comenta «LUNES» y te llega gratis. ¿A qué hora te acordarías tú?", [P("mirar_movil", "se pone un aviso", entorno="cafeteria"), CAL("cada día laborable", "hora", en="A", xifra="ultima", gris=1, marca=[4, 5, 6, 7, 8])], G("PLANTILLA GRATIS", "LUNES", "Comenta"))],
 cap="""Reto de ahorro de lunes a viernes: 1.167 € en 2027 y los findes, libres 📅

Cada día laborable guardas la última cifra del día: el jueves 14, 4 €; el miércoles 27, 7 €. Sábados y domingos, nada.

Son unos 100 € al mes y nunca más de 9 € en un día. En unos diez meses y medio llegas a 1.000 €.

Truco: haz la transferencia al encender el ordenador del trabajo.

📩 Comenta LUNES y te llega la plantilla gratis por mensaje privado.

¿A qué hora te acordarías tú? 👇

#retodeahorro #ahorro2027 #ahorrardinero #finanzaspersonales

Cálculo propio con el calendario de 2027 (261 días de lunes a viernes)."""),

"csf-216_reel-reto-dias-acaban-en-cinco-540": dict(n=72, t="Los días que acaban en 5", c="540 €", ic="calendar-heart", pose="sorpresa", pal="CALENDARIO", bote="2027", ent="gimnasio", idea="Solo tres días al mes, los que acaban en cinco: 5, 15 y 25 €. 45 € al mes y 540 € al año.",
 reg=dict(reto="Reto de los días que acaban en 5", web=CV + "acaba5"), rec=dict(g="calendari", per="Tres dies al mes: la versió curta del repte del cinc."), e=[
  E("Son quinientoscuarenta euros y solo te acuerdas tres días al mes.", "Son 540 euros y solo te acuerdas 3 días al mes.", [CAL("el 5, el 15 y el 25", "3", tacha=[5, 15, 25], gris=1), P("contar_dedos", "uno, dos y tres", en="3", entorno="gimnasio")], C("RETOS DE AHORRO 2027 · N.º 72", "540 €", "solo los días 5, 15 y 25", **GO)),
  E("Es el reto de los días que acaban en cinco. Al final tienes la plantilla gratis.", "Es el reto de los días que acaban en 5. Al final tienes la plantilla gratis.", [CAL("se resalta el cinco", "5", xifra="ultima", gris=1, tacha=[5, 15, 25]), P("saludar", "hay plantilla", en="final", entorno="gimnasio")], G("PLANTILLA GRATIS", "CALENDARIO", "gratis.", en="Al")),
  E("Ese día guardas su número. Empiezas con cinco euros y acabas con veinticinco.", "Ese día guardas su número. Empiezas con 5 euros y acabas con 25.", [P("hucha", "día 5, cinco monedas", "5", datos=dict(n=5, euros="5 €", txt="5")), P("hucha", "día 25, muchas más", "25.", en="acabas", datos=dict(n=9, euros="25 €", txt="25", color="#bfd3c1", sombra="#9db8a1"))], V("LA REGLA", ["Día 5", "5 €"], ["Día 25", "25 €"], en="5", b_en="25.")),
  E("¿Y los otros veintiocho días? Ni te acuerdes.", "¿Y los otros 28 días? Ni te acuerdes.", [P("encogerse", "ni me acuerdo", "Ni", entorno="salon")], C("LOS OTROS 28 DÍAS", "0 €", "de un mes de 31", en="28", sub_en="acuerdes.")),
  E("Cada mes son cuarentaicinco euros. Todos los meses lo mismo.", "Cada mes son 45 euros. Todos los meses lo mismo.", [P("pilas", "tres montones", "45", datos=dict(dias=[5, 15, 25], euros="45 €"))], C("CADA MES", "45 €", "5 + 15 + 25", en="45", sub_en="mismo.")),
  E("Pon tres alarmas en el móvil y ya no depende de tu memoria.", "Pon 3 alarmas en el móvil y ya no depende de tu memoria.", [P("mirar_movil", "tres alarmas", "móvil", entorno="habitacion", objeto=dict(tipo="movil", titulo="ALARMAS|DEL MES", cifra="5·15·25"))], C("TARDAS", "1 minuto", "una vez, y listo", en="alarmas", sub_en="memoria.")),
  E("¿Te sabe a poco? El doble son mil ochenta euros.", "¿Te sabe a poco? El doble son 1.080 euros.", [P("dos_botes", "normal o el doble", "1.080", datos=dict(a=["Normal", "540 €"], b=["El doble", "1.080 €"]))], V("EN UN AÑO", ["Normal", "540 €"], ["El doble", "1.080 €"], en="poco?", b_en="1.080")),
  E("Comenta calendario y te llega gratis. ¿Cuál de los tres te costaría más?", "Comenta «CALENDARIO» y te llega gratis. ¿Cuál de los 3 te costaría más?", [P("senalar_abajo", "dilo abajo", entorno="salon"), P("notas", "cinco, quince o veinticinco", "3", en="Cuál", datos=dict(dias=[5, 15, 25]))], G("PLANTILLA GRATIS", "CALENDARIO", "Comenta"))],
 cap="""Reto de ahorro con 3 días al mes: 540 € en un año 🗓️

Solo los días que acaban en 5: el 5, 5 €; el 15, 15 €; el 25, 25 €. Los demás, nada.

Son 45 € al mes. Pon tres alarmas y olvídate. ¿Te sabe a poco? El doble son 1.080 €.

📩 Comenta CALENDARIO y te llega la plantilla gratis por mensaje privado.

¿Cuál de los tres te costaría más? 👇

#retodeahorro #ahorro2027 #ahorrofacil #finanzaspersonales

Cálculo propio: (5 + 15 + 25) × 12 = 540 €."""),

"csf-217_reel-reto-ultima-cifra-ninos-161": dict(n=73, t="Para tu hijo", c="161,80 €", ic="piggy-bank", pose="sorpresa", pal="CIFRA", bote="HUCHA", ent="cocina", idea="La última cifra del día en monedas de 10 céntimos: el 27, siete monedas. 1.618 monedas, 161,80 € y unos 6,6 kilos.",
 reg=dict(regalo="la tabla para la hucha de los peques", web=CV + "peques"), rec=dict(g="calendari", millor=["2027-01-04", "2027-01-08"], per="Públic nou (pares i mares): la mateixa regla amb monedes de 10 cèntims, ideal per Reis."), e=[
  E("Un niño puede ahorrar cientosesentaiún euros solo mirando el calendario.", "Un niño puede ahorrar 161 euros solo mirando el calendario.", [P("hucha", "la hucha del niño", "161", datos=dict(n=7, euros="161 €", txt="27")), X("ultima", "solo mirando el calendario", "calendario.", en="solo", tacha=[3, 14, 27])], M(73, "161,80 €", "ultima", "en monedas de 10 céntimos")),
  E("Es el reto de la hucha con monedas de diez céntimos. La tabla para la nevera es gratis.", "Es el reto de la hucha con monedas de 10 céntimos. La tabla para la nevera es gratis.", [P("sacar_moneda", "monedas de diez", "10", entorno="cocina"), P("nevera", "la tabla, en la nevera", "nevera", en="La", datos=dict(mes=1, dias=[3, 14, 27], euros="10 CTS"))], G("TABLA GRATIS", "CIFRA", "gratis.", en="tabla")),
  E("Mira qué día es y mete en la hucha la última cifra. El veintisiete son siete monedas.", "Mira qué día es y mete en la hucha la última cifra. El 27 son 7 monedas.", [X("ultima", "¿qué día es?", "cifra.", tacha=[27]), P("hucha", "siete monedas de diez", "7", en="27", datos=dict(n=7, euros="0,70 €", txt="27"))], U("GUARDA LA ÚLTIMA CIFRA", ("27", "0,70 €"), sub="7 monedas de 10 céntimos")),
  E("¿Y el día veinte? Ninguna. Ese día se descansa.", "¿Y el día 20? Ninguna. Ese día se descansa.", [P("encogerse", "hoy no toca", "Ninguna.", entorno="cocina")], U("¿Y EL DÍA 20?", ("20", "¿?"), ("20", "0 €", "Ninguna."))),
  E("Nunca son más de noventa céntimos y practica los números sin darse cuenta.", "Nunca son más de 90 céntimos y practica los números sin darse cuenta.", [P("hucha", "lo máximo de un día", "90", datos=dict(n=9, euros="0,90 €", txt="29", color="#bfd3c1", sombra="#9db8a1"))], C("LO MÁXIMO EN UN DÍA", "0,90 €", "9 monedas", en="90", sub_en="cuenta.")),
  E("Al acabar el año hay mil seiscientasdieciocho monedas. Más de seis kilos de hucha.", "Al acabar el año hay 1.618 monedas. Más de 6 kilos de hucha.", [P("botella", "la botella llena de monedas", "1.618", datos=dict(de=0, a=1, pes="6,6 kg")), P("abrazar_pot", "más de seis kilos", en="Más", entorno="cocina")], C("EN UN AÑO", "1.618", "monedas: unos 6,6 kilos", en="1.618", sub_en="kilos")),
  E("¿Quién las pone? Eso lo decidís en casa. Vale la paga y valen las monedas del cambio.", None, [P("pensar", "¿quién las pone?", "pone?", entorno="supermercado"), P("sacar_moneda", "las del cambio", "monedas", en="Vale", entorno="supermercado")], V("¿QUIÉN LAS PONE?", ["El peque", "La paga"], ["Vosotros", "El cambio"], en="Vale", b_en="cambio.")),
  E("Comenta cifra y te llega gratis. ¿Cuánto tardaría en romper la hucha?", "Comenta «CIFRA» y te llega gratis. ¿Cuánto tardaría en romper la hucha?", [P("dedo_arriba", "la tabla es gratis", entorno="cocina"), P("hucha", "¿aguantará el año?", "romper", en="Cuánto", datos=dict(n=9, txt="¿?"))], G("TABLA GRATIS", "CIFRA", "Comenta"))],
 cap="""Reto de ahorro para niños: 161,80 € en un año con monedas de 10 céntimos 🐷

Mira qué día es y mete en la hucha la última cifra: el 13, 3 monedas; el 27, 7 monedas; el 20, ninguna. Nunca más de 90 céntimos al día.

En un año son 1.618 monedas: 161,80 € y más de 6 kilos. Las pone quien decidáis: de la paga, del cambio o a medias.

📩 Comenta CIFRA y te llega la tabla gratis por mensaje privado.

¿Cuánto tardaría en romper la hucha? 👇

#ahorroinfantil #educacionfinanciera #retodeahorro #hucha

Cálculo propio con el calendario de 2027. Una moneda de 10 céntimos pesa 4,1 g (Banco Central Europeo)."""),

"csf-218_reel-reto-ultima-cifra-ticket-936": dict(n=74, t="La última cifra del ticket", c="936 €", ic="receipt-text", pose="complice", pal="CIFRA", bote="2027", ent="cafeteria", idea="Cada vez que pagas, guardas la última cifra de los euros del ticket: 23 € → 3 €. Con cuatro compras por semana, unos 936 € al año.",
 reg=dict(reto="Reto del ticket", web="contador.html?v=ticket"), rec=dict(g="accio", per="L'última xifra, però del tiquet: s'activa cada cop que pagues."), e=[
  E("Has pagado veintitrés euros. Guarda la última cifra y al bote.", "Has pagado 23 euros. Guarda la última cifra y al bote.", [P("datafono", "pagas veintitrés", "23", datos=dict(cifra="23 €", txt="PAGADO")), P("hucha", "tres, al bote", "bote.", en="Guarda", datos=dict(n=3, euros="3 €", txt="3"))], U("TICKET: 23 €", ("23", "3 €"), sub="la última cifra, al bote", et="TICKET")),
  E("Es el reto del ticket y al final tienes el contador gratis.", None, [P("carta", "el ticket del súper", "ticket", datos=dict(titulo="SUPERMERCADO", lineas=["Leche, pan, fruta", "Total: 23 €"], sello="+3 €"))], G("CONTADOR GRATIS", "CIFRA", "gratis.", en="final")),
  E("Cada vez que pagas miras el último número de los euros. Si son cuarentaiocho guardas ocho.", "Cada vez que pagas miras el último número de los euros. Si son 48 guardas 8.", [P("pagar", "otra compra", "pagas", entorno="tienda_ropa", cifra="48 €"), P("hucha", "ocho, al bote", "8.", en="48", datos=dict(n=8, euros="8 €", txt="48"))], U("GUARDAS LA ÚLTIMA CIFRA", ("23", "3 €"), ("48", "8 €", "48"), et="TICKET")),
  E("¿Y si son treinta justos? Nada. Ese ticket te sale gratis.", "¿Y si son 30 justos? Nada. Ese ticket te sale gratis.", [P("encogerse", "treinta justos: nada", "Nada.", entorno="cafeteria")], U("¿Y SI SON 30 €?", ("30", "¿?"), ("30", "0 €", "Nada."), et="TICKET")),
  E("Nunca son más de nueve euros por ticket y de media se queda en la mitad.", "Nunca son más de 9 euros por ticket y de media se queda en la mitad.", [P("hucha", "lo máximo de un ticket", "9", datos=dict(n=8, euros="9 €", txt="19", color="#bfd3c1", sombra="#9db8a1"))], V("POR TICKET", ["Máximo", "9 €"], ["De media", "4,50 €"], en="9", b_en="mitad.")),
  E("Con cuatro compras por semana son unos novecientostreintaiséis euros al año.", "Con 4 compras por semana son unos 936 euros al año.", [CAL("cuatro compras por semana", "semana", tacha=[4, 6, 8, 9], gris=1), P("abrazar_pot", "novecientos treinta y seis", en="936", entorno="lavanderia")], C("4 COMPRAS POR SEMANA", "936 €", "4,50 € × 208 tickets", en="936", sub_en="año.")),
  E("Y si un día no compras nada tampoco guardas nada. Pero ese día ya has ahorrado más.", None, [P("negar", "hoy no compro", "nada", entorno="tienda_ropa")], C("¿NO COMPRAS?", "0 €", "y ahorras aún más", en="nada", sub_en="más.")),
  E("Comenta cifra y te llega gratis. ¿En qué número acabó tu última compra?", "Comenta «CIFRA» y te llega gratis. ¿En qué número acabó tu última compra?", [P("senalar_abajo", "dilo abajo", entorno="cafeteria"), P("carta", "¿y la tuya?", "número", en="En", datos=dict(titulo="TU ÚLTIMA COMPRA", lineas=["Total:", "¿? €"], sello="¿?"))], G("CONTADOR GRATIS", "CIFRA", "Comenta"))],
 cap="""Reto de ahorro del ticket: guarda la última cifra de cada compra 🧾

¿Has pagado 23 €? Guardas 3 €. ¿48 €? Guardas 8 €. ¿30 € justos? Nada. Los céntimos no cuentan.

De media son 4,50 € por ticket y nunca más de 9 €. Con cuatro compras por semana, unos 936 € al año. Lo tuyo depende de tus compras.

📩 Comenta CIFRA y te llega el contador gratis por mensaje privado.

¿En qué número acabó tu última compra? 👇

#retodeahorro #ahorrardinero #supermercado #finanzaspersonales

Cálculo propio: 4,5 € de media × 4 tickets × 52 semanas = 936 €."""),

"csf-219_reel-reto-febrero-406": dict(n=75, t="Reto de febrero", c="406 €", ic="calendar-days", pose="sorpresa", pal="CALENDARIO", bote="FEBRERO", ent="habitacion", idea="Solo febrero, 28 días: el número del día. 406 €; la primera mitad, 105 €; la última semana, 175 €.",
 reg=dict(reto="Reto de febrero", web=CV + "febrero"), rec=dict(g="calendari", de="2027-01-22", fins="2027-02-02", millor=["2027-01-29", "2027-02-01"], per="Només té sentit just abans de febrer: 28 dies i 406 euros."), e=[
  E("Son cuatrocientosseis euros en el mes más corto del año.", "Son 406 euros en el mes más corto del año.", [P("calendario_pared", "febrero se llena entero", "corto", datos=dict(mes=2, hasta=28)), P("celebrar", "veintiocho días", en="corto", entorno="habitacion")], M(75, "406 €", "todos", "solo febrero: 28 días", mes=2)),
  E("Es el reto de febrero y al final tienes la plantilla gratis.", "Es el reto de febrero y al final tienes la plantilla gratis.", [P("calendario_pared", "el uno, rodeado", "febrero", datos=dict(mes=2, tacha=[1], gris=1, euros="1 €")), P("susurrar", "hay plantilla", en="final", entorno="habitacion")], G("PLANTILLA GRATIS", "CALENDARIO", "gratis.", en="final")),
  E("Cada día guardas su número. El uno es un euro y el veintiocho ya son bastantes más.", "Cada día guardas su número. El 1 es 1 euro y el 28 ya son bastantes más.", [P("hucha", "día 1, una moneda", "euro", datos=dict(n=1, euros="1 €", txt="1")), P("hucha", "día 28, llena", "28", en="28", datos=dict(n=9, euros="28 €", txt="28"))], V("LA REGLA", ["Día 1", "1 €"], ["Día 28", "28 €"], en="1#2", b_en="28")),
  E("Las dos primeras semanas son solo cientocinco euros.", "Las 2 primeras semanas son solo 105 euros.", [P("calendario_pared", "del 1 al 14", "105", datos=dict(mes=2, hasta=14, gris=1, euros="105 €"))], C("DEL 1 AL 14", "105 €", "la parte fácil", en="105", sub_en="euros.")),
  E("¿Y la última? Cientosetentaicinco euros en siete días. Aquí es fácil dejarlo.", "¿Y la última? 175 euros en 7 días. Aquí es fácil dejarlo.", [P("cara", "uf, la última semana", "175", entorno="oficina", expresion="preocupado"), P("calendario_pared", "del 22 al 28", "dejarlo.", en="7", datos=dict(mes=2, tacha=[22, 23, 24, 25, 26, 27, 28], gris=1, euros="175 €"))], C("DEL 22 AL 28", "175 €", "la semana difícil", en="175", sub_en="dejarlo.")),
  E("Dale la vuelta. Empiezas por el número más alto y la última semana son veintiocho euros.", "Dale la vuelta. Empiezas por el número más alto y la última semana son 28 euros.", [P("calendario_pared", "el mes al revés: empiezas por 28", "alto", datos=dict(mes=2, reves=1, tacha=[1, 2, 3], gris=1, euros="28 €")), P("torres", "la última semana, normal y al revés", "28", en="última", datos=dict(titulo="LA ÚLTIMA SEMANA", a=["Normal", "175 €", 175], b=["Al revés", "28 €", 28]))], V("LA ÚLTIMA SEMANA", ["Normal", "175 €"], ["Al revés", "28 €"], en="vuelta.", b_en="28")),
  E("¿Es mucho? A la mitad son doscientostrés euros en un mes.", "¿Es mucho? A la mitad son 203 euros en 1 mes.", [P("dos_botes", "entero o a la mitad", "203", datos=dict(a=["Entero", "406 €"], b=["A la mitad", "203 €"]))], V("A TU RITMO", ["Entero", "406 €"], ["A la mitad", "203 €"], en="mucho?", b_en="203")),
  E("Comenta calendario y te llega gratis. ¿Normal o al revés?", "Comenta «CALENDARIO» y te llega gratis. ¿Normal o al revés?", [P("aplaudir", "a por febrero", entorno="cafeteria"), P("calendario_pared", "febrero, por estrenar", "Normal", en="Normal", datos=dict(mes=2))], G("PLANTILLA GRATIS", "CALENDARIO", "Comenta"))],
 cap="""Reto de ahorro de febrero: 406 € en 28 días 📅

Cada día guardas su número: el 1, 1 €; el 14, 14 €; el 28, 28 €. Las dos primeras semanas son 105 €. La última, 175 €.

Si esa semana te aprieta, hazlo al revés: empieza por 28 € y baja. La última semana se queda en 28 €. ¿Es mucho? A la mitad, 203 €.

📩 Comenta CALENDARIO y te llega la plantilla gratis por mensaje privado.

¿Normal o al revés? 👇

#retodeahorro #retofebrero #ahorro2027 #finanzaspersonales

Cálculo propio: 1 + 2 + … + 28 = 406 €."""),
}

def main(solo=()):
    q = R / "respuestas/claves.json"; J = json.loads(q.read_text(encoding="utf-8")); rq = R / "panel/recomanacions.json"; RT = rq.read_text(encoding="utf-8")
    for i, (s, g) in enumerate(T.items()):
        if solo and s not in solo: continue
        d = {"slug": s, "voice": "csf", "music_seed": 900 + i, "portada": dict(kicker=f"RETOS DE AHORRO 2027 · N.º {g['n']}", tema=g.get("tema", "oro"), titulo=g["t"], cifra=g["c"], icono=g["ic"], pose=g["pose"]),
             "personaje": {"bucle": False, "lleva": "nada", "bote": g["bote"], "entorno": g["ent"], "look": {"viu": 1}, "analisis": {"idea": g["idea"], "entornos": "El calendario, la hucha o el ticket a pantalla completa; el personaje, para la pregunta, la reacción y el regalo.", "nuevo": "El calendario resalta la cifra que se guarda y apaga la otra (xifra)."}},
             "plan": {"formato": "Misma tipología que csf-167 con otra regla (prueba E23)", "version_de": "csf-167_reel-reto-ultima-cifra-1000", "idea": g["idea"], "gancho": g["e"][0]["texto"], "ganchos": [g["e"][0]["texto"]], "ganxo_tipus": "cifra + regla de una frase", "marc": "ganancia", "bucle": "la cifra de la portada se paga hacia el final", "visual": "calendario y objetos", "palabra_reto": g["pal"], "experimentos": ["E17", "E23"], "fuentes": ["Cálculo propio comprobado en generator/cifra10.py"]}, "scenes": g["e"]}
        (R / "generator/specs" / f"{s}.json").write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8"); f = R / "posts" / s; f.mkdir(parents=True, exist_ok=True)
        (f / "caption.txt").write_text(g["cap"] + FIN, encoding="utf-8"); r = dict(g["reg"]); J["reels"][s] = {"palabra": g["pal"], "todos": True, **r, "web": WEB + r["web"], "total": g["c"]}
        if f'"{s[:7]}"' not in RT: RT = re.sub(r'(\n  "csf-206": .*\n)', lambda m: m[1] + f'  "{s[:7]}": {json.dumps(g["rec"], ensure_ascii=False)},\n', RT)
    q.write_text(json.dumps(J, ensure_ascii=False, indent=1), encoding="utf-8"); json.loads(RT); rq.write_text(RT, encoding="utf-8")

if __name__ == "__main__": main(sys.argv[1:])
