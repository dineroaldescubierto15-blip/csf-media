# Reels de prueba (Trial Reels)

Activados el 27-12-2026: Instagram → Tipo de perfil y herramientas → «Reels de prueba». Los sube Pol a mano; Make no interviene.
Sirven para comparar ganchos con gente que no sigue la cuenta. No sustituyen a los Reels del día.

## Cómo se hace una prueba
1. Dos versiones del mismo Reel que solo cambian en la escena 1 (misma voz, duración, texto y palabra).
2. Se suben las dos el mismo día, con pocos minutos de diferencia, en modo **manual** (no se comparten solas con los seguidores).
3. A los 2-3 días se comparan, por este orden: retención a los 3 s, tiempo medio de visualización y envíos. Las reproducciones, solo como contexto.
   Con menos de ~300 reproducciones por versión no se decide nada.
4. La ganadora se comparte con todos desde la app y **se retira su registro de Make** para que no salga dos veces.
5. Una pareja es una pista. El formato de portada se cambia cuando gana en al menos 4 de 5 parejas.

## 2. Tandas de versiones casi iguales (28-12-2026, petición de Pol)
`generator/trials.py` crea 10 versiones de csf-165 (`trial-cinco-01…10`) y 10 de csf-94 (`trial-calendario-01…10`): misma estructura, cifras y orden; cambian 2-4 detalles (color, una ilustración, un gesto y, en algunas, una frase).
- Están en la pestaña «Reels de prova» del Studio (vídeo, texto para copiar y «Ja l’he pujat», que se guarda en `perfil/trials`). **No tienen registro en Make y no se publican solas ni van a TikTok.**
- Cada una empieza por una primera línea de caption distinta: la respuesta automática y las estadísticas reconocen el vídeo por ella. No se cambia al subirla.
- Las estadísticas de `trial-*` van aparte (`trials.json`): no entran en medianas, experimentos ni tableros.
- **Aviso oficial** (ayuda de Instagram, «About trial reels», consultada el 28-12-2026): un Reel de prueba puede tener alcance limitado si Instagram detecta que ya has compartido el mismo contenido. No explica cómo lo detecta ni cuánto baja.
- Por eso el orden de subida (`generator/trials_orden.json`) va de la versión más distinta del original a la más parecida. Primero 2 (una de cada); a las 72 horas, si pasan de 300 reproducciones, 2 al día. Si se quedan paradas, se cambian más (escenas, no solo colores) antes de seguir.
- Vídeo nuevo que funcione → otra tanda: añade una función a `trials.py`.

## 3. Subirlos por API (28-12-2026, petición de Pol; pendiente de su visto bueno para publicar)
Meta permite crear Reels de prueba con `trial_params` desde el 3-12-2025. `tools/publicar_trial.py` + workflow `publicar-trial.yml` (solo a mano): `probar` crea el contenedor sin publicarlo; `publicar` lo sube.
- Comprobado el 28-12-2026 con trial-cinco-08: el token `IG_TOKEN` tiene `instagram_content_publish` y Instagram acepta el vídeo como prueba con portada propia. No se publicó.
- Modo `MANUAL`: Instagram no lo pasa solo a los seguidores. No hay API para compartirlo con todos: eso lo hace Pol en la app.
- **28-12-2026, con el visto bueno de Pol**: publicados trial-cinco-08 (12:34) y trial-calendario-07. Salen en la lista de la cuenta y la API deja leer sus comentarios y estadísticas (`publicar_trial.py estado todos`). Falta ver una respuesta automática con un comentario real.
- El resto de la tanda, solo si los dos primeros pasan de 300 reproducciones a las 72 horas (31-12) y con el OK de Pol.

