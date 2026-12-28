#!/usr/bin/env python3
"""5 ganchos para el mismo Reel (28-12-2026, petición de Pol): cuánto dinero deberías tener ahorrado a tu edad, de 5 en 5 años. Para Reels de prueba.
  python3 generator/trials_edad.py  → generator/specs/trial-edad-01…05.json, posts/<slug>/caption.txt y respuestas/claves.json
Del segundo 4 al final es el mismo guion; cambian el gancho (escena 1: frase, dibujo y tarjeta), el color del polo y dos sitios. Fuentes: docs/trial-reels.md §4."""
import copy, json, pathlib
R = pathlib.Path(__file__).resolve().parent.parent; S = R / "generator/specs"
P = lambda a, por, **k: {"accion": a, "por": por, **k}
E = lambda voz, texto, planos, tarjeta: dict(voz=voz, texto=texto, html="<div></div>", planos=planos, tarjeta=tarjeta)
POLO = {2: dict(shirt="#dbe7f3", shirtS="#b3c8dd", shirtL="#4c6480"), 3: dict(shirt="#dfe9dc", shirtS="#b9cbb5", shirtL="#54694f"), 4: dict(shirt="#3f5877", shirtS="#2d4360", shirtL="#16263a"), 5: dict(shirt="#f6ecd6", shirtS="#dccba6", shirtL="#7b6a45")}
SITIOS = {1: ("oficina", "salon"), 2: ("biblioteca", "cocina"), 3: ("cafeteria", "habitacion"), 4: ("salon", "oficina"), 5: ("cocina", "biblioteca")}
CIFRA = lambda tit, c, sub, **k: dict(tipo="cifra", titulo=tit, cifra=c, sub=sub, en=-.5, sub_en=-.4, **k)

GANCHOS = {
 1: dict(tipo="pregunta directa", canvia="ganxo: «¿Cuánto dinero deberías tener ahorrado a tu edad?» · l’escala d’edats amb la marca «¿TÚ?»", portada=("A tu edad, ¿cuánto?", "30 · 40 · 50"),
         esc=E("¿Cuánto dinero deberías tener ahorrado a tu edad?", "¿Cuánto dinero deberías tener ahorrado a tu edad?", [P("escala_edad", "la escalera entera y la marca que salta: ¿tú dónde estás?", datos={"ya": 1, "pin": 1})], CIFRA("AHORRO POR EDAD", "¿Cuánto?", "de los 30 a los 65"))),
 2: dict(tipo="resultado primero", canvia="ganxo: «Con 30, un año de sueldo ahorrado. Con 40, tres. ¿Y con la tuya?» · el resultat primer", portada=("Con 40, 3 años de sueldo", "¿Y con tu edad?"),
         esc=E("Con treinta, un año de sueldo ahorrado. Con cuarenta, tres. ¿Y con tu edad?", "Con 30, 1 año de sueldo ahorrado. Con 40, 3. ¿Y con tu edad?", [P("escala_edad", "sube el escalón de los 30", datos={"foco": 0, "ya": 1}), P("escala_edad", "y el de los 40, tres veces más alto", en="40,", datos={"foco": 2, "ya": 1})], dict(tipo="compara", titulo="LO QUE DEBERÍAS TENER", a=["Con 30", "1 año"], b=["Con 40", "3 años"], en=-.5, b_en="3."))),
 3: dict(tipo="cifra que choca", canvia="ganxo: «Con 40 años deberías tener 72.000 euros. ¿Los tienes?» · el pastís dels 40 i la xifra", portada=("Con 40 años", "72.000 €"),
         esc=E("Con cuarenta años deberías tener setentaidós mil euros. ¿Los tienes?", "Con 40 años deberías tener 72.000 euros. ¿Los tienes?", [P("tarta", "cumples cuarenta y cae la cifra", evento=1.2, datos={"num": 40, "euros": "72.000 €"})], CIFRA("CON 40 AÑOS", "72.000 €", "con un sueldo de 24.000 € brutos"))),
 4: dict(tipo="truco con tu edad", canvia="ganxo: «Coge tu edad, réstale 25…» · la calculadora des del primer segon", portada=("Tu edad menos 25", "= tu ahorro"),
         esc=E("Coge tu edad y réstale veinticinco. Así sabrás cuánto deberías tener ahorrado.", "Coge tu edad y réstale 25. Así sabrás cuánto deberías tener ahorrado.", [P("resta_edad", "tu edad menos veinticinco, en grande", datos={"gira": 1, "edad": 40, "en": ["25.", "sabrás", "ahorrado."], "fin": "¿cuánto?"})], CIFRA("HAZ LA CUENTA", "tu edad − 25", "y sabrás cuánto te toca"))),
 5: dict(tipo="reto personal", canvia="ganxo: «¿Vas tarde con tus ahorros?» · el personatge i l’agulla «tarde / bien»", portada=("¿Vas tarde?", "Mira tu edad"),
         esc=E("¿Vas tarde con tus ahorros? Lo sabes en diez segundos, solo con tu edad.", "¿Vas tarde con tus ahorros? Lo sabes en 10 segundos, solo con tu edad.", [P("encogerse", "¿voy tarde? no lo sé", entorno="gimnasio"), P("escala_edad", "diez segundos para encontrar tu escalón", en="Lo", datos={"ya": 1, "pin": 1})], CIFRA("TU AHORRO", "¿Vas tarde?", "compruébalo con tu edad"))),
}

