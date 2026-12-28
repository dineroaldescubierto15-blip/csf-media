# El personaje de Capital Sin Filtros (desde el 23-12-2026, decisión de Pol)

El chico de la ilustración (gafas, polo blanco, vaqueros, zapatillas blancas) protagoniza los Reels: camina, señala, saca monedas
de la cartera, llena el bote y habla con la voz oficial. **Siempre el mismo chico, la misma ropa y la misma voz.** Pol aprobó este
aspecto tras 8 versiones; las reglas de abajo salen de sus correcciones y no se pierden en vídeos nuevos.

## 1. De guion a vídeo: analizar, decidir, animar (petición de Pol, 23-12-2026)
**Cada guion, lo escriba Claude o Pol, se analiza antes de animar nada.** Nunca se reutiliza la puesta en escena de otro Reel.
1. **Guion** como siempre (`docs/ganchos.md`, `docs/formula-calendario.md`, dicción con `tools/diccion.py`). 60-100 palabras. Si el guion es de
   Pol, no se cambia el texto: solo la grafía fonética de `voz`; si hay un dato dudoso, se le dice.
2. **Análisis, frase a frase**: ¿qué dice la voz?, ¿qué haría una persona real al contarlo?, ¿dónde pasa?, ¿qué objeto lo enseña?
   - *Acción*: la que **cuenta** la frase (pagar, enseñar la factura, pensar…), no un gesto genérico. `cara` y `abrir_brazos`, solo de enlace.
   - *Entorno*: el sitio donde ocurre la frase (la compra → supermercado; la hipoteca → banco). 2-4 sitios por Reel; se cambia cuando cambia la idea.
   - *Objeto y letreros* con el texto y la cifra del guion.
   - **Si no existe la acción, el objeto o el sitio que pide el guion, se crea** (§5 y §6) con las reglas de §4. No se fuerza el guion a lo que hay.
3. **Spec** en `generator/specs/<slug>.json` con `voz` y `texto` por escena, más:
   - arriba, `"personaje": {"analisis": {"idea": …, "entornos": sitios y por qué, "nuevo": qué se ha creado o "nada, porque…"}, "bucle": true, "entorno": "cocina",
     "rotulo": "OFICINA"}` (opcional: `calle`, `destino`, `lleva`, `pot`, `guino`, `aviso`, `sfx`);
   - en cada escena, `"html": "<div></div>"` (reel.py lo exige para sacar la voz), `"planos"` (**cada plano con `"por"`**: qué dice la voz y por qué esa
     acción) y, si cambia, `"tarjeta"`. `entorno`, `calle`, `destino`, `lleva` y `letrero` valen por Reel, por escena o por plano.
   Ejemplos: `prova-personatge_laborables.json` (reto con bucle) y `prova-personatge_pis-compartit.json` (6 interiores, calle y objetos).
4. `python3 generator/personaje/render.py <spec> --comprobar` → «Guion analizado y plan correcto». **Sin análisis no se renderiza** (el workflow lo comprueba antes de la
   voz) ni si la secuencia de acciones se parece más de un 70 % a la de uno de los 3 últimos Reels con personaje.
5. Prueba sin voz: `… --sin-voz --frames 0,2.5,6,…` (fotogramas en `generator/.personaje/`). **Míralos ampliados**: manos, uniones de la ropa, objetos, letreros,
   subtítulos legibles sobre el fondo. Lo nuevo, además, fotograma a fotograma en el momento del gesto.
6. Render final: el workflow de siempre, `render-reel.yml` (voz oficial sin cambios + `render.py`, alineado palabra a palabra). `posts/<slug>/personaje.txt` debe decir 0
   brazos que atraviesan el bote y 0 saltos.
7. Revisión: fotogramas ampliados de **todos** los planos + `tools/gemini_revisar.py <slug>`.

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
| `mirar_objeto` | mira un `objeto` por su lado y le da la vuelta para enseñarlo | 2,0 | lo enseña |
| `pensar` | mano en la barbilla, mira arriba y cae en la cuenta | 1,7 | la idea |
| `encogerse` | hombros arriba, palmas abiertas: «¿y qué?», «ni te enteras» | 1,5 | hombros |
| `negar` | dice que no con el índice y la cabeza | 1,4 | el no |
| `pagar` | acerca la tarjeta al datáfono (`cifra`: importe) | 1,7 | pagado |
| `balanza` | una opción en cada mano: `"a": ["Alquilar","714 €"], "b": […]` | 2,0 | la segunda |
| `portatil` | teclea y levanta la vista con el resultado | 1,8 | levanta la vista |
| `saludar` | saluda con la mano | 1,5 | |
| `mirar_movil` | usa su móvil (se ve el dorso) y levanta la vista | 2,2 | levanta la vista |
| `senalar_abajo` | señala hacia los comentarios | 1,5 | |
| `susurrar` | mano junto a la boca: te lo cuenta en confianza (28-12-2026) | 1,9 | lo dice |
| `contar_dedos` | uno, dos y tres con los dedos (28-12-2026) | 2,1 | el primero; los otros, cada 0,5 s |
| `aplaudir` | tres palmadas: lo has conseguido (28-12-2026) | 1,8 | la primera |

