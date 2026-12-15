# Kit de skills para cada Reel (desde el 07-12-2026, decisión de Pol)

Pol: "Antes de hacer cualquier vídeo, explora todas las skills, mira cuáles sirven para cada cosa y tenlas a punto
para usarlas cada vez." Este documento es ese inventario. **Léelo antes de escribir el spec de cada Reel** y anota en
el `plan` del spec (campo `"skills"`) cuáles has usado y para qué.

## 1. Las tres del clip de referencia (instaladas el 07-12-2026)
| Skill | Para qué ("le da...") | Cómo se usa aquí |
|---|---|---|
| `mcp-for-blender` | **manos**: Claude construye, mira y corrige una escena de Blender | En la nube, scripts bpy por Reel (`generator/escenas3d/<slug>.py` + `generator/blender3d.py`), vista previa local con `pip install bpy==5.3.0` y render en `render-3d.yml`. En vivo, en el ordenador de Pol (`uvx mcp-for-blender setup`) |
| `blender-*` (11, EL4CTEO/blender-skills) | **oficio**: dónde va la luz, a qué hora del día, materiales de verdad | `blender-core` primero; `blender-lighting-lookdev` (key/fill/rim, 85 mm, f/1,4-4), `blender-time-of-day` (temperatura de color y ambiente), `blender-pbr-materials`, `blender-rendering` (Cycles, AgX, OIDN), `blender-animation` (claves con easing), `blender-geometry-nodes` (repetir/instanciar: monedas, billetes, sobres), `blender-stylized-npr` (look dibujado si encaja), `blender-asset-qa` (revisar mallas), `blender-scene-setup`, `blender-workflow-recipes` |
| `polyhaven` | **entornos · texturas · modelos** CC0 (~2.400) | `tools/polyhaven.py`; en el spec `"escenas3d": {"polyhaven": {...}}`; se bajan en Actions |

Flujo 3D: guion → decidir 1-3 **tomas 3D** que aporten (el objeto del que se habla: sobres, monedas, una hucha, un
piso en miniatura, un móvil con la app del banco, un gráfico 3D...) → script de la escena → fotogramas de prueba en
local (360×640, 8-12 muestras) y **mirarlos** → `render-3d.yml` (≈15-25 min en paralelo) → spec del Reel con
`<div data-video='{"src":"3d/<toma>.mp4","dim":0.3}'></div>` de fondo y el texto encima → `render-reel.yml`.
Las tomas 3D van detrás del texto (oscurecidas con `dim`), no en lugar del dato: el dato sigue siendo grande y legible.
Para reutilizar una toma de otro Reel, **cópiala** a `posts/<slug>/3d/` y usa `"src": "3d/<toma>.mp4"`: una ruta con
`../otro-slug/...` no sale en el render de Actions (fondo negro; pasó en csf-81, 09-12-2026).

## 1b. Motion Skills e Impeccable (instaladas el 13-12-2026, vídeo de referencia de Pol)
Solo guías: no cambian el generador ni el estilo v3-A; ayudan a decidir y a revisar. Usa la que toque (grep, no leas todo):
- `animation-principles`: easing, anticipación, follow-through, stagger. Si una entrada se ve "de robot", mira aquí qué curva usar.
- `motion-art-direction`: lenguaje de movimiento coherente para todo el Reel (una sola familia de entradas y salidas).
- `explainer-video`: estructura de explicativos de 20-60 s (beat por idea), útil al escribir `plan.guion_analisis`.
- `animated-infographic` y `chart-animation`: cómo revelar cifras y gráficos (barras, porcentajes, comparativas) con ritmo.
- `javascript-animation`: dibujos hechos en código (SVG/canvas) cuando no hay asset.
- `impeccable` (sin scripts; `.claude/skills/impeccable/NOTA_CSF.md`): `reference/critique.md` y `polish.md` para revisar
  los fotogramas de la vista previa; `typeset.md`, `colorize.md`, `layout.md` y `quieter.md` para afinar tarjetas v3-A.
