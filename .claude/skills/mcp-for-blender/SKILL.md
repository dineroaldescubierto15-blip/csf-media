---
name: mcp-for-blender
description: Controlar Blender desde Claude (MCP for Blender, ahujasid/mcp-for-blender) para las escenas 3D de los Reels de Capital Sin Filtros - construir, iluminar, animar y renderizar en Blender, con Poly Haven integrado. Úsala antes de crear o tocar una escena 3D (generator/escenas3d/) y cuando Pol quiera trabajar en vivo con Blender en su ordenador.
---

# MCP for Blender ("le da manos")

MCP for Blender (37k estrellas, GPL-3.0 desde la 2.4.0; antes MIT) conecta un LLM con Blender: un addon abre un
socket (puerto 9876) dentro de Blender y el servidor MCP (`uvx mcp-for-blender`) expone herramientas como
`get_scene_info`, `get_viewport_screenshot`, `execute_blender_code`, `search_assets`/`import_asset` (Poly Haven,
Sketchfab, Poly Pizza) y generación de modelos (Hyper3D, etc.).

## Cómo se usa aquí
1. **Sesión en la nube (tarea diaria, sin ventana ni Blender abierto)**: no hay addon ni socket. Se hace lo mismo
   que hace `execute_blender_code`, pero por lotes: un script bpy por Reel en `generator/escenas3d/<slug>.py`
   (utilidades en `generator/blender3d.py`) que se ejecuta con Blender como módulo de Python (`pip install bpy==5.3.0`).
   - Vista rápida local: `python generator/escenas3d/<slug>.py --toma <id> --res 360 640 --samples 8 --frames 1,60`
     con un venv que tenga bpy, y **mira los fotogramas** (es el equivalente a `get_viewport_screenshot`).
   - Render final: workflow `render-3d.yml` (trozos en paralelo, Poly Haven, mp4 a `posts/<slug>/3d/`).
2. **En el ordenador de Pol (opcional, en vivo)**: `uvx mcp-for-blender setup` instala el addon y configura Claude;
   abrir Blender y pedir la escena. Para tareas programadas que lo usen, la tarea debe tener "Require this computer".

## Método (de sus guías, `guides/*.md`)
- Antes de construir, mira la escena (`scene.md`); después de cada cambio importante, mira una imagen.
- Escala real en metros, origen en el suelo (z = 0). Nombres claros por objeto.
- Materiales PBR: `materials.md` (Principled BSDF, mapas Non-Color, roughness realista).
- Animación con claves y easing: `animation.md`. API de bpy y trampas de la 5.x: `bpy.md`.
- Las guías de rigging, retopología y level design existen por si hacen falta (`guides/`).

Combínala con las skills `blender-*` (oficio: luz, hora del día, materiales, render) y `polyhaven` (recursos CC0).
Licencia de las guías copiadas: GPL-3.0 (`guides/LICENSE-GPL-3.0`), commit 69efd71 de ahujasid/mcp-for-blender.
