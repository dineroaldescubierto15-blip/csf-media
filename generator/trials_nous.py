#!/usr/bin/env python3
"""15 temas nuevos para los Reels de prueba (30-12-2026, Pol: «provem de fer-ne de diferents… temes que ja hagin funcionat en perfils petits»). Tres días, cinco al día, ninguno repetido.
  python3 generator/trials_nous.py [slug…]  → specs, posts/<slug>/caption.txt, respuestas/claves.json y trials_orden.json. De dónde sale cada tema: docs/trial-reels.md §7.
Se copia el tema y la mecánica de vídeos que funcionaron en cuentas pequeñas, nunca su guion ni sus dibujos. Los planos nuevos (botella, sobres8, taula12, fichas, papelitos), al final de personaje/planos.js."""
import datetime as D, json, pathlib, sys
R = pathlib.Path(__file__).resolve().parent.parent; S = R / "generator/specs"; WEB = "https://dineroaldescubierto15-blip.github.io/csf-media/plantillas/"
P = lambda acc, por, ev=None, en=None, **k: {"accion": acc, "por": por, **({"evento": ev} if ev is not None else {}), **({"en": en} if en is not None else {}), **k}
E = lambda voz, texto, planos, tarjeta: dict(voz=voz, texto=texto or voz, html="<div></div>", planos=planos, tarjeta=tarjeta)
C = lambda tit, c, sub="", **k: dict(tipo="cifra", titulo=tit, cifra=c, **({"sub": sub} if sub else {}), **k)
V = lambda tit, a, b, **k: dict(tipo="compara", titulo=tit, a=a, b=b, **k)
G = lambda tit, pal, pen, **k: dict(tipo="regalo", titulo=tit, palabra=pal, palabra_en=pen, **k)
GO = dict(en=-.5, sub_en=-.4)

# ---- cuentas: ninguna cifra del guion sale de memoria
assert sum(range(1, 53)) == 1378 and sum(range(49, 53)) == 202 and sum(range(1, 61)) == 1830 and sum(range(1, 31)) == 465 and sum(range(54, 61)) == 399 and sum(range(1, 8)) == 28
SOB = [["PISO", 450], ["COMIDA", 250], ["LUZ Y MÓVIL", 100], ["MOVERTE", 100], ["SALIR", 150], ["ROPA Y SALUD", 200], ["AHORRO", 150], ["SUSTOS", 100]]; assert sum(v for _, v in SOB) == 1500 and (150 + 100) * 12 == 3000
MES = [300, 400, 400, 500, 500, 800, 500, 300, 400, 500, 600, 800]; assert sum(MES) == 6000 and sum(MES[:6]) == 2900
assert [n * 365 for n in (1, 3, 5, 10)] == [365, 1095, 1825, 3650] and sum(range(1, 13)) * 15 == 1170 and 12 * 15 == 180
assert round(10000 / 365, 1) == 27.4 and round(10000 / 12) == 833 and round(10000 / 52) == 192 and 10000 / 365 / 2 < 14 and 5000 / 365 / 2 < 7
assert (2000 + 1200) / 2 == 1600 and round(800 / 2000 * 100) == 40 and round(800 / 1200 * 100) == 67
assert 5 * (20 + 30 + 40 + 50 + 60) == 1000 and 35 * 52 == 1820 and 0 + 0 + 5 + 5 + 10 + 10 + 20 == 50 and 1500 * .1 * 12 == 1800 and 100 * 2 * 12 == 2400
assert 2 * 2 * 365 == 1460 and round(730 * 8.5 / 1000) == 6 and 730 * 1.146 / 1500 < .6   # 730 monedas de 2 € (25,75 × 2,2 mm; 8,5 g) ocupan el 56 % de 1,5 l: entran sueltas
assert 200000 * .3 == 60000 and 30000 / 60 == 500
assert (D.date(2027, 1, 1) + D.timedelta(59)) == D.date(2027, 3, 1) and (D.date(2027, 1, 1) + D.timedelta(14 * 24)).month == 12
eu = lambda v: f"{v:,}".replace(",", ".") + " €"
S8 = [[a, eu(v)] for a, v in SOB]; T12 = [eu(v) for v in MES]; U12 = [f"{15 * i} €" for i in range(1, 13)]
SEM = lambda **k: dict(titol="52 SEMANAS", n=52, cols=8, **k)
SES = lambda **k: dict(titol="60 DÍAS", n=60, cols=10, **k)
CAR = lambda **k: dict(titol="TU CARTÓN", n=25, cols=5, vals=[20, 30, 40, 50, 60, 40, 60, 20, 30, 50, 50, 20, 60, 40, 30, 30, 50, 40, 60, 20, 60, 40, 30, 20, 50], **k)
v = CAR()["vals"]; assert sum(v) == 1000 and all(sum(v[i:i + 5]) == 200 for i in range(0, 25, 5))
NIV = [["1 € al día", "365 €"], ["3 € al día", "1.095 €"], ["5 € al día", "1.825 €"], ["10 € al día", "3.650 €"]]
CTA3 = [["La tuya", ""], ["La de los dos", ""], ["La suya", ""]]
REG = [["10 % el día de cobro", "150 €"], ["Alquiler, un tercio", "500 €"], ["Fondo: 3 meses", ""], ["Suscripciones en enero", ""], ["¿Puedes pagarlo 2 veces?", ""]]
META = [["En un año", "10.000 €"], ["Al mes", "833 €"], ["A la semana", "192 €"], ["Al día", "27,40 €"]]
FIN = "\n\nContenido informativo, no es asesoramiento financiero.\n"