## 4. Cinco ganchos para un vídeo nuevo: ahorro por edad (28-12-2026, petición de Pol)
`generator/trials_edad.py` → `trial-edad-01…05`. El mismo Reel desde la escena 2; cambian el gancho, el color del polo y los sitios. Se comenta la edad y el enlace se abre ya con ella (`edad_en_enlace` en claves.json).
| N.º | Gancho | Tipo |
|---|---|---|
| 1 | ¿Cuánto dinero deberías tener ahorrado a tu edad? | pregunta directa |
| 2 | Con 30 deberías tener ahorrado 1 año de sueldo y con 40 ya son 3. ¿Y con tu edad? | resultado primero |
| 3 | Con 40 años deberías tener 72.000 euros. ¿Los tienes? | cifra que choca |
| 4 | Coge tu edad y réstale 25. Así sabrás cuánto deberías tener ahorrado. | truco con tu edad |
| 5 | ¿Vas tarde con tus ahorros? Lo sabes en 10 segundos, solo con tu edad. | reto personal |

Datos (consultados el 28-12-2026 en buscador; bde.es, ine.es y oecd.org no se abren desde la sesión): fórmula Greene, 1 sueldo bruto anual a los 30, 2 a los 35, 3 a los 40, 4 a los 45, 5 a los 50, 6 a los 55, 7 a los 60 y 8 a los 65 (VidaCaixa y Bankinter).
«(edad − 25) ÷ 5» es cálculo nuestro: da exactamente esos ocho valores. Mediana de activos financieros de los hogares que los tienen: 17.600 € (Banco de España, EFF 2024). Sueldo de ejemplo de 24.000 €; mediano, 24.497 € (INE, 2024). Pensión sobre el sueldo medio: España 80,4 %, EE. UU. 39,7 % (OCDE 2025).
Comparar por `reels_skip_rate`, retención a 3 s y comentarios. El gancho que gane se usa para el Reel normal.

## 5. Cinco al día con planning y aprobación (29-12-2026, petición de Pol)
- **Por la mañana y separados** (29-12-2026, Pol): 9:00, 10:00, 11:15, 12:30 y 14:00, para que tengan el resto del día para crecer; los del feed salen a las 10:30, 13:30 y 19:30. Instagram no publica un máximo oficial y avisa de que un contenido repetido puede tener alcance limitado, así que los 5 del día alternan familia y las versiones nuevas cambian gancho y escenas.
- **Camino**: el Studio guarda en su base de datos (`perfil/planning`) y avisa a la rutina «CSF – revisions des del Studio» con una línea `ESTAT:{json}` (id en `config/trials`) → `trials-plan.yml` → `trials/plan.json` → `trials-dia.yml` publica por API a su hora. Si el aviso falla, lo aplica la tarea diaria.
- **Nada sale sin aprobar.** Si el vídeo de una franja no está aprobado, sale el siguiente aprobado; si no hay ninguno, no sale nada. «Pausa-ho tot» lo para todo. Reglas en `tools/plan_trials.py`.
- **Qué se hace con cada uno** (a las 24-72 h): ≥ 5.000 reproducciones o ≥ 3× la mediana → Pol lo comparte con todos desde la app (la API no lo permite; conserva reproducciones y comentarios) y se preparan versiones nuevas; ≥ 1.000 → otra versión; menos → se deja.
- `generator/trials_calendario.py`: `trial-calendario-11…20`, diez ganchos nuevos del calendario con escenas distintas. Van antes que las versiones casi iguales (01-10).

## 6. Cinco tipos distintos al día (29-12-2026, petición de Pol)
`plan_trials.py` no pone dos vídeos de la misma familia el mismo día: si faltan tipos, la franja queda vacía. Temas nuevos en `generator/trials_temas.py`, elegidos con los datos del nicho del 28-12:
- **pareja** (`trial-pareja-*`): 5.000 € en 50 lunes, 50 € cada uno. Los 42 vídeos de pareja del nicho hacen de mediana 4,3 veces lo normal de su cuenta y el 55 % la triplica. Palabra LUNES; regalo `casillas.html?v=lunes50`.
- **lista** (`trial-lista-*`): 4 retos para elegir, de 1.661 € a 8.120 €. Dos vídeos iguales de una cuenta pequeña llegaron a unas 250.000 visualizaciones (67 y 66 veces su mediana). Cada nombre envía su plantilla (`"opciones"` en `claves.json`). Plano nuevo `cuatro_retos`.
Con los datos de 24-72 h, versiones de los que funcionen (≥ 5.000 reproducciones o ≥ 3 veces la mediana).