Sus scripts de Remotion/Playwright no se usan: el render sigue siendo `reel.py` + `render-reel.yml`.

## 1c. Sculta: modelar objetos 3D por código (instalada el 15-12-2026, petición de Pol)
`sculta` (skill en `.claude/skills/sculta`, CLI `sculta-3d@0.4.7`): construye objetos 3D limpios en pocas líneas
(monedas, hucha, calendario, sobres, billetes, engranajes, texto 3D, `loft`, `revolve`, booleanas). **Solo modela**: en
`generator/escenas3d/<slug>.py` usa `B.sculta('''…''', "nombre")`, que importa las piezas con su material en Blender;
la luz, los materiales finos y el render siguen en `blender3d.py` + Poly Haven. Su PNG propio es un boceto: no va al
Reel. Pol (15-12-2026): "els objectes queden molt millor, podríem utilitzar-ne més als vídeos" → cuando el tema tenga
un objeto, una toma 3D (modelada con Sculta) dentro de una tarjeta v3-A, con movimiento suave y sin giros.
Ojo con la sintaxis: no hay comprensiones anidadas (`for … for …`); usa `at=[(x,y,z), …]` para varias copias.

## 1d. BoneDry: personajes con esqueleto y animación (instalada el 15-12-2026, petición de Pol)
`bonedry` (skill en `.claude/skills/bonedry`; el workflow `render-3d.yml` la compila): anima personajes 3D (andar,
saludar, señalar…) y 2D desde un SVG (sprites, `.anim.svg`, más cercano al estilo plano v3-A). Pol quiere probar una
**mascota propia** para que se reconozca el perfil. Flujo: Sculta modela → BoneDry anima → Blender renderiza. Ver
`.claude/skills/bonedry/NOTA_CSF.md`. Antes de usarla en un Reel, Pol aprueba el diseño del personaje.

## 2. Las que ya teníamos (qué aporta cada una)
| Fase | Skill | Úsala para |
|---|---|---|
| Idea | `agent-reach` (solo lectura) | Leer vídeos/hilos de referencia cuando haya salida a esas webs (ahora casi nunca) |
| Idea | `reverse-any-video` | Si Pol manda un Reel de referencia: reconstruir su estructura escena a escena (ritmo, tipos de plano, rótulos) |
| Diseño | `hyperframes-registry` | ~450 bloques (tipografía cinética, transiciones shader, contadores, subtítulos). Busca ahí antes de inventar un efecto y pórtalo a `TL(i)` |
| Diseño | `gsap-core`, `gsap-timeline`, `gsap-plugins`, `gsap-utils`, `gsap-performance` | Animación a medida dentro de una escena (`TL(i)`, SplitText, DrawSVG, MorphSVG, CustomEase) |
| Diseño | `dataviz` | Gráficos con datos reales (`data-chart` o SVG propio): forma, color, lectura en móvil |
| Diseño | `hyperframes`, `hyperframes-cli`, `media-use` | Piezas especiales renderizadas aparte (mapas, 3D web, recortes, gradación de color) |
| Diseño | `remotion-*` | Alternativa en React para una pieza concreta (mapas `remotion-maps`, subtítulos) |
| Sonido | `earshot` | Generar efectos que falten y **escuchar** el resultado (`escucha.txt`) |
| Sonido | `real-sfx`, `real-sound` | Sonidos grabados reales cuando los sintéticos se quedan cortos |
| Revisión | `skill-inspector` + `tools/scan_skills.py` | Antes de instalar cualquier skill nueva (`docs/seguridad-skills.md`) |
| Fuera de uso | `style-sampling` (plantillas de pago de HeyGen), `figma`, `slideshow`, `remotion-saas`, `remotion-license`, `gsap-react/frameworks/scrolltrigger` | No aplican a un Reel renderizado por fotogramas |

