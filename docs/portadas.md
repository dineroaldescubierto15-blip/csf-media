# Portada propia de cada Reel (24-12-2026, petición de Pol)
En el feed se ve **la portada**, no un trozo del vídeo.
- **Diseño** (`tools/portada.py crear`): etiqueta de serie arriba, título de 2-5 palabras, el personaje con una expresión que encaje, icono del tema y la cifra en grande. Un color por familia para que el perfil se lea de un vistazo:
  **amarillo** = retos de ahorro · **claro** = reto en pareja o con amigos · **negro** = metas y resto.
- La cuadrícula recorta a 3:4: todo lo importante va en el centro (1080×1440, de y=240 a y=1680).
- **Textos**: clave `"portada"` del spec: `{"kicker","titulo","cifra","icono" (Lucide),"pose","tema"?}`. Poses: sonrie, moneda, senala, sorpresa, duda, complice, serio, alegria, saluda (`generator/portada/poses.py` las crea). La cifra y el título deben ser los del Reel:
  la portada promete lo mismo que paga el vídeo. Sin `"portada"`, se deduce del gancho y sale peor: escríbela siempre.
- **Cómo llega a Instagram**: el módulo de Make no admite una imagen de portada, solo el milisegundo de un fotograma. `portada.py aplicar` la añade como los 4 últimos fotogramas (0,13 s, casi no se nota) y guarda `portada_ms` en `posts/<slug>/portada.json`.
  El workflow de render hace las dos cosas solo. **Al crear el registro en el data store, copia `portada_ms` de `post.json`**; sin ese campo, Make usa el fotograma de 2,5 s, como antes.
- La escena 1 sigue mostrando el gancho completo desde el fotograma 0: la portada no se ve cuando el vídeo empieza solo.
- Si cambias la portada de un vídeo ya subido, usa en `video_url` la dirección con el commit (`…/csf-media@<sha>/posts/…`): jsDelivr guarda la versión vieja de `@main` varias horas.
