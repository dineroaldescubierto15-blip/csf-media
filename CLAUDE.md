# Capital Sin Filtros — guía operativa para Claude

Cuenta: **@capital.sin.filtros** (Instagram, IG user id 17841428832055293). Dueño: Pol.
Este repositorio es **público**: nunca escribas aquí tokens, IDs privados ni datos personales.

El manual de marca completo está en Google Drive (carpeta "Claude/01_Marca", archivo
`Manual_de_Marca_Capital_Sin_Filtros_v1.3.docx`, id `1PV1QBrz6NhumDElT0t6cLUAw5xfv6vMX`; las versiones anteriores siguen en la carpeta).
Lo esencial está resumido abajo; si dudas, léelo.

## Marca en 20 líneas
- Promesa: "Finanzas explicadas de forma clara, directa y sin humo". Educación, no riqueza rápida.
- Público: 18-30 años, España, español de España, tratamiento de **tú**. La marca no habla en primera persona, salvo en la **prueba E9** (21-12-2026, decisión de Pol; `docs/ganchos.md` §0b).
- Tono: directo, racional, sobrio, cercano, crítico con mitos, práctico. Amigo informado, nunca gurú.
- **E9 en prueba (21-12-2026, Pol)**: ganchos en primera persona (solo afirmaciones verdaderas: «He hecho los números…», «me habría costado…»; nunca
  experiencias inventadas), «Nadie te cuenta…» (seguido de un hecho verificable) y fechas límite reales («antes del 31 de diciembre»). Reglas en `docs/ganchos.md` §0b.
- Prohibido: FOMO, urgencia inventada, "secretos", "los bancos no quieren que sepas", prometer rentabilidades,
  ocultar riesgos, opiniones como hechos, afirmaciones absolutas, recomendaciones personalizadas.
- Pilares (alternarlos, no repetir concepto+ángulo seguidos): Ahorro y hábitos · Inversión · Vivienda ·
  Deuda y crédito · Mercados · Finanzas personales · Mitos y errores · Actualidad explicada · Cripto (solo explicativo).
- Cripto: explicar, noticias, análisis de BTC/ETH, memecoins como fenómeno. **Nunca** recomendar comprar.
  **Desde el 09-12-2026 (decisión de Pol, tras ver las estadísticas): bitcoin baja a 2 Reels por semana (lunes y jueves)**;
  banco de temas y reglas en `docs/bitcoin.md` (la prueba diaria del 27-11 dio 24 % visto, ~67 de alcance y 0 envíos).
- Productos reales (p. ej. cuentas remuneradas): permitido con condiciones completas (TAE, requisitos, límites,
  duración, FGD 100.000 €, fecha de los datos). Nunca "el mejor" en absoluto. Patrocinado → "Publicidad" visible en la slide.
- Visual: fondo #0A0A0A, texto #F5F5F2, dorado #F4C542 solo para la cifra/palabra clave; slides de contraste en #E7E7E3.
  Inter. Mucho espacio. 1 slide = 1 idea. Fuente en pequeño bajo cada dato. Sin emojis en slides.
- Cada slide/escena lleva apoyo visual propio: mejor un gráfico con datos reales que una ilustración decorativa.
  Desde el 24-11-2026 (decisión de Pol) se permiten, cuando informan: iconos (Lucide), logos para identificar de qué
  se habla (p. ej. bitcoin, la empresa de la noticia; nunca como patrocinio), titulares citados con medio y fecha,
  fotos con licencia libre y crédito visible (Unsplash, Commons) y fotos de figuras públicas ligadas al tema (sin
  retocar, sin sugerir que recomiendan nada). Nada de personajes de ficción de terceros ni capturas de medios.
- Reel: **método viral en `docs/viralidad.md` (manda desde el 25-11-2026)** + técnica en `docs/reels.md` (idea y su análisis → 3 ganchos y el mejor → estructura de retención con
  bucle abierto y re-ganchos → recursos visuales y sonidos → revisión con fotogramas y escucha). Pasan cosas todo el
  rato: un cambio visible cada 1,5-3 s, tipos de plano variados, efectos de sonido sincronizados, subtítulos.
  1080×1920, **20-35 s (60-100 palabras)**, escenas cortas, **estilo v2 por defecto** (`"subtitulos": "karaoke"`, `"ritmo": true`, `"grano": true`; ver Infraestructura), voz en off oficial ("csf"). Guion dinámico y cercano
  (preguntas, frases cortas, contrastes), números EN LETRAS en la voz. Gancho completo en el **fotograma 0** (cifra o frase concreta, sin `data-in` en la escena 1); respuesta antes del 40 %.
  Contenido en la zona segura (no tapar abajo ni a la derecha). Cierre ≤ 3 s: remate + **una sola petición en la voz** ("Comenta PALABRA…";
  "Envíaselo a quien…" y "sigue la cuenta" van al caption o en pequeño en pantalla) + aviso legal en pequeño.
- **Kit de skills por Reel (desde el 07-12-2026, decisión de Pol)**: antes de cada vídeo, lee `docs/skills-video.md` y usa todo lo
  que aporte. Incluye las 3 del clip de referencia de Pol: `mcp-for-blender` (Blender desde Claude), `blender-*` (luz, hora del
  día, materiales, render) y `polyhaven` (HDRIs, texturas y modelos CC0): **tomas 3D reales** detrás del dato cuando el tema
  tenga un objeto (workflow `render-3d.yml` → `data-video`). Anota en el `plan` del spec el campo `"skills"`.
- **ESTRUCTURA OBLIGATORIA DE CADA REEL: el arco moderno (07-12-2026, decisión de Pol; `docs/viralidad.md` §0)**. Objetivo n.º 1:
  **seguidores**. 1) Empieza a 70: los primeros 5 s caen en mitad de la historia (el resultado o el momento tenso primero);
  2) sube a 90 entre los 3 y los 10 s (contraste, opinión contraria o dato que choca); 3) sin clímax en medio: picos
  pequeños apilados cada 3-5 s hasta el final; bucle abierto que se paga al final. En el spec: `plan.arco`, `plan.bucle`,
  `plan.donde_se_aplana`, y `python3 tools/arco.py <spec> <curva.png>` debe dar "Arco OK" antes de renderizar.
  CTA del caption (en la voz solo "Comenta PALABRA", `docs/ganchos.md` §4): alterna "Envíaselo a quien…" con seguir la cuenta con un motivo (series: "Un reto nuevo cada semana: sigue la cuenta").
- **LOS 3 PRIMEROS SEGUNDOS (13-12-2026, petición de Pol)**: escena 1 con movimiento desde el fotograma 0, algo nuevo cada
  0,3-0,5 s, sello de la idea a ~1,8 s y primer cambio antes de ~3,2 s; nunca pantalla vacía entre escenas (`docs/viralidad.md` §0b).
- **ORDEN DE TRABAJO DE CADA REEL (09-12-2026, petición de Pol; `docs/reels.md`, recuadro inicial)**: herramientas →
  guion completo → **análisis del guion** (`plan.guion_analisis`: idea, clave, visual y texto en pantalla por escena) →
  visuales que enseñan exactamente lo que dice la voz en ese momento (cada cifra/palabra clave aparece cuando se dice;
  un cambio visible cada ≤ 1,8 s; ≥ 3 elementos por escena) → `python3 tools/storyboard.py <spec>` = "Storyboard OK".
- **Dicción (08-12-2026, ampliada el 09-12-2026; `docs/pronunciacion.md`)**: siglas, números e inglés en grafía fonética
  en `"voz"` y grafía normal en `"texto"`: `tools/diccion.py revisar|aplicar` antes de renderizar y `escuchar` +
  `tonicas` después, y **`posts/<slug>/pronuncia.txt`** (14-12-2026: revisión palabra a palabra que deja el
  render: palabra, sonidos y tónica; `tools/pronuncia.py`). Siglas letra a letra sin montarse (IRPF = "i-erre-pe-efe", elegido por Pol), S&P 500 bien dicho, y la tónica de
  cada cifra en su última palabra ("diez MIL"). **Cifras compuestas (19-12-2026, error muy frecuente)**: la cifra cierra la frase tras una
  palabra ("Son trescientos sesenta y siete.") o, si va seguida de "euros", con la última parte junta ("setentaidós euros");
  nunca "setenta y dos euros" ni la cifra al principio seguida de otra palabra. **Misma cifra dos veces seguidas (20-12-2026, Pol)**: la segunda con otra palabra delante y "euros" detrás ("El viernes veintinueve, guardas veintinueve euros"), nunca "veintinueve, veintinueve". **Centena pegada al resto (28-12-2026)**: «trescientossesentaicinco euros», sin espacio, o la voz hace una micro pausa. Con una sigla o una tónica mal dicha, el Reel no se envía.
