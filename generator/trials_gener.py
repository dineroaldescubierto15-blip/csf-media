#!/usr/bin/env python3
"""Seis temas nuevos para los Reels de prueba del 3 al 5 de enero (31-12-2026): faltaban temas distintos esos días. Elegidos con la segunda vuelta de la competencia (docs/nicho.md).
  python3 generator/trials_gener.py  → specs, captions, respuestas/claves.json y trials_orden.json. Mismo formato que trials_nous.py."""
import json, pathlib, sys
R = pathlib.Path(__file__).resolve().parent.parent; sys.path.insert(0, str(R / "generator"))
import trials_nous as N
from trials_nous import P, E, C, V, G, GO
assert 10 * sum(range(1, 20, 2)) == 1000 and sum(range(10, 121, 10)) == 780 and 14 + 11 + 3 + 15 + 7 == 50 and 50 * 12 == 600 and 15 * 12 == 180
assert round(600 / 31 * 7) == 135 and round(600 / 31 * 3) == 58 and 600 / 4 == 150 and 135 * 4 + 58 in (598, 599, 600) and 320 * 60 == 19200 and round(120 / (1500 / 160)) == 13 and round(28 / 9.375) == 3 and round(900 / 9.375) == 96
CI = lambda **k: dict(titol="100 DÍAS", n=100, cols=10, vals=[1, 3, 5, 7, 9, 11, 13, 15, 17, 19] * 10, **k)
SU = [["Gimnasio que no pisas", "15 €"], ["Series", "14 €"], ["Música", "11 €"], ["Juegos", "7 €"], ["Nube", "3 €"]]
T = {
"cien": dict(idea="Mil euros en cien días: cien casillas de 1 a 19 euros y cada día tachas la que puedas.", portada=("En 100 días", "1.000 €"), tema="oro", icono="grid-3x3", kicker="RETOS DE AHORRO 2027",
 linea="1.000 € en 100 días: cada día tachas la casilla que puedas, desde 1 € 💰", canvia="tema nou: 1.000 € en 100 dies, comences per 1 €", pal="CALENDARIO",
 regalo=dict(regalo="el tablero de los 100 días", web="casillas.html?v=cien", web_desc="Tachas la casilla de hoy: suma sola y guarda tu progreso"), e=[
  E("Son mil euros en cien días y el primero puedes guardar solo uno.", "Son 1.000 euros en 100 días y el primero puedes guardar solo 1.", [P("tablero", "las cien casillas", 2.2, datos=CI(todas=1))], C("EN 100 DÍAS", "1.000 €", "desde 1 € al día", **GO)),
  E("Es el reto de los cien días y al final tienes este tablero gratis.", "Es el reto de los 100 días y al final tienes este tablero gratis.", [P("tablero", "por estrenar", "tablero", datos=CI())], G("TABLERO GRATIS", "CALENDARIO", "gratis.", en="final")),
  E("Hay casillas de un euro y casillas de diecinueve. Cada día tachas la que puedas.", "Hay casillas de 1 euro y casillas de 19. Cada día tachas la que puedas.", [P("tablero", "una de cada", "tachas", datos=CI(tacha=[1, 10, 34, 58]))], V("CADA CASILLA", ["La más barata", "1 €"], ["La más cara", "19 €"], en="1", b_en="19.")),
  E("¿Vas justo? Un euro o tres. ¿Acabas de cobrar? Hoy cae una de las caras.", "¿Vas justo? 1 euro o 3. ¿Acabas de cobrar? Hoy cae una de las caras.", [P("encogerse", "hoy voy justo", "justo?", entorno="supermercado"), P("tablero", "día de cobro: la de diecinueve", "caras.", en="Acabas", datos=CI(ya=[1, 10, 34, 58, 61, 62], tacha=[80], gran=80))], V("TÚ ELIGES", ["Día justo", "1 €"], ["Día de cobro", "19 €"], en="justo?", b_en="cobrar?")),
  E("De media son diez euros al día. Por eso cien días y ni uno más.", "De media son 10 euros al día. Por eso 100 días y ni 1 más.", [P("tablero", "medio tablero hecho", "100", datos=CI(tacha=list(range(1, 51)), euros="500 €"))], C("DE MEDIA", "10 €", "al día, solo 100 días", en="10", sub_en="100")),
  E("¿Es mucho? A la mitad son quinientos euros en el mismo tiempo.", "¿Es mucho? A la mitad son 500 euros en el mismo tiempo.", [P("dos_botes", "entero o a la mitad", "500", datos=dict(a=["Entero", "1.000 €"], b=["A la mitad", "500 €"]))], V("A TU RITMO", ["Entero", "1.000 €"], ["A la mitad", "500 €"], en="mucho?", b_en="500")),
  E("Comenta calendario y te llega gratis. ¿Qué harías con mil euros en primavera?", "Comenta «CALENDARIO» y te llega gratis. ¿Qué harías con 1.000 euros en primavera?", [P("bote_playa", "mil euros en primavera", "primavera?", datos=dict(cartel="1.000 €", bote="100 DÍAS"))], G("TABLERO GRATIS", "CALENDARIO", "Comenta"))],
 cap="""Reto de ahorro de 100 días: 1.000 € y el primero puede ser solo 1 €.

El tablero tiene 100 casillas de 1 a 19 €. Cada día tachas la que puedas. Los días justos, las baratas; el día que cobras, una de las caras. De media son 10 € al día.

¿Mucho? A la mitad son 500 €. Es ahorro, no inversión: no da rentabilidad.

📩 Comenta CALENDARIO y te llega el tablero gratis por mensaje privado.

¿Qué harías con 1.000 € en primavera? 👇

#retodeahorro #100dias #ahorro2027 #ahorrardinero

Cálculo propio: 10 × (1 + 3 + 5 + … + 19) = 1.000 €."""),

"reyes": dict(idea="Un regalo de Reyes que cuesta diez euros: doce sobres, uno por mes, y el primero ya lleno.", portada=("Un regalo de 10 €", "780 €"), tema="claro", icono="gift", kicker="REGALO DE REYES",
 linea="El regalo de Reyes de 10 € que acaba el año con 780 €: 12 sobres 🎁", canvia="tema nou: regal de Reis amb 12 sobres (només fins al 5 de gener)", pal="FECHA",
 regalo=dict(regalo="el tablero de los 12 sobres", web="casillas.html?v=sobres12", web_desc="Marca cada sobre al llenarlo: suma solo y guarda el progreso"), e=[
  E("Un regalo de Reyes de diez euros que acaba el año con setecientosochenta.", "Un regalo de Reyes de 10 euros que acaba el año con 780.", [P("arbol", "el regalo bajo el árbol", "780.", datos=dict(cartel="780 €"))], V("REGALO DE REYES", ["Hoy pones", "10 €"], ["En diciembre", "780 €"], en=-.5, b_en=-.4)),
  E("Son doce sobres y al final tienes el tablero gratis para imprimir.", "Son 12 sobres y al final tienes el tablero gratis para imprimir.", [P("tablero", "doce sobres por llenar", "12", datos=dict(titol="12 SOBRES", n=12, cols=4, sobre=1, vals=[10 * i for i in range(1, 13)]))], G("TABLERO GRATIS", "FECHA", "imprimir.", en="final")),
  E("Escribes un mes en cada sobre y su cantidad. Enero diez euros y diciembre cientoveinte.", "Escribes un mes en cada sobre y su cantidad. Enero 10 euros y diciembre 120.", [P("taula12", "cada mes, su cantidad", "120.", datos=dict(titol="12 SOBRES", v=[f"{10 * i} €" for i in range(1, 13)], ya=0, fins=12))], V("CADA MES, 10 € MÁS", ["Enero", "10 €"], ["Diciembre", "120 €"], en="10", b_en="120.")),
  E("El de enero lo llenas tú. Ese es el regalo.", None, [P("hucha", "los diez primeros los pones tú", "tú.", datos=dict(n=4, euros="10 €", txt="ENE")), P("aplaudir", "y ya está empezado", en="Ese", entorno="salon")], C("EL SOBRE DE ENERO", "10 €", "ya va lleno", en="enero", sub_en="regalo.")),
  E("Los otros once los llena quien lo recibe. O lo hacéis a medias.", "Los otros 11 los llena quien lo recibe. O lo hacéis a medias.", [P("dos_botes", "o a medias", "medias.", datos=dict(a=["Tú", "390 €"], b=["Quien lo recibe", "390 €"]))], V("SI LO HACÉIS A MEDIAS", ["Tú", "390 €"], ["La otra persona", "390 €"], en="11", b_en="medias.")),
  E("En diciembre se abren todos el mismo día. Setecientosochenta euros en billetes.", "En diciembre se abren todos el mismo día. 780 euros en billetes.", [P("tablero", "los doce llenos", "780", datos=dict(titol="12 SOBRES", n=12, cols=4, sobre=1, todas=1, vals=[10 * i for i in range(1, 13)]))], C("EN DICIEMBRE", "780 €", "los 12 a la vez", en="780", sub_en="billetes.")),
  E("Comenta fecha y te llega gratis. ¿A quién se lo regalarías?", "Comenta «FECHA» y te llega gratis. ¿A quién se lo regalarías?", [P("mirar_movil", "¿a quién?", entorno="cafeteria"), P("arbol", "llegan los Reyes", "regalarías?", en="quién", datos=dict(cartel="¿PARA QUIÉN?"))], G("TABLERO GRATIS", "FECHA", "Comenta"))],
 cap="""Regalo de Reyes por 10 €: 12 sobres que en diciembre son 780 € 🎁

Un sobre por mes con su cantidad: enero 10 €, febrero 20 €… diciembre 120 €. Tú regalas la caja con el de enero ya lleno. Los otros los llena quien lo recibe, o lo hacéis a medias: 390 € cada uno.

En diciembre se abren todos el mismo día. Es ahorro, no inversión: no da rentabilidad.

📩 Comenta FECHA y te llega el tablero gratis por mensaje privado.

¿A quién se lo regalarías? 👇

#regalosdereyes #reyesmagos #ahorro2027 #retodeahorro

Cálculo propio: 10 + 20 + … + 120 = 780 €."""),

"suscrip": dict(idea="Cinco suscripciones de ejemplo son 50 € al mes y 600 € al año: quitar la que no usas devuelve 180 €.", portada=("Tus suscripciones", "600 €"), tema="negro", icono="repeat", kicker="ENERO, REPASO",
 linea="Tus suscripciones suman 600 € al año (y una casi no la usas) 📺", canvia="tema nou: les subscripcions, sumades a l'any", pal="COLCHÓN",
 regalo=dict(regalo="la calculadora de suscripciones", web="util.html?v=suscrip", web_desc="Pon las tuyas y mira lo que suman al año"), e=[
  E("Seiscientos euros al año en cosas que se cobran solas.", "600 euros al año en cosas que se cobran solas.", [P("datafono", "se cobra solo", 1.0, datos=dict(cifra="14 €", txt="COBRADO"))], C("SE COBRAN SOLAS", "600 €", "al año", **GO)),
  E("Haz la cuenta de tus suscripciones. Al final tienes la calculadora gratis.", None, [P("mirar_movil", "las tuyas, en el banco", "suscripciones.", entorno="salon")], G("CALCULADORA GRATIS", "COLCHÓN", "gratis.", en="Al")),
  E("Una de series son catorce euros. Música once y juegos siete.", "Una de series son 14 euros. Música 11 y juegos 7.", [P("tele", "otro capítulo, otra cuota", "14", datos=dict(ep=3, euros="14 €")), P("notas", "una nota por cuota", "7.", en="Música", datos=dict(dias=[14, 11, 7]))], dict(tipo="lista", titulo="CADA MES", lineas=[["Series", "14 €", "14"], ["Música", "11 €", "11"], ["Juegos", "7 €", "7."]])),
  E("La nube tres. Y el gimnasio al que fuiste en enero quince.", "La nube 3. Y el gimnasio al que fuiste en enero 15.", [P("encogerse", "fui en enero", "enero", entorno="gimnasio")], dict(tipo="lista", titulo="CADA MES", lineas=[["Nube", "3 €", "3."], ["Gimnasio", "15 €", "15."]])),
  E("Son cincuenta al mes. Parece poco hasta que lo multiplicas por doce.", "Son 50 al mes. Parece poco hasta que lo multiplicas por 12.", [P("saldo", "de cincuenta a seiscientos", "12.", datos=dict(de=50, a=600, base=600))], V("LA MISMA CUENTA", ["Al mes", "50 €"], ["Al año", "600 €"], en="50", b_en="12.")),
  E("Quita solo la que no usas. Son cientoochenta euros que vuelven a tu bote.", "Quita solo la que no usas. Son 180 euros que vuelven a tu bote.", [P("hucha", "ciento ochenta, de vuelta", "180", datos=dict(n=8, euros="+180 €", txt="180"))], C("SIN LA QUE NO USAS", "+180 €", "15 € × 12 meses", en="180", sub_en="bote.")),
  E("Comenta colchón y te llega gratis. ¿Cuál quitarías hoy?", "Comenta «COLCHÓN» y te llega gratis. ¿Cuál quitarías hoy?", [P("fichas", "¿cuál quitas?", "quitarías", datos=dict(f=SU, todas=1))], G("CALCULADORA GRATIS", "COLCHÓN", "Comenta"))],
 cap="""Suscripciones: 50 € al mes son 600 € al año, y se cobran solas.

El ejemplo: series 14 €, música 11 €, juegos 7 €, nube 3 € y un gimnasio que no pisas, 15 €. Quitar solo la que no usas devuelve 180 € al año.

Enero es buen mes para mirarlo: abre la app del banco y busca los cargos que se repiten.

📩 Comenta COLCHÓN y te llega la calculadora gratis por mensaje privado.

¿Cuál quitarías hoy? 👇

#suscripciones #ahorrardinero #gastoshormiga #finanzaspersonales

Ejemplo propio con precios inventados: pon los tuyos."""),

"cuatro": dict(idea="Un mes no tiene cuatro semanas: con 600 € para gastar son 135 € por semana, no 150 €.", portada=("Un mes no son 4 semanas", "135 €"), tema="negro", icono="calendar-x-2", kicker="POR QUÉ NO LLEGAS",
 linea="Un mes no tiene 4 semanas: por eso no llegas al día 31 📆", canvia="tema nou: per què no arribes a final de mes (el mes no té 4 setmanes)", pal="LUNES",
 regalo=dict(regalo="la calculadora de tu semana", web="util.html?v=semanas", web_desc="Pon lo que te queda y los días: te dice cuánto puedes gastar cada semana"), e=[
  E("Un mes no tiene cuatro semanas y por eso no llegas al final.", "Un mes no tiene 4 semanas y por eso no llegas al final.", [P("calendario_pared", "cuatro semanas… y tres días más", "final.", datos=dict(mes=3, tacha=[29, 30, 31], gris=1))], C("LOS DÍAS QUE SE OLVIDAN", "+3 días", "cada mes de 31", **GO)),
  E("Mira la cuenta y al final tienes tu calculadora gratis.", None, [P("portatil", "la cuenta del mes", "cuenta", entorno="oficina")], G("CALCULADORA GRATIS", "LUNES", "gratis.", en="final")),
  E("Te quedan seiscientos euros para gastar. Divides entre cuatro y salen cientocincuenta por semana.", "Te quedan 600 euros para gastar. Divides entre 4 y salen 150 por semana.", [P("sobres4", "cuatro sobres iguales", "150", datos=dict(s=[["SEMANA 1", "150 €"], ["SEMANA 2", "150 €"], ["SEMANA 3", "150 €"], ["SEMANA 4", "150 €"]], abre=3))], C("600 € ENTRE 4", "150 €", "por semana", en="150", sub_en="semana.")),
  E("Pero cuatro semanas son veintiocho días. Y al mes le quedan tres con la cuenta a cero.", "Pero 4 semanas son 28 días. Y al mes le quedan 3 con la cuenta a 0.", [P("calendario_pared", "28 días gastados", "28", datos=dict(mes=3, hasta=28, gris=1)), P("pensar", "¿y estos tres?", "3", en="Y", entorno="supermercado")], V("UN MES DE 31 DÍAS", ["Cuatro semanas", "28 días"], ["Te faltan", "3 días"], en="28", b_en="3")),
  E("El arreglo es dividir por días. Son cientotreintaicinco por semana y te guardas cincuentaiocho para el final.", "El arreglo es dividir por días. Son 135 por semana y te guardas 58 para el final.", [P("torres", "lo que de verdad puedes gastar", "135", datos=dict(titulo="POR SEMANA", a=["Entre 4", "150 €", 150], b=["Por días", "135 €", 135])), P("hucha", "los últimos tres días, cubiertos", "58", en="guardas", datos=dict(n=4, euros="58 €", txt="29-31"))], V("DIVIDE POR DÍAS", ["Cada semana", "135 €"], ["Los 3 últimos días", "58 €"], en="135", b_en="58")),
  E("Son quince euros menos a la semana. Y llegas al treintaiuno sin pedir nada.", "Son 15 euros menos a la semana. Y llegas al 31 sin pedir nada.", [P("celebrar", "llegas al final", "31", entorno="salon")], C("LA DIFERENCIA", "15 €", "menos cada semana", en="15", sub_en="semana.")),
  E("Comenta lunes y te llega gratis. ¿Qué día se te acaba a ti?", "Comenta «LUNES» y te llega gratis. ¿Qué día se te acaba a ti?", [P("calendario_pared", "¿qué día es el tuyo?", "día", datos=dict(mes=1))], G("CALCULADORA GRATIS", "LUNES", "Comenta"))],
 cap="""No llegas a fin de mes porque un mes no tiene 4 semanas.

Con 600 € para gastar, mucha gente divide entre 4: 150 € por semana. Pero 4 semanas son 28 días y quedan 3 sin dinero.

Divide por días: 600 ÷ 31 × 7 = 135 € por semana, y te quedan 58 € para los tres últimos. Son 15 € menos a la semana.

📩 Comenta LUNES y te llega la calculadora gratis por mensaje privado.

¿Qué día se te acaba a ti? 👇

#findemes #presupuesto #ahorrardinero #finanzaspersonales

Cálculo propio con un ejemplo de 600 €, después de pagar los recibos."""),

"rico": dict(idea="Mismo sueldo, dos finales: uno paga 320 € al mes en cuotas; la otra los guarda y a los cinco años tiene 19.200 €.", portada=("Parecer rico", "19.200 €"), tema="negro", icono="car", kicker="MISMO SUELDO",
 linea="Parecer rico o tener dinero: mismo sueldo, 19.200 € de diferencia 🚗", canvia="tema nou: semblar ric o tenir diners", pal="COLCHÓN",
 regalo=dict(regalo="la calculadora de tu cuota", web="mensual.html", web_desc="Pon tu cuota: cuánto tendrías si la guardaras cada mes"), e=[
  E("Uno parece rico y la otra tiene diecinueve mil doscientos euros. Ganan lo mismo.", "Uno parece rico y la otra tiene 19.200 euros. Ganan lo mismo.", [P("torres", "el mismo sueldo, dos finales", "19.200", datos=dict(titulo="A LOS 5 AÑOS", a=["Él", "0 €", 0], b=["Ella", "19.200 €", 19200]))], V("GANAN LO MISMO", ["Uno", "Parece rico"], ["La otra", "19.200 €"], en=-.5, b_en=-.4)),
  E("La diferencia es una cuota y al final tienes la calculadora gratis.", None, [P("susurrar", "la diferencia", "cuota", entorno="cafeteria")], G("CALCULADORA GRATIS", "COLCHÓN", "gratis.", en="final")),
  E("Él estrena coche y móvil. Son trescientosveinte euros al mes.", "Él estrena coche y móvil. Son 320 euros al mes.", [P("carta", "lo que estrena él", "móvil.", datos=dict(titulo="LO DE ÉL", lineas=["Coche nuevo", "Móvil nuevo"], sello="A PLAZOS")), P("datafono", "la cuota", "320", en="Son", datos=dict(cifra="320 €", txt="CUOTA"))], C("ÉL · CADA MES", "320 €", "en cuotas", en="320", sub_en="mes.")),
  E("Ella va con uno de segunda mano y guarda esos mismos trescientosveinte.", "Ella va con uno de segunda mano y guarda esos mismos 320.", [P("hucha", "los mismos trescientos veinte", "320.", datos=dict(n=7, euros="320 €", txt="320", color="#bfd3c1", sombra="#9db8a1"))], C("ELLA · CADA MES", "320 €", "al bote", en="320.", sub_en="320.")),
  E("El primer año él sale mejor en las fotos.", None, [P("encogerse", "él sale mejor", "fotos.", entorno="tienda_ropa")], V("EL PRIMER AÑO", ["Él", "Mejor foto"], ["Ella", "3.840 €"], en="primer", b_en="fotos.")),
  E("Al quinto él ha pagado las cuotas y ella tiene el dinero. Diecinueve mil doscientos euros sin invertir nada.", "Al quinto él ha pagado las cuotas y ella tiene el dinero. 19.200 euros sin invertir nada.", [P("saldo", "cinco años guardando", "19.200", datos=dict(de=3840, a=19200, base=19200))], C("LA CUENTA DE ELLA", "19.200 €", "320 € × 60 meses", en="19.200", sub_en="nada.")),
  E("Comenta colchón y te llega gratis. ¿Qué cuota te quitarías mañana?", "Comenta «COLCHÓN» y te llega gratis. ¿Qué cuota te quitarías mañana?", [P("etiquetas", "¿cuál es la tuya?", "cuota", datos=dict(gran=1, precio="¿? €"))], G("CALCULADORA GRATIS", "COLCHÓN", "Comenta"))],
 cap="""Parecer rico o tener dinero: mismo sueldo y 19.200 € de diferencia.

Él paga 320 € al mes en cuotas de coche y móvil. Ella va con un coche de segunda mano ya pagado y guarda esos 320 €. En cinco años son 19.200 €, sin invertir.

No va de no comprarse nada: va de que la cuota no llegue antes que el ahorro.

📩 Comenta COLCHÓN y te llega la calculadora gratis por mensaje privado.

¿Qué cuota te quitarías mañana? 👇

#dinero #ahorrardinero #finanzaspersonales #mentalidad

Ejemplo inventado: 320 € × 60 meses."""),

"horas": dict(idea="El precio de las cosas en horas de trabajo: unas zapatillas de 120 € son 13 horas.", portada=("Cuestan 13 horas", "120 €"), tema="negro", icono="clock", kicker="PRECIO REAL",
 linea="Estas zapatillas cuestan 13 horas de tu trabajo, no 120 € ⏰", canvia="tema nou: el preu de les coses en hores de feina", pal="FECHA",
 regalo=dict(regalo="la calculadora de horas", web="util.html?v=horas", web_desc="Pon tu sueldo y un precio: te dice cuántas horas de trabajo son"), e=[
  E("Estas zapatillas no cuestan cientoveinte euros. Cuestan trece horas de tu trabajo.", "Estas zapatillas no cuestan 120 euros. Cuestan 13 horas de tu trabajo.", [P("etiquetas", "la etiqueta se gira", "13", datos=dict(gran=1, precio="120 €", real="13 h"))], V("ESTAS ZAPATILLAS", ["En euros", "120 €"], ["En horas", "13 h"], en=-.5, b_en=-.4)),
  E("Mira cómo se calcula y al final tienes la calculadora gratis.", None, [P("portatil", "la división", "calcula", entorno="oficina")], G("CALCULADORA GRATIS", "FECHA", "gratis.", en="final")),
  E("Divide lo que cobras limpio entre las horas que trabajas al mes.", None, [P("dos_botes", "sueldo y horas", "horas", datos=dict(a=["Cobras", "1.500 €"], b=["Trabajas", "160 h"]))], V("LA CUENTA", ["Cobras", "1.500 €"], ["Trabajas", "160 h"], en="cobras", b_en="horas")),
  E("Con mil quinientos euros y cientosesenta horas salen unos nueve euros por hora.", "Con 1.500 euros y 160 horas salen unos 9 euros por hora.", [P("hucha", "nueve euros la hora", "9", datos=dict(n=5, euros="± 9 €", txt="1 h"))], C("UNA HORA TUYA", "± 9 €", "1.500 € ÷ 160 h = 9,38 €", en="9", sub_en="hora.")),
  E("Una cena de veintiocho son tres horas. Un móvil de novecientos son noventaiséis.", "Una cena de 28 son 3 horas. Un móvil de 900 son 96.", [P("pagar", "la cena, pagada en horas", "28", entorno="cafeteria", cifra="28 €"), P("etiquetas", "el móvil", "96.", en="Un", datos=dict(gran=1, precio="900 €", real="96 h"))], V("EN HORAS", ["La cena", "3 h"], ["El móvil", "96 h"], en="3", b_en="96.")),
  E("No es para no comprar nada. Es para saber si vale esas horas.", None, [P("balanza", "tú decides", "horas.", entorno="tienda_ropa", a=["Sí", "13 h"], b=["No", "13 h"])], C("TÚ DECIDES", "¿Vale 13 h?", "a veces sí", en="vale", sub_en="horas.")),
  E("Comenta fecha y te llega gratis. ¿Cuántas horas costó lo último que compraste?", "Comenta «FECHA» y te llega gratis. ¿Cuántas horas costó lo último que compraste?", [P("etiquetas", "¿y lo tuyo?", "horas", datos=dict(gran=1, precio="¿? €", real="¿? h"))], G("CALCULADORA GRATIS", "FECHA", "Comenta"))],
 cap="""¿Cuántas horas de trabajo cuesta lo que compras? Unas zapatillas de 120 €, 13 horas.

Divide lo que cobras limpio entre las horas que trabajas al mes. Con 1.500 € y 160 horas, cada hora son 9,38 €.

Cena de 28 €: 3 horas. Móvil de 900 €: 96 horas.

No es para no comprar nada: es para decidir con otro dato.

📩 Comenta FECHA y te llega la calculadora gratis por mensaje privado.

¿Cuántas horas costó lo último que compraste? 👇

#dinero #trabajo #ahorrardinero #finanzaspersonales

Cálculo propio con un ejemplo de 1.500 € y 160 horas al mes."""),
}
if __name__ == "__main__":
    N.T.clear(); N.T.update(T); N.main(sys.argv[1:])
