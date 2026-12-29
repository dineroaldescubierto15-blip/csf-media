#!/usr/bin/env python3
"""Reto del calendario con ganchos nuevos, para Reels de prueba (29-12-2026, Pol: «refarem i canviarem ganxo… i els tornarem a penjar dins de trial reels»).
  python3 generator/trials_calendario.py  → generator/specs/trial-calendario-11…20.json, posts/<slug>/caption.txt, respuestas/claves.json y trials_orden.json
Misma regla y mismas cifras que csf-94. Cambian el gancho, el guion (3 cuerpos: A, B y C), los dibujos, el polo y los sitios: Instagram puede frenar los vídeos casi iguales. Guía: docs/trial-reels.md §5."""
import json, pathlib
from trials import POLO
R = pathlib.Path(__file__).resolve().parent.parent; S = R / "generator/specs"
P = lambda a, por, **k: {"accion": a, "por": por, **k}
E = lambda voz, texto, planos, tarjeta: dict(voz=voz, texto=texto, html="<div></div>", planos=planos, tarjeta=tarjeta)
C = lambda tit, c, sub, **k: {**dict(tipo="cifra", titulo=tit, cifra=c, sub=sub, en=-.5, sub_en=-.4), **k}
MES = lambda sub, tit="RETO DEL CALENDARIO 2027": dict(tipo="mes", titulo=tit, cifra="5.738 €", modo="todos", sub=sub)
G = lambda **k: dict(tipo="regalo", titulo="PLANTILLA GRATIS", palabra="CALENDARIO", **k)
CAL = lambda por, **k: P("calendario_pared", por, **k)