## 3. Recursos de estilo nuevos en `reel_fx.py` (inspirados en el clip)
- `data-video`: vídeo de fondo determinista (tomas 3D u otro clip). Opciones: `dim`, `zoom`, `desde`, `velocidad`, `loop`.
- `.tag` (chip monoespaciado, como "abre tu Blender" del clip) con texto que se escribe (`data-a="type"`); `.tag.g` dorado.
- `.condensed` (titular en mayúsculas, peso 900, muy apretado).
- `.seg` (barra de progreso por partes "1/3"), para series o listas.

## 4. Checklist por Reel (además de `docs/viralidad.md`)
0. ¿`tools/arco.py` da "Arco OK" (empieza a 70, 90 entre 3-10 s, picos apilados, bucle abierto)?
1. ¿Hay al menos una toma 3D o una pieza visual "de verdad" (no solo texto sobre fondo)?
2. ¿Cada escena cambia de tipo de plano (3D → texto/gráfico → 3D…)?
3. ¿Los rótulos son cortos (chips) y el dato es enorme?
4. ¿Se ha mirado cada toma 3D en fotogramas antes del render final?
5. ¿Está en el `plan` del spec el campo `"skills"`?

## 5. Escena 3D reutilizable: torres de monedas (desde el 07-12-2026)
`generator/escenas3d/comun_torres.py`: gráfico de barras en 3D con torres de monedas (cobre; la cifra clave en oro),
sin escribir un script por Reel. En el spec: `"escenas3d": {"script": "generator/escenas3d/comun_torres.py",
"tomas": {"torres": 150}, "torres": {"valores": [...], "etiquetas": [...], "oro": [i], "orden": "crecen"|"juntas"}, ...}`.
Tomas: `torres` (crecen con travelling) y `caida` (moneda de oro que cae, para ganchos). Sirve para cualquier
comparación A vs B, partidas de un gasto o evolución por años. Para objetos concretos (sobres, una hucha...) se hace una
escena propia (`csf-75`, `csf-76`).
Revisión automática de textos que se salen de pantalla: renderiza `--sin-voz` y mira cada escena; las cifras de más de
6 caracteres no deben pasar de ~200 px.

## 6. VARIEDAD VISUAL (decisión de Pol, 08-12-2026): no repetir el mismo visual
Cada Reel usa una **familia visual** distinta de los anteriores; la misma familia, como mucho **1 vez cada 7-8 Reels**
(sobre todo las monedas sobre madera). Anota la familia en `plan.visual` y, antes de elegir, mira la de los últimos 8 specs
(`grep -h '"visual"' generator/specs/csf-*.json | tail -8`).
| Familia | Cómo | Ejemplo |
|---|---|---|
| 3D monedas (madera) | `comun_torres.py` | csf-76 |
| 3D curvas luminosas (suelo negro con rejilla) | `comun_curva.py` | csf-23 |
| 3D candado (piedra) | `comun_objetos.py --toma candado` | csf-69 |
| 3D nómina de papel (mármol) | `comun_objetos.py --toma nomina` | csf-73 |
| 3D calendario (pizarra) | `comun_objetos.py --toma calendario` | csf-49 |
| 3D objeto a medida | `generator/escenas3d/<slug>.py` (sobres, hucha, casa…) | csf-75 |
| Foto real a toda pantalla | `"assets"` Unsplash/Commons + `data-photo` y texto encima | csf-52, csf-71, csf-74 |
| 2D tipografía + gráfico de barras/línea | `data-chart`, `data-news` | csf-72, csf-24 |
| 2D animación a medida (GSAP) | `<script>TL(i)…</script>` (líneas de tiempo, mapas, contadores) | csf-70 |
| Diapositiva clara de contraste | `<div class="fondo claro"></div>` + texto `#0A0A0A` (una escena por Reel como mucho) | csf-24, csf-71 |
Dentro de un mismo Reel, alterna también el tipo de plano (3D/foto → tipografía → gráfico → clara…).
Que se entienda igual de bien con el arco moderno: cada escena nombra al sujeto (sin pronombres ambiguos), explica la
sigla o la palabra técnica en la misma frase y deja la cifra clave en pantalla. Anota en `plan.claridad` qué has cuidado.
