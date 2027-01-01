# YouTube de Capital Sin Filtros (29-12-2026, petición de Pol) · ACTIVO desde el 2-1-2027

Objetivo: probar YouTube como segundo sitio y como vía de ingresos. Nada sale hasta que Pol cree el canal y lo apruebe (`youtube/config.json` → `"activo": false`).

## 1. Requisitos para ganar dinero (páginas oficiales de YouTube, consultadas el 29-12-2026)
| | Hasta el 31-1-2027 | Desde el 1-2-2027 (canales nuevos) |
|---|---|---|
| Anuncios | 1.000 suscriptores + 4.000 h en 12 meses, o 10 M de Shorts en 90 días | 1.000 suscriptores + **8.000 h** en 12 meses, o **20 M** de Shorts en 90 días |
| Apoyo de los seguidores y tienda | 500 suscriptores + 3.000 h o 3 M de Shorts, y 3 vídeos en 90 días | igual (España está en la lista) |

- Las visualizaciones del feed de Shorts no cuentan como horas: con Shorts solos no se llega. Los anuncios se plantean con vídeos largos.
- 8.000 h son 120.000 visualizaciones si se ven 4 minutos de media.
- Fuentes: support.google.com/youtube/answer/72851, /12843009 y /13429240.

## 2. Reglas del canal que manda la política de YouTube
- **«Contenido no auténtico»**: no monetizan los canales con vídeos de plantilla que casi no cambian ni los que usan un personaje de IA que **se presenta como un experto humano** y da consejos de finanzas (answer/1311392). Por eso:
  1. La descripción del canal dice que el chico es un **personaje animado** y la voz, **sintética**, y que detrás hay una persona que elige y revisa los temas.
  2. En YouTube, **nada en primera persona** («he hecho los números»): la prueba E9 no se aplica aquí. Ni consejos personalizados.
  3. Cada vídeo aporta algo propio: una cuenta nueva, un caso, una comparación. Nunca el mismo guion con otra cifra.
- Contenido alterado: la animación no exige aviso; las páginas oficiales no son del todo claras con una voz sintética realista, así que se marca (`containsSyntheticMedia`). YouTube dice que marcarlo no baja el alcance.
- Azar y lotería, tampoco aquí.

## 3. Shorts
- Los enlaces de la descripción y los comentarios de un Short **no se pueden pulsar**, y no existe la respuesta por privado. Nunca «Comenta PALABRA»: el cierre es una pregunta o «guárdatelo», y el regalo va en el enlace del perfil del canal.
- Versiones `yt-*` con otro cierre; `tools/youtube_publicar.py` no publica un vídeo cuya voz diga «Comenta».

## 4. Vídeo largo (formato horizontal)
- Spec con `"personaje": {"llarg": {"capitols": [["Título", índice de escena], …]}}`: `generator/personaje/llarg.js` lo dibuja en 1920×1080 con la escena a la derecha y, a la izquierda, capítulo, tarjeta de datos e **índice con todas las partes a la vista**. Misma voz y mismo workflow (`render-reel.yml`).
- Piloto: `generator/llargs.py` → `yt-llarg-01` («Cómo ahorrar en 2027 según tu sueldo»). Las cuentas se comprueban en el propio script.
- Descripción con capítulos (0:00 …), las plantillas y el aviso legal. Los enlaces se pueden pulsar cuando el canal tiene las funciones avanzadas activadas.

## 5. Cómo se publica
1. Pol crea el canal y lo verifica con el teléfono (miniaturas propias y vídeos de más de 15 minutos).
2. **A mano al principio** (gratis): vídeo, título, descripción y miniatura listos en `posts/<slug>/youtube.json`.
3. **Automático: API oficial de Google (elegida por Pol el 1-1-2027, gratis)**. `tools/youtube_publicar.py` + `youtube-publicar.yml` (modos `probar`, `permiso`, `oculto`, `publicar`). Desde el 2-11-2026 los vídeos de proyectos sin verificar ya no quedan en privado (historial de la YouTube Data API, leído a través del buscador; se confirma con la prueba en oculto). Unas 100 subidas al día.
   - Secretos de GitHub: `YT_CLIENT_ID`, `YT_CLIENT_SECRET`, `YT_REFRESH_TOKEN`. Los pone Pol; nunca en el chat ni en el repo.
   - Para pasar a «In production», Google pide página principal (la web de plantillas) y política de privacidad (`docs/privacidad.html`, apartado YouTube). El proyecto está en la cuenta nueva del canal, no en la personal de Pol.
   - Google Cloud: proyecto propio → YouTube Data API v3 → app externa **«In production»** (en «Testing» el permiso caduca a los 7 días) → cliente «Web application» con la URI `https://developers.google.com/oauthplayground` → OAuth Playground con credenciales propias y solo `https://www.googleapis.com/auth/youtube.upload`, eligiendo el canal Capital Sin Filtros.
   - **Probado el 2-1-2027**: claves aceptadas y clip subido en oculto al canal correcto, sin quedar en privado. **Activado el mismo día** con el visto bueno de Pol: 13 Shorts en `youtube/cola.json`, uno al día hacia las 18:00 (`cron` 16:47 UTC y repesca a las 19:47). Para añadir vídeos a la cola hace falta su aprobación.
   - Orden para reactivarlo si cambian las claves: `permiso` → `oculto` → Pol mira el vídeo en YouTube Studio → Pol da el visto bueno → `"activo": true`, `cron` en el workflow y cola.
   - Los vídeos largos, a mano (miniatura). Zernio queda como alternativa (6 $ al mes por una cuenta más).
4. Orden: `youtube/cola.json`, solo con vídeos aprobados por Pol.

## 6. Estado (31-12-2026)
- **Canal creado el 1-1-2027**: youtube.com/channel/UCRbsBEmr2f03Or5bigagQ5w. Primeros vídeos, a mano: yt-llarg-01 y curt-08. Materiales: pasos, textos, banner y orden de salida en `youtube/canal/LLEGEIX-ME.md`.
- Segundo largo: `yt-llarg-02`, ¿alquilar o comprar? (`generator/llargs2.py`, con la simulación dentro). Es el tema que más se dispara en canales pequeños de vídeo largo (docs/nicho.md, segunda vuelta).
- Siguientes temas largos por demanda: cambios de 2027 que afectan a tu casa (BOE), reset de enero paso a paso. «Finanzas en pareja» y «qué hago con mi nómina» casi no se buscan en vídeo largo.
