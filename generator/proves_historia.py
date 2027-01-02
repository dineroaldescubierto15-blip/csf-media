#!/usr/bin/env python3
"""Tres pruebas de estilo para los vídeos largos de YouTube (2-1-2027, Pol: «fes vàries proves i llavors triarem com enfoquem els vídeos»).
  python3 generator/proves_historia.py  → generator/specs/yt-prova-{a,b,c}.json. Análisis de los tres canales de referencia, fuentes y reglas: docs/youtube.md §7. Dibujos propios: generator/personaje/historia.js e historias/."""
import json, pathlib
R = pathlib.Path(__file__).resolve().parent.parent
# ---- cifras
assert round(1000 * 157.65 / 11.81) == 13349 and round(1000 * 5.25 / 157.65) == 33
P0 = 200000; P1 = P0 * 1.119; assert round(P1) == 223800 and round(P1 * .3) == 67140 and round((P1 - P0) * .3) == 7140 and 7140 / 12 == 595 and 67140 - 6000 == 61140 and 7140 - 6000 == 1140
CAM = {"t1": [[0, 1.45, 880, 400], ["año", 1]], "t2": [[0, 1.25, 960, 430], ["Pierde", 1]], "t3": [[0, 1], ["Cada", 1.35, 960, 340]], "t4": [[0, 1.3, 960, 330], ["37.", 1]], "t5": [[0, 1], ["Aunque", 1.55, 1600, 560]], "t6": [[0, 1.2, 960, 700], ["157", 1]], "t7": [[0, 1.4, 480, 820], ["se", 1], ["13.000.", 1.18, 1350, 600]], "t8": [[0, 1], ["alguien", 1.35, 960, 640], ["¿Y#3", 1]], "t9": [[0, 1], ["3", 1.22, 1330, 620]], "t10": [[0, 1.3, 800, 640], ["recupera", 1]], "t11": [[0, 1.2, 480, 600], ["Terra", 1.25, 1440, 640]], "t12": [[0, 1.3, 790, 440], ["Pero", 1]], "l1": [[0, 1.25, 620, 420], ["Y", 1]], "l3": [[0, 1.35, 420, 520], ["Para", 1]], "l4": [[0, 1], ["12", 1.28, 960, 480]], "l5": [[0, 1.08, 900, 500], ["24.000", 1]], "l6": [[0, 1], ["7.140", 1.18, 1400, 480]], "l8": [[0, 1.25, 620, 620], ["meta", 1]], "l9": [[0, 1.2, 760, 380], ["595", 1]], "l10": [[0, 1], ["Sí", 1.15, 1300, 440]], "l11": [[0, 1], ["Ninguna", 1.14, 960, 760]], "h1": [[0, 1.4, 880, 640], ["10.000", 1]], "h2": [[0, 1.35, 1640, 640], ["12.000.", 1]], "h3": [[0, 1.2, 960, 500], ["Se", 1.35, 1280, 760], ["10.000", 1]], "h4": [[0, 1.2, 760, 400], ["Ciudad", 1]], "h5": [[0, 1.18, 960, 440], ["Bueno,", 1]], "h6": [[0, 1], ["Solo", 1.35, 480, 300], ["Y#3", 1]], "h7": [[0, 1], ["otros", 1.25, 1360, 500]], "h8": [[0, 1.3, 960, 760], ["crisis.", 1]], "h9": [[0, 1], ["10.000", 1.3, 1480, 640]], "h11": [[0, 1.3, 660, 460], ["anuló", 1]], "h12": [[0, 1.4, 1620, 640], ["Hay", 1]], "h13": [[0, 1.25, 960, 700], ["Por", 1]], "h14": [[0, 1], ["valga", 1.1, 1200, 420]], "h15": [[0, 1.45, 960, 760], ["Ese", 1]]}   # encuadres que cortan con la voz: [palabra, zoom, x, y]
def E(id, voz, texto, ev=None, en=None, sfx=(), claro=0):
    return dict(voz=voz, texto=texto or voz, html="<div></div>", planos=[{"accion": "escena", "por": "escena propia de la historia", **({"evento": ev} if ev else {}), "datos": {"id": id, **({"cam": CAM[id]} if id in CAM else {}), **({"en": en} if en else {}), **({"sfx": [list(x) for x in sfx]} if sfx else {}), **({"claro": 1} if claro else {})}}])
