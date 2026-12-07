---
name: polyhaven
description: Recursos 3D gratis y CC0 de Poly Haven (unos 2.400 HDRIs, texturas PBR y modelos) para las escenas de Blender de los Reels - entornos de luz, madera, papel, metal, suelos y objetos reales. Úsala al montar cualquier escena 3D (generator/escenas3d/) o cuando un plano necesite un material o un entorno realista.
---

# Poly Haven ("entornos · texturas · modelos")

Todo es **CC0** (sin crédito obligatorio; en el caption o en la escena final: "Recursos 3D: Poly Haven").

## Herramienta
`tools/polyhaven.py` (API pública `api.polyhaven.com`, con User-Agent propio):
- `buscar <hdris|textures|models> palabra...` → ids ordenados por descargas.
- `bajar <tipo> <id> <carpeta> [1k|2k|4k]` y `primero <tipo> <carpeta> <res> id1 id2 ...` (el primero que exista).

Desde la sesión de la tarea, `api.polyhaven.com` está **bloqueado**: los recursos se bajan en GitHub Actions. En el
spec del Reel: `"escenas3d": {"polyhaven": {"hdri": [ids...], "tex_<nombre>": [ids...], "mod_<nombre>": [ids...]}}`.
El workflow `render-3d.yml` los deja en `--assets` como `hdri.hdr`, `tex_<nombre>/` (con `maps.json`) y `mod_<nombre>`;
en el script: `B.asset(A.assets, "tex_madera")` + `B.mat_pbr_folder(...)`, `B.world_hdri(sc, B.asset(A.assets, "hdri"))`.
Pon siempre varias ids de reserva y un material procedural por si falla la descarga.

## Elegir bien
- HDRI de estudio tenue para producto (`brown_photostudio_02`, `studio_small_09`) o exterior a la hora del día que
  pide el guion (ver skill `blender-time-of-day`). Fuerza baja (0,05-0,3) si la luz principal son áreas.
- Texturas a 1k-2k (la cámara está lejos y el Reel se ve en un móvil); 4k solo en primerísimo plano.
- Mapas: Diffuse en sRGB; Rough, nor_gl, Displacement, arm en Non-Color.