T = {
"semanas": dict(dia=1, idea="El reto de las 52 semanas sin orden fijo: cada semana tachas el número que puedas pagar.", portada=("Eliges tú", "1.378 €"), tema="oro", icono="calendar-check", kicker="RETOS DE AHORRO 2027",
 linea="Reto de las 52 semanas sin orden: 1.378 € y tú eliges cuánto guardas cada semana 💰", canvia="tema nou: 52 setmanes, tu tries el número", pal="LUNES",
 regalo=dict(regalo="el tablero de las 52 semanas sin orden", web="casillas.html?v=semanas52", web_desc="Tachas la semana que puedas: suma sola y guarda tu progreso"), e=[
  E("Son mil trescientossetentaiocho euros y cada semana eliges tú cuánto guardas.", "Son 1.378 euros y cada semana eliges tú cuánto guardas.", [P("tablero", "las 52 casillas llenándose sin orden", 2.4, datos=SEM(todas=1))], C("52 SEMANAS SIN ORDEN", "1.378 €", "cada semana eliges tú", **GO)),
  E("El reto de siempre tiene una trampa y al final tienes este tablero gratis.", "El reto de siempre tiene una trampa y al final tienes este tablero gratis.", [P("susurrar", "tiene trampa, te la cuento", "trampa", entorno="lavanderia"), P("tablero", "el tablero que te llevas", en="final", datos=SEM(tacha=[5, 12, 30]))], G("TABLERO GRATIS", "LUNES", "gratis.", en="final")),
  E("En el de siempre empiezas por un euro y lo más caro te cae en diciembre.", None, [P("tablero", "las cuatro últimas, las más caras", "diciembre.", datos=SEM(yaFins=48, tacha=[49, 50, 51, 52]))], V("LAS 4 PRIMERAS Y LAS 4 ÚLTIMAS", ["En enero", "10 €"], ["En diciembre", "202 €"], en="euro", b_en="diciembre.")),
  E("Son más de doscientos euros justo el mes de los regalos.", "Son más de 200 euros justo el mes de los regalos.", [P("arbol", "diciembre ya tiene sus gastos", "200", datos=dict(cartel="202 €"))], C("SOLO EN DICIEMBRE", "202 €", "semanas 49 a 52", en="200", sub_en="mes")),
  E("Aquí tachas el que puedas. Si vas justo guardas tres euros y si acabas de cobrar cuarentaisiete.", "Aquí tachas el que puedas. Si vas justo guardas 3 euros y si acabas de cobrar 47.", [P("tablero", "semana justa: el tres", "3", datos=SEM(ya=[5, 12, 30, 41], tacha=[3], gran=3)), P("tablero", "semana de cobro: el cuarenta y siete", "47.", en="acabas", datos=SEM(ya=[5, 12, 30, 41, 3], tacha=[47], gran=47))], V("ESTA SEMANA", ["Vas justo", "3 €"], ["Has cobrado", "47 €"], en="3", b_en="47.")),
  E("Cuando no quede ninguna has guardado lo mismo pero sin ahogarte en Navidad.", None, [P("celebrar", "tablero completo sin ahogos", "mismo", entorno="salon")], C("MISMO TOTAL", "1.378 €", "a la mitad: 689 €", en="mismo", sub_en="Navidad.")),
  E("Comenta lunes y te llega gratis. ¿Esta vez lo acabas?", "Comenta «LUNES» y te llega gratis. ¿Esta vez lo acabas?", [P("tablero", "el tablero vacío: te toca", "acabas?", datos=SEM())], G("TABLERO GRATIS", "LUNES", "Comenta"))],
 cap="""El reto de siempre va de 1 € a 52 €, y las cuatro semanas más caras (202 €) caen en diciembre. Aquí las 52 casillas son las mismas, pero cada semana tachas la que puedas.

¿Vas justo? El 3. ¿Acabas de cobrar? El 47. Al final suman lo mismo: 1.378 €. A la mitad, 689 €.

Un consejo: no dejes todas las altas para el final. Es ahorro, no inversión: no da rentabilidad.

📩 Comenta LUNES y te llega el tablero gratis por mensaje privado.

¿Lo has intentado alguna vez? ¿Hasta cuándo aguantaste? 👇

#retodeahorro #52semanas #ahorro2027 #finanzaspersonales

Cálculo propio: 1 + 2 + … + 52 = 1.378 €; semanas 49 a 52, 202 €."""),

"sobres": dict(dia=1, idea="Un sueldo de 1.500 € repartido en ocho sobres: los dos últimos, ahorro y sustos, son 3.000 € al año.", portada=("8 sobres", "1.500 €"), tema="oro", icono="mail-open", kicker="TU SUELDO",
 linea="1.500 € de sueldo en 8 sobres: así acabas el año con hasta 3.000 € ahorrados ✉️", canvia="tema nou: el sou en 8 sobres", pal="COLCHÓN",
 regalo=dict(regalo="tu sueldo en 8 sobres", web="util.html?v=sobres8", web_desc="Pon tu sueldo, mueve los 8 sobres y mira cuánto queda al año"), e=[
  E("Con tu sueldo en ocho sobres puedes acabar el año con tres mil euros.", "Con tu sueldo en 8 sobres puedes acabar el año con 3.000 euros.", [P("sobres8", "ocho sobres cerrados que se van llenando", "3.000", datos=dict(s=S8, abre=0, hasta=8, buit=1))], V("TU SUELDO EN 8 SOBRES", ["Un ejemplo", "1.500 €"], ["Al acabar el año", "3.000 €"], en=-.5, b_en=-.4)),
  E("Vamos con mil quinientos euros. Al final tienes la calculadora gratis con el tuyo.", "Vamos con 1.500 euros. Al final tienes la calculadora gratis con el tuyo.", [P("portatil", "la calculadora con tu sueldo", "calculadora", entorno="oficina")], G("CALCULADORA GRATIS", "COLCHÓN", "gratis", en="final")),
  E("Para el piso cuatrocientoscincuenta. Para comer doscientoscincuenta.", "Para el piso 450. Para comer 250.", [P("sobres8", "piso y comida", "250.", datos=dict(s=S8, abre=0, hasta=2))], V("LO QUE NO SE MUEVE", ["Piso", "450 €"], ["Comida", "250 €"], en="450.", b_en="250.")),
  E("Cien para luz y móvil y otros cien para moverte.", "100 para luz y móvil y otros 100 para moverte.", [P("sobres8", "luz, móvil y transporte", "moverte.", datos=dict(s=S8, abre=2, hasta=4))], V("LOS RECIBOS", ["Luz y móvil", "100 €"], ["Moverte", "100 €"], en="100", b_en="100#2")),
  E("Cientocincuenta para salir y doscientos para ropa y salud.", "150 para salir y 200 para ropa y salud.", [P("sobres8", "lo que te gusta y lo que toca", "salud.", datos=dict(s=S8, abre=4, hasta=6))], V("TU VIDA", ["Salir", "150 €"], ["Ropa y salud", "200 €"], en="150", b_en="200")),
  E("Y ahora los dos importantes. Cientocincuenta para ahorrar y cien para los sustos.", "Y ahora los 2 importantes. 150 para ahorrar y 100 para los sustos.", [P("dedo_arriba", "atención: estos dos", "importantes.", entorno="cocina"), P("sobres8", "ahorro y sustos, en grande", "sustos.", en="150", datos=dict(s=S8, abre=6, hasta=8, foco=[7, 8]))], V("LOS DOS QUE NO SE TOCAN", ["Ahorro", "150 €"], ["Sustos", "100 €"], en="150", b_en="100")),
  E("Si no abres esos dos en todo el año son tres mil euros.", "Si no abres esos 2 en todo el año son 3.000 euros.", [P("hucha", "doce meses de esos dos sobres", "3.000", datos=dict(n=8, euros="3.000 €", txt="250"))], C("250 € × 12 MESES", "3.000 €", "si no abres esos dos", en="3.000", sub_en="euros.")),
  E("Comenta colchón y te llega gratis. ¿Qué sobre te costaría más?", "Comenta «COLCHÓN» y te llega gratis. ¿Qué sobre te costaría más?", [P("sobres8", "los ocho a la vista: ¿cuál es el tuyo?", "sobre", datos=dict(s=S8, abre=8))], G("CALCULADORA GRATIS", "COLCHÓN", "Comenta"))],
 cap="""Un ejemplo con 1.500 € limpios:

1. Piso: 450 €
2. Comida: 250 €
3. Luz y móvil: 100 €
4. Moverte: 100 €
5. Salir: 150 €
6. Ropa y salud: 200 €
7. Ahorro: 150 €
8. Sustos: 100 €

Los dos últimos son 250 € al mes. Si no los abres en todo el año, 3.000 €. Si tu alquiler se lleva más, empieza bajando el sobre de salir, no el de ahorro. Vale igual con sobres de papel que con cuentas separadas.

📩 Comenta COLCHÓN y te llega la calculadora gratis por mensaje privado: pones tu sueldo y mueves los sobres.

¿Qué sobre te costaría más respetar? 👇

#metododelossobres #presupuesto #ahorro2027 #finanzaspersonales

El reparto es un ejemplo, no una recomendación para tu caso."""),

"sesenta": dict(dia=1, idea="Un reto corto: 60 días, del 1 al 60, y se acaba. 1.830 €.", portada=("60 días y listo", "1.830 €"), tema="oro", icono="timer", kicker="RETOS DE AHORRO 2027",
 linea="Reto de 60 días: 1.830 € ahorrados y no dura todo el año ⏳", canvia="tema nou: 60 dies i s’acaba", pal="FECHA",
 regalo=dict(regalo="el tablero de los 60 días", web="casillas.html?v=sesenta", web_desc="Marcas un día cada noche: suma solo y guarda tu progreso"), e=[
  E("Son mil ochocientostreinta euros y este reto se acaba en sesenta días.", "Son 1.830 euros y este reto se acaba en 60 días.", [P("tablero", "sesenta casillas y se acabó", 2.4, datos=SES(todas=1, orden=1))], C("RETO DE 60 DÍAS", "1.830 €", "y se acaba", **GO)),
  E("No tienes que aguantar todo el año y al final tienes el tablero gratis.", None, [P("negar", "nada de doce meses", "año", entorno="gimnasio"), P("tablero", "el tablero que te llevas", en="final", datos=SES(tacha=[1, 2, 3]))], G("TABLERO GRATIS", "FECHA", "gratis.", en="final")),
  E("El primer día guardas un euro. El segundo dos y el último sesenta.", "El primer día guardas 1 euro. El segundo 2 y el último 60.", [P("tablero", "el uno y el dos", "2", datos=SES(tacha=[1, 2], gran=2)), P("tablero", "y el sesenta", "60.", en="último", datos=SES(yaFins=59, tacha=[60], gran=60))], V("CADA DÍA, SU NÚMERO", ["Día 1", "1 €"], ["Día 60", "60 €"], en="1", b_en="60.")),
  E("Al acabar el primer mes ya llevas cuatrocientossesentaicinco euros.", "Al acabar el primer mes ya llevas 465 euros.", [P("tablero", "medio tablero", "465", datos=SES(todas=1, fins=30, euros="465 €"))], C("DÍA 30", "465 €", "la mitad de los días", en="465", sub_en="euros.")),
  E("El segundo mes cuesta más. Por eso hay quien empieza por el sesenta el día que cobra y va bajando.", "El segundo mes cuesta más. Por eso hay quien empieza por el 60 el día que cobra y va bajando.", [P("cara", "ojo con el segundo mes", entorno="supermercado", expresion="preocupado"), P("tablero", "al revés: del sesenta hacia abajo", "bajando.", en="Por", datos=SES(tacha=[60, 59, 58, 57, 56, 55]))], V("DAY", ["", ""], ["", ""])),
  E("Si es mucho lo haces a la mitad y son novecientosquince euros.", "Si es mucho lo haces a la mitad y son 915 euros.", [P("dos_botes", "entero o a la mitad", "915", datos=dict(a=["Entero", "1.830 €"], b=["A la mitad", "915 €"]))], V("A TU RITMO", ["Entero", "1.830 €"], ["A la mitad", "915 €"], en="Si", b_en="915")),
  E("Comenta fecha y te llega gratis. ¿Qué día empiezas?", "Comenta «FECHA» y te llega gratis. ¿Qué día empiezas?", [P("tablero", "vacío: ¿cuándo empiezas?", "día", datos=SES())], G("TABLERO GRATIS", "FECHA", "Comenta"))],
 cap="""El día 1 guardas 1 €; el día 2, 2 €; el día 60, 60 €. En 60 días son 1.830 €. Si empiezas el 1 de enero, el 1 de marzo has acabado.

Lo difícil: el primer mes son 465 € y el segundo, 1.365 €. Dos salidas: empezar por el 60 el día que cobras e ir bajando, o hacerlo a la mitad (915 €).

Es ahorro, no inversión: no da rentabilidad.

📩 Comenta FECHA y te llega el tablero gratis por mensaje privado.

¿Qué día empiezas? 👇

#retodeahorro #ahorro2027 #ahorrardinero #finanzaspersonales

Cálculo propio: 1 + 2 + … + 60 = 1.830 €."""),

"medias": dict(dia=1, idea="Pagar a medias con sueldos distintos no cuesta lo mismo a los dos: cada uno pone la mitad de lo que gana.", portada=("¿A medias?", "1.200 € o 400 €"), tema="claro", icono="scale", kicker="EN PAREJA",
 linea="Gastos a medias en pareja: a uno le quedan 1.200 € y al otro 400 € 😳", canvia="tema nou: pagar a mitges amb sous diferents", pal="FINDE",
 regalo=dict(regalo="la calculadora de gastos en pareja", web="util.html?v=medias", web_desc="Poned los dos sueldos y los gastos: cuánto pone cada uno y cuánto le queda"), e=[
  E("Pagáis a medias y a uno le quedan mil doscientos euros y al otro cuatrocientos.", "Pagáis a medias y a uno le quedan 1.200 euros y al otro 400.", [P("torres", "lo que le queda a cada uno", "400.", datos=dict(titulo="LO QUE OS QUEDA", a=["Uno", "1.200 €", 1200], b=["El otro", "400 €", 400]))], V("A MEDIAS", ["A uno le quedan", "1.200 €"], ["Y al otro", "400 €"], en=-.5, b_en=-.4)),
  E("Parece justo hasta que miras los sueldos. Al final tenéis la calculadora gratis.", None, [P("balanza", "parece equilibrado", "justo", entorno="salon", a=["Uno", "800 €"], b=["El otro", "800 €"])], G("CALCULADORA GRATIS", "FINDE", "gratis.", en="final")),
  E("Uno gana dos mil y el otro mil doscientos. La casa cuesta mil seiscientos.", "Uno gana 2.000 y el otro 1.200. La casa cuesta 1.600.", [P("torres", "dos sueldos distintos", "1.200.", datos=dict(titulo="LO QUE GANÁIS", a=["Uno", "2.000 €", 2000], b=["El otro", "1.200 €", 1200])), P("lavadora", "los gastos de la casa", "1.600.", en="La", datos=dict(sello="1.600 €"))], V("DOS SUELDOS", ["Uno gana", "2.000 €"], ["El otro", "1.200 €"], en="2.000", b_en="1.200.")),
  E("A uno se le va el cuarenta por ciento del sueldo y al otro el sesentaisiete.", "A uno se le va el 40 por ciento del sueldo y al otro el 67.", [P("torres", "el mismo recibo pesa distinto", "67.", datos=dict(titulo="PARTE DEL SUELDO QUE SE VA", a=["Uno", "40 %", 40], b=["El otro", "67 %", 67]))], V("LOS MISMOS 800 €", ["Son el", "40 %"], ["Y para el otro, el", "67 %"], en="40", b_en="67.")),
  E("Hay otra manera. Cada uno pone la mitad de lo que gana.", None, [P("torres", "cada uno, la mitad de lo suyo", "mitad", datos=dict(titulo="LA MITAD DE CADA SUELDO", a=["De 2.000 €", "1.000 €", 1000], b=["De 1.200 €", "600 €", 600]))], V("LA MITAD DE CADA SUELDO", ["Uno pone", "1.000 €"], ["El otro", "600 €"], en="mitad", b_en="gana.")),
  E("La casa se paga igual. Ahora a uno le quedan mil euros y al otro seiscientos.", "La casa se paga igual. Ahora a uno le quedan 1.000 euros y al otro 600.", [P("torres", "ahora la diferencia es la de los sueldos", "600.", datos=dict(titulo="LO QUE OS QUEDA AHORA", a=["Uno", "1.000 €", 1000], b=["El otro", "600 €", 600]))], V("AHORA OS QUEDA", ["A uno", "1.000 €"], ["Al otro", "600 €"], en="1.000", b_en="600.")),
  E("Comenta finde y te llega gratis. ¿Vosotros cómo lo hacéis?", "Comenta «FINDE» y te llega gratis. ¿Vosotros cómo lo hacéis?", [P("abrir_brazos", "¿y vosotros?", entorno="cafeteria")], G("CALCULADORA GRATIS", "FINDE", "Comenta"))],
 cap="""Un ejemplo: uno gana 2.000 € y el otro 1.200 €. La casa cuesta 1.600 €.

A medias, 800 € cada uno: es el 40 % de un sueldo y el 67 % del otro. A uno le quedan 1.200 € y al otro 400 €.

Si cada uno pone la mitad de lo que gana (1.000 € y 600 €), la casa se paga igual y quedan 1.000 € y 600 €. En vuestro caso no tiene por qué ser la mitad: es el mismo porcentaje para los dos.

No hay una única forma justa. Lo importante es hablarlo con las cifras delante, y el fin de semana es buen momento.

📩 Comenta FINDE y te llega la calculadora gratis por mensaje privado.

¿Vosotros cómo lo hacéis: a medias, en proporción o todo junto? 👇

#dineroenpareja #gastoscompartidos #finanzaspersonales #ahorro

Cálculo propio con un ejemplo."""),

"nivel": dict(dia=1, idea="Cuatro niveles de ahorro diario y lo que suma cada uno en un año.", portada=("¿Cuál es tu nivel?", "de 365 € a 3.650 €"), tema="oro", icono="chart-no-axes-column-increasing", kicker="AHORRO AL DÍA",
 linea="Cuánto ahorras en un año según lo que guardas al día: de 365 € a 3.650 € 📈", canvia="tema nou: 4 nivells, d’1 a 10 € al dia", pal="CALENDARIO",
 regalo=dict(regalo="la calculadora de tu nivel de ahorro", web="util.html?v=nivel", web_desc="Pon cuánto guardas al día y mira la semana, el mes y el año"), e=[
  E("Hay cuatro niveles de ahorro y el último pasa de tres mil seiscientos euros.", "Hay 4 niveles de ahorro y el último pasa de 3.600 euros.", [P("fichas", "cuatro niveles; el último, tapado", 2.0, datos=dict(f=NIV, vistos=1, foco=3))], C("4 NIVELES", "+3.600 €", "el último, en un año", **GO)),
  E("Busca el tuyo y al final tienes la calculadora gratis.", None, [P("saludar", "quédate, hay regalo", entorno="biblioteca")], G("CALCULADORA GRATIS", "CALENDARIO", "gratis.", en="final")),
  E("Con un euro al día tienes trescientossesentaicinco euros.", "Con 1 euro al día tienes 365 euros.", [P("fichas", "nivel uno", "365", datos=dict(f=NIV, vistos=0, abre=1))], C("NIVEL 1 · 1 € AL DÍA", "365 €", "al año", en="365", sub_en="euros.")),
  E("Con tres euros al día ya pasas de mil.", "Con 3 euros al día ya pasas de 1.000.", [P("fichas", "nivel dos", "1.000.", datos=dict(f=NIV, vistos=1, abre=1))], C("NIVEL 2 · 3 € AL DÍA", "1.095 €", "al año", en="1.000.", sub_en="1.000.")),
  E("Con cinco euros son mil ochocientosveinticinco euros.", "Con 5 euros son 1.825 euros.", [P("fichas", "nivel tres", "1.825", datos=dict(f=NIV, vistos=2, abre=1))], C("NIVEL 3 · 5 € AL DÍA", "1.825 €", "al año", en="1.825", sub_en="euros.#2")),
  E("Y con diez euros al día son tres mil seiscientoscincuenta euros.", "Y con 10 euros al día son 3.650 euros.", [P("fichas", "nivel cuatro", "3.650", datos=dict(f=NIV, vistos=3, abre=1)), P("celebrar", "el nivel máximo", en="euros.#2", entorno="habitacion")], C("NIVEL 4 · 10 € AL DÍA", "3.650 €", "al año", en="3.650", sub_en="euros.#2")),
  E("Empieza por el que aguantes un mes entero y sube cuando ya ni lo notes.", None, [P("calendario_pared", "un mes entero al mismo nivel", "entero", datos=dict(mes=1, hasta=31)), P("fichas", "y subes un nivel", "notes.", en="sube", datos=dict(f=NIV, todas=1, foco=1))], C("EL TRUCO", "Un mes", "y subes de nivel", en="mes", sub_en="sube")),
  E("Comenta calendario y te llega gratis. ¿En qué nivel empiezas tú?", "Comenta «CALENDARIO» y te llega gratis. ¿En qué nivel empiezas tú?", [P("fichas", "los cuatro, para elegir", "nivel", datos=dict(f=NIV, todas=1))], G("CALCULADORA GRATIS", "CALENDARIO", "Comenta"))],
 cap="""Nivel 1: 1 € al día → 365 € al año
Nivel 2: 3 € al día → 1.095 €
Nivel 3: 5 € al día → 1.825 €
Nivel 4: 10 € al día → 3.650 €

Empieza por el que aguantes un mes entero sin pensar. Cuando ya no lo notes, sube uno. Lo más cómodo es una transferencia automática el día de cobro: 30 €, 90 €, 150 € o 300 € al mes.

Es ahorro, no inversión: no da rentabilidad.

📩 Comenta CALENDARIO y te llega la calculadora gratis por mensaje privado.

¿En qué nivel empiezas tú? 👇

#ahorrardinero #ahorro2027 #habitos #finanzaspersonales

Cálculo propio: euros al día × 365."""),

"tabla": dict(dia=2, idea="Una tabla de 12 meses para dos: cada mes tiene su cifra según lo que cuesta ese mes.", portada=("Tabla en pareja", "6.000 €"), tema="claro", icono="table-2", kicker="EN PAREJA 2027",
 linea="6.000 € en pareja en 2027 con una tabla de 12 meses 💛", canvia="tema nou: taula de 12 mesos en parella", pal="CALENDARIO",
 regalo=dict(regalo="la tabla de 12 meses en pareja", web="casillas.html?v=tabla6000", web_desc="Marcáis cada mes: suma sola y guarda vuestro progreso"), e=[
  E("Son seis mil euros en pareja con una tabla de doce meses.", "Son 6.000 euros en pareja con una tabla de 12 meses.", [P("taula12", "la tabla llenándose mes a mes", 2.2, datos=dict(titol="2027 EN PAREJA", v=T12, fins=12))], C("EN PAREJA 2027", "6.000 €", "una tabla, 12 meses", **GO)),
  E("Cada mes tiene su cifra y al final la tenéis gratis.", None, [P("taula12", "enero y febrero", "cifra", datos=dict(titol="2027 EN PAREJA", v=T12, fins=2)), P("saludar", "os la lleváis", en="final", entorno="cocina")], G("TABLA GRATIS", "CALENDARIO", "gratis.", en="final")),
  E("Enero empieza suave con trescientos euros entre los dos.", "Enero empieza suave con 300 euros entre los 2.", [P("taula12", "enero, trescientos", "300", datos=dict(titol="2027 EN PAREJA", v=T12, ya=1, foco=[1], euros="150 € cada uno"))], C("ENERO", "300 €", "150 € cada uno", en="300", sub_en="entre")),
  E("Junio y diciembre son ochocientos porque hay quien cobra paga extra.", "Junio y diciembre son 800 porque hay quien cobra paga extra.", [P("taula12", "los dos meses de paga", "800", datos=dict(titol="2027 EN PAREJA", v=T12, ya=5, foco=[6, 12]))], C("JUNIO Y DICIEMBRE", "800 €", "con la paga extra", en="800", sub_en="paga")),
  E("Y en agosto bajáis a trescientos que también hay que ir a la playa.", "Y en agosto bajáis a 300 que también hay que ir a la playa.", [P("bote_playa", "agosto, vacaciones", "300", datos=dict(cartel="300 €", bote="AGOSTO"))], C("AGOSTO", "300 €", "mes de vacaciones", en="300", sub_en="playa.")),
  E("A mitad de año ya tenéis dos mil novecientos euros.", "A mitad de año ya tenéis 2.900 euros.", [P("taula12", "seis meses hechos", "2.900", datos=dict(titol="2027 EN PAREJA", v=T12, fins=6, euros="2.900 €"))], C("A FINALES DE JUNIO", "2.900 €", "entre los dos", en="2.900", sub_en="euros.")),
  E("¿Es mucho? Con la mitad cada mes son tres mil euros.", "¿Es mucho? Con la mitad cada mes son 3.000 euros.", [P("encogerse", "si aprieta, a la mitad", entorno="supermercado"), P("dos_botes", "entera o a la mitad", "3.000", en="Con", datos=dict(a=["Entera", "6.000 €"], b=["A la mitad", "3.000 €"]))], V("A VUESTRO RITMO", ["Entera", "6.000 €"], ["A la mitad", "3.000 €"], en="Es", b_en="3.000")),
  E("Comenta calendario y te llega gratis. ¿En qué os gastaríais los seis mil?", "Comenta «CALENDARIO» y te llega gratis. ¿En qué os gastaríais los 6.000?", [P("taula12", "la tabla vacía: os toca", "gastaríais", datos=dict(titol="2027 EN PAREJA", v=T12))], G("TABLA GRATIS", "CALENDARIO", "Comenta"))],
 cap="""La tabla, entre los dos:

Enero 300 € · Febrero 400 € · Marzo 400 €
Abril 500 € · Mayo 500 € · Junio 800 €
Julio 500 € · Agosto 300 € · Septiembre 400 €
Octubre 500 € · Noviembre 600 € · Diciembre 800 €

Total: 6.000 €, 3.000 € por persona. Junio y diciembre son más altos por las pagas extra; si las cobráis prorrateadas, poned 500 € todos los meses y sale lo mismo. A la mitad, 3.000 €.

Es ahorro, no inversión: no da rentabilidad.

📩 Comenta CALENDARIO y te llega la tabla gratis por mensaje privado.

Etiqueta a tu pareja: ¿en qué os gastaríais los 6.000? 👇

#ahorroenpareja #retodeahorro #ahorro2027 #finanzaspersonales

Cálculo propio."""),

"botella": dict(dia=2, idea="Una botella de agua como hucha: cuánto cabe de verdad con monedas de 2 € y cuánto tardas en llenarla.", portada=("En una botella", "+1.000 €"), tema="oro", icono="milk", kicker="RETOS DE AHORRO 2027",
 linea="Una botella de agua llena de monedas de 2 €: caben más de 1.000 € 🍶", canvia="tema nou: ampolla plena de monedes de 2 €", pal="COLCHÓN",
 regalo=dict(regalo="el contador de tu botella", web="contador.html?v=botella", web_desc="Apuntas las monedas de cada día y ves cuánto llevas"), e=[
  E("En una botella de agua caben más de mil euros solo con monedas de dos.", "En una botella de agua caben más de 1.000 euros solo con monedas de 2.", [P("botella", "la botella llenándose de monedas", 2.4, datos=dict(de=.12, a=.95))], C("UNA BOTELLA DE AGUA", "+1.000 €", "con monedas de 2 €", **GO)),
  E("Tiene que ser de litro y medio y al final tienes el contador gratis.", None, [P("mirar_objeto", "el contador, en el móvil", entorno="cocina", objeto=dict(tipo="movil", titulo="MI|BOTELLA", cifra="1.460 €"))], G("CONTADOR GRATIS", "COLCHÓN", "gratis.", en="final")),
  E("Haz una ranura arriba porque la moneda no entra por la boca.", None, [P("botella", "la ranura, marcada", "ranura", datos=dict(de=0, a=0, ranura=1))], V("NO ENTRA POR LA BOCA", ["Moneda de 2 €", "25,75 mm"], ["Boca", "22 mm"], en="ranura", b_en="boca.")),
  E("Echa dos monedas cada día. En un año son mil cuatrocientossesenta euros.", "Echa 2 monedas cada día. En un año son 1.460 euros.", [P("moneda2", "dos monedas al día", "monedas", datos=dict(n=7, euros="+4 €")), P("botella", "un año después", "1.460", en="En", datos=dict(de=.3, a=.97, euros="1.460 €"))], C("2 MONEDAS AL DÍA", "1.460 €", "en un año", en="1.460", sub_en="euros.")),
  E("Y pesa unos seis kilos. Tampoco es fácil sacarla de casa para gastarla.", "Y pesa unos 6 kilos. Tampoco es fácil sacarla de casa para gastarla.", [P("botella", "llena y pesada", "6", datos=dict(de=.97, a=.97, pes="6 kg")), P("encogerse", "a ver quién la mueve", en="tampoco", entorno="salon")], C("730 MONEDAS", "6 kg", "8,5 g cada una", en="6", sub_en="casa")),
  E("¿Pagas con el móvil? Cada noche pasas cuatro euros a una cuenta aparte.", "¿Pagas con el móvil? Cada noche pasas 4 euros a una cuenta aparte.", [P("mirar_movil", "la botella digital", "4", entorno="habitacion")], C("SIN EFECTIVO", "4 €", "cada noche, a otra cuenta", en="4", sub_en="cuenta")),
  E("Comenta colchón y te llega gratis. ¿Qué harías el día que la abras?", "Comenta «COLCHÓN» y te llega gratis. ¿Qué harías el día que la abras?", [P("botella", "la botella vacía: te toca", "abras?", datos=dict(de=0, a=.08))], G("CONTADOR GRATIS", "COLCHÓN", "Comenta"))],
 cap="""Una botella de litro y medio, una ranura en la parte de arriba (la moneda mide 25,75 mm y no entra por la boca) y dos monedas de 2 € al día. En un año son 730 monedas: 1.460 € y unos 6 kilos.

¿Dos al día es mucho? Con una son 730 €. ¿No usas efectivo? Pasa esos euros cada noche a una cuenta aparte.

Cuidado al cortar el plástico, y cuando la llenes, al banco: pregunta antes si cobran por contar monedas. Es ahorro, no inversión: no da rentabilidad.

📩 Comenta COLCHÓN y te llega el contador gratis por mensaje privado.

¿Qué harías el día que la abras? 👇

#retodeahorro #hucha #ahorro2027 #finanzaspersonales

Cálculo propio: 730 monedas ocupan algo más de la mitad del volumen; sueltas dejan huecos, así que el máximo exacto depende de la botella."""),

"carton": dict(dia=2, idea="Un cartón de 25 casillas: cada línea completa son 200 € y un premio pequeño.", portada=("25 casillas", "1.000 €"), tema="oro", icono="grid-3x3", kicker="RETOS DE AHORRO 2027",
 linea="1.000 € con un cartón de 25 casillas: cada línea tiene premio 🎯", canvia="tema nou: cartró de 25 caselles amb premi per línia", pal="LUNES",
 regalo=dict(regalo="el cartón de las 25 casillas", web="casillas.html?v=carton", web_desc="Tachas casillas, cierras líneas y guarda tu progreso"), e=[
  E("Son mil euros solo con un cartón de veinticinco casillas.", "Son 1.000 euros solo con un cartón de 25 casillas.", [P("tablero", "el cartón entero llenándose", 2.2, datos=CAR(todas=1))], C("SOLO 25 CASILLAS", "1.000 €", "y cada línea tiene premio", **GO)),
  E("Cada línea que cierras tiene premio y al final tienes el cartón gratis.", None, [P("aplaudir", "premio por línea", "premio", entorno="biblioteca"), P("tablero", "el cartón que te llevas", en="final", datos=CAR(tacha=[3, 7]))], G("CARTÓN GRATIS", "LUNES", "gratis.", en="final")),
  E("Las casillas van de veinte a sesenta euros y tachas la que puedas.", "Las casillas van de 20 a 60 euros y tachas la que puedas.", [P("tablero", "una de veinte", "20", datos=CAR(tacha=[1], gran=1)), P("tablero", "y una de sesenta", "60", en="a", datos=CAR(ya=[1], tacha=[5], gran=5))], V("ELIGES TÚ", ["La más suave", "20 €"], ["La más alta", "60 €"], en="20", b_en="60")),
  E("Con una cada dos semanas lo acabas a principios de diciembre.", "Con 1 cada 2 semanas lo acabas a principios de diciembre.", [P("calendario_pared", "una cada dos semanas", "semanas", datos=dict(mes=1, tacha=[1, 15, 29]))], C("UNA CADA DOS SEMANAS", "3 dic.", "última casilla", en="semanas", sub_en="diciembre.")),
  E("Cada línea son doscientos euros y ahí te das un premio pequeño.", "Cada línea son 200 euros y ahí te das un premio pequeño.", [P("tablero", "primera línea completa", "200", datos=CAR(tacha=[1, 2, 3, 4, 5], euros="200 €")), P("cartera", "un premio pequeño", en="premio", entorno="cocina")], C("LÍNEA COMPLETA", "200 €", "y un premio pequeño", en="200", sub_en="premio")),
  E("¿Mil es mucho? A la mitad son quinientos.", "¿1.000 es mucho? A la mitad son 500.", [P("dos_botes", "entero o a la mitad", "500.", datos=dict(a=["Entero", "1.000 €"], b=["A la mitad", "500 €"]))], V("A TU RITMO", ["Entero", "1.000 €"], ["A la mitad", "500 €"], en="1.000", b_en="500.")),
  E("Comenta lunes y te llega gratis. ¿Qué premio te darías?", "Comenta «LUNES» y te llega gratis. ¿Qué premio te darías?", [P("tablero", "el cartón vacío: te toca", "premio", datos=CAR())], G("CARTÓN GRATIS", "LUNES", "Comenta"))],
 cap="""25 casillas de 20, 30, 40, 50 y 60 €. Cada dos semanas tachas la que puedas y guardas ese dinero. Las 25 suman 1.000 €.

Cada línea completa son 200 € y se celebra: un café, una peli, algo pequeño que no salga de lo ahorrado. Si empiezas el 1 de enero, la última cae el 3 de diciembre.

¿Es mucho? A la mitad, de 10 a 30 € por casilla: 500 €. Es ahorro, no inversión: no da rentabilidad.

📩 Comenta LUNES y te llega el cartón gratis por mensaje privado.

¿Qué premio te darías en la primera línea? 👇

#retodeahorro #ahorro2027 #ahorrardinero #finanzaspersonales

Cálculo propio: 5 × (20 + 30 + 40 + 50 + 60) = 1.000 €."""),

"cuentas": dict(dia=2, idea="Tres cuentas en pareja: la tuya, la suya y la común, con 100 € de cada uno que no se tocan.", portada=("3 cuentas", "2.400 €"), tema="claro", icono="credit-card", kicker="EN PAREJA",
 linea="Tres cuentas en pareja y 2.400 € guardados al año sin preguntar quién paga 💳", canvia="tema nou: el sistema de 3 comptes en parella", pal="FINDE",
 regalo=dict(regalo="el plan de las 3 cuentas", web="util.html?v=tres", web_desc="Poned sueldos y gastos: cuánto pasa cada uno a la común y cuánto se queda"), e=[
  E("Con tres cuentas en pareja podéis guardar dos mil cuatrocientos euros al año.", "Con 3 cuentas en pareja podéis guardar 2.400 euros al año.", [P("fichas", "tres cuentas y una importante", "2.400", datos=dict(f=CTA3, todas=1, foco=1))], C("3 CUENTAS EN PAREJA", "2.400 €", "guardados al año", **GO)),
  E("La tuya la suya y la de los dos. Al final tenéis la calculadora gratis.", "La tuya la suya y la de los 2. Al final tenéis la calculadora gratis.", [P("contar_dedos", "una, dos y tres", "tuya", entorno="cocina")], G("CALCULADORA GRATIS", "FINDE", "gratis.", en="final")),
  E("El día que cobráis cada uno pasa su parte a la común.", None, [P("mirar_movil", "la transferencia del día de cobro", "pasa", entorno="oficina"), P("fichas", "todo va a la del medio", "común.", en="parte", datos=dict(f=CTA3, todas=1, foco=1))], C("DÍA DE COBRO", "A la común", "cada uno, su parte", en="pasa", sub_en="parte")),
  E("De ahí salen el alquiler la luz y las cenas y nadie pregunta quién paga.", None, [P("pagar", "la cena, con la tarjeta común", "cenas", entorno="cafeteria", cifra="42 €")], dict(tipo="lista", titulo="LO PAGA LA COMÚN", lineas=[["Alquiler", "✓", "alquiler"], ["Luz", "✓", "luz"], ["Cenas", "✓", "cenas"]])),
  E("Y cada mes cien euros de cada uno se quedan ahí sin tocar.", "Y cada mes 100 euros de cada uno se quedan ahí sin tocar.", [P("hucha", "cien y cien", "100", datos=dict(n=5, euros="100 € + 100 €", txt="200"))], C("CADA MES", "200 €", "100 € de cada uno", en="100", sub_en="uno")),
  E("Lo que queda en la tuya es tuyo y no se dan explicaciones.", None, [P("fichas", "la tuya es tuya", "tuyo", datos=dict(f=CTA3, todas=1, foco=0)), P("susurrar", "sin explicaciones", en="explicaciones.", entorno="salon")], C("LA TUYA", "Es tuya", "sin dar explicaciones", en="tuyo", sub_en="explicaciones.")),
  E("Comenta finde y te llega gratis. ¿Lo tenéis todo junto o separado?", "Comenta «FINDE» y te llega gratis. ¿Lo tenéis todo junto o separado?", [P("balanza", "junto o separado", "separado?", entorno="habitacion", a=["Todo", "junto"], b=["Todo", "separado"])], G("CALCULADORA GRATIS", "FINDE", "Comenta"))],
 cap="""La tuya, la suya y la de los dos.

1. El día de cobro, cada uno pasa su parte a la común: a medias si ganáis parecido, en proporción si no.
2. De la común salen alquiler, luz, compra y cenas.
3. 100 € de cada uno se quedan ahí cada mes sin tocar: 200 € al mes, 2.400 € al año.
4. Lo que queda en la tuya es tuyo.

Antes de abrirla, mirad que no tenga comisiones. Y en una cuenta común, los dos podéis disponer del dinero: habladlo antes.

📩 Comenta FINDE y te llega la calculadora gratis por mensaje privado.

¿Vosotros: todo junto, todo separado o mitad y mitad? 👇

#dineroenpareja #cuentacomun #ahorroenpareja #finanzaspersonales

Cálculo propio: 100 € × 2 × 12 = 2.400 €."""),

"diezmil": dict(dia=2, idea="Una meta enorme dividida hasta que cabe en un día: 10.000 € son 27,40 € al día.", portada=("10.000 € en un año", "27 € al día"), tema="oro", icono="target", kicker="TU META",
 linea="10.000 € en un año son 27,40 € al día: así se parte una meta grande 🎯", canvia="tema nou: 10.000 € dividits per dia", pal="FECHA",
 regalo=dict(regalo="la calculadora de tu meta por día", web="util.html?v=diezmil", web_desc="Pon tu meta y tu fecha: cuánto es al mes, a la semana y al día"), e=[
  E("Diez mil euros en un año son veintisiete euros al día.", "10.000 euros en un año son 27 euros al día.", [P("fichas", "de diez mil a veintisiete", "27", datos=dict(f=META, vistos=1, foco=3))], V("10.000 € EN UN AÑO", ["La meta", "10.000 €"], ["Cada día", "27 €"], en=-.5, b_en=-.4)),
  E("Así ya se puede pensar y al final tienes la calculadora gratis con tu meta.", None, [P("pensar", "así ya se puede pensar", "pensar", entorno="biblioteca")], G("CALCULADORA GRATIS", "FECHA", "gratis", en="final")),
  E("Al mes son ochocientostreintaitrés euros y a la semana cientonoventaidós.", "Al mes son 833 euros y a la semana 192.", [P("fichas", "lo que toca al mes", "833", datos=dict(f=META, vistos=1, abre=1)), P("fichas", "la semana", "192.", en="semana", datos=dict(f=META, vistos=2, abre=1))], V("LO MISMO, MÁS PEQUEÑO", ["Al mes", "833 €"], ["A la semana", "192 €"], en="833", b_en="192.")),
  E("Con un sueldo solo para mucha gente es imposible.", None, [P("negar", "una sola persona no llega", "imposible.", entorno="oficina")], C("CON UN SUELDO DE 1.500 €", "55 %", "de lo que cobras", en="sueldo", sub_en="gente")),
  E("Pero en pareja son menos de catorce euros al día cada uno.", "Pero en pareja son menos de 14 euros al día cada uno.", [P("torres", "lo mismo cada uno", "14", datos=dict(titulo="CADA DÍA", a=["Tú", "13,70 €", 10], b=["Tu pareja", "13,70 €", 10]))], V("EN PAREJA, AL DÍA", ["Tú", "13,70 €"], ["Tu pareja", "13,70 €"], en="14", b_en="cada")),
  E("Y si vais a por cinco mil son menos de siete.", "Y si vais a por 5.000 son menos de 7.", [P("saldo", "la meta, a la mitad", "7.", datos=dict(de=10000, a=5000, txt="5.000 €", base=10000))], C("5.000 € ENTRE LOS DOS", "6,85 €", "al día cada uno", en="7.", sub_en="7.")),
  E("Comenta fecha y te llega gratis. ¿Para qué es tu meta?", "Comenta «FECHA» y te llega gratis. ¿Para qué es tu meta?", [P("fichas", "la escalera de la meta", "meta?", datos=dict(f=META, todas=1))], G("CALCULADORA GRATIS", "FECHA", "Comenta"))],
 cap="""10.000 € asustan. Partidos, menos:

Al mes: 833 €
A la semana: 192 €
Al día: 27,40 €

Con un sueldo de 1.500 € sería más de la mitad: para mucha gente sola no es realista, y no pasa nada. En pareja son 13,70 € al día cada uno; y si la meta es 5.000 €, 6,85 €.

El truco vale para cualquier meta: divide lo que falta entre los días que quedan y mira si cabe. Si no cabe, cambia la fecha o la cifra, no te castigues.

📩 Comenta FECHA y te llega la calculadora gratis por mensaje privado.

¿Para qué es tu meta de 2027? 👇

#metas2027 #ahorrardinero #ahorro2027 #finanzaspersonales

Cálculo propio: 10.000 € ÷ 365 = 27,40 €. Es ahorro, no inversión."""),

"porciento": dict(dia=3, idea="El reto del 1 %: cada mes guardas un 1 % más de tu sueldo, del 1 % en enero al 12 % en diciembre.", portada=("El reto del 1 %", "1.170 €"), tema="oro", icono="percent", kicker="RETOS DE AHORRO 2027",
 linea="El reto del 1 %: empiezas con 15 € al mes y acabas el año con 1.170 € 📈", canvia="tema nou: un 1 % més cada mes", pal="CALENDARIO",
 regalo=dict(regalo="tu tabla del 1 %", web="util.html?v=porciento", web_desc="Pon tu sueldo: cuánto toca cada mes y cuánto llevas"), e=[
  E("Empiezas guardando quince euros y acabas el año con más de mil cien.", "Empiezas guardando 15 euros y acabas el año con más de 1.100.", [P("taula12", "de quince euros a la tabla llena", "1.100.", datos=dict(titol="EL RETO DEL 1 %", v=U12, fins=12))], V("EL RETO DEL 1 %", ["En enero", "15 €"], ["Al acabar el año", "1.170 €"], en=-.5, b_en=-.4)),
  E("Es el reto del uno por ciento y al final tienes tu tabla gratis.", "Es el reto del 1 por ciento y al final tienes tu tabla gratis.", [P("portatil", "la tabla con tu sueldo", "ciento", entorno="cafeteria")], G("TABLA GRATIS", "CALENDARIO", "gratis.", en="final")),
  E("En enero guardas el uno por ciento de tu sueldo. Con mil quinientos son quince euros.", "En enero guardas el 1 por ciento de tu sueldo. Con 1.500 son 15 euros.", [P("saldo", "de mil quinientos, casi nada", "ciento", datos=dict(de=1500, a=1485, txt="−1 %", base=1500)), P("taula12", "enero, quince", "15", en="Con", datos=dict(titol="EL RETO DEL 1 %", v=U12, fins=1, foco=[1]))], C("ENERO · 1 %", "15 €", "de 1.500 €", en="15", sub_en="euros.")),
  E("En febrero guardas el dos y cada mes subes un uno más.", "En febrero guardas el 2 y cada mes subes un 1 más.", [P("taula12", "sube quince euros cada mes", "más.", datos=dict(titol="EL RETO DEL 1 %", v=U12, ya=1, fins=6))], V("CADA MES, 15 € MÁS", ["Febrero · 2 %", "30 €"], ["Marzo · 3 %", "45 €"], en="2", b_en="mes")),
  E("En diciembre ya guardas el doce por ciento y son cientoochenta euros.", "En diciembre ya guardas el 12 por ciento y son 180 euros.", [P("taula12", "diciembre, ciento ochenta", "180", datos=dict(titol="EL RETO DEL 1 %", v=U12, ya=11, fins=12, foco=[12]))], C("DICIEMBRE · 12 %", "180 €", "1.170 € en total", en="180", sub_en="euros.")),
  E("Si te aprieta en Navidad lo haces al revés y acabas con quince.", "Si te aprieta en Navidad lo haces al revés y acabas con 15.", [P("arbol", "diciembre, con regalos", "Navidad", datos=dict(cartel="180 €")), P("taula12", "al revés: diciembre, quince", "15.", en="revés", datos=dict(titol="AL REVÉS", v=U12[::-1], ya=11, fins=12, foco=[12]))], V("EN DICIEMBRE", ["Normal", "180 €"], ["Al revés", "15 €"], en="Navidad", b_en="15.")),
  E("Comenta calendario y te llega gratis. ¿Llegarías al doce por ciento?", "Comenta «CALENDARIO» y te llega gratis. ¿Llegarías al 12 por ciento?", [P("abrir_brazos", "¿tú llegarías?", entorno="lavanderia")], G("TABLA GRATIS", "CALENDARIO", "Comenta"))],
 cap="""En enero guardas el 1 % de tu sueldo; en febrero, el 2 %; en diciembre, el 12 %. Con 1.500 € al mes empiezas con 15 € y cada mes subes 15 €. Al acabar el año, 1.170 €.

Con 1.200 € de sueldo son 936 €; con 2.000 €, 1.560 €. ¿Diciembre te aprieta? Hazlo al revés: empiezas por el 12 % y acabas con el 1 %.

Es ahorro, no inversión: no da rentabilidad.

📩 Comenta CALENDARIO y te llega tu tabla gratis por mensaje privado.

¿Llegarías al 12 %? 👇

#retodeahorro #ahorro2027 #habitos #finanzaspersonales

Cálculo propio: 1 % + 2 % + … + 12 % = 78 % de un sueldo mensual."""),

"papelitos": dict(dia=3, idea="Un juego para los caprichos: siete papelitos con lo que puedes gastar cada día, 50 € a la semana como mucho.", portada=("¿Cuánto gastas hoy?", "7 papelitos"), tema="negro", icono="dices", kicker="JUEGO DE AHORRO",
 linea="7 papelitos deciden cuánto te gastas hoy: 50 € de caprichos a la semana como mucho 🎲", canvia="tema nou: el joc dels 7 paperets", pal="FINDE",
 regalo=dict(regalo="el juego de los 7 papelitos", web="util.html?v=papelitos", web_desc="Sacas un papel al día y te dice cuánto puedes gastar; guarda lo que sobra"), e=[
  E("Siete papelitos deciden cuánto gastas hoy y nunca pasas de cincuenta euros.", "7 papelitos deciden cuánto gastas hoy y nunca pasas de 50 euros.", [P("papelitos", "sale un papel con la cifra de hoy", 1.0, datos=dict(surt="10 €"))], C("¿CUÁNTO GASTAS HOY?", "50 €", "como mucho en una semana", **GO)),
  E("Es un juego para los caprichos y al final lo tienes gratis en el móvil.", None, [P("mirar_objeto", "el juego, en el móvil", entorno="cafeteria", objeto=dict(tipo="movil", titulo="HOY|TOCA", cifra="10 €"))], G("JUEGO GRATIS", "FINDE", "gratis", en="final")),
  E("Dos papeles llevan un cero y dos llevan un cinco. Dos llevan un diez y el último un veinte.", "2 papeles llevan un 0 y 2 llevan un 5. 2 llevan un 10 y el último un 20.", [P("papelitos", "los siete papeles, uno a uno", "20.", datos=dict(dins=["0", "0", "5", "5", "10", "10", "20"]))], C("LOS SIETE SUMAN", "50 €", "0 · 0 · 5 · 5 · 10 · 10 · 20", en="20.", sub_en="20.")),
  E("Cada mañana sacas uno y eso es lo máximo para caprichos.", None, [P("papelitos", "el papel de hoy", "uno", datos=dict(surt="5 €"))], C("CADA MAÑANA", "Uno", "y es tu máximo del día", en="uno", sub_en="máximo")),
  E("¿Ha salido un cero? Hoy café en casa. ¿Un veinte? Guárdalo para la cena.", "¿Ha salido un 0? Hoy café en casa. ¿Un 20? Guárdalo para la cena.", [P("papelitos", "sale cero", "0?", datos=dict(surt="0 €")), P("papelitos", "sale veinte", "20?", en="Un", datos=dict(surt="20 €")), P("aplaudir", "hoy hay cena", en="cena.", entorno="salon")], V("DEPENDE DEL DÍA", ["Café en casa", "0 €"], ["Cena fuera", "20 €"], en="0?", b_en="20?")),
  E("Lo que no gastas va al bote y el lunes vuelves a empezar.", None, [P("hucha", "lo que sobra", "bote", datos=dict(n=4, euros="Lo que sobra", txt="€"))], C("LO QUE SOBRA", "Al bote", "y el lunes, otra vez", en="bote", sub_en="lunes")),
  E("Comenta finde y te llega gratis. ¿Qué harías el día del cero?", "Comenta «FINDE» y te llega gratis. ¿Qué harías el día del 0?", [P("papelitos", "el bote que te espera", "0?", datos=dict(surt="0 €"))], G("JUEGO GRATIS", "FINDE", "Comenta"))],
 cap="""Siete papelitos en un bote: 0, 0, 5, 5, 10, 10 y 20 €. Cada mañana sacas uno y eso es lo máximo que puedes gastar en caprichos (cafés, comida a domicilio, compras tontas). La compra y los recibos van aparte.

Los siete suman 50 €: no puedes pasarte en la semana. Lo que no gastes va al bote y el lunes vuelves a meter los siete.

¿Tu cifra es otra? Cambia los papeles: lo importante es que el máximo lo decidas tú antes de empezar.

📩 Comenta FINDE y te llega el juego gratis por mensaje privado.

¿Qué harías el día que sale cero? 👇

#retodeahorro #gastohormiga #ahorro2027 #finanzaspersonales

Juego de presupuesto: no hay apuestas ni premios."""),

"reglas": dict(dia=3, idea="Cinco reglas del dinero con la cifra que les toca a un sueldo de 1.500 €.", portada=("5 reglas", "sueldo de 1.500 €"), tema="negro", icono="list-checks", kicker="REGLAS DEL DINERO",
 linea="5 reglas del dinero para un sueldo de 1.500 €: guardas 1.800 € al año 📋", canvia="tema nou: 5 regles amb la xifra d’un sou normal", pal="COLCHÓN",
 regalo=dict(regalo="las 5 reglas con tu sueldo", web="util.html?v=reglas", web_desc="Pon tu sueldo y sale la cifra de cada regla, con lista para marcar"), e=[
  E("Con cinco reglas y un sueldo de mil quinientos guardas mil ochocientos euros al año.", "Con 5 reglas y un sueldo de 1.500 guardas 1.800 euros al año.", [P("fichas", "cinco reglas tapadas", "1.800", datos=dict(f=REG, vistos=0, foco=4))], V("5 REGLAS", ["Sueldo", "1.500 €"], ["Guardas al año", "1.800 €"], en=-.5, b_en=-.4)),
  E("La quinta es la que más duele y al final las tienes gratis con tu sueldo.", None, [P("susurrar", "la quinta duele", "duele", entorno="tienda_ropa")], G("TUS REGLAS GRATIS", "COLCHÓN", "gratis", en="final")),
  E("El día que cobras apartas el diez por ciento. Son cientocincuenta euros.", "El día que cobras apartas el 10 por ciento. Son 150 euros.", [P("fichas", "regla uno", "10", datos=dict(f=REG, vistos=0, abre=1)), P("hucha", "ciento cincuenta el día de cobro", "150", en="Son", datos=dict(n=5, euros="150 €", txt="150"))], C("REGLA 1 · DÍA DE COBRO", "150 €", "el 10 %", en="150", sub_en="euros.")),
  E("El alquiler que no pase de un tercio y son quinientos euros.", "El alquiler que no pase de un tercio y son 500 euros.", [P("puerta", "el alquiler, un tercio", "500", datos=dict(cartel="500 €"))], C("REGLA 2 · ALQUILER", "500 €", "un tercio del sueldo", en="500", sub_en="euros.")),
  E("Antes de invertir guarda tres meses de gastos.", "Antes de invertir guarda 3 meses de gastos.", [P("fichas", "regla tres", "3", datos=dict(f=REG, vistos=2, abre=1))], C("REGLA 3 · COLCHÓN", "3 meses", "de gastos, antes de invertir", en="3", sub_en="gastos.")),
  E("Cada enero repasa las suscripciones y deja solo las que usas.", None, [P("fichas", "regla cuatro", "suscripciones", datos=dict(f=REG, vistos=3, abre=1)), P("mirar_movil", "fuera las que no usas", "usas.", en="deja", entorno="salon")], C("REGLA 4 · CADA ENERO", "Suscripciones", "solo las que usas", en="suscripciones", sub_en="usas.")),
  E("Y la quinta. Si no puedes pagarlo dos veces todavía no lo compres.", "Y la quinta. Si no puedes pagarlo 2 veces todavía no lo compres.", [P("etiquetas", "un capricho de sesenta: ¿tienes ciento veinte?", "2", datos=dict(gran=1, precio="60 €", real="¿120 €?")), P("negar", "todavía no", "compres.", en="todavía", entorno="cocina")], C("REGLA 5 · CAPRICHOS", "× 2", "¿puedes pagarlo dos veces?", en="2", sub_en="veces")),
  E("Comenta colchón y te llega gratis. ¿Qué regla añadirías?", "Comenta «COLCHÓN» y te llega gratis. ¿Qué regla añadirías?", [P("fichas", "las cinco, para guardar", "regla", datos=dict(f=REG, todas=1))], G("TUS REGLAS GRATIS", "COLCHÓN", "Comenta"))],
 cap="""Con un sueldo de 1.500 €:

1. El día de cobro apartas el 10 %: 150 € al mes, 1.800 € al año.
2. El alquiler, un tercio como mucho: 500 €.
3. Antes de invertir, tres meses de gastos guardados.
4. Cada enero, repaso de suscripciones.
5. Los caprichos, solo si podrías pagarlos dos veces.

Son guías, no leyes: en muchas ciudades un alquiler por 500 € no existe. Si la segunda no se cumple, la primera puede empezar en el 3 % o en el 5 %.

📩 Comenta COLCHÓN y te llegan las 5 reglas con tu sueldo, gratis, por mensaje privado.

¿Qué regla añadirías? 👇

#reglasdeldinero #finanzaspersonales #ahorro2027 #presupuesto

Cálculo propio con un ejemplo de 1.500 € limpios."""),

"siete": dict(dia=3, idea="La regla de los siete días: apuntas el capricho con su fecha y decides a la semana.", portada=("Espera 7 días", "1.820 €"), tema="negro", icono="hourglass", kicker="TRUCO DE AHORRO",
 linea="La regla de los 7 días: 1.820 € al año si evitas una compra de 35 € por semana ⏳", canvia="tema nou: esperar 7 dies abans de comprar", pal="FECHA",
 regalo=dict(regalo="la lista de los 7 días", web="util.html?v=siete", web_desc="Apuntas lo que quieres comprar y te avisa cuándo decidir; suma lo que no compras"), e=[
  E("Esperar siete días antes de comprar puede dejarte mil ochocientos euros al año.", "Esperar 7 días antes de comprar puede dejarte 1.800 euros al año.", [P("calendario_pared", "siete días tachados", "1.800", datos=dict(mes=1, tacha=[4, 5, 6, 7, 8, 9, 10], gris=1, euros="1.820 €"))], C("ESPERA 7 DÍAS", "1.820 €", "al año", **GO)),
  E("Es la regla de los siete días y al final tienes la lista gratis.", "Es la regla de los 7 días y al final tienes la lista gratis.", [P("mirar_objeto", "la lista, en el móvil", entorno="tienda_ropa", objeto=dict(tipo="movil", titulo="ESPERA|7 DÍAS", cifra="35 €"))], G("LISTA GRATIS", "FECHA", "gratis.", en="final")),
  E("Ves algo de treintaicinco euros. No lo compras y apuntas la fecha.", "Ves algo de 35 euros. No lo compras y apuntas la fecha.", [P("etiquetas", "algo de treinta y cinco euros", "35", datos=dict(gran=1, precio="35 €")), P("carta", "se apunta con su fecha", "fecha.", en="No", datos=dict(titulo="TU LISTA", lineas=["Auriculares", "35 €", "4 de enero"], sello="ESPERA"))], C("LO QUE HAS VISTO", "35 €", "apuntado, no comprado", en="35", sub_en="apuntas")),
  E("A la semana lo miras otra vez y si aún lo quieres lo compras tranquilo.", None, [P("calendario_pared", "pasa la semana", "semana", datos=dict(mes=1, marca=[4], tacha=[5, 6, 7, 8, 9, 10, 11])), P("pagar", "si aún lo quieres, adelante", "compras", en="quieres", entorno="supermercado", cifra="35 €")], V("SIETE DÍAS DESPUÉS", ["¿Aún lo quieres?", "Cómpralo"], ["¿Ya no?", "Al bote"], en="miras", b_en="tranquilo.")),
  E("¿Ya ni te acordabas? Pues esos treintaicinco euros van al bote.", "¿Ya ni te acordabas? Pues esos 35 euros van al bote.", [P("encogerse", "ni me acordaba", entorno="habitacion"), P("hucha", "los treinta y cinco, al bote", "35", en="Pues", datos=dict(n=4, euros="35 €", txt="35"))], C("NO LO HAS COMPRADO", "+35 €", "al bote", en="35", sub_en="bote.")),
  E("Si te pasa una vez por semana son mil ochocientosveinte euros al año.", "Si te pasa una vez por semana son 1.820 euros al año.", [P("saldo", "de una semana a un año", "1.820", datos=dict(de=35, a=1820, txt="1.820 €", base=1820, lento=1))], C("35 € × 52 SEMANAS", "1.820 €", "al año", en="1.820", sub_en="año.")),
  E("Comenta fecha y te llega gratis. ¿Qué tienes ahora en el carrito?", "Comenta «FECHA» y te llega gratis. ¿Qué tienes ahora en el carrito?", [P("etiquetas", "¿y lo tuyo?", "carrito?", datos=dict(gran=1, precio="¿? €"))], G("LISTA GRATIS", "FECHA", "Comenta"))],
 cap="""Ves algo que no necesitas. En vez de comprarlo, apuntas qué es, cuánto cuesta y la fecha. A los siete días lo miras otra vez.

¿Aún lo quieres? Cómpralo tranquilo. ¿Ni te acordabas? Ese dinero va al bote.

Si una vez por semana evitas una compra de 35 €, son 1.820 € al año. Puede ser más o menos: lo verás en tu lista. No vale para lo que hace falta de verdad (medicinas, averías).

📩 Comenta FECHA y te llega la lista gratis por mensaje privado.

¿Qué tienes ahora mismo en el carrito? 👇

#comprasimpulsivas #ahorrardinero #ahorro2027 #finanzaspersonales

Cálculo propio: 35 € × 52 semanas = 1.820 €."""),

"piso": dict(dia=3, idea="Cuánto hay que tener ahorrado para un piso de 200.000 €: entrada más impuestos y gastos.", portada=("Piso de 200.000 €", "60.000 €"), tema="negro", icono="key-round", kicker="VIVIENDA",
 linea="Para un piso de 200.000 € necesitas unos 60.000 € ahorrados: la cuenta completa 🔑", canvia="tema nou: quant cal per a un pis de 200.000 €", pal="COLCHÓN",
 regalo=dict(regalo="la calculadora de la entrada", web="entrada.html?p=200000", web_desc="Pon el precio y los años: cuánto necesitas y cuánto al mes, solo o en pareja"), e=[
  E("Para un piso de doscientos mil euros necesitas unos sesenta mil ahorrados.", "Para un piso de 200.000 euros necesitas unos 60.000 ahorrados.", [P("puerta", "la puerta del piso y lo que pide", "60.000", datos=dict(cartel="60.000 €"))], V("ANTES DE LA HIPOTECA", ["El piso", "200.000 €"], ["Tus ahorros", "60.000 €"], en=-.5, b_en=-.4)),
  E("Mira de dónde sale y al final tienes la calculadora gratis.", None, [P("portatil", "la cuenta del piso", "sale", entorno="piso_vacio", letrero="SE VENDE")], G("CALCULADORA GRATIS", "COLCHÓN", "gratis.", en="final")),
  E("El banco suele prestarte el ochenta por ciento así que faltan cuarenta mil euros.", "El banco suele prestarte el 80 por ciento así que faltan 40.000 euros.", [P("saldo", "del precio, el banco pone una parte", "80", datos=dict(de=200000, a=160000, txt="80 %", base=200000)), P("hucha", "el veinte por ciento lo pones tú", "40.000", en="así", datos=dict(n=6, euros="40.000 €", txt="20 %"))], C("LA ENTRADA · 20 %", "40.000 €", "el banco suele poner el 80 %", en="40.000", sub_en="euros.")),
  E("Y luego están los impuestos y los gastos. Cuenta con otros veinte mil.", "Y luego están los impuestos y los gastos. Cuenta con otros 20.000.", [P("carta", "impuestos, notaría, registro", "20.000.", datos=dict(titulo="IMPUESTOS Y GASTOS", lineas=["Impuesto de compra", "Notaría y registro", "Gestoría y tasación"], sello="≈ 20.000 €"))], C("IMPUESTOS Y GASTOS", "20.000 €", "en torno al 10 %", en="20.000.", sub_en="20.000.")),
  E("En pareja son quinientos euros al mes cada uno durante cinco años.", "En pareja son 500 euros al mes cada uno durante 5 años.", [P("torres", "lo mismo cada uno", "500", datos=dict(titulo="CADA MES", a=["Tú", "500 €", 10], b=["Tu pareja", "500 €", 10]))], C("EN PAREJA, 5 AÑOS", "500 €", "al mes cada uno", en="500", sub_en="cada")),
  E("Y si eres joven mira antes si tu comunidad rebaja el impuesto.", None, [P("dedo_arriba", "esto puede cambiar la cuenta", "joven", entorno="biblioteca")], C("SI ERES JOVEN", "Pregunta", "por el impuesto y los avales", en="joven", sub_en="impuesto.")),
  E("Comenta colchón y te llega gratis. ¿En qué ciudad buscarías?", "Comenta «COLCHÓN» y te llega gratis. ¿En qué ciudad buscarías?", [P("plano_piso", "tu piso, por pintar", "ciudad", datos=dict(de=0, a=120))], G("CALCULADORA GRATIS", "COLCHÓN", "Comenta"))],
 cap="""La cuenta de un piso de 200.000 €:

Entrada: lo habitual es que el banco preste hasta el 80 %, así que el 20 % lo pones tú: 40.000 €.
Impuestos y gastos (ITP o IVA, notaría, registro, gestoría y tasación): en torno al 10 %, unos 20.000 €. Depende mucho de tu comunidad.

Total: unos 60.000 € antes de firmar. En cinco años son 1.000 € al mes; en pareja, 500 € cada uno.

Antes de rendirte, pregunta en tu comunidad: algunas tienen el impuesto rebajado o avales para jóvenes, y la cuenta cambia.

📩 Comenta COLCHÓN y te llega la calculadora gratis por mensaje privado.

¿En qué ciudad buscarías? 👇

#comprarpiso #entradapiso #hipoteca #vivienda

Cálculo propio y orientativo: 20 % de entrada + 10 % de impuestos y gastos."""),
}
T["sesenta"]["e"][4]["tarjeta"] = V("LA ÚLTIMA SEMANA", ["Normal", "399 €"], ["Al revés", "28 €"], en="cuesta", b_en="bajando.")

