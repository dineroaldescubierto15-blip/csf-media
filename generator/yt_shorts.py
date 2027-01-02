#!/usr/bin/env python3
"""Shorts de YouTube hechos con los Reels que mejor han ido en Instagram (2-1-2027, petición de Pol). Guía: docs/youtube.md §3.
  python3 generator/yt_shorts.py  → generator/specs/yt-*.json y posts/yt-*/youtube.json
Parten de las versiones que corrigen el punto de fuga (trials_corba.py). Cambia lo que en YouTube no sirve: ni «Comenta PALABRA» ni plantilla prometida en el vídeo
(no hay respuesta por privado); el cierre es una pregunta fácil de contestar. Los totales, siempre con «euros» y la centena junta."""
import json, pathlib, re, shutil
R = pathlib.Path(__file__).resolve().parent.parent; S = R / "generator/specs"; WEB = "https://dineroaldescubierto15-blip.github.io/csf-media/plantillas/"
LEGAL = '<div class="src" data-in="0.2" data-a="fade">Contenido informativo, no es asesoramiento financiero.</div>'
def di(e, voz, texto): e.update(voz=voz, texto=texto)
def cierre(e, voz, texto, tarjeta, por=None):
    di(e, voz, texto); e["tarjeta"] = tarjeta
    if por: e["planos"][0]["por"] = por
def cierre_html(e, voz, texto, titulo, a, b):
    """Pregunta grande y dos opciones en tarjetas negras: (rótulo, cifra)."""
    di(e, voz, texto); caja = lambda x, t, s: (f'<div data-in="{t}" data-a="pop" data-sfx="{s}" style="flex:1;background:#0F0F0E;border-radius:34px;padding:44px 20px;text-align:center;box-shadow:0 20px 50px rgba(0,0,0,.28)">'
        f'<div style="font-size:42px;font-weight:700;color:#F5F5F2">{x[0]}</div><div style="font-size:100px;font-weight:900;letter-spacing:-.03em;color:#F4C542;margin-top:14px">{x[1]}</div></div>')
    e["html"] = (f'<div class="col center" style="gap:44px;margin-top:-20px"><div class="dark" data-in="0" data-a="up" style="font-size:92px;font-weight:900;line-height:1.05;text-align:center">{titulo}</div>'
        f'<div style="display:flex;gap:28px;width:900px">{caja(a, 0.1, "pop")}{caja(b, 0.9, "pop")}</div></div>' + LEGAL)

def ultima(d):
    s = d["scenes"]; s[1]["tarjeta"]["sub"] = "nunca más de 9 € al día"
    di(s[1], "La regla es mirar qué día es y guardar el último número. El día trece guardas tres euros y el día veintisiete guardas siete euros.", "La regla es mirar qué día es y guardar el último número. El día 13 guardas 3 euros y el día 27 guardas 7 euros.")
    s[1]["planos"][1]["en"] = "guardar"
    cierre(s[6], "¿Qué día es hoy? Pues ya sabes cuánto te toca guardar.", "¿Qué día es hoy? Pues ya sabes cuánto te toca guardar.",
        {"tipo": "cifra", "titulo": "¿QUÉ DÍA ES HOY?", "cifra": "¿? €", "sub": "su última cifra, a la hucha", "en": "hoy", "sub_en": "cuánto"}, "pregunta por hoy y vuelca el bote: enlaza con el inicio")
def cinco(d):
    s = d["scenes"]; s[2]["tarjeta"]["titulo"] = "GUARDAS EL NÚMERO DEL DÍA"
    di(s[1], "Solo cuentan los días que acaban en cinco o en cero. Y guardas el número del día.", "Solo cuentan los días que acaban en 5 o en 0. Y guardas el número del día."); s[1]["planos"][1]["en"] = "guardas"
    di(s[2], "El día cinco guardas cinco euros y el día treinta guardas treinta euros.", "El día 5 guardas 5 euros y el día 30 guardas 30 euros.")
    di(s[3], "Un mes suma cientocinco euros y todo el año son mil doscientostreinta euros.", "Un mes suma 105 euros y todo el año son 1.230 euros."); s[3]["planos"][1].update(en="todo", evento="año")
    di(s[4], "¿Te parece mucho? Hazlo a la mitad y son seiscientosquince euros.", "¿Te parece mucho? Hazlo a la mitad y son 615 euros.")
    cierre(s[5], "¿Y tú cómo lo harías, entero o a la mitad?", "¿Y tú cómo lo harías, entero o a la mitad?", {"tipo": "compara", "titulo": "¿Y TÚ?", "a": ["Entero", "1.230 €"], "b": ["A la mitad", "615 €"], "en": "entero", "b_en": "mitad"}, "hace la pregunta y el bote vuelve a volcarse: enlaza con el inicio")
