# Serie "Retos de ahorro 2027" (desde el 09-12-2026, decisión de Pol)

Los retos son lo que trae seguidores: desde el 27-11, 2 de 26 Reels (csf-65 y csf-75) hicieron el 52 % del alcance,
con 22 y 6 guardados, 9 y 3 envíos y el 34 % y el 61 % del vídeo visto (el resto: ~27 % y ~68 cuentas de alcance).
Pol aprobó el 09-12-2026: **1 reto cada día hasta enero**, guardados + plantilla por mensaje privado, bucle y 3D en
cada reto, y portada de serie.

## Reglas de cada reto
1. **Uno al día** (de los 3 Reels diarios), con **prioridad 1** para que salga el primero (9:30): es el formato que
   mejor funciona. Si ese día hay Reel de bitcoin (lunes y jueves), el reto sigue siendo el primero y bitcoin va con 0.
2. **Portada de serie**: escena 1 con el chip `RETOS DE AHORRO 2027 · N.º N` (N = número de la tabla de abajo), la
   cifra final enorme en dorado y el objeto del reto. Mismo esquema en todos para que la cuadrícula del perfil se lea
   como una serie.
3. **3D del objeto en las escenas clave** (sobres, hucha, monedas, calendario, nómina, tarjeta…), como csf-75: lo que se
   dice, se ve. Respeta la variedad visual (`docs/skills-video.md` §6): cambia de objeto y de superficie.
4. **Bucle**: la última frase empalma con la primera (p. ej. termina "…y así llegas al último sobre." y el vídeo vuelve a
   "Último sobre: el cien."), para que se vea dos veces.
5. **Plantilla gratis al final (idea de Pol, 09-12-2026)**: el Reel la promete al principio y la da al final, para que
   valga la pena quedarse hasta el último segundo y comentar.
   - **Escena 2** (el bucle abierto del arco): "Al final, la plantilla gratis para hacerlo." (chip `AL FINAL: PLANTILLA
     GRATIS`).
   - **Palabra propia de cada reto** (Pol, 09-12-2026: con varios vídeos activos hay que saber qué plantilla enviar):
     una palabra corta y única ligada al reto (SOBRES, SEMANAS, CENTIMO, PAGATE…), dada de alta en
     `respuestas/claves.json`. La respuesta es automática (`docs/respuestas.md`). En adelante, PALABRA = esa palabra.
   - **Última escena** (cierre de hasta 3,5 s): voz "Comenta PALABRA y te llega la plantilla gratis." En pantalla, la
     tabla del reto en miniatura (el PNG de `posts/recursos/`) + el chip `COMENTA «PALABRA»` + "plantilla gratis por
     privado". Aviso legal en pequeño, como siempre.
   - **Caption**, antes de los hashtags: `📩 Comenta PALABRA y te llega la plantilla gratis por mensaje privado.`
   - Es un intercambio de valor real (la tabla existe y se envía), no un "comenta SÍ si…" vacío, que Meta penaliza.
     Que nunca prometa más de lo que es: una plantilla imprimible, no "una herramienta para hacerte rico".
   - La respuesta (mensaje privado con la plantilla + "¡Enviada! 📩" en público) la manda sola cada 5 min el workflow
     `responder-comentarios.yml`. "RETO" sirve de comodín en todos los retos de la lista.
   - "Guárdalo para empezar el 1 de enero" y "sigue la cuenta" pasan al caption.
6. **La tabla**: cada reto tiene la suya (`tools/tabla_reto.py docs/retos/<reto>.json` → `posts/recursos/<id>.png` y
   `.pdf`), hecha ANTES del vídeo para poder enseñarla en el cierre. Al entregar el Reel, manda a Pol por Telegram el
   PNG (para responder los comentarios).
7. Datos y cifras como siempre: calculadas con Python, sin prometer rentabilidades.

## El que más ha funcionado: csf-94, reto del calendario (13-12-2026, Pol: "hem de seguir per aquest camí")
El primer Reel con más comentarios e interacciones que nunca (14 comentarios con la palabra el primer día, 2 veces
más que cualquier otro). Qué tenía, para repetirlo en los próximos retos:
- **Regla de una frase y cifra concreta y redonda en la portada**: "5.738 € solo mirando el calendario" (cada día, el número del día).
- **Alternativa fácil dentro del vídeo**: en la voz, **"¿Te parece mucho? Hazlo a la mitad y son dos mil ochocientos
  sesenta y nueve."** (elegida por Pol el 16-12-2026 en la prueba de variantes; segunda opción: "¿Mucho? Haz la mitad:
  …"). La de antes ("¿Mucho? Hazlo a la mitad: …") a veces cortaba tras "hazlo" o antes de la cifra. En pantalla puede
  seguir "¿Mucho? A la mitad: 2.869 €" y pregunta que invita a opinar ("¿completo o a la mitad?").
