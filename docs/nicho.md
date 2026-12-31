# Datos del nicho y panel "Radar del nínxol CSF"

Pedido por Pol el 12-12-2026: analizar los vídeos que mejor funcionan en el nicho (finanzas en español, Instagram y
TikTok) para aplicar lo que se repite a @capital.sin.filtros.

- Recogida: workflow `nicho.yml` (cada lunes 05:10 UTC y a mano) → `tools/nicho.py` → `stats/nicho.*.enc` (CIFRADO,
  como las estadísticas). Cuentas, hashtags y búsquedas en `nicho/cuentas.json`. Solo lectura: nunca comenta, da like
  ni sigue.
  - Instagram: API oficial (business_discovery) con `IG_TOKEN`. Sin reproducciones de cuentas ajenas; la búsqueda de
    hashtags necesita la revisión de Meta "Instagram Public Content Access" (no la tenemos).
  - TikTok: yt-dlp sobre páginas públicas, sin sesión (algunas cuentas fallan: "secondary user ID").
  - ScrapeCreators (skill `scrapecreators-api`): búsqueda por palabra clave en Reels y TikTok, con reproducciones.
    Solo si existe el secreto `SCRAPECREATORS_API_KEY` en GitHub (1 crédito por llamada).
- Descifrar: `CSF_CRYPTO_NOMBRE=nicho STATS_PRIV="$(cat clave)" python3 tools/stats_crypto.py descifrar <fuera_del_repo>`.
- Panel (artifact privado de Pol, tipo Data, "Radar del nínxol CSF"): `python3 -I tools/nicho_panel.py <descifrado>
  <salida>` genera `nicho_videos.json` y `nicho_cuentas.json`; súbelos al artifact y cambia la `url` de los datasets
  `nicho_videos` / `nicho_cuentas` (con `updated`). Los Reels propios salen de `tools/panel_datos.py`
  (`propios_reels` = reels.json, `propios_historia` = historia.json).
- Multiplicador = vistas (TikTok) o interacciones (Instagram) ÷ mediana de esa cuenta: compara cuentas grandes y pequeñas.
- Conclusiones del 12-12-2026 (298 publicaciones sin la cuenta argentina @finanzasya_): las afirmaciones genéricas son
  el gancho más común y el que peor rinde (×0,86); cifra (×1,21), aviso/error (×1,33) y pregunta (×1,14) por encima;
  series/retos ×1,14 y "comenta…" ×1,10; sábado y domingo por encima (×1,16 y ×1,52); en TikTok, <15 s y 60-120 s
  superan la franja de 30-60 s. Muestras pequeñas en varios grupos: orientativo.

## Ideas, conclusiones y experimentos (12-12-2026)
- `nicho/ideas.json`: banco de ideas a partir de los vídeos que más se salen (enlace al original, gancho propuesto en
  español, formato, por qué). Estado: pendent → en cua (con slug) → publicat, o descartada.
- `nicho/conclusiones.json`: conclusiones con el grupo del panel que las sostiene y el experimento que las comprueba.
- `nicho/experimentos.json`: E1 gancho de aviso/pregunta (% visto), E2 «comenta» fuera de los retos (reproducciones),
  E3 lo mejor el fin de semana (reproducciones), E4 versión corta 12-18 s (% visto), E5 caso en tercera persona
  (% visto). Inicio 13-12-2026. `tools/experimentos.py` clasifica cada Reel por su spec (gancho, CTA, duración,
  fin de semana, `plan.experimentos`); el panel compara grupo con el cambio vs el resto desde el inicio.
- Punto de partida (51 Reels hasta el 11-12): 37 abren con cifra y 36 cierran con «Envíaselo»; ya se ve (sin
  buscarlo) que los Reels de fin de semana tienen +72 % de reproducciones medianas (12 vs 39 Reels).

## Cuando se acaben los créditos de ScrapeCreators (12-12-2026)
- `tools/nicho.py` deja de llamar a ScrapeCreators con < 2 créditos (o si responde 401/402/403) y avisa en el log
  con < 20. Entonces usa **Apify** si existe el secreto `APIFY_TOKEN` (cuenta gratuita sin tarjeta, ~5 $ de uso al mes
  que se renuevan; actores `clockworks/free-tiktok-scraper` por palabra clave e `apify/instagram-hashtag-scraper` por
  hashtag, ~0,003 $ por resultado: ~160 resultados por semana caben en el plan gratuito). Sin ninguna de las dos, solo
  se leen las cuentas seguidas.
- `tools/nicho_descubrir.py` (en el workflow, cada lunes) añade a `nicho/cuentas.json` hasta 3 cuentas nuevas por
  plataforma que destacan en las búsquedas; desde entonces se leen gratis (API oficial / yt-dlp) aunque no haya
  créditos. `descartadas` evita anuncios o cuentas ajenas al tema.