# n: (cuerpo, polo, sitios, voz, texto, planos, tarjeta, portada (título, cifra), qué cambia (catalán), primera línea del caption)
H = {
 11: ("B", "azul", ("salon", "cafeteria"), "¿Qué día es hoy? Esos euros son los que guardas.", "¿Qué día es hoy? Esos euros son los que guardas.",
      [CAL("el calendario y el día de hoy, rodeado", evento="Esos", datos={"mes": 1, "tacha": [17], "gris": 1, "euros": "17 €"})], C("RETO DEL CALENDARIO 2027", "¿Qué día es?", "eso es lo que guardas hoy"), ("¿Qué día es hoy?", "5.738 €"), "ganxo: «¿Qué día es hoy? Esos euros son los que guardas»", "¿Qué día es hoy? Eso es lo que guardas: 5.738 € en 2027 📅"),
 12: ("A", "salvia", ("biblioteca", "gimnasio"), "Tu calendario de dos mil veintisiete vale cinco mil setecientostreintaiocho euros.", "Tu calendario de 2027 vale 5.738 euros.",
      [CAL("el calendario entero vale dinero", evento="5.738", datos={"mes": 1, "hasta": 31, "euros": "5.738 €"})], MES("lo que vale tu calendario"), ("Tu calendario vale", "5.738 €"), "ganxo: «Tu calendario de 2027 vale 5.738 euros»", "Tu calendario de 2027 vale 5.738 €. Solo tienes que mirarlo 📅"),
 13: ("C", "crema", ("cocina", "oficina"), "Empiezas con un euro y acabas el año con cinco mil setecientostreintaiocho.", "Empiezas con 1 euro y acabas el año con 5.738.",
      [P("hucha", "el primer euro", evento="euro", datos={"n": 1, "euros": "1 €", "txt": "1"}), P("pilas", "y al final del año, montones", en="acabas", evento="5.738.", datos={"dias": [5, 9, 14, 20, 26, 31], "euros": "5.738 €"})], C("DE 1 € A", "5.738 €", "mirando el calendario"), ("Empieza con 1 €", "5.738 €"), "ganxo: «Empiezas con 1 euro y acabas el año con 5.738»", "Empieza con 1 € y acaba el año con 5.738 €: el reto del calendario 📅"),
 14: ("B", "marino", ("lavanderia", "salon"), "¿Quieres ahorrar cinco mil euros este año? Solo tienes que saber qué día es.", "¿Quieres ahorrar 5.000 euros este año? Solo tienes que saber qué día es.",
      [P("susurrar", "te cuento cómo", entorno="lavanderia"), CAL("basta con mirar el día", en="Solo", evento="día", datos={"mes": 1, "hasta": 31})], C("EN 2027", "+5.000 €", "solo con saber qué día es"), ("Más de 5.000 €", "¿Qué día es?"), "ganxo: «¿Quieres ahorrar 5.000 euros este año?» · obre el personatge", "Ahorrar más de 5.000 € en 2027 solo con saber qué día es 📅"),
 15: ("A", "rosa", ("habitacion", "restaurante"), "Si nunca has conseguido ahorrar empieza mañana con un solo euro.", "Si nunca has conseguido ahorrar empieza mañana con 1 solo euro.",
      [P("encogerse", "nunca lo he conseguido", entorno="habitacion"), P("hucha", "un solo euro a la hucha", en="empieza", evento="euro.", datos={"n": 1, "euros": "1 €", "txt": "1"})], C("SI NUNCA LO HAS CONSEGUIDO", "1 €", "para empezar mañana"), ("¿Nunca ahorras?", "Empieza con 1 €"), "ganxo: «Si nunca has conseguido ahorrar, empieza mañana con 1 euro»", "Si nunca has conseguido ahorrar, empieza con 1 €: así llegas a 5.738 € 📅"),
 16: ("C", "gris", ("tienda_ropa", "biblioteca"), "Pega un calendario en la nevera y ahorra cinco mil setecientostreintaiocho euros.", "Pega un calendario en la nevera y ahorra 5.738 euros.",
      [P("nevera", "el calendario en la puerta, con los días rodeados", evento="5.738", datos={"mes": 1, "dias": [1, 7, 13, 19, 25, 31], "euros": "5.738 €"})], C("EN TU NEVERA", "5.738 €", "un calendario y un rotulador"), ("En tu nevera", "5.738 €"), "ganxo: «Pega un calendario en la nevera» · la nevera a pantalla completa", "Pega un calendario en la nevera y ahorra 5.738 € en 2027 📅"),
 17: ("B", "lila", ("aeropuerto", "cocina"), "Un solo mes de este reto son cuatrocientosnoventaiséis euros.", "Un solo mes de este reto son 496 euros.",
      [P("agenda", "un mes apuntado día a día", evento="496", datos={"titulo": "ENERO", "dias": [1, 7, 13, 19, 25, 31], "euros": "496 €"})], C("UN SOLO MES", "496 €", "mirando el calendario"), ("Un solo mes", "496 €"), "ganxo: «Un solo mes de este reto son 496 euros» · l’agenda", "Un solo mes de este reto son 496 €. El año entero, 5.738 € 📅"),
 18: ("A", None, ("oficina", "lavanderia"), "¿Qué pasa si cada día guardas el número del calendario?", "¿Qué pasa si cada día guardas el número del calendario?",
      [P("notas", "un día, una nota, un número", evento="número", datos={"dias": [1, 7, 13, 19, 25, 31]})], C("SI LO HACES TODO 2027", "5.738 €", "guardando el número del día"), ("¿Y si guardas la fecha?", "5.738 €"), "ganxo: «¿Qué pasa si cada día guardas el número del calendario?» · notes adhesives", "¿Qué pasa si cada día guardas el número del calendario? 5.738 € en 2027 📅"),
 19: ("C", "verde", ("restaurante", "habitacion"), "El reto de ahorro más fácil de recordar cabe en una frase.", "El reto de ahorro más fácil de recordar cabe en 1 frase.",
      [P("carta", "una sola frase, escrita a mano", evento="frase.", datos={"titulo": "LA REGLA", "lineas": ["Cada día guardo", "el número", "del calendario"], "sello": "5.738 €"})], C("UNA SOLA FRASE", "5.738 €", "y ya te la sabes"), ("Cabe en una frase", "5.738 €"), "ganxo: «El reto más fàcil de recordar cap en una frase» · la frase escrita a mà", "El reto de ahorro que cabe en una frase: 5.738 € en 2027 📅"),
 20: ("B", "azul", ("banco", "tienda_ropa"), "Hoy un euro y mañana dos. En diciembre tienes cinco mil setecientostreintaiocho.", "Hoy 1 euro y mañana 2. En diciembre tienes 5.738.",
      [CAL("día uno y día dos", evento="2.", datos={"mes": 1, "tacha": [1, 2], "gris": 1}), P("celebrar", "y en diciembre, la cifra", en="En", evento="5.738.", entorno="banco")], MES("si empiezas el 1 de enero"), ("Hoy 1 €, mañana 2 €", "5.738 €"), "ganxo: «Hoy 1 euro y mañana 2» · dies que es van ratllant", "Hoy 1 €, mañana 2 €… y en diciembre, 5.738 €: el reto del calendario 📅"),
}