- **FRASEO LIGADO EN TODOS LOS GUIONES NUEVOS (28-12-2026, elegido por Pol de oído; `docs/fraseo.md`, MANDA sobre «frases cortas»)**: la voz hace una pausa en cada signo, también en la coma y los dos puntos. En `"voz"`, tramos de 9-14 sílabas
  unidos con «y», «que» o «si», sin coma; el punto, solo para cerrar de verdad; la portada también ligada («Son 730 euros solo con monedas de dos.»). `python3 tools/fraseo.py guion <spec>` debe dar «Fraseo OK» antes de renderizar, y mira `posts/<slug>/fraseo.txt` después. La voz no cambia.
- **ESTILO v3-A EN TODOS LOS REELS (12-12-2026, decisión de Pol; `docs/estilo-v3a.md`)**: interfaz clara (fondo #E7E7E3,
  tarjetas negras de interfaz, dorado en la cifra, indicador de pasos arriba), movimiento suave y SIN giros 3D ni sonidos
  extra. En el spec `"estilo": "v3a"` y `"pasos"`, con los atajos `data-dock` y `data-win`: el CSS ya lo pone el
  generador (no lo copies en las escenas). Sustituye al fondo negro del estilo v2 (se mantienen karaoke, ritmo y grano).
  Ejemplo: `generator/specs/csf-92_reel-pareja-alquiler-proporcional-714.json`.
- **Ahorro de uso (petición de Pol, 12-12-2026: no pasar el límite de uso)**: escribe specs cortos con los atajos v3-A;
  la lista del data store sale enorme: procésala con Python desde el archivo guardado, no la leas entera; lee enteros
  solo `CLAUDE.md`, `docs/viralidad.md` y `docs/estilo-v3a.md`, y de los demás docs solo la sección que necesites
  (grep); vistas previas con ≤ 8 fotogramas y mosaicos pequeños; no relances renders sin cambios; no pidas búsquedas
  web que no aporten datos al Reel.
- **Variedad visual (08-12-2026, decisión de Pol)**: la misma familia visual (p. ej. monedas sobre madera) como mucho 1 vez
  cada 7-8 Reels; tabla de familias en `docs/skills-video.md` §6. Anota `plan.visual` en el spec.
- **Qué funciona (07-12-2026, confirmado con estadísticas el 09-12-2026, `docs/viralidad.md` §11)**: los retos (csf-65,
  csf-75) hicieron el 52 % del alcance y traen los seguidores. **Desde el 09-12-2026 (decisión de Pol): 1 Reel de la serie
  "Retos de ahorro 2027" CADA DÍA hasta enero**: portada de serie con número, 3D del
  objeto, bucle y **plantilla gratis al final**: se promete en la escena 2 y en el cierre "Comenta PALABRA y te llega la
  plantilla gratis" (idea de Pol, 09-12-2026), con **una palabra distinta por reto** en `respuestas/claves.json`: la
  respuesta por privado es automática (`docs/respuestas.md`, workflow `responder-comentarios.yml`). Reglas y registro en
  `docs/retos.md`. Ganchos en ganancia o curiosidad antes que en pérdida.
  **Desde el 13-12-2026 (csf-94, el calendario, el mejor Reel hasta ahora; Pol: "seguir per aquest camí")**: retos de la
  misma familia (regla de una frase + cifra anual redonda en portada + versión fácil "a la mitad" + pregunta), y cada reto
  con **plantilla doble en tema claro**: página interactiva en `docs/plantillas/<reto>.html` (copia la estructura de
  `calendario.html`: progreso guardado, copia en el enlace, aviso de navegador de Instagram) + imagen para imprimir con
  `tools/tabla_reto.py docs/retos/<reto>.json`; en `respuestas/claves.json`, `web` y `recurso`. Ver `docs/retos.md`.
- **LA FÓRMULA DEL CALENDARIO (17-12-2026, Pol; `docs/formula-calendario.md`) MANDA en todos los retos y se adapta al
  resto**: csf-94 retuvo al 50 % hasta los 6-7 s (59 % visto) y csf-104, con la misma estructura, lo perdió a los 3 s.
  Escena 1: cifra grande en dorado sobre tarjeta negra + el objeto que explica la regla, y la palabra de curiosidad en
  ≤ 18 sílabas (~2,5 s), sin el año en la voz; nunca pantalla vacía (`storyboard.py` antes y `tools/huecos.py` después).
  Objetivo: retener a la mayoría 1/3-1/2 del vídeo.
- **SERIES Y GANCHOS DE INTRIGA (17-12-2026, Pol; `docs/series.md`)**: los Reels que no son reto salen de las series de
  `docs/series.md` (Errores con el dinero, Te deben dinero, 25 años del euro, ¿A o B?, Hacienda te devuelve, Adivina la
  cifra, Paradojas, Parecer rico vs ser rico, Top 5, Tu sueldo al desnudo, Historias), con número de episodio en la
  portada y sin repetir serie dos días seguidos. El gancho es lo más importante: consecuencia primero, hueco de
  información, que señale a quien lo ve y que se pague lo prometido; test de 3 ganchos (intriga, concreción, me toca;
  ≥ 12/15) en `plan.ganchos`. Nunca "hoy te explico" ni contexto primero.
- **GANCHO DIRECTO EN TODOS LOS REELS (22-12-2026, Pol: «tenen molt més impacte… i fan augmentar la retenció»; MANDA sobre
  §0-§1 de `docs/ganchos.md` en la escena 1)**: la escena 1 abre con una pregunta o frase directa y provocadora que señala
  una consecuencia para quien mira, como «¿Por qué no deberías comprar lotería?», «¿Por qué pierdes dinero con…?»,
  «Tienes X probabilidades de perder…» (modelo: csf-130). En pantalla, la frase grande + la cifra que la demuestra
  («98 de 100 pierden dinero»), y la escena 2 lo paga con el dato. Siempre verdadero y calculado (la regla de Pol: persuasivo
  sí, mentir nunca); las prohibiciones de «Nunca…»/«No hagas…» y de preguntas que filtran ya no aplican a este gancho.
- **ESTRUCTURA DE LOS REELS QUE NO SON RETO (26-12-2026, Pol; `docs/estructura.md`, en prueba E14)**: abre con una historia concreta o una equivalencia con un hueco, nunca con un aviso de pérdida (retiene 3-4 s frente a 6-8 s); la respuesta, a partir de
  la mitad; cada escena, una pieza nueva. Pasa `tools/estructura.py` por el guion antes de animar.
- **PERSONAJE EN LOS REELS (23-12-2026, Pol; `docs/personaje.md`, léelo antes de hacer uno)**: el chico de la ilustración (gafas,
  polo blanco) protagoniza los vídeos. **Cada guion nuevo (de Claude o de Pol) se analiza frase a frase antes de animar**: qué acción cuenta lo
  que dice la voz, en qué entorno pasa y qué objeto lo enseña. Si la acción, el objeto o el entorno que pide el guion no existe, **se crea** (§5-§6)
  con las mismas reglas. En el spec: `"personaje"` con `"analisis"`, `"planos"` con `"por"`, `"entorno"` y `"tarjeta"`; `render.py <spec> --comprobar`
  antes de lanzar el render (sin análisis, o con una secuencia repetida, no se renderiza). Mismo workflow y misma voz. Todas las correcciones de Pol (v1-v8)
  están en `generator/personaje/` y en §4: nada atraviesa nada, sin descosidos, manos y andar naturales, sin dientes al hablar, cara idéntica a la
  ilustración y bucle sin corte. No hagas Reels con personaje por otro camino. `personaje.txt` debe dar 0 errores y hay que mirar todos los planos ampliados.
- **VARIEDAD EN CADA REEL (25-12-2026, Pol; `docs/personaje.md` §2b)**: no repitas siempre caminar, la cocina, la oficina, señalar la tarjeta o el dedo arriba. Al menos un 30 % de los planos, **sin personaje**: el objeto del guion a pantalla
  completa (`generator/personaje/planos.js`; crea los que hagan falta). Sitios distintos de los 2 Reels anteriores. `render.py --comprobar` lo exige desde csf-168.
