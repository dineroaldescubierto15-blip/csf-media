# Seguridad de las skills (NVIDIA SkillSpector)

Desde el 25-11-2026 (decisión de Pol) toda skill nueva se escanea **antes** de instalarla.

## Herramientas
- **SkillSpector** (NVIDIA, Apache 2.0, `NVIDIA/skillspector`, fijado a `0205488`): escáner estático de skills
  (71 patrones: inyección de prompt, exfiltración, escalada de privilegios, cadena de suministro, YARA...).
- **Skill `skill-inspector`** (`.claude/skills/skill-inspector`, del mismo repo): procedimiento para revisar una skill
  combinando el informe de SkillSpector con una revisión semántica (intención, permisos, comportamiento oculto).
- `tools/scan_skills.py <carpeta>`: lanza SkillSpector (`--no-llm`) sobre una skill o todas y resume.
  Ignora AE1 (referencia que el parser no leyó entera) y PE3 (el texto menciona una API key o un `.env`), que en
  skills de documentación son falsos positivos, y las huellas ya revisadas de `tools/skills_revisadas.json`.
  Sale con error si queda algo grave sin revisar.
- Workflow `.github/workflows/scan-skills.yml`: se ejecuta solo al cambiar `.claude/skills/**` (y a mano);
  deja el informe como artefacto `informe-skillspector`.

## Cómo instalar una skill nueva
1. Descárgala a una carpeta temporal (nunca directamente a `.claude/skills`).
2. `pip install "git+https://github.com/NVIDIA/skillspector.git@0205488a8257869cac3054397ddd5a5d29180aab"` en un venv
   y `python3 tools/scan_skills.py <carpeta>`.
3. Lee los hallazgos graves uno a uno (`skillspector scan <carpeta> --no-llm`). Un "SAFE" no es garantía (Checkmarx
   mostró skills maliciosas con "SAFE") y un "DO_NOT_INSTALL" puede ser un falso positivo: decide leyendo el código.
4. Solo entonces cópiala a `.claude/skills/`, añádela a `skills-lock.json` (repo, commit, hash) y, si tenía
   hallazgos revisados, sus huellas a `tools/skills_revisadas.json`.

## Revisión del 25-11-2026 (37 skills)
- Sin hallazgos graves reales. Los "CRITICAL/DO_NOT_INSTALL" de hyperframes, media-use, real-sfx, remotion-* y
  slideshow venían de AE1/PE3 (documentación que habla de tokens de Mapbox, HeyGen, AWS...) y de 12 hallazgos
  revisados a mano: comentarios HTML en plantillas de subtítulos (P2), código de tests que simula llamadas DELETE
  (TM1), una lectura de archivo propio en `critique.py` (TT1), frases de documentación (AR2, P6).
- `media-use` puede leer claves de HeyGen/ElevenLabs/Gemini de un `.env` si existen: aquí no hay ninguno y no se usa.
- **Agent Reach** (`Panniantong/Agent-Reach`, `8d9ecc1`): instalada **solo la skill** (`SKILL.md` + referencias,
  SkillSpector: SAFE, 0). El CLI completo (`pip install agent-reach`) da CRITICAL porque reutiliza sesiones y cookies
  del navegador para entrar en redes con tu cuenta (PE3/SSRF/TT3 en `runtime/browser.py`): **no se instala** el CLI
  con cuentas ni cookies. Si algún día hace falta, solo canales públicos sin login y en un entorno sin datos personales.
  Además, este entorno no tiene salida a YouTube/Instagram/TikTok/Reddit: la investigación se hace con la búsqueda web.

## Revisión del 07-12-2026 (skills de 3D, pedidas por Pol)
- **EL4CTEO/blender-skills** (`9e2c3aa`, MIT): 11 skills `blender-*`. SkillSpector: SAFE salvo `blender-core`
  (CAUTION 36, sin graves): `scripts/run_in_blender.py` usa `subprocess` para lanzar Blender y `wslpath` (esperado).
- **mcp-for-blender**: no se instala el servidor ni el addon en la nube (no hay Blender abierto ni socket); solo una skill
  propia con sus guías (`guides/`, GPL-3.0, commit `69efd71`). SkillSpector: SAFE. El paquete tiene telemetría anónima:
  si Pol lo instala en su ordenador, puede desactivarla en las preferencias del addon.
- **polyhaven**: skill propia + `tools/polyhaven.py` (API pública). SkillSpector: SAFE.
- Descartadas por licencia: kevinbadi/blender-skills y MaksPyn/polyhaven-skill (sin licencia: no se pueden copiar a un repo público).

## Revisión del 10-12-2026 (logos, pedido por Pol)
- **kaankiziltug/logo-design-skill** (`9e92d67`, MIT, ~6.400 estrellas): skill `logo-design` (brief → 8-12 ideas → 3
  conceptos en SVG → pruebas a 16 px, a una tinta y en negativo → kit). Scripts solo con la biblioteca estándar de
  Python; `subprocess` únicamente para renderizar (rsvg/Inkscape/Chromium). SkillSpector: DO_NOT_INSTALL por 2 AR2 y
  1 PE3, revisados a mano y falsos positivos (frases "Never judge a logo…" y el flag de Chrome
  `--password-store=basic`). No se copian los 1.432 SVG de logos de marcas (de terceros) al repo público.
- **anthropics/skills · canvas-design** (`c82f95b`, oficial): piezas visuales estáticas (pósters, gráficos) con
  filosofía de diseño. SkillSpector: CAUTION 0, sin hallazgos graves.
