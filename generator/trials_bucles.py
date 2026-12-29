#!/usr/bin/env python3
"""Estructura con bucles (29-12-2026, dos vídeos que envió Pol; docs/estructura.md §«Bucles y mapa»): gancho → promesa → valor 1 → bucle → valor 2 → bucle → valor 3 → acción,
con el mapa entero a la vista desde el fotograma 0 y barra de progreso. Tema: las 3 maneras de hacer el reto del calendario. Prueba E20 frente a trial-calendario-11…20.
  python3 generator/trials_bucles.py  → trial-calendario-21 y 22"""
import copy, json, pathlib
R = pathlib.Path(__file__).resolve().parent.parent; S = R / "generator/specs"
P = lambda a, por, **k: {"accion": a, "por": por, **k}
E = lambda voz, texto, planos, tarjeta: dict(voz=voz, texto=texto, html="<div></div>", planos=planos, tarjeta=tarjeta)
C = lambda tit, c, sub, **k: dict(tipo="cifra", titulo=tit, cifra=c, sub=sub, **k); GO = dict(en=-.5, sub_en=-.4)
M = lambda por, ev=None, en=None, **k: P("tres_caminos", por, **({"evento": ev} if ev else {}), **({"en": en} if en else {}), datos=k)
G = {
 21: dict(canvia="estructura amb 2 bucles i mapa · ganxo: «Son 5.738 euros solo con un calendario. Hay 3 maneras de hacerlo»", tipo="mapa cerrado", linea="Reto del calendario: 3 maneras de ahorrar 5.738 € (o la mitad) en 2027.", portada=("3 maneras", "5.738 €"),
          esc=E("Son cinco mil setecientostreintaiocho euros solo con un calendario. Hay tres maneras de hacerlo.", "Son 5.738 euros solo con un calendario. Hay 3 maneras de hacerlo.", [M("las tres maneras, cerradas", 1.0)], C("EL RETO DEL CALENDARIO", "5.738 €", "hay 3 maneras de hacerlo", **GO))),
 22: dict(canvia="estructura amb 2 bucles i mapa · ganxo: «Son 5.738 euros sin sufrir a final de mes»", tipo="resultado sin dolor", linea="5.738 € en 2027 sin sufrir a final de mes: 3 maneras de hacer el reto del calendario.", portada=("Sin sufrir a final de mes", "5.738 €"),
          esc=E("Son cinco mil setecientostreintaiocho euros sin sufrir a final de mes.", "Son 5.738 euros sin sufrir a final de mes.", [P("abrazar_pot", "el bote lleno y tranquilo", evento="5.738", entorno="cafeteria"), M("tres maneras, aún cerradas", "mes.", "sin")], C("EL RETO DEL CALENDARIO", "5.738 €", "sin sufrir a final de mes", **GO))),
}
CUERPO = [
 E("Te llevas las tres y la plantilla gratis.", "Te llevas las 3 y la plantilla gratis.", [P("saludar", "la promesa: tres maneras y un regalo", entorno="salon")], dict(tipo="regalo", titulo="3 MANERAS + PLANTILLA", palabra="CALENDARIO", palabra_en="gratis.")),
 E("La normal es guardar cada día su número. El uno un euro y el treintaiuno treintaiún euros.", "La normal es guardar cada día su número. El 1, 1 euro y el 31, 31 euros.", [M("se abre la primera: sube cada día", "31", foco=0)], dict(tipo="compara", titulo="1 · NORMAL", a=["Día 1", "1 €"], b=["Día 31", "31 €"], en="El", b_en="31,")),
 E("Pero tiene una trampa y llega a final de mes.", "Pero tiene una trampa y llega a final de mes.", [M("los siete últimos días, en rojo", "final", foco=0, final=1, pega="¿?")], C("LA TRAMPA", "¿?", "del día 25 al 31", sub_en="final")),
 E("La última semana son cientonoventaiséis euros. Así que dale la vuelta y empieza por treintaiuno el día que cobras.", "La última semana son 196 euros. Así que dale la vuelta y empieza por 31 el día que cobras.",
   [M("lo que pesa la última semana", "196", foco=0, final=1, pega="196 €"), M("se abre la segunda: baja cada día", "31", "Así", foco=1, vistos=1)], dict(tipo="compara", titulo="LA ÚLTIMA SEMANA", a=["Normal", "196 €"], b=["Al revés", "28 €"], en="196", b_en="vuelta")),
 E("Y aún falta la más fácil de acabar.", "Y aún falta la más fácil de acabar.", [M("queda una cerrada", "falta", vistos=2)], C("FALTA UNA", "¿?", "la más fácil de acabar", sub_en="fácil")),
 E("Es la mitad de cada día y nunca pasas de dieciséis euros. Son dos mil ochocientossesentainueve.", "Es la mitad de cada día y nunca pasas de 16 euros. Son 2.869.", [M("se abre la tercera: la mitad de alta", "2.869.", foco=2, vistos=2)], C("3 · A LA MITAD", "2.869 €", "nunca más de 16 € al día", en="2.869.", sub_en="pasas")),
 E("Guárdate el vídeo y comenta calendario para tener la plantilla.", "Guárdate el vídeo y comenta «CALENDARIO» para tener la plantilla.", [M("las tres abiertas: el mapa completo", "vídeo", todas=1)], dict(tipo="regalo", titulo="PLANTILLA GRATIS", palabra="CALENDARIO", palabra_en="comenta")),
]
CAP = """1. NORMAL: el día 1, 1 €; el 31, 31 €. Un mes de 31 días son 496 €, y la última semana, 196 €.
2. AL REVÉS: el día 1, 31 €; el 31, 1 €. El total es el mismo, pero la última semana baja a 28 €.
3. A LA MITAD: la mitad de cada número, nunca más de 15,50 €. En todo 2027, 2.869 €.

Elige la que puedas acabar. Es ahorro, no inversión: no da rentabilidad.

📩 Comenta CALENDARIO y te llega la plantilla gratis por mensaje privado.

¿Cuál harías tú: 1, 2 o 3? 👇

#retodeahorro #ahorro2027 #ahorrardinero #finanzaspersonales

Cálculo propio: suma de los días de cada mes de 2027; última semana de un mes de 31 días: 25 + 26 + … + 31 = 196 € y 7 + 6 + … + 1 = 28 €.
Contenido informativo, no es asesoramiento financiero.
"""
def main():
    q = R / "respuestas/claves.json"; J = json.loads(q.read_text(encoding="utf-8")); K = J["reels"]; o = R / "generator/trials_orden.json"; O = json.loads(o.read_text(encoding="utf-8"))
    for n, g in G.items():
        s = f"trial-calendario-{n}"; t, c = g["portada"]
        d = {"slug": s, "trial": "bucles", "voice": "csf", "music_seed": 600 + n, "portada": dict(kicker="RETO DEL CALENDARIO", tema="oro", titulo=t, cifra=c, icono="calendar-days", pose="sorpresa"),
             "personaje": {"bucle": False, "lleva": "nada", "bote": "2027", "entorno": "salon", "barra": 1, "analisis": {"idea": "Tres maneras de hacer el reto del calendario; cada una se abre después de una duda.", "entornos": "El mapa de las tres maneras a pantalla completa; el salón, solo para la promesa.", "nuevo": "Plano «tres_caminos» (mapa cerrado que se destapa) y barra de progreso"}},
             "plan": {"trial": "Reel de prueba: estructura con bucles", "cambia": g["canvia"], "gancho": g["esc"]["texto"], "ganxo_tipus": g["tipo"], "bucle": "dos bucles hablados («tiene una trampa», «aún falta la más fácil») y fichas cerradas a la vista", "visual": "mapa que se destapa", "experimentos": ["E20"]},
             "scenes": [copy.deepcopy(g["esc"]), *copy.deepcopy(CUERPO)]}
        (S / f"{s}.json").write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8"); f = R / "posts" / s; f.mkdir(parents=True, exist_ok=True); (f / "caption.txt").write_text(g["linea"] + "\n\n" + CAP, encoding="utf-8")
        K[s] = {k: v for k, v in K["trial-calendario-08"].items() if k not in ("boton", "boton_texto")}; O["canvia"][s] = g["canvia"]
    O["calendario"] = [*[n for n in O["calendario"] if n not in G], *G]
    q.write_text(json.dumps(J, ensure_ascii=False, indent=1), encoding="utf-8"); o.write_text(json.dumps(O, ensure_ascii=False, indent=1), encoding="utf-8")
if __name__ == "__main__": main()
