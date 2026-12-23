# El personaje de Capital Sin Filtros (desde el 23-12-2026, decisión de Pol)

El chico de la ilustración (gafas, polo blanco, vaqueros, zapatillas blancas) protagoniza los Reels: camina, señala, saca monedas
de la cartera, llena el bote y habla con la voz oficial. **Siempre el mismo chico, la misma ropa y la misma voz.** Pol aprobó este
aspecto tras 8 versiones; las reglas de abajo salen de sus correcciones y no se pierden en vídeos nuevos.

## 1. Cómo se hace un Reel con personaje
1. Guion como siempre (`docs/ganchos.md`, `docs/formula-calendario.md`, dicción con `tools/diccion.py`). 60-100 palabras.
2. Spec normal en `generator/specs/<slug>.json` con `voz` y `texto` por escena, más:
   - arriba, `"personaje": {"bucle": true, "rotulo": "OFICINA"}` (opcional: `pot` monedas iniciales del bote, `guino`, `aviso`, `sfx`);
   - en cada escena, `"html": "<div></div>"` (reel.py lo exige para sacar la voz), `"planos"` y, si cambia, `"tarjeta"`.
   Ejemplo completo: `generator/specs/prova-personatge_laborables.json`.
3. Prueba rápida sin voz: `python3 generator/personaje/render.py <spec> --sin-voz --frames 0,2.5,6,…` (deja los fotogramas en
   `generator/.personaje/`). **Míralos ampliados**: manos, uniones de la ropa, objetos.
4. Render final: el workflow de siempre, `render-reel.yml`. reel.py genera la voz (bloqueada, sin cambios) y después
   `generator/personaje/render.py` dibuja el vídeo encima, alineado palabra a palabra. Deja `posts/<slug>/personaje.txt` con la
   comprobación física: debe decir 0 brazos que atraviesan el bote y 0 saltos.
5. Revisión: fotogramas ampliados de **todos** los planos + `tools/gemini_revisar.py <slug>` (ve y oye el vídeo: labios, sonido).

## 2. Planos (acciones)
`{"accion": …, "en": palabra o segundos, "evento": palabra, "etiqueta": "+4 €", "expresion": …, "z": zoom, "rotulo": …}`
`en` = cuándo empieza (palabra del `texto`, `"euros#2"` = segunda vez; número = segundos desde el inicio de la escena).
`evento` = palabra en la que cae el instante clave (la moneda se suelta, el salto).

| Acción | Qué hace | Dura | Instante clave |
|---|---|---|---|
| `abocar_pot` | vacía el bote sobre la mesa (solo para abrir) | 1,2 s | |
| `sorpresa_pot` | primer plano, mira las monedas y a cámara (después de `abocar_pot`) | 0,9 | sorpresa |
| `abrir_brazos` | brazos abiertos: explicación, "solo eso" | 1,3+ | |
| `caminar` | camina por la calle con el maletín hasta el edificio `rotulo` (OFICINA, BANCO, HACIENDA…) | 1,5-3,5 | |
| `sacar_hoja` | saca la plantilla de detrás del maletín (va después de `caminar`) | 1,7 | la enseña |
| `detalle_hoja` | detalle de la plantilla llenándose | 1-1,5 | |
| `senalar_tarjeta` | señala la tarjeta de arriba | 1,6 | |
| `dedo_arriba` | plano medio, dedo levantado: la idea clave | 1,3+ | |
| `sacar_moneda` | saca una moneda de la cartera | 1,1 | sale la moneda |
| `soltar_moneda` | detalle: la moneda cae en el bote | 0,9 | se suelta |
| `cartera` | cara satisfecha y saca varias monedas | 1,4 | |
| `soltar_monedas` | detalle: caen muchas monedas | 1,5 | caen |
| `cara` | primer plano hablando (con `expresion`) | 1-2 | |
| `celebrar` | salto con lluvia de monedas a los lados | 1,7 | el salto |
| `abrazar_pot` | abraza el bote lleno | 1,7+ | |
| `final_pot` | sonrisa, guiño y vuelve a inclinar el bote: **enlaza con `abocar_pot`** | 2,4 | |

Expresiones: `sorpresa`, `duda`, `complice`, `alegria`, `serio`, `preocupado`, `neutra`.
Tarjetas: `cifra` (titulo, cifra, sub), `dias`, `regalo` (titulo, palabra), `calendario` (anio, mes, marcar, resaltar), `lista` (lineas),
`compara` (a, b). La de la escena 1 es la **portada**: completa a los 2,5 s y con la cifra desde el fotograma 0.

## 3. Reglas de Pol (obligatorias)
- **Cara idéntica a la ilustración**: la cabeza usa los píxeles originales (`plates.js`). No redibujarla. Al girar mantiene las
  proporciones (nada de caras aplastadas ni gafas ensanchadas) y es una sola silueta, sin capas superpuestas.
- **Hablando no se ven los dientes**; la sonrisa original solo sale cuando está callado. La boca sigue el volumen real de la voz.
- **Nada atraviesa nada**: cada brazo va entero por delante o entero por detrás del objeto. La moneda, siempre por delante de la mano.
  Los objetos salen de algún sitio (cartera, maletín) o entran con un corte; nunca aparecen de la nada.
- **Sin descosidos**: mano, brazo, manga, cuello, camal, zapatilla y fondo se ven como una sola imagen. El camal acaba en el tobillo,
  nunca encima de la zapatilla.
- **Manos anatómicas**: palma o dorso según el gesto, pulgar en su sitio, muñeca que no se dobla más de lo posible.
- **Movimiento de persona**: primero mira, luego gira la cabeza y luego mueve la mano; arcos, anticipación y asentamiento; al caminar los
  pies no resbalan y la pierna de apoyo va casi recta. Nada de quedarse quieto como un muñeco que mueve un brazo.
- **Que pasen cosas**: un plano nuevo cada 1-2 s, alternando general, medio, primer plano y detalle.
- **Bucle sin corte** siempre que se pueda: empieza con `abocar_pot` y acaba con `final_pot`.
- Las acciones deben contar lo que dice la voz en ese momento. **Varía** el orden, los planos y las tarjetas: no repitas la misma
  secuencia que el Reel anterior con personaje; si una idea pide un gesto u objeto que no existe, créalo (§4) y revísalo ampliado.

## 4. Piezas (`generator/personaje/`)
`motor.js` cabeza, cuerpo, manos (`HAND`), ropa, marcha (captura CMU 02_01, uso libre) y boca (`VIS`) · `escena.js` habitación, calle, objetos,
acciones y tarjetas · `mocdata.js` captura de movimiento · `plates.js` cabeza original · `render.py` plan, alineación, comprobación, sonido y vídeo.
Para una acción nueva: añade un tramo al final de `SH` y `ACC` con sus claves en `RK`/`LK` (manos), `HR`/`HL` (postura de la mano), mirada, cejas y
hombros; su duración en `DUR_ACC` y, si tiene instante clave, `ANCLA` (escena.js) y `CLAVE` (render.py). El tiempo de la coreografía es
propio de cada acción; la voz, la boca y las tarjetas usan el tiempo real.
Límite conocido: gira unos 25°; para perfil o espaldas hacen falta ilustraciones nuevas de Pol.