- **SERIES ELEGIDAS POR POL (23-12-2026)**: «Tu meta en 12 meses» y «Reto en pareja (o con amigos)» (`docs/series.md`): **~32 s (meta, cada una un juego: `docs/series.md`) o 40-60 s (pareja)** con personaje, pregunta que
  invite a conversar y herramienta web (`meta.html`, `pareja.html`). Los retos del calendario siguen en ~30 s: la auditoría dice que alargar solo compensa en temas que se explican. Análisis y variaciones de csf-94: `docs/analisis-csf-94.md`.
- **Sin más Reels de lotería (23-12-2026, Pol)**: los 4 publicados (csf-120, 121, 125, 130) dieron 11-21 % visto y ~125
  reproducciones (como el resto de no-retos; los retos, ×10). No se hacen más; csf-123 y csf-124 se rechazaron.
- **GANCHOS (20-12-2026, recerca a fons de Pol; `docs/ganchos.md` §0-§1, manda)**: concreto y creíble antes que
  ingenioso. Retos: «CIFRA €. Solo + acción cotidiana». Resto: contraste interno de dos datos en ≤ 2 frases, resultado
  primero, marco de ganancia (una pérdida, solo como «error que cuesta X € + arreglo»); nunca una noticia de mercado,
  «Mito:», «Nunca…», «¿Sabías que…?» retórico ni preguntas que filtran (solo preguntas-paradoja o con cifra). Respuesta
  al «¿cómo?» antes del 40 % y un pago mayor al final. En el spec, `plan.ganxo_tipus` y `plan.marc`.
  Experimentos: con 5 Reels por grupo es lectura preliminar; para adoptar, ≥ 10 por grupo.
- **COMPRUEBA EL REGALO ANTES DE PONER UN REEL EN PENDIENTES (29-12-2026, Pol; `docs/respuestas.md`)**: varios Reels comparten palabra (CALENDARIO), y el regalo se elige por el vídeo, reconocido por la primera línea del caption. **Antes de crear el registro en el data store**, `python3 tools/comprobar_regalo.py <slug>` debe dar
  «Regalo OK» (primera línea única, misma palabra en vídeo, caption y `claves.json`, plantilla y versión existentes, y el mensaje con botón enviaría la correcta). Repítelo si cambias el caption o la palabra. `send_review.py` no envía si falla y `plan_trials.py` lo saca del planning. No cambies la primera línea de un Reel publicado.
- **BUCLES Y MAPA QUE SE DESTAPA (29-12-2026, vídeos que envió Pol; `docs/estructura.md`, en prueba E20)**: gancho → promesa → valor → bucle → valor → bucle → valor → acción, con todas las piezas a la vista y cerradas desde el fotograma 0 y barra de progreso (`personaje.barra`). Solo en los Reels de prueba hasta tener el resultado; si gana, en todos los guiones con 3 o más piezas.
- **TIKTOK: 3 VÍDEOS PROPIOS AL DÍA (30-12-2026, Pol: «comença a llançar-ho a partir de demà 3 al dia… ves estudiant què funciona i què no i ves adaptant»; `docs/tiktok.md` §Adaptación, prueba E21; MANDA sobre lo anterior)**: `curt-*` (`generator/curts.py`, `generator/llarg60.py`): 45-75 s, un problema y su arreglo por bloque, fondos de color (`look.viu`), nunca «Comenta PALABRA» ni primera persona ni azar.
  Salen por `tiktok/cola.json` a las 14:00, 18:00 y 20:30, delante de las copias de Instagram. **Cada día, la tarea diaria**: 1) descifra `tiktok` y ejecuta `tools/tiktok_aprende.py <nicho.json> --ordena`; 2) si quedan menos de 9 vídeos sin publicar, crea 3 nuevos con lo que gane (tema, cierre, duración) y lo que funcione en cuentas pequeñas, los revisa (física, pronunciación, huecos, Gemini, fotogramas) y los añade a la cola; 3) dile a Pol en una línea qué va mejor y qué ha cambiado. Un vídeo sin revisar no entra nunca. **Desde el 2-1-2027** (curt-05, «52 semanas en pareja», ×30 lo normal): la mitad de los nuevos, de esa familia (reto en pareja o con amigos + fecha + «3 cosas que lo rompen» + «envíaselo»; `generator/curts4.py`), y los éxitos de Instagram entran en su versión `yt-*` sin «Comenta». Lee `perfil/xarxes` del Studio (`tt`: los que Pol saca de la cola) y los «FALTA» de `tools/tiktok_diag.py` en el registro de `tiktok-stats.yml`.
- **YOUTUBE (`docs/youtube.md`; 31-12-2026, Pol: «tira endavant també amb YouTube, m'agrada»)**: textos, banner y orden en `youtube/canal/`; largos `yt-llarg-01` y `02`; canal creado el 1-1-2027 (Pol sube a mano). **Shorts automáticos desde el 2-1-2027** (API de Google, **dos al día** desde el 2-1-2027, Pol: hacia las 13:00 y las 18:00): `youtube/cola.json`, solo lo que Pol apruebe; avísale cuando queden menos de 6. **Aprobaciones desde el Studio** (2-1-2027): lee `perfil/xarxes` (`yt`: `ok` → añádelo a `cola.json` sin dos retos seguidos; `no` → a `rebutjats` y fuera de la cola; `estil` y `notes` → díselo a la sesión que haga los largos). Los largos los sube él. Horizontal: `personaje.llarg`; guiones largos en `docs/guiones-youtube.md`. Las muestras de `voices/laboratorio/` son para escuchar: no cambian la voz (VOZ BLOQUEADA).
- **REELS DEL PERFIL, MÁS LARGOS (30-12-2026, Pol: «prova d'acostar-te al minut a veure com va»; prueba E22)**: los nuevos del feed, 50-60 s (145-170 palabras), un reto con sus 2-3 problemas resueltos por bloques, barra de progreso y fondos vivos; modelos csf-207 a 209 (`generator/llarg60.py`). Los Reels de prueba siguen en ~30 s: sirven de comparación. Con 5 largos publicados, mira **segundos vistos, alcance y envíos** (no el % visto, que baja solo por durar más); si el alcance mediano baja más de un 20 % frente a los retos de 30 s del mismo tema, vuelve a 30-40 s y díselo a Pol.
- **VARIACIONES DE UN ÉXITO (31-12-2026, Pol: «si funcionen igual de bé…»; prueba E23)**: csf-167 (última cifra) explotó y es una variación del calendario. Dos caminos: 1) **el mismo Reel con otro gancho**, solo en Reels de prueba (`generator/trials_ultima.py`, uno cada 2 días);
  2) **la misma estructura con otra regla**, en el perfil (`generator/cifra10.py`, csf-210 a 219): «Son X euros + regla de una frase», tablero desde el fotograma 0, «Es el reto de…», una sorpresa («¿y el día 20?»), la suma de un mes, un hito y el total. Nunca dos de la familia el mismo día en el perfil. Con 5 publicados, lectura; con 10, veredicto. La familia ayuda, no garantiza (csf-176 y csf-187 se quedaron muy por debajo).
- **CAMBIAR EL PUNTO DONDE SE VA LA GENTE (1-1-2027, Pol: «fer unes versions noves canviant aquell punt»; prueba E24; `docs/trial-reels.md` §10)**: cada Reel que pase de 5.000 reproducciones se analiza (`reels_skip_rate`, tiempo visto y la curva, que solo da una captura de Pol: pídesela) y se hace una versión de prueba que cambia solo ese punto (`generator/trials_corba.py`).
  En los Reels nuevos, primera frase de ≤ 8-10 sílabas y el tablero a la vista también entre los segundos 3 y 8 (nada de paseo, «Es el reto de…» ni tarjeta sola de «plantilla gratis»: en las 8 curvas es donde más gente se va después del segundo 3). La plantilla se anuncia en un texto pequeño mientras sale la regla. Tras el total, a la petición en ≤ 7 s, sin más cálculos.
