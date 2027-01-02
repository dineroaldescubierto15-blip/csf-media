#!/usr/bin/env python3
"""Serie «Retos de inversión» (2-1-2027, petición de Pol): los retos de ahorro de siempre, y qué pasa según dónde se guarda ese dinero. Guía: docs/inversion.md
  python3 generator/inversion.py [slug…]  → specs, captions, respuestas/claves.json y panel/recomanacions.json. Todas las cifras se comprueban aquí.
Reglas: nunca una rentabilidad como promesa («podría», «en un ejemplo del 5 %», «no lo garantiza nadie»); siempre la caída y el plazo; sin nombres de entidades en el vídeo; el caption avisa de la publicidad que lleva la calculadora. No van a TikTok."""
import json, pathlib, re, sys
R = pathlib.Path(__file__).resolve().parent.parent; sys.path.insert(0, str(R / "generator"))
from trials_nous import P, E, C, V, G, GO, WEB
fv = lambda anual, r, n: sum(anual / 12 * (1 + r / 12) ** k for k in range(12 * n))   # aportación a final de cada mes
CTA, INV = .0275, .05   # 2,75 % TIN: tipo del BCE que trasladan algunas cuentas (2-1-2027) · 5 %: ejemplo, no previsión
r0 = lambda *a: round(fv(*a))
assert (1618 * 10, r0(1618, CTA, 10), r0(1618, INV, 10)) == (16180, 18599, 20937) and 20937 - 16180 == 4757
assert 20000 * CTA == 550 and round(550 * .81, 2) == 445.5 and round(445.5 / 12, 1) == 37.1
assert 365 * 30 == 10950 and r0(365, INV, 30) == 25315 and r0(365, INV, 10) == 4723 and r0(365, INV, 1) - 365 == 8
assert r0(5738, CTA, 1) - 5738 == 73 and r0(5738, INV, 1) - 5738 == 133 and 5738 * 5 == 28690 and r0(5738, INV, 5) == 32518 and round(5738 * .5 * .3) == 861
assert 600 * 40 == 24000 and 600 * 30 == 18000 and r0(600, INV, 40) == 76301 and r0(600, INV, 30) == 41613 and 76301 - 41613 == 34688
LIN = lambda ini: [r0(600, INV, max(0, e - ini)) + 1 for e in range(21, 61)]
L = lambda t, *f: dict(tipo="lista", titulo=t, lineas=[list(x) for x in f])
CAL = lambda por, ev=None, en=None, **k: P("calendario_pared", por, ev, en, datos=dict(mes=1, **k))
TP = lambda v, **k: dict(v=v, **k); CORBA = dict(pts=[100, 108, 104, 121, 130, 91, 99, 117, 133, 146], cau=[4, 5], txt="−30 %")
V1 = [["CAJÓN", "16.180 €", 24], ["CUENTA", "18.600 €", 28], ["INVERTIDO", "20.900 €", 33]]
V3 = [["CAJÓN", "10.950 €", 14], ["CUENTA", "16.900 €", 21], ["INVERTIDO", "25.300 €", 33]]
V4 = [["CAJÓN", "5.738 €", 28], ["CUENTA", "+73 €", 29], ["INVERTIDO", "+133 €", 30]]
REG = "la calculadora «¿Dónde guardas tu reto?»"
PUB = "Publicidad: la calculadora incluye enlaces de invitación de Trade Republic y MyInvestor, las dos que usamos; si te das de alta con ellos podemos recibir una recompensa. Sirve igual sin usarlos."
RIE = "El 5 % anual es un ejemplo, no una previsión: invertir puede dar pérdidas, también a largo plazo. Importes antes de impuestos y comisiones."
GC = lambda pal, pen="Comenta", **k: G("CALCULADORA GRATIS", pal, pen, **k)