- **Plantilla doble en el privado**: página interactiva (marca cada día, total acumulado, se guarda en el móvil) + imagen
  para imprimir día a día (tema claro v3-A). Desde ahora, cada reto nuevo lleva su página en `docs/plantillas/` y su
  imagen con `tools/tabla_reto.py` (tema claro por defecto), y las dos en `respuestas/claves.json` (`web` + `recurso`).
- **Respuesta en minutos** a cada comentario (respuesta pública que pide mirar «Solicitudes»).
- Siguiente paso: retos de la misma familia (regla sencilla + cifra anual + versión fácil), p. ej. calendario semanal,
  calendario inverso (del 31 al 1) o "el día de la semana" (lunes 1 €… domingo 7 €).

## Registro (número de la serie → Reel → tabla)
| N.º | Reel | Reto | Tabla |
|---|---|---|---|
| 1 | csf-65 | 52 semanas (1.378 €) | `posts/recursos/reto-52-semanas-2027.png` |
| 2 | csf-75 | 100 sobres (5.050 €) | `posts/recursos/reto-100-sobres-2027.png` |
| 3 | csf-76 | Céntimo (667,95 €; a la mitad, 334,89 €) · COMPLETO / MITAD | `posts/recursos/reto-centimo-2027.png` + `calendario-versiones.html?v=centimo` |
| 4 | csf-84 (csf-78 borrado: sin plantilla en el audio) | Redondeo (361 €) · REDONDEO | `posts/recursos/reto-redondeo-2027.png` |
| 5 | csf-83 (csf-82 borrado: no decía la plantilla en el audio) | Págate a ti primero (1.440 €) | `posts/recursos/reto-pagate-primero-2027.png` |
| 6 | csf-85 | 7 días: lunes 1 € … domingo 7 € (1.461 € en 2027) · SIETE | `posts/recursos/reto-siete-dias-2027.png` |
| 7 | csf-88 | Billetes de 5 € (3 a la semana: 156 billetes, 780 €) · BILLETES | `posts/recursos/reto-billetes-5-2027.png` |
| 8 | csf-91 | Escalera del 1 % (del 1 % al 12 % del sueldo; con 1.200 €: 936 €) · ESCALERA | `posts/recursos/reto-escalera-1-2027.png` + web `plantillas/escalera.html` |
| 9 | csf-94 | Calendario (el número del día en €: 5.738 € en 2027; a la mitad, 2.869 €) · CALENDARIO | `posts/recursos/reto-calendario-2027.png` |
| 10 | csf-97 | Meses (cada día, el número del mes: 2.382 € en 2027; a la mitad, 1.191 €) · MESES | `posts/recursos/reto-meses-2027.png` + web `plantillas/meses.html` |
| 11 | csf-100 | Mensual a tu medida (600 €/mes: 7.200 € en 2027; a la mitad, 3.600 €; pedido por una seguidora) · MENSUAL | `posts/recursos/reto-mensual-2027.png` + web `plantillas/mensual.html` |
| 12 | csf-104 | Finde (cada sábado y domingo, el número del día: 1.661 € en 2027; a la mitad, 830,50 €) · FINDE | `posts/recursos/reto-finde-2027.png` + web `plantillas/finde.html` |
| 13 | csf-107 | Fecha (cada día, el día + el mes: 8.120 € en 2027; a la mitad, 4.060 €) · FECHA | `posts/recursos/reto-fecha-2027.png` + web `plantillas/fecha.html` |
| 14 | csf-110 | Dado (cada día tiras un dado y guardas lo que sale: de media 1.278 € en 2027, 99 % por encima de 1.200 €; a la mitad, ~639 €) · DADO | `posts/recursos/reto-dado-2027.png` + web `plantillas/dado.html` (dado virtual) |
| 15 | csf-111 | Pasos (cada 1.000 pasos que marca el móvil, 1 €: con 10.000 al día, 3.650 € en 2027; a la mitad, 1.825 €) · PASOS | `posts/recursos/reto-pasos-2027.png` + web `plantillas/pasos.html` |
| 16 | csf-115 | Edad (cada lunes, tu edad en euros: 52 lunes en 2027; con 25 años, 1.300 €; con 18, 936 €; con 30, 1.560 €; a la mitad, 650 €) · EDAD | `posts/recursos/reto-edad-2027.png` + web `plantillas/edad.html` (con tu edad y tu cumpleaños) |
| 17 | csf-118 | Lunes a viernes (de lunes a viernes, el número del día: 261 días, 4.077 € en 2027; con el finde, 5.738 €; a la mitad, 2.038,50 €) · LUNES | `posts/recursos/reto-laborables-2027.png` + web `plantillas/laborables.html` |
| 18 | csf-127 | Zapato (cada domingo, tu número de pie: 52 domingos en 2027; con un 40, 2.080 €; con un 37, 1.924 €; con un 43, 2.236 €; a la mitad, 1.040 €) · ZAPATO | `posts/recursos/reto-zapato-2027.png` + web `plantillas/zapato.html` |
| 19 | csf-132 | Sueño (cada mañana, 1 € por hora dormida: con 7 h, 2.555 € en 2027; con 8 h, 2.920 €; a la mitad, 1.277,50 €) · SUEÑO | `posts/recursos/reto-sueno-2027.png` + web `plantillas/sueno.html` |
| 20 | csf-135 | Letras (cada día, tantos euros como letras tiene: lunes 5 € … miércoles 9 €; 46 €/semana, 2.399 € en 2027; a la mitad, 1.199,50 €) · LETRAS | `posts/recursos/reto-letras-2027.png` + web `plantillas/letras.html` |
| 21 | csf-154 | Sol (cada día, 1 € por hora de sol redondeada: 9 € el 1-1, 15 € el 21-6; enero 300 €, julio 459 €; 4.450 € en 2027 en Madrid, Sevilla 4.469 €, Bilbao 4.442 €; a la mitad, 2.225 €) · SOL | `posts/recursos/reto-sol-2027.png` + web `plantillas/calendario-versiones.html?v=sol` |
| 22 | csf-149 | Medio calendario (la mitad del número del día: 2.869 € en 2027; entero, 5.738 €) · MITAD | `docs/plantillas/calendario-versiones.html?v=mitad` |
| 23 | csf-150 | Calendario al revés (31 € el día 1, 1 € el último: 5.738 €; enero: 196 € la primera semana, 28 € la última) · REVES | `…?v=reves` |
| 24 | csf-151 | Suma de la fecha (cifras del día + cifras del mes: 3.584 € en 2027; máximo 20 € el 29-9) · SUMA | `…?v=suma` |
| 25 | csf-152 | Domingos libres (calendario sin los 52 domingos: 4.897 €) · DOMINGO | `…?v=domingo` |