- yt-dlp no tiene búsqueda por palabra clave en TikTok y su extractor de hashtags está roto (comprobado con la
  versión 2026.12.06): no sirve como relevo.
- Prueba sin gastar: lanzar `nicho.yml` con `sin_busquedas: si`.

## Creadores en inglés (12-12-2026, petición de Pol)
- `nicho/cuentas.json` → `ingles`: 18 creadores grandes en inglés (EE. UU./R. Unido) para ideas y formatos; el panel los
  separa con el filtro de idioma. Algunos no se pueden leer (Instagram no profesional o TikTok sin datos): se quedan en
  la lista por si cambian, el log lo dice cada lunes.
- Con 1.545 publicaciones (791 en castellà, 754 en inglés): en inglés el gancho de aviso/error es el más fuerte (×1,42),
  los vídeos de < 15 s (×1,31) y el domingo (×1,41) destacan en los dos idiomas, y mercados/actualidad es el tema que
  más se sale en ambos. La "historia personal" deja de destacar con más datos (×0,83 en castellà).
- Clasificador de temas y ganchos bilingüe en `tools/nicho.py`.

## Formato (12-12-2026, primera medición: 200 vídeos del nicho y nuestros 60 últimos Reels)
- `tools/formato.py` (en `nicho.yml` cada lunes y `propios` para los nuestros): cortes, voz, texto, caras, movimiento,
  color. Cuentas sin cara confirmadas: economicsexplained, visualcap, conceptodinero, academiaplay, angiecoachdeahorro,
  austinhankwitz (las demás candidatas no tienen datos legibles).
- Dentro de cada cuenta, los vídeos que más se salen tienen +16 % de movimiento y +13 % de saturación y hacen el primer
  corte más tarde (×1,2); no cortan más a menudo. Ninguna diferencia llega al 20 % del umbral: el estilo de cada cuenta
  pesa más que el vídeo concreto.
- Frente al nicho, nuestros Reels: 30 s (nicho ~59 s), 0,09 cortes/s, movimiento 4,9 (nicho ~10-11), saturación 11
  (nicho ~75), 2,8 palabras/s (nicho ~3,1). De ahí E6 (estilo v3 de interfaz en movimiento; pendiente de que Pol lo
  apruebe) y E7 (decisión A/B en los comentarios). La velocidad de la voz no se toca (VOZ BLOQUEADA).
- Referencias de Pol: workflow `referencia.yml` + `tools/referencia.py` (hoja de fotogramas, animación a 10 fps,
  paleta y transcripción, CIFRADO en `stats/referencias.*.enc`).

## Competencia, segunda vuelta (31-12-2026, Pol: «explora més la competència»)
1.613 vídeos desde el 15-10 de 68 cuentas (Instagram y TikTok, datos del 28-12) y búsqueda nueva del 31-12: 1.919 vídeos y 260 canales de YouTube, 192 Shorts y 10 de TikTok. «Se sale» = triplica la mediana de su propia cuenta. Agregados; los datos, cifrados.
| Tema | Vídeos | Se salen |
|---|---|---|
| En pareja | 39 | 41 % |
| Retos con una regla | 111 | 33 % |
| Sueldo y trabajo | 121 | 30 % |
| Rico y pobre, mentalidad | 83 | 30 % |
| Impuestos · deuda | 147 · 108 | 23 % |
| Vivienda | 261 | 21 % |
| Inversión | 357 | 15 % |
- **Una cifra de dinero en la primera línea**: se sale el 29 %, frente al 16-20 % de las afirmaciones y las preguntas.
- **Sábado y domingo**, 20 % y 26 %; entre semana, 15-19 %. Encaja con E3.
- Pedir comentario, envío, guardado o seguir cambia poco (23-27 %). En nuestra cuenta la palabra sí ayuda (E2).
- **Lo que corre ahora en TikTok (última semana)**: las 52 semanas, sobre todo en pareja, y calendarios para colorear, en cuentas de menos de 600 seguidores con 90.000-145.000 visualizaciones y miles de envíos.
- **YouTube largo**: planes y presupuestos de 2027, listas de cambios del año nuevo, «reset» de enero y alquilar o comprar (varios canales pequeños a más de 100 veces su mediana). «Finanzas en pareja», «qué hago con mi nómina» y «cómo ahorrar 10.000 €» apenas se ven en la búsqueda.
- **Shorts**: curiosidad con una cifra (precios, cine, sueldos) y abrir una hucha después de un año.
- Límite: solo vemos lo que la búsqueda enseña, y casi todo lo que se sale es de cuentas de América Latina o en inglés.