def calendario(d):
    s = d["scenes"]; di(s[0], "Son casi seis mil euros. Solo mirando el calendario.", "Son casi 6.000 euros. Solo mirando el calendario.")
    di(s[1], "La regla es guardar el número del día. El día uno guardas un euro y el día trece guardas trece euros.", "La regla es guardar el número del día. El día 1 guardas 1 euro y el día 13 guardas 13 euros.")
    di(s[2], "Un mes de treintaiún días suma cuatrocientosnoventaiséis euros.", "Un mes de 31 días suma 496 euros.")
    di(s[3], "Y todo el año son cinco mil setecientostreintaiocho euros.", "Y todo el año son 5.738 euros.")
    di(s[4], "¿Es mucho? Hazlo a la mitad y son dos mil ochocientossesentainueve euros.", "¿Es mucho? Hazlo a la mitad y son 2.869 euros.")
    cierre_html(s[5], "¿Hasta qué día del mes crees que aguantarías?", "¿Hasta qué día del mes crees que aguantarías?", "¿Hasta qué día<br>aguantarías?", ("Día 13", "13 €"), ("Día 31", "31 €"))
def laborables(d):
    s = d["scenes"]; assert "AL FINAL, LA PLANTILLA GRATIS" in s[1]["html"]; s[1]["html"] = s[1]["html"].replace("AL FINAL, LA PLANTILLA GRATIS", "EN EUROS, A LA HUCHA")
    di(s[2], "Enero suma trescientostreintaiún euros.", "Enero suma 331 euros."); di(s[3], "Y todo el año son cuatro mil setentaisiete euros.", "Y todo el año son 4.077 euros.")
    di(s[4], "¿Y si le sumas el reto del finde? El calendario entero son cinco mil setecientostreintaiocho euros.", "¿Y si le sumas el reto del finde? El calendario entero son 5.738 euros.")
    for i in (4, 5): s[i]["html"] = re.sub(r'<div class="src".*?</div>', "", s[i]["html"].replace(" (N.º 12)", ""), flags=re.S)   # el subtítulo de dos líneas pisaba la cuenta (va en la descripción)
    di(s[5], "¿Te parece mucho? Hazlo a la mitad y son casi dos mil cuarenta euros.", "¿Te parece mucho? Hazlo a la mitad y son casi 2.040 euros.")
    cierre_html(s[6], "¿Tú cuál harías, de lunes a viernes o solo el finde?", "¿Tú cuál harías, de lunes a viernes o solo el finde?", "¿Tú cuál<br>harías?", ("Lunes a viernes", "4.077 €"), ("Solo el finde", "1.661 €"))
def domingos(d):
    s = d["scenes"]; s[1]["tarjeta"]["sub"] = "los domingos, 0 €"
    di(s[1], "La regla es guardar el número del día menos los domingos. El sábado dieciséis guardas dieciséis euros. Y el domingo diecisiete no guardas nada.", "La regla es guardar el número del día menos los domingos. El sábado 16 guardas 16 euros. Y el domingo 17 no guardas nada.")
    for x in [*s[1]["planos"], s[1]["tarjeta"]]: x.update({k: "domingo" for k in ("en", "evento") if x.get(k) == "Domingo"})
    di(s[3], "Y todo el año son cuatro mil ochocientosnoventaisiete euros.", "Y todo el año son 4.897 euros."); s[3]["tarjeta"]["en"] = "año"
    di(s[4], "¿Te parece mucho? Hazlo a la mitad y son casi dos mil cuatrocientoscincuenta euros.", "¿Te parece mucho? Hazlo a la mitad y son casi 2.450 euros.")
    cierre(s[5], "¿Y tú qué día de la semana te quedarías libre?", "¿Y tú qué día de la semana te quedarías libre?", {"tipo": "cifra", "titulo": "¿Y TÚ?", "cifra": "¿Qué día?", "sub": "te quedarías libre", "en": "qué", "sub_en": "quedarías"}, "hace la pregunta y el bote vuelve a volcarse: enlaza con el inicio")
def doce(d):
    s = d["scenes"]; s[0]["tarjeta"]["sub"] = "uno por mes, todos distintos"
    cierre(s[8], "¿Qué mes de los doce te costaría más?", "¿Qué mes de los 12 te costaría más?", {"tipo": "cifra", "titulo": "LOS 12 RETOS: 999 €", "cifra": "¿Qué mes?", "sub": "te costaría más", "en": "mes", "sub_en": "costaría"}); s[8]["planos"][0]["evento"] = "12"

