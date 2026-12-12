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