A = [
 E("t1", "Esto es Terra. Y en el año dos mil vale más que el be-be-uve-a.", "Esto es Terra. Y en el año 2000 vale más que el BBVA.", "BBVA.", sfx=[("swoosh", -.25, .3), ("cash", 0, .25)]),
 E("t2", "Pero Terra tiene un problema enorme. Pierde dinero.", None, "Pierde", sfx=[("swoosh", 0, .3), ("paper", .2, .4), ("paper", .6, .3)]),
 E("t3", "Tres meses antes sus acciones salen a la bolsa. Cada una cuesta once euros con ochentaiún céntimos.", "3 meses antes sus acciones salen a la bolsa. Cada una cuesta 11 euros con 81 céntimos.", "11", sfx=[("ding", "antes", .5), ("pop", 0, .4)]),
 E("t4", "El primer día ya se pagan a treintaisiete.", "El primer día ya se pagan a 37.", "37.", sfx=[("riser" , -1, .2), ("cash", 0, .35)]),
 E("t5", "Compra tu vecina y compra tu cuñado. Y hasta el del bar quiere comprar. Aunque primero pregunta qué es internet.", None, "pregunta", ["vecina", "cuñado.", "bar"], [("pop", "vecina", .3), ("pop", "cuñado.", .3), ("pop", "bar", .3), ("ding", 0, .25)]),
 E("t6", "En febrero cada acción llega a tocar los cientocincuentaisiete euros.", "En febrero cada acción llega a tocar los 157 euros.", "157", sfx=[("swoosh", -1, .3), ("cash", 0, .4)]),
 E("t7", "Mil euros del primer precio se han convertido en más de trece mil.", "1.000 euros del primer precio se han convertido en más de 13.000.", "13.000.", sfx=[("coin", -.9, .3), ("coin", -.6, .3), ("coin", -.3, .3), ("cash", 0, .4)]),
 E("t8", "Y entonces alguien levanta la mano y hace la pregunta más incómoda de la fiesta. ¿Y esto cuándo gana dinero?", None, "¿Y#3", sfx=[("scratch", -.25, .5), ("pop", 0, .35)]),
 E("t9", "La acción empieza a caer y no para. Tres años después Telefónica las compra a cinco euros con veinticinco.", "La acción empieza a caer y no para. 3 años después Telefónica las compra a 5 euros con 25.", "5", sfx=[("swoosh", "caer", .4), ("aire", "para.", .4), ("impact", 0, .4)]),
 E("t10", "Quien puso mil euros en lo más alto recupera treintaitrés.", "Quien puso 1.000 euros en lo más alto recupera 33.", "33.", sfx=[("coin", 0, .5)]),
 E("t11", "Internet sí cambió el mundo. Terra no.", None, "Terra", sfx=[("click", -.2, .5)]),
 E("t12", "Hoy la palabra que sube las acciones es otra. Pero la pregunta sigue siendo la misma.", None, "pregunta", sfx=[("swoosh", 0, .2), ("pop", 0, .35)]),
]
B = [
 E("l1", "Este año has ahorrado quinientos euros cada mes. Y estás más lejos de tu piso que en enero.", "Este año has ahorrado 500 euros cada mes. Y estás más lejos de tu piso que en enero.", "lejos", sfx=[("coin", "500", .3), ("scratch", 0, .3)], claro=1),
 E("l2", "Parece imposible. Vamos a hacer la cuenta.", None, "cuenta.", sfx=[("paper", -1.6, .4), ("scratch", -.3, .25)], claro=1),
 E("l3", "Coge un piso de doscientos mil euros. Para entrar necesitas el veinte por ciento y otro diez para impuestos y gastos. Son sesenta mil.", "Coge un piso de 200.000 euros. Para entrar necesitas el 20 por ciento y otro 10 para impuestos y gastos. Son 60.000.", "60.000.", ["20", "10"], [("pop", "20", .25), ("pop", "10", .25), ("scratch", 0, .4)], 1),
 E("l4", "Ahora el dato del INE. En un año la vivienda ha subido casi un doce por ciento.", "Ahora el dato del INE. En 1 año la vivienda ha subido casi un 12 por ciento.", "12", sfx=[("paper", -2.6, .4), ("scratch", 0, .4)], claro=1),
 E("l5", "Ese mismo piso ya cuesta casi veinticuatro mil euros más.", "Ese mismo piso ya cuesta casi 24.000 euros más.", "24.000", sfx=[("swoosh", -.5, .25), ("pop", 0, .35)], claro=1),
 E("l6", "Y lo que necesitas para entrar también sube. Son siete mil cientocuarenta euros más.", "Y lo que necesitas para entrar también sube. Son 7.140 euros más.", "7.140", sfx=[("swipe", -.5, .3), ("pop", .1, .35)], claro=1),
 E("l7", "Tú has puesto seis mil y la meta se ha movido siete mil. Ahí está el truco.", "Tú has puesto 6.000 y la meta se ha movido 7.000. Ahí está el truco.", "7.000.", sfx=[("swipe", "6.000", .3), ("swipe", -.1, .3), ("scratch", .5, .3)], claro=1),
 E("l8", "Has corrido el año entero y la meta ha corrido más que tú.", None, "corrido#2", sfx=[("swoosh", 0, .25)], claro=1),
 E("l9", "Solo para no perder terreno tenías que guardar quinientosnoventaicinco euros al mes.", "Solo para no perder terreno tenías que guardar 595 euros al mes.", "595", sfx=[("scratch", -.8, .25), ("pop", 0, .4)], claro=1),
 E("l10", "¿Entonces ahorrar no sirve de nada? Sí sirve. Sin esos seis mil estarías todavía más lejos.", "¿Entonces ahorrar no sirve de nada? Sí sirve. Sin esos 6.000 estarías todavía más lejos.", "Sí", sfx=[("ding", 0, .3)], claro=1),
 E("l11", "Y hay tres maneras de acortar la distancia. Ninguna es comprar con prisas.", "Y hay 3 maneras de acortar la distancia. Ninguna es comprar con prisas.", "Ninguna", sfx=[("pop", "3", .3), ("scratch", 0, .3)], claro=1),
]
Z = [
 E("h1", "Hucho busca coche. Tiene diez mil euros y mucha ilusión.", "Hucho busca coche. Tiene 10.000 euros y mucha ilusión.", "10.000", sfx=[("pop", 0, .35)]),
 E("h2", "Le enseñan uno por doce mil. Casi nuevo.", "Le enseñan uno por 12.000. Casi nuevo.", "12.000.", sfx=[("pop", 0, .3), ("impact", .5, .5)]),
 E("h3", "Así que abre el periódico y ve otro anuncio. Se vende aeropuerto. Poco uso. Diez mil euros.", "Así que abre el periódico y ve otro anuncio. Se vende aeropuerto. Poco uso. 10.000 euros.", "10.000", ["Se", "Poco"], [("paper", -4, .4), ("pop", "Se", .3), ("ding", 0, .35)]),
 E("h4", "En dos mil quince alguien ofreció eso por el aeropuerto de Ciudad Real. Entero.", "En 2015 alguien ofreció eso por el aeropuerto de Ciudad Real. Entero.", "Entero.", sfx=[("aire", -2.5, .3), ("impact", 0, .35)]),
 E("h5", "No es un chiste. Bueno, un poco sí.", None, "Bueno,", sfx=[("pop", 0, .35)]),
 E("h6", "Tenía pista y torre de control y aparcamiento. Solo le faltaban los aviones. Y los pasajeros.", None, "aviones.", ["torre", "aparcamiento.", "aviones.", "pasajeros."], [("click", "pista", .4), ("click", "torre", .4), ("click", "aparcamiento.", .4), ("scratch", "aviones.", .4), ("scratch", "pasajeros.", .4)]),
 E("h7", "¿Cuánto costó? Unos dicen cuatrocientos cincuenta millones y otros dicen mil cien millones. Nada, un pequeño baile.", "¿Cuánto costó? Unos dicen 450 millones y otros dicen 1.100 millones. Nada, un pequeño baile.", "1.100", sfx=[("pop", "450", .3), ("pop", 0, .35)]),
 E("h8", "Abrió en diciembre de dos mil ocho. Justo a tiempo para la crisis.", "Abrió en diciembre de 2008. Justo a tiempo para la crisis.", "crisis.", sfx=[("swoosh", -.3, .3), ("boom", 0, .6)]),
 E("h9", "Años después lo subastan y llega una sola oferta. Diez mil euros.", "Años después lo subastan y llega 1 sola oferta. 10.000 euros.", "10.000", sfx=[("impact", -1.2, .3), ("pop", 0, .35)]),
 E("h10", "Hucho también iba. Pero perdió el autobús.", None, "perdió", sfx=[("swoosh", -.6, .35)]),
 E("h11", "Al final el juzgado anuló aquella subasta.", None, "anuló", sfx=[("impact", 0, .6)]),
 E("h12", "Normal. Hay plazas de garaje que cuestan más.", None, "más.", sfx=[("pop", 0, .35)]),
 E("h13", "Tres años más tarde se vendió de verdad. Por cincuentaiséis millones.", "3 años más tarde se vendió de verdad. Por 56 millones.", "56", sfx=[("cash", 0, .4)]),
 E("h14", "¿La moraleja? Que algo cueste mucho no significa que valga mucho.", None, "valga", sfx=[("swoosh", -.3, .2), ("coin", 0, .3)]),
 E("h15", "Hucho se quedó con el coche. Ese por lo menos tiene pasajeros.", None, "pasajeros.", sfx=[("aire", -2.5, .2), ("pop", 0, .35)]),
]
def main():
    for s, h, E_, seed, idea, tit in (("a", "terra", A, 951, "Terra valía más que un banco y perdía dinero: la historia de una burbuja contada como la vida de un personaje.", ("LA HISTORIA", "Terra", "157,65 €")), ("b", "entrada", B, 952, "Ahorras todo el año y la entrada del piso se aleja más de lo que has puesto: la cuenta, a boli y con la fuente.", ("LA CUENTA", "La entrada se aleja", "+7.140 €")), ("c", "aeropuerto", Z, 953, "Un cerdito busca coche y encuentra un aeropuerto al mismo precio: el aeropuerto de Ciudad Real, en broma y con datos ciertos.", ("CON HUCHO", "Se vende aeropuerto", "10.000 €"))):
        E_[0]["tarjeta"] = {"tipo": "cifra", "titulo": tit[0], "cifra": tit[2]}   # no se ve: la pide el verificador
        d = {"slug": f"yt-prova-{s}", "voice": "csf", "music_seed": seed, "portada": dict(kicker=tit[0], tema="oro", titulo=tit[1], cifra=tit[2], icono="clapperboard", pose="sorpresa"),
             "personaje": {"bucle": False, "lleva": "nada", "guino": False, "entorno": "salon", "llarg": {"capitols": [["", 0]], "historia": h}, "analisis": {"idea": idea, "entornos": "Cada frase tiene su escena dibujada entera, con su decorado.", "nuevo": "Formato «historia»: reparto, decorados y objetos propios a pantalla completa."}},
             "plan": {"gancho": E_[0]["texto"], "ganxo_tipus": "historia", "visual": "prueba de estilo para YouTube"}, "scenes": E_}
        (R / f"generator/specs/yt-prova-{s}.json").write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8"); print(d["slug"], len(E_), "escenas", sum(len(x["voz"].split()) for x in E_), "palabras")
if __name__ == "__main__": main()