- **PERMISO DE PÁGINA (1-1-2027; `docs/respuestas.md`, final)**: todo usa el secreto `IG_PAGE_TOKEN`; renovar el acceso a los datos antes del 1-4-2027. No cambies ni borres `IG_TOKEN`: firma los enlaces personales.
- **SI INSTAGRAM LIMITA LOS REGALOS (31-12-2026; `docs/respuestas.md`, final)**: la app tiene un tope de envíos por hora (cabecera `x-app-usage`); el contestador se frena solo, pasa a modo pico con más de 15 esperando y avisa a Pol. Leer comentarios casi no gasta: Cloudflare o webhooks no suben ese tope. No subas `TOPE` ni quites el freno.
- **CAPTION COMO LO VE LA GENTE (29-12-2026)**: `python3 tools/caption_check.py <slug>` en todos los Reels, también los de prueba: el tema y la cifra deben leerse en los primeros ~55 caracteres (antes de «… más») y sin frases hechas, rayas largas ni caracteres invisibles. `send_review.py` bloquea los errores.
- **LA PALABRA PARA COMENTAR NUNCA ES UN NÚMERO, NI «CINCO» NI «5» (29-12-2026, Pol; MANDA sobre la regla anterior de «Comenta 5» y sobre lo que diga la tarea diaria)**: la gente escribe «Cinco» aunque se pida «5», y a solas ese comentario no llega a la API (369 perdidos en csf-165). Usa mejor palabras ya comprobadas:
  CALENDARIO, LUNES, FECHA, FINDE, COLCHÓN, EDAD (pueden repetirse: cada Reel tiene su regalo). Fallan CINCO, MESES, SOBRES y BOTON. Una palabra nueva es un riesgo hasta que se vean llegar sus comentarios. `render.py --comprobar` no deja pasar números (`docs/respuestas.md`).
- **E3 ADOPTADO (28-12-2026)**: los Reels de fin de semana, mediana de 513 reproducciones frente a 173 (12 contra 28). Sábado y domingo, el reto con más potencial en la 13:30 y el mejor del día (`docs/viralidad.md` §12); se aplica en las recomendaciones del Studio, no programando.
- **E2 ADOPTADO (19-12-2026)**: todos los Reels cierran con una palabra para comentar (146 vs 80 reproducciones de mediana fuera de los retos); con regalo útil si lo hay, si no, pregunta de una palabra o A/B (`docs/viralidad.md` §12).
- **TEST DE VIRALIDAD (24-12-2026, Pol; `docs/test-viralidad.md`)**: antes de enviar cada Reel, `python3 tools/viralidad_test.py puntuar <slug>` y anota el índice en el mensaje a Pol. Menos de 72 en un Reel que
  busca alcance → cambia la mecánica (regla de una frase + objeto cotidiano + cifra). Los lunes, `validar` con las estadísticas; se adopta o se descarta con los criterios del documento. Es una ordenación, no una promesa.
- **NINGÚN REEL DE POTENCIAL BAJO LLEGA A POL (27-12-2026, Pol: «si tenen potencial baix o molt baix vull que els refacis»; `docs/formula-exitos.md` §7)**: puntúa el guion antes de renderizar; con menos de 50, rehazlo entero (mecánica, objeto, orden y gancho;
  modelos csf-139 a 142), hasta 3 intentos, y si no, cambia de idea. Al menos 2 de los 3 Reels del día con ≥ 72. `send_review.py` bloquea los que no llegan; solo pasa una noticia o un plazo real, con `CSF_BAJO_MOTIVO`.
- **TABLERO NUMERADO (27-12-2026, análisis de los 4 éxitos; `docs/formula-exitos.md`, en prueba E15, MANDA en los retos)**: en la portada, desde el fotograma 0, un conjunto numerado (días, sobres, casillas) donde el número son los euros, sin cuentas ni «=»;
  «Son X euros. Solo…»; plantilla y palabra. Uno cada dos días a las 13:30, alternando con otro tipo de reto.
- **SOLO RETOS Y SERIES CON TABLERO, DEL 28-12-2026 AL 10-1-2027 (27-12-2026, Pol: «si»; prueba E17; MANDA sobre los pilares, las series, los lunes y jueves de bitcoin y los carruseles)**: los tres Reels del día son retos (`docs/retos.md`), «Tu meta en 12 meses», «Reto en pareja o con amigos» o un método con un
  conjunto numerado (como los 4 sobres). Nada de bitcoin, mitos, errores, historias, actualidad ni carruseles; excepción: **1 noticia de verdad por semana**, y si se puede, convertida en regla de ahorro (modelo: csf-183). La tarea diaria no crea Reels de otros temas esos días.
  Hay más de 40 Reels pendientes (no repitas sus reglas; csf-184 es solo para Reels de prueba, sin registro); la tarea rehace lo que rechace Pol y solo añade tableros nuevos si la reserva baja. Si hay ≥ 6 en reserva, mejor 1 Reel muy bueno que 3. El 11-1, compara con los 14 días anteriores (13 al 26-12): alcance total, mediana por Reel y
  seguidores nuevos. Si la mediana por Reel no se dobla, vuelve la mezcla; díselo a Pol con las cifras.
- **5 REELS DE PRUEBA AL DÍA (29-12-2026, Pol; `docs/trial-reels.md` §5; además de los 3 del feed)**: `posts/trial-*` (`generator/trials*.py`), a las 9:00, 10:00, 11:15, 12:30 y 14:00 (por la mañana, Pol, 29-12), nunca juntos y **nunca dos del mismo tipo en un día** (Pol, 29-12; cinco tipos: calendario, cinco, edad, pareja y lista; si un tipo se queda sin vídeos, haz un tema nuevo). **Un tema no vuelve hasta pasados 4 días y cada lote es de temas distintos, sacados de vídeos que ya han funcionado en cuentas pequeñas (30-12-2026, Pol; `docs/trial-reels.md` §7, `generator/trials_nous.py`)**; las versiones, solo de los que exploten. **Solo salen los que Pol aprueba** en el Studio («Reels de prova»):
  `trials/plan.json` → `trials-dia.yml` los publica. No tienen registro en Make ni van a TikTok, y sus estadísticas van aparte (`trials.json`). Cada día, la tarea diaria: 1) lee `perfil/planning` de la base de datos del Studio y, si `trials/plan.json` no coincide, lanza `trials-plan.yml` con ese estado (nunca añadas aprobaciones tuyas);
  2) `tools/plan_trials.py planifica` y commit; 3) si quedan menos de 7 días de vídeos (35), haz versiones nuevas de los que hayan explotado (≥ 5.000 reproducciones o ≥ 3× la mediana a las 24-72 h): otro gancho y otras escenas, no solo el color; 4) si uno ha explotado, dile a Pol que lo comparta con todos desde la app (conserva reproducciones y comentarios). Al publicar el Studio, sube también `tri/*.webp` y `prv/*.mp4` (vídeo ligero para verlo dentro del Studio).
- **MENOS DEL 45 % QUE PASA DE LARGO (28-12-2026, `docs/viralidad.md` §13)**: es lo que más se relaciona con el alcance en 94 Reels. Mira `reels_skip_rate` antes que el % visto y ajusta primero la primera frase y el fotograma 0.
- **LA PROGRAMACIÓN DEL FEED LA HACE POL EN EL STUDIO; TÚ SOLO RECOMIENDAS (29-12-2026, Pol; MANDA sobre cualquier reparto por franjas anterior)**: los registros nuevos o rehechos van con `prioridad` 0 y `fecha` = ahora, nunca 1, 2 ni 3 ni una `fecha` futura.
  Al aprobar en el Studio, la página le da a cada Reel un día y una franja (`prioridad` 2 y `fecha` = 85 minutos antes); puede haber franjas vacías, y si una está ocupada, el que había pasa a la siguiente libre. **No cambies nunca `prioridad` ni `fecha` de un aprobado ni llenes huecos por tu cuenta**; si rehaces un aprobado, conserva las suyas.
  `prioridad` 3 = «Publica'l ja»: sale en la siguiente pasada de Make (9:30, 10:30, 12:30, 13:30, 18:30 o 19:30), aunque no sea una franja; solo si Pol lo pide. Un aprobado por Telegram queda en `prioridad` 0 y sale en el primer hueco hasta que Pol toque algo en «Aprovats».
  «Recomanacions» propone vídeos para las franjas vacías con el índice de viralidad y `panel/recomanacions.json`: por cada Reel nuevo añade ahí su `csf-NN` con `g` (mecánica), `de`/`fins`/`millor` si el texto solo encaja en unas fechas y `per` (motivo en una frase, en catalán). Si un aprobado va a salir fuera de sus fechas, avisa a Pol.