`objeto`: `"llaves"` o `{"tipo": "movil", "titulo": "GASTADO|EN 2027", "cifra": "1.095 €"}`. Tipos: `movil`, `papel` (ticket, factura, contrato), `tarjeta`, `llaves`, `billete`.

Expresiones: `sorpresa`, `duda`, `complice`, `alegria`, `serio`, `preocupado`, `neutra`.
Tarjetas: `cifra` (titulo, cifra, sub), `dias`, `regalo` (titulo, palabra), `calendario` (anio, mes, marcar, resaltar), `lista` (lineas),
`compara` (a, b). Desde el 23-12-2026 (`tarjetas.js`, ideas del catálogo Motion Director): `tachar` (gastos que se tachan en su palabra y contador anual: `lineas` [texto, precio, palabra], `mult`, `total`, `sufijo`),
`recibo` (ticket que se imprime y total sellado: `lineas`, `total`, `total_en`), `cascada` (del sueldo a lo que queda: `lineas` con `-714 €` y la última `"="`), `aguja` (medidor: `valor` 0-1, `zona` roja, `cifra`, `sub`),
`puntos` (N de cada 100: `valor`, `sub`) e `iceberg` (lo que ves / lo que pagas: `a`, `b`, `b_en`). Usa la que explique el dato, no siempre `cifra`. Más ideas para redibujar: `generator/motion_director/CATALOG.md`.
La de la escena 1 es la **portada**: completa a los 2,5 s y con la cifra desde el fotograma 0.

## 2b. Variedad y planos SIN personaje (Pol, 25-12-2026: «al 3 o 4 es fará avorrit… si hi ha moments que no surt, cap problema»)
En los 22 primeros Reels, señalar la tarjeta salía en los 22 y el dedo arriba, en 21. Desde csf-168, `render.py` **no renderiza** si:
- hay menos de un 30 % de planos sin personaje; · un gesto gastado (`caminar`, `senalar_tarjeta`, `dedo_arriba`, `mirar_objeto`, `cara`, `abrir_brazos`, `senalar_abajo`) sale más de una vez, o entre todos pasan de 3 (o de 1/4 de los planos);
- más de la mitad de los sitios coinciden con los de los 2 últimos Reels.
**Cada guion manda en su puesta en escena**: elige el objeto del que habla (batería, ticket, llaves…) y dale planos a pantalla completa. El personaje entra cuando hay una reacción o una acción que contar.
Los planos sin personaje están en `planos.js`: `ventanas` (edificio numerado que se enciende), `cajas` (mudanza), `hora` (móvil a las 11:11), `tarta` (velas con tu día), `muntanya` (un mes que sube y baja), `anys` (de tu edad a los 67) y `moneda2` (28-12-2026), `escala_edad` (de los 30 a los 65, un bloque por año de sueldo) y `resta_edad` (la cuenta con tu edad) (28-12-2026; con `datos.en` se marcan varias palabras clave en un mismo plano), `hucha`, `notas`, `nevera`, `agenda`, `pilas` y `dos_botes` (28-12-2026, creados para los Reels de prueba del 5), `raya4` (4 en raya con fichas que caen), `tele` (capítulo en marcha o muro de capítulos), `etiquetas` (rebajas que se giran de «−50 %» a «GUARDAS»), `bateria`, `mesilla`, `columnas` (barras de monedas con datos), `bote_playa`, `apagado`, `panel` (salidas del aeropuerto con filas de datos), `datafono`, `compra` (café, cesta, compra de madrugada), `arbol`, `semaforo`, `autoescuela`, `dia_rojos`, `cartera_cero`, `kit_cero`, `mes_cero`, `puerta`, `usb`, `papel_vuela`, `btc_quietos`, `correo`, `registro`, `contrato_paga`, `moneda_doble`, `carrera`, `torres`, `reloj_deuda`, `carta`, `saldo`, `cuenta_atras`, `donativo`, `coche_menos`, `folleto`, `tablero` (N casillas o sobres numerados, pareja con `doble`), `calendario_pared` (el mes entero, días que se rodean); se piden como cualquier acción, con `"datos": {…}`. No reutilices siempre estos: **crea los del
objeto de cada Reel** (formato al principio del archivo; todo se mueve algo desde el primer fotograma) y míralos ampliados. Ejemplo: `csf-168_reel-reto-bateria-1825.json`.

## 3. Entornos
| Interior (`entorno`) | Para hablar de |
|---|---|
| `habitacion` | ahorro en casa, el bote (la de la primera serie) |
| `cocina` | gastos de casa, luz, comida, familia |
| `oficina` | sueldo, IRPF, trabajo, hacer números |
| `banco` | hipoteca, cuentas, préstamos; con `letrero` también HACIENDA, SEGUROS, NOTARÍA |
| `supermercado` | IPC, precios, la compra |
| `cafeteria` | gasto hormiga, planes con amigos (`letrero`) |
| `piso_vacio` | alquiler, compra, mudanza (`letrero`: SE ALQUILA, SE VENDE) |
| `salon` | planes en casa, pareja, tele y suscripciones (28-12-2026) |
| `gimnasio` | cuotas, hábitos, constancia (28-12-2026) |
| `biblioteca` | aprender, estudios, normas y reglas (28-12-2026) |
| `tienda_ropa` | rebajas, regalos, compras (`letrero`: REBAJAS) (28-12-2026) |
| `lavanderia` | gastos de casa, electrodomésticos, rutina semanal (28-12-2026) |