N = "Es ahorro, no inversión: no da rentabilidad."; L = "Contenido informativo, no es asesoramiento financiero."
V = {  # slug: (función, versión de partida, título, texto, pregunta, cálculo, plantilla, etiquetas)
 "yt-ultima-cifra": (ultima, "ultima-16", "Reto de ahorro: 1.000 € guardando solo la última cifra del día", "Guardas solo la última cifra del día: el 13, 3 €; el 27, 7 €; el 20, nada. Nunca más de 9 € en un día.\n\nEn unos 7 meses y medio llegas a 1.000 €. En un año, 1.618 €.", "¿Qué número te toca hoy? 👇", "Cálculo propio con los 365 días de 2027.", "calendario-versiones.html?v=ultima", "reto de ahorro, ahorrar 1000 euros, cómo ahorrar dinero, ahorro 2027"),
 "yt-cinco": (cinco, "cinco-11", "Reto de ahorro de 6 días al mes: 1.230 € en un año", "Solo guardas los días que acaban en 5 o en 0: el 5, 5 €; el 30, 30 €.\n\nUn mes normal suma 105 €. Todo 2027, 1.230 €. A la mitad, 615 €.", "¿Entero o a la mitad? 👇", "Cálculo propio: 11 meses de 105 € y febrero de 75 €.", "calendario-versiones.html?v=cinco", "reto de ahorro, cómo ahorrar dinero, ahorro 2027, ahorrar poco a poco"),
 "yt-calendario": (calendario, "calendario-24", "Reto del calendario: 5.738 € en un año guardando el número del día", "Guardas el número del día: el 1, 1 €; el 13, 13 €; el 31, 31 €.\n\nUn mes de 31 días suma 496 €. Todo 2027, 5.738 €. A la mitad, 2.869 €.", "¿Hasta qué día del mes aguantarías? 👇", "Cálculo propio: 7 meses de 31 días, 4 de 30 y febrero de 28.", "calendario.html", "reto del calendario, reto de ahorro, cómo ahorrar dinero, ahorro 2027"),
 "yt-laborables": (laborables, "laborables-01", "Reto de ahorro de lunes a viernes: 4.077 € y el finde descansas", "De lunes a viernes guardas el número del día. Sábado y domingo, nada.\n\nEnero suma 331 €. Todo 2027, 4.077 €. A la mitad, 2.038,50 €.", "¿De lunes a viernes o solo el finde? 👇", "Cálculo propio: 261 días de lunes a viernes en 2027. Solo los fines de semana, 1.661 €.", "laborables.html", "reto de ahorro, ahorrar cada día, cómo ahorrar dinero, ahorro 2027"),
 "yt-domingos": (domingos, "domingos-01", "Reto de ahorro con los domingos libres: 4.897 € en un año", "Guardas el número del día, menos los domingos. Son 52 días de descanso y solo dejas de guardar 841 €.\n\nTodo 2027 suma 4.897 €. A la mitad, 2.448,50 €.", "¿Qué día te quedarías libre tú? 👇", "Cálculo propio con el calendario de 2027.", "calendario-versiones.html?v=domingo", "reto de ahorro, cómo ahorrar dinero, ahorro 2027, ahorrar sin esfuerzo"),
 "yt-doce-retos": (doce, "doce-01", "12 retos de ahorro, uno por mes: 999 € en un año", "Un reto distinto cada mes: los lunes de enero, 2 € al día en febrero, los viernes de marzo… y agosto, nada.\n\nEntre los 12 suman 999 €. Si un mes sale mal, no arrastras nada.", "¿Qué mes te costaría más? 👇", "Cálculo propio con el calendario de 2027.", "casillas.html?v=doce", "retos de ahorro, reto por mes, cómo ahorrar dinero, ahorro 2027"),
}
def main():
    for i, (slug, (f, de, tit, txt, preg, calc, web, tags)) in enumerate(V.items()):
        t = (S / f"trial-{de}.json").read_text(encoding="utf-8"); t = re.sub(r"(RETOS DE AHORRO 2027) · N\.º \d+", r"\1", t); d = json.loads(t); d.pop("trial", None); f(d)
        g = d["scenes"][0]["texto"]; d.update(slug=slug, music_seed=940 + i); d["plan"].update(trial="", cambia="", version_de=f"trial-{de}", visual="Short de YouTube", gancho=g, ganchos=[g], experimentos=[])
        todo = json.dumps(d["scenes"], ensure_ascii=False); assert not re.search(r"comenta |plantilla|gratis|escribe ", todo, re.I), (slug, re.search(r".{40}(comenta |plantilla|gratis|escribe ).{20}", todo, re.I))
        (S / f"{slug}.json").write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8"); p = R / "posts" / slug; p.mkdir(parents=True, exist_ok=True)
        if (a := R / f"posts/trial-{de}/assets").is_dir(): shutil.copytree(a, p / "assets", dirs_exist_ok=True)
        desc = f"{txt}\n\n{preg}\n\n" + (f"Plantilla gratis para marcar tus días: {WEB}{web}\n\n" if web else "") + f"#retodeahorro #ahorro2027 #ahorrar #finanzaspersonales\n\n{calc} {N} {L}"
        (p / "youtube.json").write_text(json.dumps({"titulo": tit, "descripcion": desc, "etiquetas": tags.split(", ")}, ensure_ascii=False, indent=1) + "\n", encoding="utf-8"); print(slug, len(tit))
if __name__ == "__main__": main()
