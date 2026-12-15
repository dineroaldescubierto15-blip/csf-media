# BoneDry en Capital Sin Filtros (instalada el 15-12-2026, petición de Pol)

Origen: github.com/wrong-nebula/bonedry, commit d9e347466d24891163e0ead9c23fe6a5d262b4a3 (MIT). Revisada con
`tools/scan_skills.py` (15, SAFE). No está en npm: el workflow `render-3d.yml` la compila (`cargo install --git … --rev`,
~45 s, con caché). En local: clonar y `cargo build --release -p bonedry-cli`.

**Para qué en CSF**: Pol quiere probar un **personaje propio** (mascota de la cuenta) para que se reconozca el perfil.
BoneDry pone esqueleto y anima (andar, saludar, señalar, IK) personajes 3D (`biped_rig`, o un modelo de Sculta con
`bind_skin`) y también **2D desde un SVG** (`2d_svg_character`: sprites y `.anim.svg`), que encaja con el estilo plano
v3-A. Flujo 3D: Sculta modela → BoneDry anima y exporta `.glb` → Blender ilumina y renderiza (`blender3d.py`).
Prueba del 15-12-2026: `examples/biped_walk.bd` → ciclo de andar con piel y `.glb` animado en 0,1 s.
Marca: solo personajes PROPIOS (nunca de terceros); la mascota no habla en primera persona como la marca sin decidirlo Pol.