Calle (`caminar`): `calle` = `ciudad` · `comercial` · `parque`; `destino` = `edificio` · `tienda` · `casa` (con `rotulo`); `lleva` = `maletin` · `bolsa` · `nada`.
El bote solo está en `habitacion` y `cocina`: en los demás sitios, `abrir_brazos`, `senalar_tarjeta`, `dedo_arriba`, `cara` y `celebrar` salen sin él; las acciones
del bote y la cartera (`abocar_pot`, `soltar_moneda`, `final_pot`…) se hacen en casa.
`sacar_hoja` necesita que venga de `caminar` con maletín. Logos o nombres de empresas reales, nunca en los letreros.

## 4. Reglas de Pol (obligatorias)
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
  secuencia que el Reel anterior con personaje; si una idea pide un gesto u objeto que no existe, créalo (§5) y revísalo ampliado.

## 5. Crear una acción u objeto (`generator/personaje/acciones.js`, `entornos.js`)
Una acción es una ficha con pistas de tiempo propias: muñecas (`R`/`L`), postura y giro de las manos (`HR`, `aR`, `fR`), codo (`bR`), cabeza, mirada, cejas y sonrisa. El formato está
explicado al principio de `acciones.js`; `render.py` la reconoce sola por `nombre:{dur:…,clave:…`. Copia la más parecida y cambia las pistas. Al hacerla:
- la primera pista es la postura de espera: tiene que verse natural, porque puede durar hasta que la voz llegue al `evento`;
- primero mirada, después cabeza, después mano; vuelta suave; nada de mano quieta en el aire más de 1 s;
- los objetos que sostiene van en `OBJETOS` (origen = centro de la palma, dos caras); los de la mesa, en `detras` (él pasa por delante) o `delante` (él queda entero por detrás);
- si la mano sube por encima del cuello del polo, `manoDelante:1`.
Las 16 primeras acciones viven en `escena.js` (tablas `SH`, `RK`, `LK`…): no las toques para hacer una nueva.

## 6. Crear un entorno (Blender, 23-12-2026, aprobado por Pol)
Los interiores son **fondo + mesa renderizados una sola vez en Blender**; el chico, los objetos de la mano y el bote siguen siendo los dibujados (el personaje entero en 3D se probó y se descartó).
1. En `generator/escenas3d/entornos/interiores.py`, una función con el nombre del sitio (copia la más parecida) y su color de mesa en `TAULA`. Se mide en píxeles de escenario; piezas: `box`, `torn`
   (torneado), `taza`, `finestra`, `planta`, `quadre`, `rajoles`, `fusta`. Placas de letrero, vacías: el texto lo pone `entornos.js` (`textos`).
2. Vista previa: `python interiores.py <nombre> sala 360 12 x.png` (~20 s; necesita un venv con `bpy==5.3.0`). Final: `sala` y `mesa` a 1800 y 36 muestras (~4 min) → `publicar.py`.
3. Una línea en `ENTORNOS` de `entornos.js`. `render.py` lo reconoce solo.
Reglas: pared **clara** y sin objetos oscuros entre y 640 y 735 (ahí van los subtítulos); lo que identifica el sitio, entre 750 y 1430, sobre todo a la derecha; luz de ventana por la izquierda, cantos
redondeados, paleta apagada, dorado solo en 1-2 detalles; que se reconozca en medio segundo y también desenfocado. No subas renders a medias.
Calles (`CALLES`) y destinos (`DESTINOS`, y su nombre en `render.py`) siguen dibujados: se mueven con paralaje al caminar.

## 6b. Variaciones de color (`look`, 28-12-2026)
`"look": {"color": {"shirt", "shirtS", "shirtL"}, "tarjeta": color, "fons": "filtro CSS"}` en `personaje`: cambia el polo, la tarjeta o la luz del fondo sin tocar nada más. Colores de polo ya probados en `POLO` (`generator/trials.py`).

## 7. Piezas (`generator/personaje/`)
`motor.js` cabeza, cuerpo, manos (`HAND`), ropa, marcha (captura CMU 02_01, uso libre) y boca (`VIS`) · `acciones.js` y `entornos.js` bibliotecas que crecen con cada guion · `escena.js` habitación, calle, bote,
acciones y tarjetas · `mocdata.js` captura de movimiento · `plates.js` cabeza original · `render.py` plan, alineación, comprobación, sonido y vídeo.
El tiempo de la coreografía es propio de cada acción; la voz, la boca y las tarjetas usan el tiempo real.
Límite conocido: gira unos 25°; para perfil o espaldas hacen falta ilustraciones nuevas de Pol.