- **«SON 1.000 EUROS», NUNCA «SON 1.000» (27-12-2026, Pol)**: la primera frase dice siempre la moneda, en voz y subtítulo («Son mil euros. Solo con cien casillas.»); también los totales del final. Las compuestas, con la última parte junta («ochocientos veintinueve euros»).
- **PRUEBA DEL SENTIDO (27-12-2026, Pol, al rechazar el reto de la batería; `docs/retos.md`)**: en cada reto, la cifra se entiende sola, guardar y hacerlo bien van en la misma dirección (nunca pagar más por portarte bien) y el regalo es útil de verdad. Si falla una, otra idea.
- **PROGRESO EN EL ENLACE PERSONAL (28-12-2026, Pol; `docs/progreso.md`, en prueba con `calendario.html` y `calendario-versiones.html`)**: el tablero se guarda en internet y se abre igual desde cualquier sitio. No quites `sync.js` de esas dos páginas ni conectes calculadoras con sueldos o deudas.
- **REGALOS SOLO SI VALEN LA PENA (17-12-2026, Pol)**: elaborados y muy útiles (herramienta que calcula su caso,
  plantilla que guarda el progreso); si un Reel del día no tiene un regalo así, va sin regalo. `docs/regalos.md`.
- **UN REGALO (útil) EN LOS REELS (14-12-2026, petición de Pol; `docs/regalos.md`)**: el calendario (csf-94) prometió una plantilla
  y pasó de 200 comentarios y 10.000 visualizaciones. Todos los Reels, no solo los retos, prometen al principio (escena 1-2,
  texto y voz) un regalo útil del tema (calculadora interactiva, checklist, plantilla) y lo pagan en el cierre: "Comenta
  PALABRA y te lo envío gratis". Palabra única por Reel en `respuestas/claves.json` (`palabra`, `regalo`, `web`/`recurso`,
  `web_desc`); la respuesta por privado es automática. Prueba el regalo antes de enviar el Reel.
- Crecimiento (cuenta nueva, ver `docs/crecimiento.md`): primera línea del caption con la palabra clave que se busca
  (Euríbor, IRPF, fondo de emergencia…); gancho del Reel en texto en pantalla y voz en el primer segundo; alterna CTA
  y usa "Envíaselo a quien…" cuando el tema se preste; usa series reconocibles ("Mito o realidad", "Tu primer sueldo",
  "Explicado en 40 segundos"). Nunca automatices comentarios, likes ni follows en cuentas ajenas.
- **Solo Reels (desde el 23-11-2026, decisión de Pol)**: los Reels traen alcance y seguidores; los carruseles tenían 0 visualizaciones.
  Mientras dure, los carruseles son la excepción: **el experimento E10 (21-12-2026, Pol)**: 1 carrusel los
  miércoles durante 4 semanas, con `media`="carousel" y `prioridad`=2 (Make ya publica carruseles de prioridad 2, sin cambios). Portada del Reel: Make usa el fotograma de 2,5 s
  (`thumb_offset` 2500), así que la escena 1 debe mostrar el gancho **completo** a los 2,5 s (todos los `data-in` ≤ 1,8 s)
  y durar ≥ 3,2 s. Es lo que se ve en la cuadrícula del perfil y en búsquedas: el título del Reel, nunca negro.
  **PORTADA PROPIA EN TODOS LOS REELS (24/25-12-2026, Pol; `docs/portadas.md`)**: cada spec lleva `"portada"` (`kicker`, `titulo` de 2-5 palabras, `cifra`, `icono`, `pose`); el render crea `posts/<slug>/portada.jpg`
  con el sello «CSF». Es una imagen aparte: **nunca dentro del vídeo** (el Reel es un bucle). Sin `portada_ms` en registros nuevos. Amarillo = retos, claro = pareja/amigos, negro = resto.
  **Portada limpia (21-12-2026, Pol)**: el generador no pone subtítulos karaoke en la escena 1 (la portada salía con trozos de
  frase); el texto de la escena 1 debe bastar sin ellos. `"subs": true` en la escena 1 los recupera.
- **CARRUSELES A LAS 15:30 (2-1-2027, Pol; `docs/carruseles.md`, prueba E26; MANDA sobre E10 y E17)**: franja extra diaria en Make para el carrusel aprobado más antiguo. Siempre en `prioridad` 0: **nunca** `prioridad` 2 (ni los miércoles). Generador `generator/carrusel.py`.
- **RETOS DE INVERSIÓN (2-1-2027, Pol; `docs/inversion.md`, prueba E25)**: los retos de siempre y qué pasa si ese dinero va a un cajón, a una cuenta que paga o invertido (`generator/inversion.py`, regalo `inversion.html`). Nunca prometer rentabilidad; siempre la caída y el plazo; una cuenta al 2,75 % no gana a la inflación. Publicidad marcada. Solo Instagram.
- **CLICS Y VISITAS (2-1-2027, Pol; `docs/clics.md`)**: `cuenta.js` cuenta visitas y clics, en totales; prueba A/B del orden de los enlaces en `index.html`. Cada día, tras las estadísticas, `tools/clics.py ver` y una línea a Pol con visitas y clics a Trade Republic y MyInvestor.
- **DESTACADAS (24-12-2026, Pol; `docs/destacadas.md`)**: 7 destacadas con 38 historias y portadas en `destacadas/`. Las sube Pol a mano.
- Carrusel, estructura: 1080×1350, 6-9 slides. 1 Hook → 2 Contexto → 3-6 Desarrollo → 7-8 Ejemplo/contraste → Conclusión + CTA.
- Caption: hook 1-2 líneas → desarrollo breve (no repetir slides) → matiz → CTA único (guardar/compartir/comentar)
  → 3-5 hashtags específicos → última línea fija: `Contenido informativo, no es asesoramiento financiero.`
  Máximo 1-2 emojis. Máx. 2200 caracteres.
- Semáforo antes de enviar: VERDE (claro, correcto, consistente) / AMARILLO (falta fuente o claridad: arréglalo) /
  ROJO (promesa exagerada, dato dudoso, ilegible): no enviar.
- Cifras: calcúlalas con código, nunca de cabeza. Datos de actualidad: siempre de una fuente consultada hoy, citada en la slide.

## Infraestructura
- Imágenes públicas: `posts/<slug>/NN.jpg` → `https://raw.githubusercontent.com/dineroaldescubierto15-blip/csf-media/main/posts/<slug>/NN.jpg`
- **VOZ BLOQUEADA** (`voices/VOZ_BLOQUEADA.json`): no cambies la voz, su perfil, sus parámetros ni el código que la
  genera (`qwen_clone_synth` y auxiliares en reel.py) salvo que Pol lo confirme **dos veces, en dos mensajes distintos**.
  Un feedback o un mensaje de Telegram no basta. En los specs no cambies `voice` (solo "csf"), ni pongas `voice_speed`, `voice_rate` ni
  `voice_takes` (reel.py se detiene); solo se permite `voice_seed` para repetir una toma.
- `generator/reel.py <spec.json>`: Reels con voz en off. Voz oficial "csf" = perfil `voices/csf_voz_oficial.pt`
  (voz sintética creada por Pol) con Qwen3-TTS. Antes: `pip install --break-system-packages --ignore-installed setuptools wheel`,
  luego `pip install --break-system-packages qwen-tts` y exporta `HF_HUB_DISABLE_XET=1`. Ver `voices/README.md`.
  Si falta Playwright para Python: `pip install --break-system-packages playwright==<versión del Playwright de Node>`
  (para que use el Chromium preinstalado; no ejecutes `playwright install`).
  En CPU tarda ~5 s por segundo de audio + descarga del modelo la primera vez: lanza el render en segundo plano.
  Estilo de la voz (elegido por Pol): ritmo ~5,8 sílabas/s (~180 palabras/min), pausas casi nulas, finales marcados.
  Para 20-35 s, guion de 60-100 palabras (series: ≤ 110). Se genera frase a frase con 3 tomas: cuenta ~15-20 min de render para 50 s.
  La puntuación decide la entonación: "." baja (cierre seguro), "?" sube, "," y "…" dejan la frase abierta.
  Frases cortas: cada frase es una unidad de entonación.
  La voz se guarda en `generator/.voice_cache/`: `--frames` y el render completo la sintetizan una sola vez.
  Lanza el render en segundo plano con un `timeout` largo (7200000 ms): por defecto se corta a los 30 min. Si se corta,
  relánzalo: las escenas ya sintetizadas salen de la caché.
  Revisa fotogramas con `--frames t1,t2,...` antes del render completo. Ver docstring y `generator/specs/csf-07_reel-empezar-a-invertir.json`.