| 26 | csf-165 | Cinco (solo los días 5, 10, 15, 20, 25 y 30, el número del día: 71 días, 1.230 € en 2027; un mes 105 €, febrero 75 €; a la mitad, 615 €) · CINCO | `posts/recursos/reto-cinco-2027.png` + `…?v=cinco` |
| 27 | csf-167 | Última cifra (cada día, la última cifra del día: el 13, 3 €; el 27, 7 €; los días 10, 20 y 30, nada; 1.000 € el 15-8 y 1.618 € en todo 2027; a la mitad, 809 €) · CIFRA | `posts/recursos/reto-ultima-cifra-2027.png` + `…?v=ultima` |
| 28 | csf-168 | **RECHAZADO por Pol (27-12)** Batería (antes de dormir, 1 € por cada 10 % de batería que te queda: 80 %, 8 €; 30 %, 3 €; apagado, 0; con un 50 % de media, 5 € al día, 1.060 € el 1-8 y 1.825 € en 2027; a la mitad, 912,50 €) · BATERÍA | `posts/recursos/reto-bateria-2027.png` + web `plantillas/bateria.html` |
| 29 | csf-169 | Bip (cada pago con tarjeta o móvil, 1 €: con 3 al día, 818 € el 30-9 y 1.095 € en 2027; a la mitad, 547,50 €) · BIP | `posts/recursos/reto-bip-2027.png` + web `plantillas/contador.html?v=bip` |
| 30 | csf-170 | Semáforo (cada rojo que te para, 1 €: con 4 al día, 1.200 € el 27-10 y 1.460 € en 2027; a la mitad, 730 €; si conduces, apuntarlo al llegar) · SEMÁFORO | `posts/recursos/reto-semaforo-2027.png` + `…?v=semaforo` |
| 31 | csf-171 | Día cero (cada día sin comprar nada, 10 €: uno sí y uno no, 183 días, 1.830 € en 2027; con 5 €, 915 €) · CERO | `posts/recursos/reto-cero-2027.png` + `…?v=cero` |
| 32 | csf-173 | Despertador (de lunes a viernes, si no pospones la alarma, 5 €; finde libre: 261 días, 1.305 € en 2027; a la mitad, 652,50 €) · ALARMA | `posts/recursos/reto-alarma-2027.png` + web `plantillas/calendario-versiones.html?v=alarma` |
| 33 | csf-175 | 100 sobres con tablero (numeras 100 sobres, abres uno y metes su número: 5.050 €; 2 por semana, 50 semanas; a la mitad, 2.525 €). Rehace csf-75, que no pedía nada · SOBRES | `posts/recursos/reto-100-sobres-2027.png` + web `plantillas/casillas.html?v=sobres` |
| 34 | csf-176 | Enero (solo 31 días, el número del día: 496 €; el día 15, 120 €; del 25 al 31, 196 €; a la mitad, 248 €) · ENERO | `posts/recursos/reto-enero-2027.png` + `…calendario-versiones.html?v=enero` |
| 35 | csf-177 | Viernes (cada viernes, el número del día: 53 viernes, 829 €; enero 75 €; el 1-1 es viernes; a la mitad, 414,50 €) · VIERNES | `posts/recursos/reto-viernes-2027.png` + `…?v=viernes` |
| 36 | csf-182 | Quincena (del 1 al 15 de cada mes, el número del día; del 16 al 31, nada: 120 € al mes, 1.440 € en 2027; a la mitad, 720 €) · QUINCENA | `posts/recursos/reto-quincena-2027.png` + `…calendario-versiones.html?v=quincena` |
| 37 | csf-185 | 10, 20 y 30 (solo esos tres días, el número del día: 60 € al mes, 690 € en 2027; a la mitad, 345 €) · 10 | `posts/recursos/reto-diez-2027.png` + `…calendario-versiones.html?v=diez` |
| 38 | csf-186 | Primera semana (del 1 al 7, el número del día: 28 € al mes, 336 € en 2027; el doble, 672 €) · SEMANA | `posts/recursos/reto-semana-2027.png` + `…?v=semana` |
| 39 | csf-187 | 100 casillas (cada casilla, 10 €; pintas una cuando puedes: 1.000 €; dos por semana, 50 semanas; a la mitad, 500 €) · CASILLAS | `posts/recursos/reto-100-casillas-2027.png` + web `plantillas/casillas.html?v=mil` |
| 40 | csf-189 | Rebajas (cada cosa que dejas en la tienda, su precio al bote; 10 cosas de 30 €, 300 €) · REBAJAS | `posts/recursos/reto-rebajas-2027.png` + web `plantillas/rebajas.html` |
| 41 | csf-190 | Series (cada capítulo que ves, 1 €: con 2 al día, 300 € el 30-5 y 730 € en 2027; a la mitad, 365 €) · SERIE | `posts/recursos/reto-series-2027.png` + web `plantillas/contador.html?v=serie` |
| 42 | csf-191 | 52 semanas al revés (la primera, 52 €; cada semana, un euro menos; 1.378 €; en la semana 26, 1.027 €; a la mitad, 689 €) · ATRÁS | `posts/recursos/reto-52-semanas-reves-2027.png` + web `plantillas/casillas.html?v=reves` |
| 43 | csf-192 | Tabla de multiplicar (las 100 casillas de la tabla del 1 al 10; tachas la que quieras y guardas el número que pone: 3.025 €; 27 casillas valen 10 € o menos; la mitad de arriba, filas 1-5, 825 €) · TABLA | `posts/recursos/reto-tabla-multiplicar-2027.png` + web `plantillas/casillas.html?v=tabla` |
| 44 | csf-193 | Cada mes, un euro más al día hasta la mitad y un euro menos después. Nunca más de 16 €. 2.962 € en 2027. Sustituye a csf-164 · SUBE | web `plantillas/calendario-versiones.html?v=sube` |
| 45 | csf-194 | Solo dos días al mes, los de cifras iguales: el 11, 11 €; el 22, 22 €. 33 € al mes, 396 € al año. Sustituye a csf-24 · GEMELOS | web `plantillas/calendario-versiones.html?v=gemelos` |
| 46 | csf-195 | Cada vez que miras el móvil y son las 11:11, guardas 11 €. Una vez por semana, 572 € al año. Sustituye a csf-23 · HORA | web `plantillas/contador.html?v=hora` |
| 47 | csf-196 | Empiezas con 1 € y cada casilla vale el doble que la anterior. Diez casillas, 1.023 €. Las eliges en el orden que quieras. Sustituye a csf-174 · DOBLE | web `plantillas/casillas.html?v=doble` |
| 48 | csf-197 | Un edificio con 50 ventanas numeradas. Enciendes la que quieras y guardas su número: 1.275 €. Una por semana, 50 semanas. Sustituye a csf-153 · VENTANA | web `plantillas/casillas.html?v=ventanas` |
| 49 | csf-198 | La fianza de tu próximo piso en 42 cajas numeradas: 903 €. Un piso de 60 m² sale de media por 912 € al mes. Sustituye a csf-133 · CAJA | web `plantillas/casillas.html?v=cajas` |
| 50 | csf-199 | Cada vez que te pasa algo bueno, 10 € para una causa. Con 25 son 250 € y, si pagas IRPF, en la renta se descuentan 200. Sustituye a csf-131 · BUENA | web `plantillas/casillas.html?v=buenas` |
| 51 | csf-200 | Redondear la cuota de 313 a 400 €: 28 meses en vez de 36 y 305 € menos de intereses (10.000 € al 8 %, 3 años, sin comisión). Sustituye a csf-93 · CUOTA | web `plantillas/cuota.html` |
| 52 | csf-201 | En vez de comprar a plazos, te pagas la cuota a ti antes: 12 de 50 € y compras al contado. A plazos al 20 % TAE serían 61 € más. Sustituye a csf-136 · PLAZOS | web `plantillas/casillas.html?v=plazos` |
| 53 | csf-202 | Doce sobres, uno por mes, para abrirlos en diciembre: enero 10 €, febrero 20 €… diciembre 120 €. 780 €. Sustituye a csf-166 · FUTURO | web `plantillas/casillas.html?v=sobres12` |
| 54 | csf-203 | Cada lunes, tantos euros como años te faltan para los 67. Con 30, 37 €: 1.924 € en 2027. Y cada cumpleaños baja uno. Sustituye a csf-109 · AÑOS | web `plantillas/edad.html?v=jubilacion` |
| 55 | csf-204 | Cada domingo guardas el día en que naciste: el 17, 17 €. 52 domingos, 884 €. Del 1 (52 €) al 31 (1.612 €). Sustituye a csf-128 · CUMPLE | web `plantillas/edad.html?v=cumple` |
| 56 | csf-205 | Un reto corto: 21 días. El primero, 1 €; el último, 21 €. 231 € en tres semanas y empieza cuando quieras. Sustituye a csf-108 · 21 | web `plantillas/casillas.html?v=dias21` |
| 57 | csf-206 | Cada moneda de 2 € que te llega, al bote: no se gasta nunca. Con una al día, 730 € al año. Sustituye a csf-172 · MONEDA | web `plantillas/contador.html?v=moneda` |
| 66 | csf-210 | Cada día guardas la primera cifra del día: el 13, 1 €; el 27, 2 €. Pasado el día 9, nunca más de 3 €. · CIFRA | web `calendario-versiones.html?v=primera` |
| 67 | csf-211 | Solo los días pares, el número del día: el 2, 2 €; el 28, 28 €. Los impares, libres. · CALENDARIO | web `calendario-versiones.html?v=pares` |
| 68 | csf-212 | Cada noche miras el saldo y apartas la última cifra: 847 € → 7 €. La cuenta acaba siempre en cero. · CIFRA | web `contador.html?v=saldo` |
| 69 | csf-213 | Los dos guardáis cada día la última cifra del día: nunca más de 9 € cada uno y 3.236 € entre los dos en un año. · CIFRA | web `calendario-versiones.html?v=ultima2` |
| 70 | csf-214 | Cada día guardas la cifra más alta del día: el 13, 3 €; el 27, 7 €; el 20, 2 €. Mil euros en siete meses. · CIFRA | web `calendario-versiones.html?v=alta` |
| 71 | csf-215 | La última cifra del día, solo de lunes a viernes: 1.167 € en 2027 y los fines de semana, libres. · LUNES | web `calendario-versiones.html?v=ultimalv` |
| 72 | csf-216 | Solo tres días al mes, los que acaban en cinco: 5, 15 y 25 €. 45 € al mes y 540 € al año. · CALENDARIO | web `calendario-versiones.html?v=acaba5` |
| 73 | csf-217 | La última cifra del día en monedas de 10 céntimos: el 27, siete monedas. 1.618 monedas, 161,80 € y unos 6,6 kilos. · CIFRA | web `calendario-versiones.html?v=peques` |
| 74 | csf-218 | Cada vez que pagas, guardas la última cifra de los euros del ticket: 23 € → 3 €. Con cuatro compras por semana, unos 936 € al año. · CIFRA | web `contador.html?v=ticket` |
| 75 | csf-219 | Solo febrero, 28 días: el número del día. 406 €; la primera mitad, 105 €; la última semana, 175 €. · CALENDARIO | web `calendario-versiones.html?v=febrero` |
csf-178 (serie en pareja, sin número): 52 semanas en pareja con tablero (cada domingo, el número de la semana: 1.378 € cada uno, 2.756 € entre dos; al revés para que diciembre sea 1 €) · PAREJA · web `casillas.html?v=semanas`.
csf-188 (serie en pareja, sin número): 4 en raya (cada domingo, una ficha cada uno y 10 € por ficha; 42 fichas, 21 domingos, 420 € entre los dos; quien pierde, invita) · RAYA · web `raya.html`; plano nuevo `raya4`.
csf-148 repite el N.º 9 (mismo guion que csf-94, con el personaje) para comparar solo la imagen.