def cuerpo(n):
    a, b = SITIOS[n]
    return [
     E("Al final, tu cifra gratis.", "Al final, tu cifra gratis.",
       [P("saludar", "quédate, hay regalo", entorno=a)], dict(tipo="regalo", titulo="TU CIFRA GRATIS", frase="Comenta tu edad", palabra="TU EDAD", palabra_en="gratis.")),
     E("La regla: resta veinticinco a tu edad y divide entre cinco. Son tus años de sueldo.", "La regla: resta 25 a tu edad y divide entre 5. Son tus años de sueldo.",
       [P("resta_edad", "la cuenta con cuarenta años", evento="Son", datos={"edad": 40, "en": ["25", "5.", "años"]})], dict(tipo="compara", titulo="FÓRMULA GREENE · CON 40 AÑOS", a=["40 − 25", "15"], b=["15 ÷ 5", "3 años"], en="25", b_en="años")),
     E("A los treinta, uno. A los treintaicinco, dos. A los cuarenta, tres. Cada cinco años, un sueldo más, hasta ocho a los sesentaicinco.", "A los 30, 1. A los 35, 2. A los 40, 3. Cada 5 años, 1 sueldo más, hasta 8 a los 65.",
       [P("escala_edad", "un escalón cada cinco años, en su palabra", evento="65.", datos={"en": ["1.", "2.", "3."]})], dict(tipo="cifra", titulo="CADA 5 AÑOS", cifra="+1 sueldo", sub="brutos, de un año entero", en="Cada", sub_en="más,")),
     E("Con un sueldo de veinticuatro mil, a los cuarenta son setentaidós mil euros.", "Con un sueldo de 24.000, a los 40 son 72.000 euros.",
       [P("escala_edad", "un escalón son veinticuatro mil euros", evento="24.000,", datos={"ya": 1, "foco": 0, "euros": "24.000 €"}), P("escala_edad", "a los cuarenta, tres escalones", en="40", evento="72.000", datos={"ya": 1, "foco": 2, "euros": "72.000 €"})], dict(tipo="cifra", titulo="CON 40 AÑOS", cifra="72.000 €", sub="24.000 € brutos × 3", en="72.000", sub_en="euros.")),
     E("¿No llegas? La mitad de los hogares con ahorros no pasa de diecisiete mil seiscientos.", "¿No llegas? La mitad de los hogares con ahorros no pasa de 17.600.",
       [P("negar", "no, no llego", entorno=b), P("hucha", "lo que hay de verdad en el hogar del medio", en="La", evento="17.600", datos={"n": 3, "euros": "17.600 €", "txt": "€"})], dict(tipo="compara", titulo="REGLA Y REALIDAD", a=["A los 40, la regla", "72.000 €"], b=["El hogar mediano", "17.600 €"], en="La", b_en="17.600")),
     E("Ojo: la regla es de Estados Unidos y aquí la pensión cubre más.", "Ojo: la regla es de Estados Unidos y aquí la pensión cubre más.",
       [P("susurrar", "el matiz, en confianza", entorno=a), P("columnas", "lo que cubre la pensión en cada país", en="aquí", evento="más.", datos={"col": [["EE. UU.", 40], ["ESPAÑA", 80]], "esc": 10, "sufix": " %"})], dict(tipo="compara", titulo="LA PENSIÓN CUBRE DEL SUELDO", a=["EE. UU.", "40 %"], b=["España", "80 %"], en="Unidos", b_en="aquí")),
     E("Comenta tu edad y te llega tu cifra gratis. ¿Vas por delante o por detrás?", "Comenta tu edad y te llega tu cifra gratis. ¿Vas por delante o por detrás?",
       [P("escala_edad", "¿tú en qué escalón estás?", datos={"ya": 1, "pin": 1})], dict(tipo="regalo", titulo="TU CIFRA GRATIS", frase="Comenta tu edad", palabra="TU EDAD", palabra_en="Comenta")),
    ]