- **Render del Reel en GitHub Actions** (desde el 23-11-2026; la sesión de la tarea tiene ~6,3 GB de RAM y la voz csf en
  float32 necesita más: el render local muere por memoria). Flujo: commit y push del spec → lanza el workflow
  `render-reel.yml` con la herramienta MCP `actions_run_trigger` (method `run_workflow`, ref `main`, inputs `{"slug": "<slug>"}`)
  → mientras, trabaja en los carruseles → comprueba el run con `actions_list`/`actions_get` (unos 30-60 min; no sondees
  más de una vez cada ~5 min) → al acabar, el workflow sube `posts/<slug>/reel.mp4` y `cover.jpg` a `main`: `git pull`,
  extrae fotogramas del mp4 con ffmpeg y **míralos** (solapes, textos cortados) → si hay que corregir, edita el spec y
  relanza (la voz de las escenas sin cambios sale de la caché del workflow) → **revisión con Gemini** (abajo) → `build_post.py --reel`, commit, push.
  No cambies la voz, sus parámetros ni las versiones de `generator/requirements-reel.txt` (son las de la voz aprobada).
  No ejecutes `reel.py` en local para la voz csf (ni con `--frames`): se queda sin memoria. **Sí** puedes usar
  `--sin-voz` en local (no sintetiza la voz, estima la duración): `--sin-voz --frames 0.5,2.5,…` para fotogramas y
  `--sin-voz` solo para un vídeo de prueba en `generator/.preview_reel.mp4`. Antes, `npm ci` (GSAP e iconos).
- **Revisión con Gemini (13-12-2026, decisión de Pol)**: tras cada render, `python3 tools/gemini_revisar.py <slug>`
  (Gemini ve el vídeo entero con sonido: solapes, sincronía voz-pantalla, siglas y tónicas, volumen de efectos,
  tirones, gancho a 0 y 2,5 s). Veredicto `CORREGIR` (problema de gravedad alta o media) → arréglalo y relanza el
  render antes de enviar; los de gravedad baja, si son fáciles. Compruébalo también con los fotogramas: Gemini puede
  equivocarse con los segundos. La clave es un secreto de red del entorno (host generativelanguage.googleapis.com,
  cabecera x-goog-api-key), nunca en el repo; si falta o falla, sigue con la revisión de siempre y dilo en el resumen.
- **Extras de los Reels** (`generator/reel_fx.py`, ver su docstring y `docs/reels.md`): iconos (`data-icon`), gráficos con
  datos (`data-chart`), titulares (`data-news`), fotos con crédito (`data-photo`), animaciones extra (`slide`, `zoom`,
  `stamp`, `words`, `type`, `hl`…), timelines GSAP por escena (`TL(i)`), transiciones (`trans`), fondo animado,
  subtítulos palabra a palabra (`"subtitulos": true`) y **efectos de sonido** (`data-sfx`, `"sfx"`) de
  `generator/sfx/` (generados con earshot). El workflow deja `posts/<slug>/escucha.txt` (lo que "oye" earshot) y
  `sfx_cues.json`.
- **Estilo v2 de los Reels (POR DEFECTO desde el 25-11-2026, aprobado por Pol)**: en cada spec `"subtitulos": "karaoke"`,
  `"ritmo": true`, `"grano": true`; cifras con `data-a="wheel"` (contador de rodillos; no uses `count`, que enseña un "0"),
  1-3 golpes por Reel con `data-a="punch"`/`"slam"` (temblor y destello) en la cifra o palabra clave, `.bgword` (palabra de
  fondo) en 2-3 escenas y los sonidos `boom`, `caja`, `scratch`, `swipe`, `aire` además de los de siempre (docstring de
  `reel_fx.py`). Referencia: `generator/specs/prova-estil-v2_mito-renta.json`. No abuses: el golpe pierde fuerza si está en todas las escenas.
- Estadísticas: `tools/ig_stats.py` + workflow `stats-reels.yml` (diario, 03:40 UTC) → `stats/estadisticas.*.enc`
  (CIFRADAS con `tools/stats_crypto.py`; clave privada solo en el data store, registro `config-stats`). Nunca subas las
  estadísticas descifradas. Necesita el secreto `IG_TOKEN` en GitHub (`docs/estadisticas.md`).
- `tools/assets.py`: busca y descarga fotos (Unsplash, Wikimedia Commons, Openverse) y sonidos (Openverse) con licencia
  libre y guarda el crédito. En el spec, `"assets"`: el workflow los descarga antes del render. Unsplash necesita el
  secreto `UNSPLASH_ACCESS_KEY` en GitHub; Openverse, `OPENVERSE_CLIENT_ID` y `OPENVERSE_CLIENT_SECRET`.
- Fotos de personas (decisión de Pol, 24-11-2026): por defecto, **la persona sin fondo** sobre el fondo de la marca, en
  color natural (`"recorte": "real"` en el asset) o en blanco y negro cálido (`"recorte": "bn"`). Candidatas con el
  workflow `ilustracion.yml` (Commons, Openverse/Flickr, Unsplash); `tools/ilustrar.py` también hace ilustraciones y
  estilos de dibujo si alguna vez hacen falta. Ver `docs/reels.md`.
- Skills de vídeo y sonido en `.claude/skills/` (versiones en `skills-lock.json`): `gsap-*`, `hyperframes*` (y su
  registro de ~450 bloques), `remotion-*`, `earshot`, `real-sound`, `real-sfx`, `find-skills`, y desde el 07-12-2026
  `mcp-for-blender`, `blender-*` (11) y `polyhaven`; desde el 13-12-2026 `animation-principles`, `motion-art-direction`,
  `explainer-video`, `animated-infographic`, `chart-animation`, `javascript-animation` (iart-ai/motion-skills) e `impeccable`
  (sin scripts); desde el 15-12-2026 `sculta` y `bonedry` (personajes con esqueleto y animación; mascota propia en prueba) (modelar objetos 3D por código → `blender3d.sculta()`; más tomas 3D de
  objetos en los Reels, petición de Pol). Inventario y uso: `docs/skills-video.md` §1b.
- **3D (Blender)**: `generator/blender3d.py` (utilidades bpy: luz, cámara, materiales, render) + `generator/escenas3d/<slug>.py`
  (una escena por Reel, con `--toma`). Vista previa local: venv con `pip install bpy==5.3.0` y `--res 360 640 --samples 8 --frames 1,60`.
  Render: workflow `render-3d.yml` (inputs `{"slug": ...}`; trozos en paralelo, Poly Haven, sube `posts/<slug>/3d/<toma>.mp4`),
  **antes** de `render-reel.yml`. En el spec: `"escenas3d"` (script, tomas con nº de fotogramas, res, samples, polyhaven).
- `generator/render.py <spec.json>`: genera las slides desde un spec (ver docstring y `generator/specs/ejemplo-csf-01.json`).
- `tools/build_post.py <slug> <caption.txt> [--reel]`: crea `posts/<slug>/post.json` (carrusel: files; reel: video_url
  servido por jsDelivr como video/mp4).
- `tools/send_msg.py <archivo.txt>`: envía un texto a Pol por Telegram (borradores de comentarios, respuestas, informes).
- `tools/send_review.py <slug> "<título>" "<mensaje>"`: envía álbum (carrusel) o vídeo (reel) + botones a Telegram. Necesita
  `CSF_TG_TOKEN` y `CSF_TG_CHAT` (ambos en el data store, registro `config-telegram`: `texto` = token, `slug` = chat id).