## 7. Quince temas distintos (30-12-2026, petición de Pol)
Pol: «tants dies seguits fent els mateixos potser no anirà tan bé, esperem uns dies a repetir». **Un tema no se repite hasta pasados 4 días** (`SEP` en `plan_trials.py`) y los lotes nuevos son de temas nuevos, no versiones. Generador: `generator/trials_nous.py`; planos nuevos `botella`, `sobres8`, `taula12`, `fichas` y `papelitos`; fondos vivos (`look.viu`). Regalos: `util.html?v=…`, `casillas.html`, `contador.html?v=botella` y `entrada.html?p=200000`.
De dónde sale cada tema (vistos el 28 y 29-12; se copia la mecánica, no el guion):
| Vídeo | Tema | Referencia |
|---|---|---|
| semanas | 52 semanas sin orden | 27.000 seguidores → 1,46 M |
| sobres | Sueldo en 8 sobres | 40.000 → 1,97 M |
| sesenta | 60 días, 1.830 € | Instagram, 849.000 |
| medias | A medias con sueldos distintos | 1,8 M |
| nivel | 1, 3, 5 o 10 € al día | 40.000 → 563.000 |
| tabla | 6.000 € en pareja, 12 meses | 41.000 → 1,45 M y 980.000 |
| botella | Botella de monedas de 2 € | Shorts de botellas con monedas, 186.000-414.000 |
| carton | 25 casillas con premio por línea | tableros de una cuenta de 7.700 → 499.000 |
| cuentas | 3 cuentas en pareja | 362.000 |
| diezmil | 10.000 € en un año, al día | Short, 1,4 M |
| porciento | 1 % más cada mes | 63.000 → 235.000 |
| papelitos | ¿Cuánto me toca gastar hoy? | 365 seguidores → 310.000 |
| reglas | 5 reglas con cifras | 6.400 → 745.000 |
| siete | Esperar 7 días | 1,2 M (vídeo largo) |
| piso | Cuánto hace falta para un piso | 1.082 → 909.000 |

## Por comprobar en la primera
- Si la respuesta automática con la plantilla llega en un Reel de prueba (Pol comenta la palabra desde otra cuenta).
- Si dos versiones casi iguales se frenan entre ellas: por eso se empieza con una sola pareja.

## Registro
| Pareja | A | B | Qué cambia | Resultado |
|---|---|---|---|---|
| 1 | csf-177 (calendario) | csf-184 (personaje y cifra) | escena 1 | pendiente de que Pol las suba |

## 8. Quince ganchos de un mismo Reel: la última cifra (31-12-2026, petición de Pol)
`generator/trials_ultima.py` → `trial-ultima-01…15`. Es csf-167 desde la escena 2: solo cambian la primera frase, su dibujo, el color del polo y tres frases con fecha fija, para que sirvan se publiquen el día que se publiquen.
- Familias de gancho: cifra primero (01, 11, 12, 14), instrucción que se hace al momento (02, 03), consecuencia o reto personal (04, 05, 07), contraste (06, 09, 13, 15), objeto de casa (08) y compartir (10).
- **Uno cada 2 días** (`SEPF` en `plan_trials.py`), no los 4 de los demás temas: es una prueba de ganchos, y a 4 días duraría dos meses. Orden: de más distinto del original a más parecido.
- Riesgo: Instagram avisa de que un Reel de prueba puede tener menos alcance si se parece a uno ya publicado. En nuestra cuenta, copias casi iguales han hecho desde 1.600 hasta 15.000 reproducciones: puede salir, pero no es seguro. Si tres seguidas quedan por debajo de 500, se para y se cambian también las escenas.
- Se compara `reels_skip_rate` entre ellas y con csf-167. Menos de 300 reproducciones: no se decide nada.

## 9. Seis temas para los días 3 a 5 de enero (31-12-2026)
Esos días faltaban temas distintos. `generator/trials_gener.py`: `cien` (1.000 € en 100 días), `reyes` (regalo de 12 sobres; **solo hasta el 5-1**), `suscrip` (600 € en suscripciones), `cuatro` (un mes no tiene cuatro semanas), `rico` (parecer rico o tener dinero) y `horas` (el precio en horas de trabajo). Elegidos con `docs/nicho.md` §«segunda vuelta». Regalos nuevos: `casillas.html?v=cien` y `util.html?v=semanas|horas|suscrip`.

