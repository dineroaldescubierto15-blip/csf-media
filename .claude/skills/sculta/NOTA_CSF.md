# Sculta en Capital Sin Filtros (instalada el 15-12-2026, petición de Pol)

Origen: github.com/wrong-nebula/sculta, commit bdf85539a2b458ba50e2acd92ec8a15d3bbc048b; CLI por npm `sculta-3d@0.4.7`
(versión fijada). Revisada con `tools/scan_skills.py` (10/10, SAFE). Solo el SKILL.md: el código lo trae npm.

**Uso en CSF: solo para MODELAR objetos 3D** (monedas, hucha, calendario, sobres, billetes, engranajes, texto 3D…)
en pocas líneas de Sculta-Pipe. Su render propio es un boceto técnico: **no se usa en los Reels**. El GLB se importa
en Blender con `blender3d.sculta(...)` y la luz, los materiales y el render siguen siendo los de `generator/blender3d.py`
(+ Poly Haven). Prueba del 15-12-2026: 9 monedas modeladas en 6 líneas (<1 s) y render realista en 7 s.