Siguiente número libre: **77** (ver también «Números usados en plantillas de Reels de prueba»). Los números no tienen que salir en orden estricto (dependen de cuándo apruebe Pol),
pero cada reto conserva el suyo.

## Prueba del sentido (27-12-2026, Pol, al rechazar csf-168: «no li acabo de trobar el sentit… te interessos que xoquen, i no te un regal que aporti gaire»)
Antes de escribir un reto, las tres respuestas deben ser sí:
1. **¿Se entiende por qué guardas justo esa cifra?** El número está en el objeto (día, sobre, casilla) o es el precio de lo que no compras.
2. **¿Guardar y hacerlo bien van en la misma dirección?** Si portarte bien te cuesta más (cargar el móvil, dormir más), el reto choca y se descarta.
3. **¿El regalo sirve de verdad?** Un tablero que se llena, un juego o una calculadora con su caso; un contador suelto no basta.

## Números usados en plantillas de Reels de prueba (30-12-2026)
58 = 50 lunes en pareja (`casillas.html?v=lunes50`) · 59 = 60 días (`sesenta`) · 60 = cartón de 25 (`carton`) · 61 = 52 semanas sin orden (`semanas52`) · 62 = 2027 en pareja, 6.000 € (`tabla6000`) · 63 = botella (`contador.html?v=botella`). · 64 = 12 retos en un año (csf-208, `casillas.html?v=doce`) · 65 = reto por niveles (csf-209, `casillas.html?v=niveles`). 66-75 = csf-210 a 219 (31-12-2026, misma tipología que csf-167; `generator/cifra10.py`). 76 = 100 días (`casillas.html?v=cien`, trial-cien-01). **Siguiente número libre: 77.**

## Ideas para los próximos (verifica cada cifra el día que lo uses)
- **HECHO en csf-100 (15-12-2026). (Pedido por una seguidora, 14-12-2026: "¿alguna para guardar todos los meses 600 €?")**: reto de ahorro
  mensual a tu medida: "600 € al mes son 7.200 € en 2027" (a la mitad, 300 € → 3.600 €). Plantilla ya hecha:
  `docs/plantillas/mensual.html` (eliges la cantidad, 12 meses para marcar, por semana y por día). Falta la imagen
  para imprimir y el Reel (palabra propuesta: MENSUAL). Gancho: la pregunta real de una seguidora, sin datos personales.
- Reto de las monedas de 2 € (cada moneda de 2 € que te den, a la hucha) · Reto de los 30 días sin compras impulsivas
  (regla de las 72 h) · Reto de la semana sin gastar (1 por mes) ·
  Reto de las suscripciones (darse de baja
  de una al mes) · Reto de la lista de la compra (ahorro medio de ir con lista) · Reto del día de cobro en pareja.
