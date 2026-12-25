# Portada propia de cada Reel (24-12-2026; corregido el 25-12-2026, Pol)
En el feed se ve **la portada**, no un trozo del vídeo. Y **la portada nunca sale dentro del vídeo**: los Reels son un bucle limpio (Pol, 25-12-2026).
- **Diseño** (`tools/portada.py crear`): etiqueta de serie arriba, título de 2-5 palabras, el personaje con una expresión que encaje, icono del tema a la izquierda, **sello «CSF» a la derecha** (siempre) y la cifra en grande. Un color por familia:
  **amarillo** = retos de ahorro · **claro** = reto en pareja o con amigos · **negro** = metas y resto.
- La cuadrícula recorta a 3:4: todo lo importante va en el centro (1080×1440, de y=240 a y=1680).
- **Textos**: clave `"portada"` del spec: `{"kicker","titulo","cifra","icono" (Lucide),"pose","tema"?}`. Poses: sonrie, moneda, senala, sorpresa, duda, complice, serio, alegria, saluda. La cifra y el título deben ser los del Reel:
  la portada promete lo mismo que paga el vídeo. Sin `"portada"`, se deduce del gancho y sale peor: escríbela siempre.
- **Cómo llega a Instagram**: como imagen aparte (`cover_url` de la API) → `posts/<slug>/portada.jpg`, en el mismo commit que el vídeo. El workflow de render la crea sola. En el data store basta con `video_url` (con el commit); no hay campo de portada.
- **Make**: el módulo «Create a reel post» no admite `cover_url`. Hace falta una conexión HTTP con el token de Instagram (la crea Pol una vez); entonces el escenario crea el contenedor, espera y publica. Hasta que exista, Make publica el vídeo limpio con el fotograma de 2,5 s.
- `portada_ms` en registros del 24 y 25-12-2026: resto de la primera versión (portada al final del vídeo). Make lo usa solo para coger la versión limpia del vídeo. **No lo pongas en registros nuevos.**
- La escena 1 sigue mostrando el gancho completo desde el fotograma 0.