T = {
"csf-220_reel-inversion-ultima-cifra-tres-botes": dict(n=1, t="Tres botes", c="+4.757 €", ic="trending-up", pose="complice", pal="FECHA", ent="biblioteca", tema="oro", web="inversion.html?r=ultima",
 idea="El reto de la última cifra durante diez años en tres botes: cajón, cuenta que paga e invertido.", per="Converteix el reto que més ha funcionat (última xifra) en la primera peça de la sèrie d'inversió.", e=[
  E("El mismo dinero en tres botes. A los diez años se llevan casi cinco mil euros.", "El mismo dinero en 3 botes. A los 10 años se llevan casi 5.000 euros.", [P("tres_pots", "los tres botes, ya llenos", "5.000", datos=TP(V1, any="10 AÑOS", ple=1, foco=2))], C("MISMO RETO, TRES BOTES", "+4.757 €", "en 10 años", **GO)),
  E("Es el reto de la última cifra. El trece guardas tres euros y el veintisiete guardas siete.", "Es el reto de la última cifra. El 13 guardas 3 euros y el 27 guardas 7.", [CAL("se apaga la primera cifra", "13", xifra="ultima", gris=1, tacha=[13, 27]), P("hucha", "día 27, siete monedas", "7.", en="27", datos=dict(n=7, euros="7 €", txt="27"))], V("GUARDAS LA ÚLTIMA CIFRA", ["Día 13", "3 €"], ["Día 27", "7 €"], en="13", b_en="7.")),
  E("En un año son mil seiscientosdieciocho euros. Y el primer bote es un cajón de casa.", "En un año son 1.618 euros. Y el primer bote es un cajón de casa.", [P("tres_pots", "el primero: lo que pones", "cajón", datos=TP(V1, any="10 AÑOS", tapats=[1, 2], foco=0))], C("EN EL CAJÓN, 10 AÑOS", "16.180 €", "justo lo que has puesto", en="cajón", sub_en="casa.")),
  E("Ahí no crece nada. Y los precios sí. El último año han subido un tres y medio por ciento.", "Ahí no crece nada. Y los precios sí. El último año han subido un 3,5 por ciento.", [P("negar", "ahí no crece nada", "nada.", entorno="lavanderia"), P("compra", "la misma compra, más cara", "3,5", en="precios", datos=dict(cosa="cafe", precio="+3,5 %", mas=""))], C("LOS PRECIOS, EN 2026", "+3,5 %", "INE, avance de diciembre", en="3,5", sub_en="ciento.")),
  E("El segundo es una cuenta que te paga intereses. Al dos setentaicinco serían unos dieciocho mil seiscientos euros.", "El segundo es una cuenta que te paga intereses. Al 2,75 serían unos 18.600 euros.", [P("tres_pots", "el segundo: la cuenta que paga", "18.600", datos=TP(V1, any="10 AÑOS", tapats=[2], foco=1))], C("EN UNA CUENTA AL 2,75 %", "18.600 €", "si el tipo no cambia", en="18.600", sub_en="euros.")),
  E("Y el tercero está invertido. Con un cinco por ciento al año serían unos veinte mil novecientos.", "Y el tercero está invertido. Con un 5 por ciento al año serían unos 20.900.", [P("tres_pots", "el tercero: invertido", "20.900.", datos=TP(V1, any="10 AÑOS", foco=2))], C("INVERTIDO, EJEMPLO AL 5 %", "20.900 €", "nadie lo garantiza", en="20.900.", sub_en="20.900.")),
  E("Pero hay años que cae un treinta por ciento. Por eso es solo para dinero que no vas a tocar en mucho tiempo.", "Pero hay años que cae un 30 por ciento. Por eso es solo para dinero que no vas a tocar en mucho tiempo.", [P("corba", "sube, cae y sigue", "30", datos=CORBA), P("susurrar", "y hay que aguantarlo", "tocar", en="Por", entorno="biblioteca")], C("LA PARTE MALA", "−30 %", "puede pasar en un solo año", en="30", sub_en="tocar")),
  E("Comenta fecha y haces la cuenta con tu reto. ¿Tú en qué bote lo pondrías?", "Comenta «FECHA» y haces la cuenta con tu reto. ¿Tú en qué bote lo pondrías?", [P("tres_pots", "¿cuál eliges?", "bote", datos=TP(V1, any="¿CUÁL?", ple=1))], GC("FECHA"))],
 cap="""Dónde guardar lo que ahorras: el mismo reto en 3 botes y casi 5.000 € de diferencia en 10 años 📈

Retos de inversión · N.º 1. Con el reto de la última cifra pones 1.618 € al año.

En el cajón: 16.180 €
En una cuenta al 2,75 %: unos 18.600 €
Invertido, con un 5 % anual de ejemplo: unos 20.900 €

El tercero no es «el bueno»: puede caer un 30 % en un año. Solo para dinero que no necesites en mucho tiempo, y después del colchón de emergencia.

📩 Comenta FECHA y te llega gratis la calculadora para hacerlo con tu reto.

¿En qué bote lo pondrías tú? 👇

#invertir #ahorro2027 #cuentaremunerada #finanzaspersonales"""),

"csf-221_reel-inversion-cena-al-mes-445": dict(n=2, t="Una cena al mes", c="37 €", ic="utensils", pose="alegria", pal="COLCHÓN", ent="cafeteria", tema="negro", web="inversion.html?r=cuenta",
 idea="20.000 € parados frente a 20.000 € en una cuenta al 2,75 %: 445 € netos al año, 37 al mes.", per="L'exemple de Pol (20.000 € al 2,75 %): 37 € nets al mes, un sopar.", e=[
  E("Son treintaisiete euros al mes. Solo por cambiar el dinero de cuenta.", "Son 37 euros al mes. Solo por cambiar el dinero de cuenta.", [P("taula12", "los doce meses, llenos desde el principio", 1.6, datos=dict(v=["37 €"] * 12, titol="CADA MES", ya=12, fins=12)), P("celebrar", "una cena cada mes", en="Solo", entorno="cafeteria")], C("CADA MES, SIN HACER NADA", "37 €", "con 20.000 € ahorrados", **GO)),
  E("Imagina que tienes veinte mil euros guardados. En una cuenta que no paga son cero euros al año.", "Imagina que tienes 20.000 euros guardados. En una cuenta que no paga son 0 euros al año.", [P("mirar_movil", "el saldo del banco", "guardados.", entorno="salon", objeto=dict(tipo="movil", titulo="TU SALDO", cifra="20.000 €")), P("saldo", "el dinero, quieto", "0", en="En", datos=dict(de=20000, a=20000, base=24000, txt="+0 €"))], C("20.000 € PARADOS", "0 €", "al año", en="0", sub_en="año.")),
  E("Y hay cuentas que ahora pagan un dos setentaicinco por ciento. Son quinientoscincuenta euros.", "Y hay cuentas que ahora pagan un 2,75 por ciento. Son 550 euros.", [P("torres", "cero contra quinientos cincuenta", "550", datos=dict(titulo="EN UN AÑO", a=["No paga", "0 €", 0], b=["Al 2,75 %", "550 €", 550], dif="+550 €"))], C("20.000 € AL 2,75 %", "550 €", "en un año, antes de impuestos", en="550", sub_en="euros.")),
  E("Hacienda se lleva el diecinueve por ciento. Te quedan cuatrocientoscuarentaicinco euros.", "Hacienda se lleva el 19 por ciento. Te quedan 445 euros.", [P("carta", "la retención", "445", datos=dict(titulo="INTERESES", lineas=["Ganas · 550 €", "Hacienda · −104,50 €"], sello="445,50 €"))], L("EN UN AÑO", ["Intereses", "550 €", "Hacienda"], ["Hacienda · 19 %", "−104 €", "19"], ["Te quedan", "445 €", "445"])),
  E("Es una cena fuera cada mes. O medio depósito de gasolina.", "Es una cena fuera cada mes. O medio depósito de gasolina.", [P("pagar", "la cena del mes", "fuera", entorno="cafeteria", cifra="37 €"), P("datafono", "o medio depósito", "gasolina.", en="O", datos=dict(cifra="37 €", txt="DEPÓSITO"))], V("37 € AL MES SON", ["Una", "cena fuera"], ["O medio", "depósito"], en="cena", b_en="gasolina.")),
  E("¿Dónde está la trampa? El tipo cambia y puede bajar. Y los precios suben un tres y medio.", "¿Dónde está la trampa? El tipo cambia y puede bajar. Y los precios suben un 3,5.", [P("pensar", "¿dónde está la trampa?", "trampa?", entorno="banco"), P("balanza", "ganas menos de lo que sube todo", "3,5.", en="Y", entorno="cafeteria", a=["Te pagan", "2,75 %"], b=["Suben", "3,5 %"])], V("LA TRAMPA", ["La cuenta", "2,75 %"], ["Los precios", "3,5 %"], en="tipo", b_en="3,5.")),
  E("O sea que no te haces rico. Pierdes menos que dejándolo quieto.", None, [P("encogerse", "ni rico ni pobre", "rico.", entorno="salon")], V("FRENTE A LOS PRECIOS", ["Parado", "Pierdes más"], ["En la cuenta", "Pierdes menos"], en="rico.", b_en="menos")),
  E("Comenta colchón y te llega la calculadora. ¿A ti cuánto te paga tu banco?", "Comenta «COLCHÓN» y te llega la calculadora. ¿A ti cuánto te paga tu banco?", [P("mirar_movil", "míralo en la app", "banco?", entorno="salon", objeto=dict(tipo="movil", titulo="INTERESES|2026", cifra="¿? €"))], GC("COLCHÓN"))],
 cap="""Cuenta remunerada: con 20.000 € son unos 37 € al mes limpios, una cena fuera 🍝

Retos de inversión · N.º 2. En una cuenta que no paga, 0 €. Al 2,75 % TIN, 550 € al año; con la retención del 19 %, 445 €.

No te hace rico: los precios han subido un 3,5 % en 2026 (INE, avance de diciembre). Pierdes menos que con el dinero quieto.

Antes de abrir una, mira tres cosas: si es solo para clientes nuevos, cuánto dura y hasta qué saldo. El tipo es variable y puede bajar. Los depósitos están cubiertos hasta 100.000 € por banco y persona.

📩 Comenta COLCHÓN y te llega gratis la calculadora con tu cantidad.

¿Cuánto te paga tu banco? 👇

#cuentaremunerada #ahorro #interes #finanzaspersonales"""),

"csf-222_reel-inversion-un-euro-al-dia-30-anos": dict(n=3, t="Un euro al día", c="25.300 €", ic="coins", pose="sorpresa", pal="FECHA", ent="gimnasio", tema="oro", web="inversion.html?r=dia",
 idea="Un euro al día durante treinta años: 10.950 € puestos y unos 25.300 € con un 5 % de ejemplo.", per="Una moneda al dia: regla d'una frase i xifra gran amb el pas del temps.", e=[
  E("Un euro al día puede acabar en veinticinco mil. Y tú solo pones once mil.", "Un euro al día puede acabar en 25.000. Y tú solo pones 11.000.", [P("torres", "lo que pones y lo que puede ser", "25.000.", datos=dict(titulo="30 AÑOS", a=["Pones", "10.950 €", 10950], b=["Puede ser", "25.300 €", 25315]))], C("1 € AL DÍA, 30 AÑOS", "25.300 €", "poniendo 10.950 €", **GO)),
  E("Es una moneda cada día. Al año son trescientossesentaicinco euros.", "Es una moneda cada día. Al año son 365 euros.", [P("hucha", "una moneda al día", "moneda", datos=dict(n=1, euros="1 €", txt="1")), P("agenda", "todos los días del año", "365", en="Al", datos=dict(titulo="CADA DÍA, 1 €", dias=[2, 5, 8, 11, 14, 17, 20, 23, 26, 29], euros="365 €"))], C("UN AÑO", "365 €", "1 € × 365 días", en="365", sub_en="euros.")),
  E("Si la inviertes el primer año ni lo notas. Son unos ocho euros más.", "Si la inviertes el primer año ni lo notas. Son unos 8 euros más.", [P("encogerse", "ocho euros, ¿y qué?", "8", entorno="gimnasio")], C("EL PRIMER AÑO", "+8 €", "con un 5 % de ejemplo", en="8", sub_en="más.")),
  E("Pero lo que ganas también gana. A los diez años llevas cuatro mil setecientos.", "Pero lo que ganas también gana. A los 10 años llevas 4.700.", [P("contar_dedos", "lo que ganas, también gana", "gana#1", entorno="lavanderia"), P("saldo", "diez años", "4.700.", en="10", datos=dict(de=365, a=4700, base=6000, txt="10 años"))], V("A LOS 10 AÑOS", ["Has puesto", "3.650 €"], ["Podrías tener", "4.700 €"], en="10", b_en="4.700.")),
  E("Y en los veinte siguientes pasa casi todo. Más de veinticinco mil euros a los treinta.", "Y en los 20 siguientes pasa casi todo. Más de 25.000 euros a los 30.", [P("cursa", "las dos líneas se separan", "25.000", datos=dict(a=[r0(365, INV, n) for n in range(1, 31)], b=[365 * n for n in range(1, 31)], noms=["Invertido", "Cajón"]))], V("A LOS 30 AÑOS", ["Cajón", "10.950 €"], ["Invertido", "25.300 €"], en="20", b_en="25.000")),
  E("¿Es seguro? No. Es un ejemplo al cinco por ciento y hay años que cae un treinta.", "¿Es seguro? No. Es un ejemplo al 5 por ciento y hay años que cae un 30.", [P("negar", "seguro no es", "No.", entorno="supermercado"), P("corba", "los años malos", "30.", en="ejemplo", datos=CORBA)], C("NADIE LO GARANTIZA", "−30 %", "también puede pasar", en="30.", sub_en="30.")),
  E("Por eso primero va el colchón de emergencia. Y luego el dinero que no necesites pronto.", None, [P("fichas", "el orden", "luego", datos=dict(f=[["1 · Colchón", "3 meses"], ["2 · Deudas caras", "0 €"], ["3 · Largo plazo", "1 € al día"]], vistos=0, abre=3))], L("EL ORDEN", ["1 · Colchón", "3 meses", "colchón"], ["2 · Deudas caras", "fuera", "emergencia."], ["3 · Largo plazo", "1 €/día", "luego"])),
  E("Comenta fecha y pruebas con tus años. ¿Cuántos aguantarías tú?", "Comenta «FECHA» y pruebas con tus años. ¿Cuántos aguantarías tú?", [P("saludar", "pruébalo", entorno="gimnasio"), P("hucha", "una moneda al día: el bucle", "aguantarías", en="Cuántos", datos=dict(n=1, euros="1 € AL DÍA", txt="1"))], GC("FECHA"))],
 cap="""Invertir 1 € al día: en 30 años pones 10.950 € y podrías tener unos 25.300 € 🪙

Retos de inversión · N.º 3. El primer año ni se nota: unos 8 € más. A los 10 años, 4.700 €. Lo grande pasa al final, porque lo que ganas también gana.

El orden importa: primero el colchón de 3 meses, luego las deudas caras y después el largo plazo.

📩 Comenta FECHA y te llega gratis la calculadora para probar con tus años.

¿Cuántos aguantarías tú? 👇

#interescompuesto #invertir #ahorro #finanzaspersonales"""),

"csf-223_reel-inversion-calendario-primer-ano": dict(n=4, t="El primer año", c="5.738 €", ic="calendar-check", pose="duda", pal="CALENDARIO", ent="oficina", tema="negro", web="inversion.html?r=calendario",
 idea="El reto del calendario el primer año: el sitio casi da igual (73 o 133 € de diferencia); lo que cuenta es guardar.", per="El calendari, el reto estrella, amb una resposta que ningú espera: el primer any gairebé tant és on ho guardis.", e=[
  E("Son cinco mil setecientostreintaiocho euros. ¿Y cuánto más si los inviertes?", "Son 5.738 euros. ¿Y cuánto más si los inviertes?", [CAL("el calendario, tachándose", "inviertes?", hasta=31, gris=1, euros="5.738 €")], C("EL RETO DEL CALENDARIO", "5.738 €", "¿y si los inviertes?", **GO)),
  E("Cada día guardas el número del día. El uno es un euro y el treintaiuno son treintaiuno.", "Cada día guardas el número del día. El 1 es 1 euro y el 31 son 31.", [P("hucha", "el día treinta y uno, la hucha llena", "31", datos=dict(n=9, euros="31 €", txt="31"))], V("LA REGLA", ["Día 1", "1 €"], ["Día 31", "31 €"], en="1", b_en="31")),
  E("En una cuenta al dos setentaicinco son setentaitrés euros más en todo el año.", "En una cuenta al 2,75 son 73 euros más en todo el año.", [P("tres_pots", "la cuenta", "73", datos=TP(V4, any="1 AÑO", tapats=[2], foco=1))], C("EN UNA CUENTA AL 2,75 %", "+73 €", "antes de impuestos", en="73", sub_en="año.")),
  E("Invertidos al cinco por ciento serían cientotreintaitrés. Y en un año malo puedes perder más de ochocientos.", "Invertidos al 5 por ciento serían 133. Y en un año malo puedes perder más de 800.", [P("balanza", "un año bueno y uno malo", "800.", entorno="oficina", a=["Al 5 %", "+133 €"], b=["Año malo", "−800 €"])], V("INVERTIDOS, EL 1.er AÑO", ["Ejemplo al 5 %", "+133 €"], ["Si cae un 30 %", "−860 €"], en="133.", b_en="800.")),
  E("O sea que el primer año casi da igual dónde lo pongas. Lo que cuenta es guardarlo.", None, [P("aplaudir", "lo que cuenta es guardarlo", "guardarlo.", entorno="salon")], V("EL PRIMER AÑO", ["Guardar", "5.738 €"], ["El sitio", "+73 €"], en="cuenta", b_en="guardarlo.")),
  E("La diferencia llega cuando repites. Al quinto año serían casi cuatro mil euros.", "La diferencia llega cuando repites. Al quinto año serían casi 4.000 euros.", [P("cursa", "año a año se separan", "4.000", datos=dict(a=[r0(5738, INV, n) for n in range(1, 6)], b=[5738 * n for n in range(1, 6)], noms=["Invertido", "Cajón"]))], V("A LOS 5 AÑOS", ["Cajón", "28.690 €"], ["Ejemplo al 5 %", "32.518 €"], en="repites.", b_en="4.000")),
  E("Así que primero coge el hábito y luego ya elegirás el sitio.", None, [P("contar_dedos", "primero el hábito", "hábito", entorno="habitacion")], L("EL ORDEN", ["1 · El hábito", "este año", "hábito"], ["2 · El sitio", "después", "sitio."])),
  E("Comenta calendario y te llegan las dos cosas. ¿Tú ya has empezado?", "Comenta «CALENDARIO» y te llegan las dos cosas. ¿Tú ya has empezado?", [CAL("un mes por empezar", "empezado?", gris=1), ], G("PLANTILLA Y CALCULADORA", "CALENDARIO", "Comenta"))],
 cap="""Ahorrar o invertir 5.738 €: el primer año casi da igual dónde los pongas 📅

Retos de inversión · N.º 4. Cada día guardas el número del día. Al acabar el año:

En el cajón: 5.738 €
En una cuenta al 2,75 %: 73 € más
Invertido, con un 5 % de ejemplo: 133 € más
Invertido, si justo cae un 30 %: unos 860 € menos

La diferencia llega repitiendo: en 5 años, 28.690 € en el cajón y unos 32.500 € en el ejemplo del 5 %. Primero el hábito; luego, el sitio.

📩 Comenta CALENDARIO y te llegan gratis la plantilla y la calculadora.

¿Ya has empezado? 👇

#retodeahorro #invertir #ahorro2027 #finanzaspersonales"""),

"csf-224_reel-inversion-20-o-30-anos": dict(n=5, t="Empezar a los 20", c="34.688 €", ic="hourglass", pose="sorpresa", pal="EDAD", ent="salon", tema="oro", web="inversion.html?r=edad",
 idea="Ana empieza a los 20 y Luis a los 30, los dos con 50 € al mes hasta los 60: 76.300 € y 41.600 € con un 5 % de ejemplo.", per="Comparació de dues persones amb xifra alta; paraula EDAD, ja comprovada.", e=[
  E("Ana empezó diez años antes que Luis. Y acaba con treintaicuatro mil euros más.", "Ana empezó 10 años antes que Luis. Y acaba con 34.000 euros más.", [P("torres", "los dos, a los sesenta", "34.000", datos=dict(titulo="A LOS 60", a=["Luis", "41.600 €", 41613], b=["Ana", "76.300 €", 76301], dif="+34.688 €"))], V("A LOS 60 AÑOS", ["Ana", "76.300 €"], ["Luis", "41.600 €"], en=-.5, b_en=-.4)),
  E("Los dos ponen lo mismo. Cincuenta euros cada mes hasta los sesenta años.", "Los dos ponen lo mismo. 50 euros cada mes hasta los 60 años.", [P("aplaudir", "los dos ponen lo mismo", "mismo.", entorno="cafeteria"), P("datafono", "cincuenta al mes, los dos", "50", en="50", datos=dict(cifra="50 €", txt="AL MES"))], C("LOS DOS, CADA MES", "50 €", "hasta los 60 años", en="50", sub_en="años.")),
  E("Ella empieza a los veinte. Él dice que ya lo hará y empieza a los treinta.", "Ella empieza a los 20. Él dice que ya lo hará y empieza a los 30.", [P("xat", "ya lo haré", "hará", datos=dict(nom="Luis", m=[["jo", "¿Empezamos ya?"], ["ell", "El año que viene 😅"]]))], V("EMPIEZAN", ["Ana", "20 años"], ["Luis", "30 años"], en="20.", b_en="30.")),
  E("Ella pone veinticuatro mil euros en total y él dieciocho mil. Solo son seis mil de diferencia.", "Ella pone 24.000 euros en total y él 18.000. Solo son 6.000 de diferencia.", [P("dos_botes", "lo que ha puesto cada uno", "18.000.", datos=dict(a=["Luis pone", "18.000 €"], b=["Ana pone", "24.000 €"])), P("encogerse", "tampoco es tanto", "6.000", en="Solo", entorno="banco")], V("LO QUE PONEN", ["Ana", "24.000 €"], ["Luis", "18.000 €"], en="24.000", b_en="18.000.")),
  E("Pero el dinero de Ana tiene diez años más para crecer. Y lo que crece también crece.", "Pero el dinero de Ana tiene 10 años más para crecer. Y lo que crece también crece.", [P("cursa", "las dos líneas, de los 21 a los 60", "crece.", datos=dict(a=LIN(20), b=LIN(30), noms=["Ana", "Luis"]))], C("LA DIFERENCIA", "10 años", "de ventaja, no de dinero", en="10", sub_en="crecer.")),
  E("Es un ejemplo al cinco por ciento al año. Nadie te lo garantiza y habrá años de pérdidas.", "Es un ejemplo al 5 por ciento al año. Nadie te lo garantiza y habrá años de pérdidas.", [P("corba", "con sus caídas", "pérdidas.", datos=CORBA)], C("ES UN EJEMPLO", "5 % al año", "puede ser menos, o pérdidas", en="5", sub_en="pérdidas.")),
  E("¿Y si ya tienes treinta? Empezar hoy sigue ganando a empezar a los cuarenta.", "¿Y si ya tienes 30? Empezar hoy sigue ganando a empezar a los 40.", [P("pensar", "¿y si ya tengo 30?", "30?", entorno="biblioteca"), P("celebrar", "hoy también vale", "hoy", en="Empezar", entorno="lavanderia")], C("¿Y SI YA TIENES 30?", "Hoy", "mejor que a los 40", en="hoy", sub_en="40.")),
  E("Comenta edad y haces tu cuenta. ¿Tú eres Ana o Luis?", "Comenta «EDAD» y haces tu cuenta. ¿Tú eres Ana o Luis?", [P("torres", "¿cuál eres tú?", "Luis?", datos=dict(titulo="¿TÚ?", a=["Luis", "a los 30", 30], b=["Ana", "a los 20", 55]))], GC("EDAD"))],
 cap="""Empezar a invertir a los 20 o a los 30: los mismos 50 € al mes y 34.688 € de diferencia ⏳

Retos de inversión · N.º 5. Ana empieza a los 20 y Luis a los 30; los dos paran a los 60.

Ana pone 24.000 € → unos 76.300 €
Luis pone 18.000 € → unos 41.600 €

Solo ha puesto 6.000 € más. Lo demás son diez años de ventaja. ¿Ya tienes 30 o 40? Hoy sigue siendo mejor que dentro de diez años.

📩 Comenta EDAD y te llega gratis la calculadora con tus años.

¿Eres Ana o Luis? 👇

#interescompuesto #invertir #finanzaspersonales #ahorro

Personajes inventados."""),
}