def cuerpo(t, a, b):
    if t == "A": return [
     E("Es el reto del calendario y al final tienes la plantilla gratis.", "Es el reto del calendario y al final tienes la plantilla gratis.", [CAL("el calendario del reto", datos={"mes": 2, "hasta": 28}), P("saludar", "quédate, hay plantilla", en="final", entorno=a)], G(en="final", palabra_en="gratis.")),
     E("Cada día guardas el número que marca el calendario. El día trece son trece euros.", "Cada día guardas el número que marca el calendario. El día 13 son 13 euros.", [CAL("los números del mes, uno a uno", evento="calendario.", datos={"mes": 3, "hasta": 13}), P("hucha", "día 13, trece monedas", en="día#2", evento="euros.", datos={"n": 7, "euros": "13 €", "txt": "13"})], dict(tipo="compara", titulo="LA REGLA", a=["Día 1", "1 €"], b=["Día 13", "13 €"], en="número", b_en="13")),
     E("Un mes de treintaiún días son cuatrocientosnoventaiséis euros. El año entero son cinco mil setecientostreintaiocho.", "Un mes de 31 días son 496 euros. El año entero son 5.738.", [P("agenda", "el mes apuntado", evento="496", datos={"titulo": "ENERO", "dias": [1, 7, 13, 19, 25, 31], "euros": "496 €"}), P("contar_dedos", "y el año entero", en="año", entorno=b)], dict(tipo="compara", titulo="LO QUE SUMA", a=["Un mes", "496 €"], b=["2027 entero", "5.738 €"], en="496", b_en="5.738.")),
     E("¿Te parece mucho? Hazlo a la mitad y son dos mil ochocientossesentainueve euros.", "¿Te parece mucho? Hazlo a la mitad y son 2.869 euros.", [P("encogerse", "¿mucho? hay versión fácil", entorno=a), P("dos_botes", "entero o a la mitad", en="Hazlo", evento="2.869", datos={"a": ["Entero", "5.738 €"], "b": ["A la mitad", "2.869 €"]})], C("A LA MITAD", "2.869 €", "el día 13, 6,50 €", en="mitad", sub_en="euros.")),
     E("Comenta calendario y te llega la plantilla gratis.", "Comenta «CALENDARIO» y te llega la plantilla gratis.", [CAL("la plantilla vacía: te toca", datos={"mes": 1, "gris": 1, "tacha": [1]})], G(palabra_en="Comenta"))]
    if t == "B": return [
     E("La plantilla es gratis y la regla cabe en una frase. Guardas el número del día.", "La plantilla es gratis y la regla cabe en 1 frase. Guardas el número del día.", [P("saludar", "hay plantilla gratis", entorno=a), P("notas", "el número del día, en una nota", en="Guardas", evento="número", datos={"dias": [1, 10, 31]})], G(palabra_en="gratis")),
     E("El uno guardas un euro y el treintaiuno guardas treintaiún euros.", "El día 1 guardas 1 euro y el 31 guardas 31 euros.", [P("hucha", "día 1, una moneda", evento="euro", datos={"n": 1, "euros": "1 €", "txt": "1"}), P("hucha", "día 31, la hucha a tope", en="31", evento="31#2", datos={"n": 10, "euros": "31 €", "txt": "31", "color": "#f0c9a0", "sombra": "#dba876"})], dict(tipo="compara", titulo="LA REGLA", a=["Día 1", "1 €"], b=["Día 31", "31 €"], en="1", b_en="31")),
     E("En enero juntas cuatrocientosnoventaiséis euros. Con los doce meses son cinco mil setecientostreintaiocho.", "En enero juntas 496 euros. Con los 12 meses son 5.738.", [CAL("enero entero", evento="496", datos={"mes": 1, "hasta": 31, "euros": "496 €"}), P("pilas", "los doce meses, montones", en="12", evento="5.738.", datos={"dias": [5, 9, 14, 20, 26, 31], "euros": "5.738 €"})], C("ENERO", "496 €", "y en todo 2027, 5.738 €", en="496", sub_en="5.738.")),
     E("Si un día no puedes lo cambias por otro más bajo. Y con la mitad juntas dos mil ochocientossesentainueve euros.", "Si 1 día no puedes lo cambias por otro más bajo. Y con la mitad juntas 2.869 euros.", [P("negar", "hoy no puedo", entorno=b), P("dos_botes", "entero o a la mitad", en="Y", evento="2.869", datos={"a": ["Entero", "5.738 €"], "b": ["A la mitad", "2.869 €"]})], C("A LA MITAD", "2.869 €", "tú marcas el ritmo", en="mitad", sub_en="euros.")),
     E("Comenta calendario y te llega la plantilla gratis.", "Comenta «CALENDARIO» y te llega la plantilla gratis.", [P("nevera", "la plantilla, en tu nevera", datos={"mes": 1, "dias": [1, 2, 3]})], G(palabra_en="Comenta"))]
    return [
     E("Cada mañana miras la fecha y guardas ese número en euros. Hay plantilla gratis al final.", "Cada mañana miras la fecha y guardas ese número en euros. Hay plantilla gratis al final.", [P("mirar_movil", "miras la fecha en el móvil", entorno=a), CAL("ese número, en euros", en="guardas", evento="número", datos={"mes": 1, "tacha": [8], "gris": 1, "euros": "8 €"})], G(en="Hay", palabra_en="final.")),
     E("El día cinco son cinco euros y el día veinte son veinte.", "El día 5 son 5 euros y el día 20 son 20.", [P("hucha", "día 5, cinco monedas", evento="euros", datos={"n": 5, "euros": "5 €", "txt": "5"}), P("hucha", "día 20, muchas más", en="día#2", evento="20.", datos={"n": 9, "euros": "20 €", "txt": "20", "color": "#bfd3c1", "sombra": "#9db8a1"})], dict(tipo="compara", titulo="LA REGLA", a=["Día 5", "5 €"], b=["Día 20", "20 €"], en="5#2", b_en="20.")),
     E("Al acabar el mes tienes más de cuatrocientos euros. Al acabar el año tienes cinco mil setecientostreintaiocho.", "Al acabar el mes tienes más de 400 euros. Al acabar el año tienes 5.738.", [CAL("el mes completo", evento="400", datos={"mes": 4, "hasta": 30, "euros": "465 €"}), P("aplaudir", "y el año entero: lo has hecho", en="año", entorno=b)], C("AL ACABAR 2027", "5.738 €", "de 406 € a 496 € cada mes", en="año", sub_en="5.738.")),
     E("¿Demasiado para ti? Con la mitad juntas dos mil ochocientossesentainueve euros.", "¿Demasiado para ti? Con la mitad juntas 2.869 euros.", [P("encogerse", "¿demasiado?", entorno=a), P("dos_botes", "entero o a la mitad", en="Con", evento="2.869", datos={"a": ["Entero", "5.738 €"], "b": ["A la mitad", "2.869 €"]})], C("A LA MITAD", "2.869 €", "el día 20, 10 €", en="mitad", sub_en="euros.")),
     E("Comenta calendario y te llega la plantilla para marcar cada día.", "Comenta «CALENDARIO» y te llega la plantilla para marcar cada día.", [P("agenda", "tu plantilla, día a día", datos={"titulo": "TU 2027", "dias": [1, 2, 3, 4, 5, 6]})], G(palabra_en="Comenta"))]