- Descartadas: shadowtor/BrandDesign (1 estrella; llama a APIs externas y descarga mockups en cada uso),
  seb1n/awesome-ai-agent-skills · logo-design (161 instalaciones, solo guía).

## Revisión del 12-12-2026 (datos del nicho, pedido por Pol)
- **scrapecreators/agent-skills · scrapecreators-api** (`0b31b63`): solo `SKILL.md` (documentación de una API REST de
  lectura: perfiles, Reels, vídeos de TikTok, búsquedas por palabra clave/hashtag, transcripciones). SkillSpector:
  SAFE (7), sin hallazgos graves. No usa cookies ni cuentas de nadie: una clave de API (`SCRAPECREATORS_API_KEY`,
  secreto de GitHub, nunca en el repo; 1 crédito por llamada). La usa `tools/nicho.py` (workflow `nicho.yml`).
- Descartadas: StableSocial/AgentCash social-scraping (pide escribir secretos en la respuesta), Social Media Scraper
  de ClawHub (pide credenciales de cuentas sociales y proxies), TikSpyder (solo TikTok, conda y SerpAPI).
- Sin skill nueva: la API oficial de Instagram (business_discovery y hashtags) con el token de la cuenta y yt-dlp
  para TikTok (páginas públicas sin sesión).
- 12-12-2026: relevo de ScrapeCreators con **Apify** por su API REST directamente desde `tools/nicho.py` (sin instalar
  ninguna skill ni paquete; secreto `APIFY_TOKEN`, solo lectura, sin cookies ni cuentas). Descartadas las skills de
  ClawHub basadas en yt-dlp ("tiktok-crawling" y similares): piden cookies del navegador y alguna envía datos a un
  servidor externo; además yt-dlp no tiene búsqueda en TikTok.

## Revisión del 13-12-2026 (vídeo de referencia de Pol: "5 herramientas para hacer vídeos con Claude")
- **iart-ai/motion-skills** (`eaa7341`, ~3.000 estrellas): 6 de sus 10 skills, solo guías y scripts locales de
  revisión (ffprobe, hojas de contacto, Playwright): `animation-principles`, `motion-art-direction`,
  `explainer-video`, `animated-infographic`, `chart-animation`, `javascript-animation`. SkillSpector: SAFE (3),
  CAUTION (2) y DO_NOT_INSTALL (javascript-animation) solo por AE1 (referencias que el parser no lee enteras):
  falsos positivos. No instaladas: remotion-video (ya tenemos las oficiales), talking-head-b-roll (sin cara),
  lower-thirds y repo-launch-video (no encajan).
- **pbakaus/impeccable** (`6a5c946`, ~126.000 estrellas): vocabulario de diseño (critique, polish, typeset,
  colorize, animate…). SkillSpector: DO_NOT_INSTALL por AR2/MP3/AS1/TM1, revisados a mano: frases de diseño
  ("never judge", "new identity" = identidad de marca, "clear state") y la doc de su comando `hooks`. Riesgo real:
  `scripts/` descarga un binario de GitHub Releases y puede tocar `~/.claude/settings.json`. **Instalada sin
  `scripts/`**, solo `SKILL.md` + `reference/` (ver `.claude/skills/impeccable/NOTA_CSF.md`).
- Ya instaladas: `gsap-*` (greensock/gsap-skills, la n.º 2 del vídeo).
- Descartadas: **claude-mem** (memoria permanente con un servicio en segundo plano y hooks que guardan toda la
  sesión; nuestras sesiones son efímeras en la nube y la memoria ya vive en CLAUDE.md y docs/) y **revisión con
  Gemini** de momento (necesita una clave de API de Google; nuestra revisión usa fotogramas + earshot + whisper).
- 13-12-2026: la n.º 1 del vídeo (Gemini que "ve" el vídeo) se hace sin skill: `tools/gemini_revisar.py` llama a la
  API de Gemini directamente (solo `requests`). La clave es un secreto de red del entorno (cabecera x-goog-api-key),
  nunca en el repo ni en variables; solo se envía el Reel ya renderizado, que es público.
- 15-12-2026: **sculta** (wrong-nebula/sculta, commit bdf85539, GPL-3.0): `tools/scan_skills.py` 10/10 SAFE. Solo se
  instala el SKILL.md; el ejecutable llega por npm con la versión fijada (`sculta-3d@0.4.7`) en `render-3d.yml`.
  Corre en local sin red ni claves; solo escribe el .glb en una carpeta temporal.
- 15-12-2026: **bonedry** (wrong-nebula/bonedry, commit d9e34746, MIT): `tools/scan_skills.py` 15 SAFE. Solo el SKILL.md
  en el repo; el binario se compila desde el commit fijado en `render-3d.yml`. Sin red ni claves al ejecutarse.

## 29-12-2026: `postzen-dev/instagram-agent-skill` (vídeo que envió Pol): NO instalada
14 skills de Instagram (guiones, viral, caption, carrusel, perfil, plan, comentarios, mensajes, publicar…) que necesitan conectar la cuenta a PostZen, un servicio externo de pago con versión gratuita limitada. No se pudo leer el código (acceso al repositorio denegado en la sesión), así que no está revisada. Casi todo ya lo hacemos con nuestras estadísticas y con la API oficial.
Se han hecho propias las dos ideas que faltaban: vista previa del caption antes de «… más» y filtro de texto de robot (`tools/caption_check.py`). Nunca dos robots contestando los mismos comentarios.