def main(solo=()):
    q = R / "respuestas/claves.json"; J = json.loads(q.read_text(encoding="utf-8")); rq = R / "panel/recomanacions.json"; RT = rq.read_text(encoding="utf-8")
    for i, (s, g) in enumerate(T.items()):
        if solo and s not in solo: continue
        d = {"slug": s, "voice": "csf", "music_seed": 960 + i, "portada": dict(kicker=f"RETOS DE INVERSIÓN · N.º {g['n']}", tema=g["tema"], titulo=g["t"], cifra=g["c"], icono=g["ic"], pose=g["pose"]),
             "personaje": {"bucle": False, "lleva": "nada", "bote": "2027", "entorno": g["ent"], "look": {"viu": 1}, "analisis": {"idea": g["idea"], "entornos": "Los botes, las líneas y los objetos a pantalla completa; el personaje, en la pregunta y en la reacción.", "nuevo": "tres_pots (el mismo dinero en tres botes) y corba (lo invertido, con su caída)."}},
             "plan": {"formato": "Retos de inversión (serie nueva, 2-1-2027)", "idea": g["idea"], "gancho": g["e"][0]["texto"], "ganchos": [g["e"][0]["texto"]], "ganxo_tipus": "comparación con cifra", "marc": "ganancia con riesgo", "bucle": "la diferencia de la portada se explica bote a bote", "visual": "tres botes", "palabra_reto": g["pal"], "experimentos": ["E25"], "fuentes": ["Cálculo propio comprobado en generator/inversion.py", "INE, IPC adelantado de diciembre de 2026: 3,5 % (30-12-2026)", "Trade Republic: 2,75 % TIN, tipo del BCE (consultado el 2-1-2027)"]}, "scenes": g["e"]}
        (R / "generator/specs" / f"{s}.json").write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8"); f = R / "posts" / s; f.mkdir(parents=True, exist_ok=True)
        (f / "caption.txt").write_text(g["cap"] + f"\n\n{PUB}\n{RIE}\nContenido informativo, no es asesoramiento financiero.\n", encoding="utf-8")
        J["reels"][s] = {"palabra": g["pal"], "todos": True, "reto": "¿Dónde guardas tu reto?", "regalo": REG, "web": WEB + g["web"], "web_desc": "Pones tu reto y los años y ves el cajón, la cuenta y la inversión, también con un año malo"}
        if f'"{s[:7]}"' not in RT: RT = re.sub(r'(\n  "csf-206": .*\n)', lambda m: m[1] + f'  "{s[:7]}": {json.dumps(dict(g="inversio", per=g["per"]), ensure_ascii=False)},\n', RT)
    q.write_text(json.dumps(J, ensure_ascii=False, indent=1), encoding="utf-8"); json.loads(RT); rq.write_text(RT, encoding="utf-8")

if __name__ == "__main__": main(sys.argv[1:])
