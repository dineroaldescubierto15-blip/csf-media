# Portada propia de cada Reel (24-12-2026; corregido el 25-12-2026, Pol)
En el feed se ve **la portada**, no un trozo del vídeo. Y **la portada nunca sale dentro del vídeo**: los Reels son un bucle limpio (Pol, 25-12-2026).
- **Diseño** (`tools/portada.py crear`): etiqueta de serie arriba, título de 2-5 palabras, el personaje con una expresión que encaje, icono del tema a la izquierda, **sello «CSF» a la derecha** (siempre) y la cifra en grande. Un color por familia:
  **amarillo** = retos de ahorro · **claro** = reto en pareja o con amigos · **negro** = metas y resto.
- La cuadrícula recorta a 3:4: todo lo importante va en el centro (1080×1440, de y=240 a y=1680).
- **Textos**: clave `"portada"` del spec: `{"kicker","titulo","cifra","icono" (Lucide),"pose","tema"?}`. Poses: sonrie, moneda, senala, sorpresa, duda, complice, serio, alegria, saluda. La cifra y el título deben ser los del Reel:
  la portada promete lo mismo que paga el vídeo. Sin `"portada"`, se deduce del gancho y sale peor: escríbela siempre.
- **Cómo llega a Instagram**: como imagen aparte (`cover_url` de la API) → `posts/<slug>/portada.jpg`, en el mismo commit que el vídeo. El workflow de render la crea sola. En el data store basta con `video_url` (con el commit); no hay campo de portada.
- **Make (activo desde el 1-1-2027)**: el escenario prepara el Reel por HTTP con `cover_url`, espera 75 s y lo publica; si aún no está listo, espera otros 75 s y lo intenta una vez más. Si Instagram rechaza la portada, el plan B lo publica sin ella (módulo de siempre, fotograma de 2,5 s). Telegram dice «con su portada» o «sin la portada propia». El camino antiguo (módulos 14-19) sigue en el escenario, desactivado: para volver atrás, se reactiva ese y se desactiva el nuevo, **nunca los dos a la vez**.
- `portada_ms` en registros del 24 y 25-12-2026: resto de la primera versión (portada al final del vídeo). Make lo usa solo para coger la versión limpia del vídeo. **No lo pongas en registros nuevos.**
- La escena 1 sigue mostrando el gancho completo desde el fotograma 0.
- **Reels antiguos (2-1-2027, Pol)**: la API de Instagram solo acepta la portada al publicar; en un Reel ya publicado se cambia a mano desde la app. `docs/portades.html` (lista en `portades.json`) da a Pol la portada de cada uno, el enlace al Reel y una casilla de «feta». Textos en `generator/portada/portadas.json`.
