# YouTube de Capital Sin Filtros (29-12-2026, petición de Pol) · ACTIVO desde el 2-1-2027

Objetivo: probar YouTube como segundo sitio y como vía de ingresos. Solo sale lo que Pol aprueba (`youtube/cola.json`); se apaga en `youtube/config.json`.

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

## 7. Hacia dónde ir con los vídeos largos: tres referencias de Pol y tres pruebas (2-1-2027)
Pol envió 15 vídeos de tres canales («agafen una temàtica interessant i d'actualitat, en fan recerca i ho transformen en una història que enganxa»). Vistos enteros con Gemini y con sus fotogramas públicos. Las visitas no se han podido leer (sin crédito en ScrapeCreators).

| | Paper Billions (inglés) | Casual Finance (inglés) | Los Ecomonos (castellano) |
|---|---|---|---|
| Duración | 14-40 min | 15-30 min | 8-12 min |
| Apertura | Presenta un protagonista y su problema enorme en 10 s | Un dato o gráfico del momento que no encaja | Una escena cotidiana de la pareja protagonista que se tuerce |
| Cuerpo | Vida del protagonista, con giros; cada concepto es un objeto o un personaje | La pregunta se desmonta con documentos y fuentes en pantalla | Capítulos con título; el mismo reparto en cada vídeo; una metáfora fija |
| Dibujo | Escenas completas a color, decorado en cada frase | Monigotes sobre blanco, recortes y gráficos | Animales a color con decorado |
| Ritmo | ~3 s por imagen, ~150 palabras/min | ~4-5 s, ~150-160 | ~3-4 s, ~140-150 |
| Cierre | Devuelve la pregunta del principio | Quién paga la factura | Moraleja y siguiente vídeo |

**Qué se aplica** (ideas, nunca sus personajes, guiones ni dibujos): 1) un protagonista con un problema antes de explicar nada; 2) tema actual contado como historia, no como lección; 3) una escena dibujada por frase, 3-5 s; 4) el concepto difícil convertido en objeto; 5) fuente a la vista cuando se dice el dato; 6) reparto fijo que la gente reconozca; 7) la pregunta del principio vuelve al final; 8) un chiste cada 15-20 s en los vídeos de humor.
**Qué no se copia**: patrocinios de trading con apalancamiento ×1000, titulares de pánico («colapso total», «no compres»), cifras inventadas dentro de la broma, ni logos.

**Pruebas** (`generator/proves_historia.py`, un minuto cada una; motor `generator/personaje/historia.js` + `historias/<nombre>.js`, reparto y decorados propios):
- **A · `yt-prova-a`, historia con personajes**: Terra, la empresa que valía más que el BBVA y perdía dinero. Salida a bolsa a 11,81 € (17-11-1999), 37 € el primer día, máximo de 157,65 € (14-2-2000, dentro de la sesión) y OPA de Telefónica a 5,25 € (28-5-2003). Fuentes: Público, Wikipedia, Rankia y Ara.
- **B · `yt-prova-b`, libreta con la cuenta y la fuente**: la entrada de un piso de 200.000 € se aleja 7.140 € en un año. INE, IPV del 3.er trimestre de 2026: +11,9 %.
- **C · `yt-prova-c`, humor con Hucho**, un cerdito hucha: el aeropuerto de Ciudad Real. Única oferta de 10.000 € (julio de 2015), subasta anulada y venta por 56,2 M€ (escrituras en 2018). Coste: entre 450 y 1.100 M€ según la fuente. Fuentes: Público, Bloomberg, Al Jazeera, Lanza Digital y Aerotendencias.

Falta que Pol elija estilo y temas. Hasta entonces no se hacen más largos nuevos.

## 8. Canales pequeños de finanzas que se disparan (2-1-2027, petición de Pol)
Herramienta: `virales.yml`, modo `finanzas` (`tools/virales.py`): 3.362 vídeos largos, 700 canales con sus suscriptores. Miramos los 80 de finanzas con menos de 60.000 suscriptores; 30 vídeos, vistos con Gemini. Cuidado: solo vemos a los que han funcionado.

**¿Largos o Shorts?** De 35 canales pequeños con un largo disparado (≥ 50.000 visualizaciones y ≥ 3 veces su mediana), **20 no tienen ni un Short** y 26 tienen menos de 10. De los 18 que hacen las dos cosas con regularidad, en 13 el largo normal se ve más que el Short normal. Los Shorts no son lo que hace crecer a estos canales.
**¿Los Shorts son trozos de un vídeo largo?** Hay de los dos. De 15 Shorts destacados, Gemini ve 10 **recortes** (mediana de unas 35.000 visualizaciones; el mejor, 610.000, de un canal con 48.400 suscriptores) y 5 **hechos a propósito** (mediana de 414.000): ahorrar 10.000 € en un año con una hucha y sin voz (1,4 M con 2.620 suscriptores), ahorrar en pareja en 12 meses (1,2 M con 2.970), abrir una botella llena de monedas (414.000 con 8.530). Los recortes sirven a quien ya tiene largos y cara conocida; son pocos casos y elegidos por haber funcionado.
**Duración** de los largos disparados: mediana 22 minutos; los españoles que más se parecen a lo que podemos hacer, de 18 a 22.

| Canal | Suscriptores | Vídeo | Visualizaciones | Qué hace bien |
|---|---|---|---|---|
| Don Dinero (España, dibujo) | 4.130 | Renting o comprar coche en España | 317.000 | Dos personajes con nombre compran lo mismo el mismo día; 10 años de cuentas; sorpresa al final |
| Don Dinero | 4.130 | ¿Eres más rico que la mayoría de españoles? | 170.000 | Tres puertas, «¿tú cuál eres?», datos del Banco de España |
| Vivir Distinto (España, dibujo) | 598 | Compras un velero de 6.500 € para dejar de pagar alquiler | 144.000 | En segunda persona, una cuenta atrás de costes que se complica |
| Dinero Dibujado (Paraguay) | 2.440 | Un caso bancario del momento, con dibujos | 190.000 | Actualidad local explicada en 8 minutos |
| Dinero Desarmado (dibujo) | 6.100 | Cómo funciona de verdad el lavado de dinero | 3,2 M | Empieza con un problema absurdo: un millón en efectivo que no puedes justificar |
| POV: Tu dinero | 1.790 | El arte japonés de ahorrar con un sueldo normal | 73.000 | Un día en la vida de un personaje |

**Temas que se repiten en varios canales a la vez** (mejor señal que un solo éxito): blanqueo de dinero (3 canales), casa o bolsa (2), coche: renting, nuevo o usado (2), psicología del dinero (3), historias en segunda persona (4).
**Qué aplicamos**: largos de 15-20 minutos; título «X o Y en España: las cuentas reales»; dos personajes con nombre; una imagen nueva cada 3-5 segundos; una duda que se resuelve al final; Shorts hechos a propósito, no recortes.
**Lista propuesta** (falta que Pol elija estilo): 1) ¿Renting, a plazos o al contado? El mismo coche, 10 años; 2) ¿Eres clase media? Lo que tiene de verdad un hogar español; 3) Vivir en una furgoneta para no pagar alquiler: un año de cuentas; 4) Cómo se blanquea dinero en España y cómo los pillan; 5) Terra, la historia entera (prueba A).
- **Dos Shorts al día (2-1-2027, Pol)**: hacia las 13:00 y las 18:00 (`al_dia`: 2 en `youtube/config.json`; repescas a las 14:47 y 20:47 por si uno falla). Gasta 14 aprobados por semana: avisa a Pol cuando queden menos de 6.