def main(solo=()):
    q = R / "respuestas/claves.json"; J = json.loads(q.read_text(encoding="utf-8")); K = J["reels"]; o = R / "generator/trials_orden.json"; O = json.loads(o.read_text(encoding="utf-8"))
    for i, (fam, g) in enumerate(T.items()):
        slug = f"trial-{fam}-01"
        if solo and slug not in solo: continue
        t, c = g["portada"]
        d = {"slug": slug, "trial": "nuevo", "voice": "csf", "music_seed": 610 + i, "portada": dict(kicker=g["kicker"], tema=g["tema"], titulo=t, cifra=c, icono=g["icono"], pose="complice" if g["tema"] == "claro" else "sorpresa"),
             "personaje": {"bucle": False, "lleva": "nada", "bote": "JUNTOS" if g["tema"] == "claro" else "2027", "entorno": "salon", "look": {"viu": 1},
                           "analisis": {"idea": g["idea"], "entornos": "El objeto del tema a pantalla completa sobre colores vivos; el personaje, para el regalo, la reacción y el remate.", "nuevo": "Tema nuevo para Reels de prueba; planos de objeto propios donde no había (planos.js)."}},
             "plan": {"trial": "Reel de prueba: tema nuevo", "cambia": g["canvia"], "gancho": g["e"][0]["texto"], "bucle": "la cifra de la portada se paga hacia el final", "visual": fam}, "scenes": g["e"]}
        (S / f"{slug}.json").write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8"); f = R / "posts" / slug; f.mkdir(parents=True, exist_ok=True)
        (f / "caption.txt").write_text(g["linea"] + "\n\n" + g["cap"] + FIN, encoding="utf-8")
        r = dict(g["regalo"]); K[slug] = {"palabra": g["pal"], "todos": True, **r, "web": WEB + r["web"]}; O["canvia"][slug] = g["canvia"]; O[fam] = [1]
    q.write_text(json.dumps(J, ensure_ascii=False, indent=1), encoding="utf-8"); o.write_text(json.dumps(O, ensure_ascii=False, indent=1), encoding="utf-8")

if __name__ == "__main__": main(sys.argv[1:])