- Make (zona eu1, team 3680760). Plan gratuito: **ahorra operaciones**; todo lo que puedas hacer tú, hazlo tú.
  - Data store **"CSF cola"** id `265346`. Registros:
    - **Claves (2-1-2027)**: la herramienta nueva de Make (`data_store_record_create`) pone una clave aleatoria. El slug va siempre en el campo `slug`; para actualizar, usa la `key` real del registro. El Studio y `panel_csf.py` ya lo entienden y Make publica igual; **los botones de Telegram no** (buscan key = slug): esos Reels se aprueban en el Studio y no se envían con `send_review.py`.
    - posts: key = slug; `tipo`="post", `media` = carousel | reel, `estado` = pendiente | aprobado | rechazado | publicado,
      `caption`, `prioridad` (2 = serie en partes, 1 = actualidad, 0 = normal), `fecha`; carrusel: `files` (lista de `{media_type:"IMAGE", image_url}`);
      reel: `video_url` (el de post.json, con el commit; Make coge `portada.jpg` del mismo commit).
    - feedback de Pol: key `fb-...`, `tipo`="feedback", `estado`="nuevo" | "leido", `texto`.
    - `publicado_en` (fecha): marca permanente que pone Make al publicar. Si existe, el post **nunca** se vuelve a
      publicar (aunque alguien lo apruebe otra vez). No la borres ni la cambies; no reutilices un slug publicado.
    - `config-telegram` (no tocar).
  - Escenario "Aprobar o rechazar desde Telegram" (webhook del bot): cambia `estado` a aprobado/rechazado y guarda feedback.
  - Escenario "Publicar en Instagram": a las **10:30** (desde el 21-12-2026, petición de Pol; antes 9:30), a las 13:30 y a las 19:30 (desde el 13-12-2026, decisión de Pol tras ver que la franja de las 17:00 rendía la mitad) publica un reel `aprobado` (mayor `prioridad` y luego
    más antiguo), con su portada propia desde el 1-1-2027 (`docs/portadas.md`; si falla, fotograma de 2,5 s). Los carruseles no se publican mientras dure "solo Reels".
    Avisos (24-11-2026, decisión de Pol): el mismo escenario corre también a las 9:30, 12:30 y 18:30; si no hay
    nada aprobado avisa a Pol por Telegram ("d'aquí a 1 hora…") y, si en una franja no se publica, le dice que no
    se ha publicado nada y el motivo (sin aprobados, o error de Instagram). Coste: ~1 operación por pasada.
    **Prioridad 3 = publicar ya** (14-12-2026): un reel aprobado con `prioridad` 3 sale en la siguiente pasada del
    escenario, a cualquier hora (p. ej. al reactivarlo); úsalo solo cuando Pol pida publicar algo en cuanto esté.
    Nunca republica: busca solo registros sin `publicado_en`. El botón "Aprobar" de Telegram tampoco reaprueba un post
    ya publicado (responde "ya está publicado").
  - Series en partes ("Parte 1/3"…): `prioridad` 2 y `fecha` en orden de parte (la parte 1 la más antigua). Las partes
    aprobadas con prioridad 2 ocupan **todas las franjas seguidas** (10:30, 13:30 y 19:30, sea carrusel o reel) hasta acabar,
    sin nada entre medias. Cada parte debe entenderse sola (gancho propio) y enlazar con la siguiente; en el caption,
    "las siguientes salen en las próximas publicaciones del perfil" (nunca "mañana": depende de cuándo apruebe Pol).
    Pide aprobarlas juntas.
  - En Make, los campos de un registro buscado se mapean como `{{1.data.<campo>}}` (no `{{1.<campo>}}`).
  - Escribe/lee el data store con las herramientas MCP de Make (no gastan operaciones). No crees escenarios nuevos
    (máx. 2 activos en el plan gratuito).

## Cambios en el sistema
Para modificar cualquier pieza (marca, generadores, voz, horarios, Make, tarea diaria) usa la skill
`/csf-cambios` (`.claude/skills/csf-cambios/SKILL.md`). Los IDs internos están en el data store, registro `config-sistema`.

## Procedimiento diario (tarea programada)
1. Prepara el entorno: añade el repo con push y clónalo; lee el data store (token, feedback nuevo, cola de posts).
2. Feedback `nuevo`: aplícalo al contenido de hoy y márcalo `leido`. Si pide cambios en un post rechazado, rehazlo.
   Mensajes especiales (ver `docs/crecimiento.md`): `comenta:` → 2 borradores de comentario que aporten valor para ese
   post ajeno (1-3 frases, tono de marca, sin enlaces ni "sígueme", datos solo verificados); `respon:` → borrador de
   respuesta a un comentario propio; `stats:` → breve análisis y ajuste de temas/formatos (anótalo en el resumen).
   Junta todos los borradores en un solo mensaje y envíalo con `tools/send_msg.py`. Márcalos `leido`.
2b. **Nicho, ideas y experimentos (desde el 12-12-2026, petición de Pol; `docs/nicho.md`)**: el objetivo es aplicar lo que
   funciona en el nicho y **comprobar si nos funciona**. Cada día: tras descifrar las estadísticas (2c),
   `python3 tools/experimentos.py <reels.json de panel_datos.py> <salida fuera del repo>` y sube los JSON al panel
   "Radar del nínxol CSF" (datasets `propios_reels`, `experimentos`, `ideas`, `conclusiones`). Los lunes, además, los
   datos nuevos del nicho (`stats/nicho.*.enc` → `tools/nicho_panel.py`: datasets `nicho_videos`, `nicho_cuentas` y `formato_videos`) y revisa `nicho/conclusiones.json`.
   - Experimentos `en prova` de `nicho/experimentos.json`: aplica su `canvi` a la parte de los Reels que dice (alternando
     para que haya grupo de control) y anota en el spec `plan.experimentos` los ids aplicados (p. ej. `["E1","E4"]`).
     E4 (versión corta 12-18 s, 40-50 palabras) es una excepción permitida a los 20-35 s.
   - Con ≥ 5 Reels en cada grupo, el panel da una lectura preliminar; el veredicto, con ≥ 10 por grupo (20-12-2026, `docs/ganchos.md` §7) (≥ +15 % en su métrica: funciona; ≤ −10 %: no funciona).
     Funciona → pásalo a regla fija (CLAUDE.md / `docs/viralidad.md`), `estado`="adoptat"; no funciona →
     `estado`="descartat"; en ambos casos abre el siguiente experimento con lo que diga el nicho y avisa a Pol en el resumen.
   - **Aplicar lo que funciona (petición de Pol, 12-12-2026: "a mida que vagis trobant coses que funcionen ves aplicant-les
     als futurs vídeos")**: los lunes, con los datos nuevos (`nicho.json` y `formato.json`: ritmo de cortes, palabras/s,
     primer corte, texto en pantalla, caras, duración), si un rasgo separa claramente los vídeos que más se salen de los
     que menos (diferencia de medianas ≥ 20 % con ≥ 15 vídeos por grupo) y no hay experimento abierto sobre él, abre uno
     nuevo (E6, E7…) con un `canvi` concreto y medible (máximo 6 abiertos a la vez). Lo `adoptat` se aplica a TODOS los
     Reels desde el día siguiente y se escribe como regla en este archivo y en `docs/viralidad.md`.
   - Banco de ideas (`nicho/ideas.json`): cada día, al menos 1 Reel sale de una idea `pendent` que encaje con el pilar del
     día (datos verificados hoy, adaptada a la marca; primera persona solo dentro de E9). Pon `estado`="en cua" y `reel`=slug;
     al publicarse, "publicat".
2c. Estadísticas: si existe `stats/estadisticas.tar.enc` (workflow `stats-reels.yml`), descífralo FUERA del repo con la
   clave del registro `config-stats` (`docs/estadisticas.md`), lee `resum.md` y ajusta
   formatos, ganchos y temas según el % visto y los envíos; anota 1-2 conclusiones en el resumen.
   **Trial Reels**: 5 al día con aprobación en el Studio; ver la regla «5 REELS DE PRUEBA AL DÍA» y `docs/trial-reels.md` §5.