### Franjas perdidas y límite de Instagram (31-12-2026)
El 31-12 no salieron las tres primeras: los regalos de csf-167 mantenían el uso de la app al 90-99 % e Instagram rechazó la publicación (código 4). Desde entonces: 1) mientras queden aprobados de hoy por
salir (8:00-18:00), el contestador solo usa hasta el 50 % del límite; 2) si Instagram rechaza por límite, `publicar_trial.py` espera y repite; 3) `plan_trials.py toca` recupera las franjas perdidas del día hasta las 18:00, con 45 min entre vídeos.

## 10. Cambiar el punto donde se va la gente (1-1-2027, petición de Pol; prueba E24)
Ocho Reels pasan de 5.000 reproducciones. La API no da la curva de retención: solo el tiempo medio visto y `reels_skip_rate` (quién se va antes del segundo 3). La curva sale de una captura de Pol (Insights del Reel → «Tiempo durante el que la gente ha visto tu reel»).
- **Dos grupos.** Arranque fuerte (pasa de largo el 27-29 %: última cifra y cinco) y arranque mejorable (38-52 %: los demás). De los que se quedan, todos ven unos 30 s, dure lo que dure el vídeo: en los de 28-34 s eso es casi entero; en uno de 54 s, poco más de la mitad. (Estimación: tiempo medio sin los que se van antes del s 3, e incluye a quien lo ve dos veces.)
- **Las ocho curvas (1-1-2027, capturas de Pol, `tools/curva_retencion.py`) dicen lo mismo:**
  1. **Segundos 0-3:** entre el 24 y el 47 % se va antes del segundo 3. Es la mayor pérdida en todos.
  2. **Segundos 4-8, la escena de «Es el reto de… al final, la plantilla gratis»:** en los 7 que la tienen se va entre el 4 y el 7 % de los que quedan **cada segundo**. El único que no la tiene (la lista, que entra directa en el primer reto) pierde un 2 % en su sitio.
  3. **La regla, los ejemplos, la sorpresa y la suma de un mes casi no pierden** (0,6-2 % por segundo). Ahí no se toca nada. La escena de «los días que te saltas» de csf-152, que parecía un bache, tampoco pierde.
  4. **Desde el total del año vuelve a caer** (2-4 % por segundo), más si después se añade otro cálculo.
  5. **La petición final pierde siempre** (9-16 % por segundo): es normal, pero tiene que ser corta.
  Con una sola lista de control, el punto 2 es un indicio fuerte, no una prueba: lo dirán las versiones.
- **Primera frase corta:** en 33 retos del perfil, con la primera frase de 8 sílabas o menos pasa de largo el 43 % de mediana; con más, el 47-49 % (correlación de rangos 0,45). Es una relación, no una prueba.
- **Versiones** (`generator/trials_corba.py`; cada una cambia una sola cosa): `cinco-11` y `ultima-16` (fuera el hueco del s 3-8), `laborables-01` (lo mismo), `cinco-12` (final en una escena), `calendario-23` y `lista-06` (primera frase más corta). Segunda tanda, con las curvas delante: `domingos-01` y `calendario-24` (fuera el hueco), `laborables-02` (además, fuera el cálculo de después del total) y `doce-01` (inicio más corto y sin presentación: dos cambios a la vez, porque pierde en los 13 primeros segundos).
- **Cómo se lee:** contra su original y las otras versiones del mismo reto, con ≥ 300 reproducciones. `cinco-11`, `ultima-16`, `laborables-01` y `cinco-12`: tiempo medio visto dividido por la duración, y la curva. `calendario-23` y `lista-06`: `reels_skip_rate`. Una versión que gana es una pista; el cambio pasa a regla si gana en 3 de 4.
- **2-1-2027 (Pol: «podriem provar algun a partir de demà ja?»)**: salen ya `calendario-23`, `cinco-11` y `lista-06` en lugar de `calendario-11`, `cinco-10` y `lista-02`, que pasan al 6-1.
