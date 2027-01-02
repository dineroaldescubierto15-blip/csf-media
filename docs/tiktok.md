# TikTok de Capital Sin Filtros (desde el 13-12-2026, decisión de Pol)

Mismo sistema que `mustang-media`: **Zernio** (API oficial de TikTok, plan gratuito: 2 cuentas conectadas, posts sin
límite). Cada Reel que sale en Instagram se publica solo en TikTok, en público, con su texto.

## Lo que hace Pol (una vez)
1. App de TikTok: cuenta `capitalsinfiltros` (así se llama en TikTok), cambiar a **cuenta de empresa** (Configuración y privacidad → Cuenta),
   foto y bio como en Instagram.
2. zernio.com (la misma cuenta que Mustang si solo tiene 1 cuenta conectada; si ya tiene 2, una cuenta nueva de Zernio
   con otro correo): **Connect account → TikTok** e inicia sesión con el TikTok de CSF.
3. GitHub → repo `csf-media` → Settings → Secrets and variables → Actions → **New repository secret**:
   nombre `ZERNIO_API_KEY`, valor = la API key de Zernio (Settings → API keys; la misma que usa Mustang si es la misma
   cuenta). Nunca en el repo ni en el chat.

## Lo automático
- Workflow `tiktok-publicar.yml`, a las ~14:00, ~18:00 y ~20:30 (Madrid; franjas propias de TikTok, ver abajo): `tools/tiktok_publicar.py` mira los últimos Reels de
  Instagram, los empareja con `posts/<slug>/post.json` y publica en TikTok UNO (el más antiguo) de < 72 h que no esté en
  `tiktok/publicados.json`.
- Texto: `posts/<slug>/tiktok.txt` si existe (la tarea diaria puede escribirlo); si no, sale del caption (sin la línea
  📩, hasta 6 hashtags y el aviso legal). En los retos, "comenta PALABRA en Instagram" (la respuesta automática solo
  existe en Instagram).
- Varias cuentas de TikTok en el mismo Zernio: elige la que contiene "capital" (o el secreto/variable ZERNIO_TIKTOK_ID).
- Prueba sin publicar: lanzar el workflow con `probar = si`; ver cuentas conectadas: `cuentas = si`.

## Comentarios en TikTok (14-12-2026, petición de Pol)
TikTok no deja enviar privados por API. `tools/tiktok_comentarios.py` (dentro del workflow `responder-comentarios.yml`,
cada ~9 min) contesta **en público** a los comentarios de los retos con la palabra (o a todos si el Reel tiene
`"todos": true`) y los manda a Instagram a comentar la palabra, donde la plantilla llega sola. Vía Zernio
(`/inbox/comments/{postId}`); contestados en `tiktok/comentarios.json`. Ojo: Zernio dice que algunas acciones de
comentarios en TikTok solo van con cuentas conectadas por la app "TikTok for Business"; si responder da error, reconectar.

## Horas de TikTok (14-12-2026, investigación para Pol)
Los estudios no coinciden, pero en España apuntan a la tarde-noche: Metricool (3 M de publicaciones, ~85.000 cuentas)
da las 20:00 casi todos los días (sábado 18:00); Sprout Social, de martes a jueves de 14 a 18 h; Buffer (7,1 M,
global), las noches y el mediodía. TikTok aconseja publicar hasta 2 h antes del pico de actividad de tus seguidores
(TikTok Studio → Espectadores, con ≥ 100 seguidores). Elegido: **~14:00, ~18:00 y ~20:30** (público 18-30 al salir de
clase/trabajo y por la noche), distinto de Instagram (9:30/13:30/19:30). Con ≥ 100 seguidores y 2-3 semanas de datos,
revisar con las horas de actividad de TikTok Studio. En horario de verano (UTC+2) el cron sale una hora más tarde: restar 1 a las horas UTC.

## Restricción de TikTok (22-12-2026) y regla fija
TikTok eliminó csf-125 (lotería) por sus normas de juegos de azar y restringió publicar. Pol hizo la formación de normas
el mismo día, se levantó la restricción y envió la apelación (respuesta en 7 días).
**Regla fija (22-12-2026, Pol): nunca se publica en TikTok nada de lotería, décimos, sorteos, apuestas ni juegos de azar.**
`tools/tiktok_publicar.py` los detecta por slug y caption (regex `AZAR`) y los marca como omitidos. En Instagram sí se publican.

## Medir TikTok (27-12-2026)
`tiktok-stats.yml` (diario, 03:25 UTC) lee el perfil público `@capitalsinfiltros` y guarda las cifras cifradas en `stats/tiktok.*.enc` (`CSF_CRYPTO_NOMBRE=tiktok`, archivo `nicho.json`). Si yt-dlp falla, prueba la analítica de Zernio.
Un vídeo que está en `tiktok/publicados.json` y no sale en el perfil puede estar retirado o limitado: revísalo en la app.