CUERPO = """Reto del calendario: cada día guardas el número del día. El 1, 1 €. El 13, 13 €. El 31, 31 €.

Un mes de 31 días son 496 €; uno de 30, 465 €; febrero, 406 €. En todo 2027, 5.738 €.

¿Mucho? A la mitad, 2.869 €. Y si un día no llegas, cámbialo por otro más bajo del mismo mes. Es ahorro, no inversión: no da rentabilidad.

📩 Comenta CALENDARIO y te llega la plantilla gratis por mensaje privado.

#retodeahorro #ahorro2027 #ahorrardinero #finanzaspersonales

Cálculo propio: suma de los días de cada mes de 2027.
Contenido informativo, no es asesoramiento financiero.
"""

def main():
    q = R / "respuestas/claves.json"; J = json.loads(q.read_text(encoding="utf-8")); base = J["reels"][next(k for k in J["reels"] if k.startswith("csf-94"))]
    o = R / "generator/trials_orden.json"; O = json.loads(o.read_text(encoding="utf-8"))
    for n, (t, polo, (a, b), voz, texto, planos, tarjeta, (tit, cif), canvia, linea) in H.items():
        slug = f"trial-calendario-{n:02d}"
        d = {"slug": slug, "trial": "csf-94", "voice": "csf", "music_seed": 600 + n, "portada": dict(kicker="RETO DEL CALENDARIO", tema="oro", titulo=tit, cifra=cif, icono="calendar-days", pose="sorpresa" if n % 2 else "complice"),
             "personaje": {"bucle": False, "lleva": "nada", "bote": "2027", "entorno": a, "look": {"color": POLO[polo]} if polo else {}, "analisis": {"idea": "Cada día guardas el número del día: 5.738 € en 2027.", "entornos": "El calendario, la hucha y las notas a pantalla completa; el personaje, solo cuando reacciona.", "nuevo": f"Gancho nuevo y cuerpo {t}: otro guion y otros dibujos que csf-94"}},
             "plan": {"trial": "Reel de prueba: el reto del calendario con otro gancho", "cambia": canvia, "gancho": texto, "bucle": "plantilla prometida al principio y pagada al final", "visual": "calendario"},
             "scenes": [E(voz, texto, planos, tarjeta), *cuerpo(t, a, b)]}
        (S / f"{slug}.json").write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8"); f = R / "posts" / slug; f.mkdir(parents=True, exist_ok=True); (f / "caption.txt").write_text(linea + "\n\n" + CUERPO, encoding="utf-8")
        x = {**base, "todos": True}; x.pop("boton", None); J["reels"][slug] = x; O["canvia"][slug] = canvia
        if n not in O["calendario"]: O["calendario"].append(n)
    q.write_text(json.dumps(J, ensure_ascii=False, indent=1), encoding="utf-8"); o.write_text(json.dumps(O, ensure_ascii=False, indent=1), encoding="utf-8")

if __name__ == "__main__": main()