2d. **Panell CSF (17-12-2026, petició de Pol)**: https://claude.ai/artifact/A2eTxURH6V4eBKvp1Xyr8c (artefacte de tipus Data:
   miniatures, totes les mètriques per vídeo, comparativa, què funciona, pendents, audiència i "Anàlisi i propostes").
   Cada dia, després de 2c: `tools/historial_stats.py <fora del repo>/historial.json` → guarda la cua del data store
   (key, estado, prioridad, fecha, publicado_en) en un JSON fora del repo → `tools/panel_csf.py <reels.json desxifrat>
   <historial.json> <cola.json> <sortida>` → si `miniaturas.txt` no és buit, fes miniatures 270×480 del fotograma de 2,5 s
   (`ffmpeg`), copia-les a una carpeta ignorada dins del repo, puja-les (`Artifact` amb `url` i `asset: true`) i afegeix
   les URL a `panel/miniaturas.json` (i torna a executar panel_csf.py) → **escriu l'anàlisi del dia** amb
   `tools/panel_analisis.py <sortida>` com a base: revisa i reescriu les conclusions (`avui`), les propostes (`proposta`) i,
   si un Reel s'ha disparat (≥ 3× la mediana), una anàlisi a fons com la de csf-94 (`exit`); xifres sempre calculades →
   puja cada JSON (reels, historial, cuenta, seguidores, cola, audiencia, analisis) amb una crida pròpia → amb
   `ArtifactData`, `get` + `update` de cada `datasets/<id>` (nova `source.url` i `updated: {at, by: "Claude"}`, amb
   `if_version`). Llegeix també `data/retencio` (punts de retenció que Pol apunta des de l'app) i usa'ls a l'anàlisi.
   Al resum, 2-3 línies de l'anàlisi. Mai pugis al repo les dades desxifrades.
2e. **CSF Studio (20-12-2026, petició de Pol)**: https://claude.ai/artifact/7twvfqAeLf5nYTMyg65K8v, el tauler de treball amb
   l'aspecte del "Content Hub" dels vídeos de referència de Pol (pendents, aprovats amb franja, calendari, els meus reels,
   resultats, audiència, estrateg/nínxol, competència, guionista/idees, ganxos, sèries, regals, experiments, cervell, paleta).
   Cada dia, després de 2d: `tools/studio_datos.py <sortida de panel_csf + panel_analisis> <nínxol desxifrat> <sortida>`
   (miniatures de `posts/<slug>/cover.jpg`) i torna a publicar l'artifact amb `Artifact` (`url` de dalt, `file_path` =
   una còpia de `panel/studio.html` posada a la sortida com a `index.html`, `root` = la sortida i `files` = `studio.json` + `thumbs/*.jpg`).
   **Miniatures SEMPRE (22-12-2026, Pol)**: `studio_datos.py` fa cada miniatura del fotograma de 2,5 s del `reel.mp4` (la portada
   d'Instagram), la refà si el vídeo és nou i acaba amb error si en falta alguna: no publiquis el Studio fins que surti sense
   error, i puja SEMPRE tots els `thumbs/*.jpg` (també quan un Reel es refà o arriba nou a la cua). Al Panell CSF, el mateix:
   `miniaturas.txt` ha de quedar buit abans de publicar.
   **TikTok, YouTube i Clics (2-1-2027, Pol)**: desa `tiktok.json` i `clics.json` (els `nicho.json` desxifrats) a la carpeta bruta; `studio_datos.py` fa `xarxes.json`, `xar/*.jpg` i els `prv/*.mp4`: publica'ls sempre amb la pàgina.
   **Vídeos de referència (2-1-2027, Pol)**: col·lecció `referencies` del Studio (`url`, `plat`, `compte`, `seg`, `views`, `tema`, `per`, `idea`, `ull`, `fet`). Cada dia, els que no tinguin `per` (Pol enganxa enllaços): YouTube, amb Gemini per l'enllaç; Instagram i TikTok, amb `mira.yml` (`tools/mira.py`); escriu-hi l'anàlisi en català. Quan en surti un vídeo nostre, `fet` = el seu nom.
   **Pestanyes noves (24-12-2026, Pol)**: «Test de viralitat» (`viralidad/puntuaciones.json`), «Millores del perfil» (`panel/millores.json`: actualitza `estat` quan una acció avança; el que Pol marca és a `perfil/fets`), «Carrusels» (desa
   també els carrusels pendents i aprovats a `carruseles.json`, al costat de `cola.json`: id, slug, estado, prioridad, fecha) i «Destacades». Publica també `car/*.webp` i `des/*`. Si l'eina no afegeix sola la capçalera HTML, l'`index.html` ha de començar per `<!doctype html>` i `<meta charset=utf-8>`.
   **Llegeix-ne la base de dades** amb `ArtifactData` (`list`): `idees` (idees que Pol apunta: fes-les i posa `estado`="fet"
   quan surti el Reel), `fer` (ids del banc `nicho/ideas.json` que Pol vol primer), `notes` (nota per Reel pendent: aplica-la
   i rehaz el vídeo) i `marca` (fets que el "cervell" ha de saber: passa'ls a CLAUDE.md o als docs).
   **Recerca (23-12-2026, Pol)**: pestanya «Recerca» (dades a `panel/recerca.json`, publicat com a `recerca.json`): sèries noves, problemes reals amb font
   i millores. La selecció de Pol és a `recerca/seleccio` (`s`, `p`, `d`: índexs; `fets`: problemes ja enviats a `idees`). Fes servir les sèries
   i problemes marcats per triar temes; «Fes-ne un Reel» arriba com a idea `tipus`="Problema real". Dades desxifrades mai al repo.
   **Aprovar i rebutjar des del Studio (20-12-2026)**: la pàgina canvia `estado` al data store amb el connector de Make
   de Pol (aprobado / rechazado / pendiente) i ho anota a la col·lecció `decisions` (`via`="make"). Si no va poder
   connectar, `via`="pendent": aplica-ho tu al data store (mai si té `publicado_en`) i posa `via`="aplicat". Un rebutjat
   des del Studio amb nota a `notes/<id>` = refés-lo amb la nota.
   **Revisions en directe (20-12-2026)**: des de «Pendents» Pol envia revisions (fonètica, temàtica, disseny, altres) a la
   col·lecció `revisions`; la pàgina engega la tasca «CSF – revisions des del Studio» (sense horari) i la pestanya
   «Revisions en directe» mostra els `passos`. Procediment a `docs/revisions.md`; la tasca diària processa les `nova` que trobi.
3. Revisa la cola de reels (`pendiente` + `aprobado`). Objetivo: ≥ 6 reels en cola. Cada día: 3 reels (4 si hay menos
   de 3 en cola): **1 reto de ahorro** (`docs/retos.md`), **los lunes y jueves 1 de bitcoin**
   (`docs/bitcoin.md`, prioridad 0) y los demás de otros pilares, con temas distintos entre sí (se publican 3 al día: 10:30, 13:30 y 19:30; la tarea debe dejarlos enviados a Pol temprano para que pueda aprobar antes de las 10:30). Primero adapta a Reel los carruseles de la cola que nunca se publicaron
   (guion propio, datos revisados hoy) y después temas nuevos. Lanza los workflows de render en paralelo.
4. Actualidad: busca noticias financieras de las últimas 24 h relevantes para el público (BCE, Euríbor, IPC,
   fiscalidad, grandes movimientos de mercado o de Bitcoin, cambios en productos de ahorro populares en España).
   Solo si hay algo **realmente relevante**, crea además un Reel de actualidad (`prioridad` 0) y dile a Pol que conviene ponerlo primero.
   Orden del día: lo decide Pol en «Aprovats» (29-12-2026); tú solo recomiendas, con el reto de más potencial a las 13:30. Tras crear los registros, envía a Pol la lista de la cola
   (aprobados en orden de publicación con número y tema, y pendientes) con `tools/send_msg.py`.
5. Elige temas sin repetir los publicados/pendientes recientes (mira los slugs de la cola). Varía pilares.
6. Para cada carrusel o reel: lee `docs/skills-video.md` y prepara las skills útiles (3D con Blender/Poly Haven si hay un objeto); investiga y verifica datos (WebSearch), calcula cifras con Python, escribe el spec con
   SVG propios, renderiza, **mira el mosaico** (`generator/.preview.png`) y arregla solapes o textos densos,
   escribe el caption, pasa el semáforo. Reels: sigue `docs/viralidad.md` (reglas duras, ganchos, formatos, temas) y `docs/reels.md` (plan en el spec con idea, 3 ganchos,
   estructura y re-ganchos; vista previa `--sin-voz`; tras el render, fotogramas + `escucha.txt` + `tools/gemini_revisar.py`).
7. `build_post.py`, commit y push. Espera a que la URL raw de `post.json` responda 200.
8. Crea el registro en el data store (`estado`="pendiente", `tipo`="post", `media`, caption, files o video_url,
   prioridad, fecha=ahora).
9. `send_review.py` con un título corto y en el mensaje: pilar, semáforo y fuentes principales. Al final del mensaje,
   `Shorts:` + un título de ≤ 90 caracteres con la palabra clave al principio + 3 hashtags + #shorts (Pol lo sube a mano).
   **TikTok es automático desde el 13-12-2026** (`docs/tiktok.md`): cuando el Reel sale en Instagram, el workflow
   `tiktok-publicar.yml` lo publica en TikTok vía Zernio. **Nunca** sube a TikTok nada de lotería, décimos, sorteos, apuestas ni juegos de azar (22-12-2026, Pol, tras una infracción; filtro `AZAR` en `tools/tiktok_publicar.py`). Si quieres un texto propio para TikTok, escríbelo en
   `posts/<slug>/tiktok.txt` (palabra clave al principio, ≤ 6 hashtags, aviso legal).
10. Termina con un resumen breve: qué se ha generado, estado de la cola y cualquier problema.

Slugs: `csf-NN_tema-corto` (≤ 55 caracteres, minúsculas, sin acentos). NN = siguiente número libre.
Commits: termina el mensaje con las líneas de atribución que indique la sesión.