## Qué dicen los datos (29-12-2026, 31 vídeos propios y 1.202 del nicho en TikTok)
- **Distribución baja desde la restricción del 22-12**: la mediana por vídeo era de 787 visualizaciones del 17 al 19-12 y es de 252 desde el 23-12, incluso en los que triunfan en Instagram. Encaja con un límite de alcance, pero no está demostrado: se confirma en la app (estado de la cuenta).
- Los retos no tienen más visualizaciones que el resto, pero sí 2,5 veces más me gusta por visualización y casi todos los comentarios.
- **Nicho: «pareja» es lo que más sobresale** (19 vídeos: mediana 6 veces la normal de su cuenta; el 63 % la triplica, frente al 20 % general). El mayor es el de las 52 semanas en pareja. Muestra pequeña: es una hipótesis para probar.
- La duración casi no separa: no hace falta alargar los vídeos para TikTok.

## Por qué no va como Instagram (29-12-2026, noche; informe de Pol y `docs/virales.md`)
- La animación y la voz sintética no son el problema: en diciembre de 2026 explotan cuentas pequeñas que hacen justo eso.
- Compartidos por 1.000 visualizaciones: 31-54 en los que explotan; nuestra mediana, 0. Me gusta: 13 frente a 37 del nicho. Solo 3 de nuestros 31 vídeos eran de pareja o amigos.
- «Comenta PALABRA» no sirve en TikTok (no hay privados). El cierre allí es «envíaselo» o «guárdatelo».
- `tiktok/cola.json`: vídeos propios de TikTok aprobados por Pol; salen antes que los Reels copiados, uno por franja.

## Adaptación: 3 propios al día (30-12-2026, petición de Pol)
- **Punto de partida** (30 copias de Instagram con ≥ 40 h): mediana de unas 270 visualizaciones, 0 compartidos y 12 «me gusta» por 1.000. En los vídeos que explotan en cuentas pequeñas, los compartidos son de 30 a 75 por 1.000. Eso es lo primero que hay que mover.
- **Qué se comparte y qué se guarda en cuentas de menos de 80.000 seguidores** (medianas por 1.000 visualizaciones, 28 y 29-12): compartidos → rico o pobre 10, pareja 9, reglas 8; guardados → reglas 15, sueldo 14, retos y pareja 10; comentarios → sobres 1,4, inversión 0,9, preguntas 0,8.
- **Primera tanda** (`tiktok/cola.json`): 13 vídeos, sin repetir tema seguido. Cada uno acaba con algo distinto: «envíaselo», una pregunta de elegir o «guárdatelo».
- **Cada día**: `tools/tiktok_aprende.py <tiktok descifrado>/nicho.json --ordena`. La cifra que manda es «× lo normal» (visualizaciones ÷ mediana de los 10 anteriores), con ≥ 40 h de vida.
- **Decisiones**: un tema con ≥ 3 vídeos y ≥ 1,5× pasa a uno de cada tres; con ≥ 3 y ≤ 0,7×, se deja. Un vídeo con ≥ 5× → segunda parte en 24 h con otro problema del mismo tema. Si a los 14 días (12-1) los propios no superan en un 30 % a las copias, se cambia el formato, no solo el tema.
- **Cuidado**: con menos de 5 por grupo es una pista. Si tres seguidos se quedan por debajo de 100, puede ser la cuenta (restricción) y no el vídeo: avisa a Pol para que lo mire en la app.

## Lo que ha cambiado el 2-1-2027: no es un bloqueo, es el tema
- **23 de los 44 vídeos se quedaron entre 236 y 292 visualizaciones**, con temas y calidades muy distintas: es la primera muestra que TikTok enseña a cada vídeo. Si esa gente no lo termina, comparte o guarda, ahí se para. TikTok no publica ningún tope oficial.
- **La cuenta no está bloqueada**: `curt-05`, «El reto de las 52 semanas en pareja», pasó de 518 a más de 8.000 en un día, unas 30 veces lo normal, con 57 compartidos.
- **Es el mismo tema que dispara a otras cuentas pequeñas**: entre el 14 y el 30-12, las 52 semanas en pareja dieron 4,1 millones a una cuenta de 53.000 seguidores, 268.000 a dos de 3.000-4.600, 144.000 a una de 503 y 95.000 a una de 234. También «tú contra tu amigo y el que falle paga» (687.000 y 58.000 compartidos).
- **Error nuestro**: al poner los vídeos propios delante, los éxitos de Instagram (csf-167, csf-208) pasaron de 72 h y nunca salieron en TikTok. Arreglado: entran en su versión sin «Comenta» (`yt-ultima-cifra`, `yt-doce-retos`, `yt-domingos`).
- **Qué se hace**: mitad de los nuevos, retos en pareja o con amigos (curt-17 a 20); la otra mitad, éxitos de Instagram; los temas que se quedan en 250 (reglas, suscripciones, precios), fuera salvo idea muy buena.
- **Vigilar**: `curt-10` («100 sobres») llevaba 880 visualizaciones en 11 h y ya no está en el perfil. Zernio dice que se publicó. Puede haberlo retirado TikTok: Pol lo mira en la app (TikTok Studio → estado de la cuenta). Mientras tanto, nada de «sobres» con número al azar.
- **Etiqueta de IA (2-1-2027, aprobada por Pol)**: los vídeos nuevos salen con `video_made_with_ai` en `tiktokSettings`, porque TikTok pide etiquetar el audio realista hecho con IA. Los antiguos se quedan como estaban. El 12-1, compara visualizaciones de antes y después (orientativo: los temas también han cambiado).