LINEA = {1: "Cuánto dinero deberías tener ahorrado a tu edad, de los 30 a los 65 📊", 2: "Con 30, un año de sueldo ahorrado. Con 40, tres. Mira tu edad 👇", 3: "72.000 € ahorrados a los 40: lo que pide la regla y lo que hay de verdad 👀",
         4: "Resta 25 a tu edad: así sabes cuánto deberías tener ahorrado 🧮", 5: "¿Vas tarde con tus ahorros? Compruébalo con tu edad ⏱️"}
CUERPO = """Es la fórmula Greene. A tu edad le restas 25 y divides entre 5: salen los años de sueldo bruto que deberías tener ahorrados.

30 años · 1 sueldo anual
35 · 2
40 · 3
45 · 4
50 · 5
55 · 6
60 · 7
65 · 8

Con un sueldo de 24.000 € brutos, a los 40 son 72.000 €. ¿No llegas? El hogar mediano con ahorros en España tiene 17.600 €, contando cuentas, fondos y demás activos financieros.

El matiz: es una regla de Estados Unidos, pensada para la jubilación. Aquí la pensión pública cubre más parte del sueldo (en torno al 80 %, frente al 40 % de allí), así que úsala de guía, no de examen. Primero, tu colchón de emergencia.

📩 Comenta tu edad y te llega gratis la calculadora con tu cifra por mensaje privado.

¿Vas por delante o por detrás? 👇

#ahorro #finanzaspersonales #ahorrardinero #jubilacion

Fuentes: fórmula Greene (VidaCaixa, Bankinter); Banco de España, EFF 2024; OCDE, Pensions at a Glance 2025. Cálculo propio.
Contenido informativo, no es asesoramiento financiero.
"""

def main():
    q = R / "respuestas/claves.json"; J = json.loads(q.read_text(encoding="utf-8"))
    for n, g in GANCHOS.items():
        slug = f"trial-edad-{n:02d}"; t, c = g["portada"]
        d = {"slug": slug, "trial": "nuevo", "voice": "csf", "music_seed": 520 + n,
             "portada": dict(kicker="AHORRO POR EDAD", tema="oro", titulo=t, cifra=c, icono="hourglass", pose="sorpresa"),
             "personaje": {"bucle": False, "lleva": "nada", "bote": "2027", "entorno": SITIOS[n][0], "look": {"color": POLO[n]} if n in POLO else {},
                           "analisis": {"idea": "Cuánto deberías tener ahorrado a tu edad, de 5 en 5 años: (edad − 25) ÷ 5 = años de sueldo.", "entornos": "La escalera y la cuenta a pantalla completa; el personaje, solo para el regalo, la reacción y el matiz.", "nuevo": "Planos nuevos «escala_edad» y «resta_edad»"}},
             "plan": {"trial": "Reel de prueba: mismo Reel, 5 ganchos", "cambia": g["canvia"], "gancho": g["esc"]["texto"], "ganxo_tipus": g["tipo"], "bucle": "la cifra propia se promete en la escena 2 y se paga al comentar la edad", "visual": "escalera de edades"},
             "scenes": [copy.deepcopy(g["esc"]), *cuerpo(n)]}
        (S / f"{slug}.json").write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8"); f = R / "posts" / slug; f.mkdir(parents=True, exist_ok=True); (f / "caption.txt").write_text(LINEA[n] + "\n\n" + CUERPO, encoding="utf-8")
        J["reels"][slug] = {"palabra": "EDAD", "regalo": "tu cifra de ahorro por edad", "todos": True, "edad_en_enlace": True, "web": "https://dineroaldescubierto15-blip.github.io/csf-media/plantillas/ahorro-edad.html", "web_desc": "Calculadora con tu edad y tu sueldo: tu cifra, la de cada 5 años y cuánto guardar al mes para el siguiente escalón"}
    q.write_text(json.dumps(J, ensure_ascii=False, indent=1), encoding="utf-8")
    o = R / "generator/trials_orden.json"; O = json.loads(o.read_text(encoding="utf-8")); O["edad"] = [3, 1, 4, 2, 5]; O["canvia"].update({f"trial-edad-{n:02d}": g["canvia"] for n, g in GANCHOS.items()}); o.write_text(json.dumps(O, ensure_ascii=False, indent=1), encoding="utf-8")

if __name__ == "__main__": main()
