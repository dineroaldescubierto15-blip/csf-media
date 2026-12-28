# Reels de prueba (Trial Reels)

Activados el 27-12-2026: Instagram → Tipo de perfil y herramientas → «Reels de prueba». Los sube Pol a mano; Make no interviene.
Sirven para comparar ganchos con gente que no sigue la cuenta. No sustituyen a los Reels del día.

## Cómo se hace una prueba
1. Dos versiones del mismo Reel que solo cambian en la escena 1 (misma voz, duración, texto y palabra).
2. Se suben las dos el mismo día, con pocos minutos de diferencia, en modo **manual** (no se comparten solas con los seguidores).
3. A los 2-3 días se comparan, por este orden: retención a los 3 s, tiempo medio de visualización y envíos. Las reproducciones, solo como contexto.
   Con menos de ~300 reproducciones por versión no se decide nada.
4. La ganadora se comparte con todos desde la app y **se retira su registro de Make** para que no salga dos veces.
5. Una pareja es una pista. El formato de portada se cambia cuando gana en al menos 4 de 5 parejas.

## 2. Tandas de versiones casi iguales (28-12-2026, petición de Pol)
`generator/trials.py` crea 10 versiones de csf-165 (`trial-cinco-01…10`) y 10 de csf-94 (`trial-calendario-01…10`): misma estructura, cifras y orden; cambian 2-4 detalles (color, una ilustración, un gesto y, en algunas, una frase).
- Están en la pestaña «Reels de prova» del Studio (vídeo, texto para copiar y «Ja l’he pujat», que se guarda en `perfil/trials`). **No tienen registro en Make y no se publican solas ni van a TikTok.**
- Cada una empieza por una primera línea de caption distinta: la respuesta automática y las estadísticas reconocen el vídeo por ella. No se cambia al subirla.
- Las estadísticas de `trial-*` van aparte (`trials.json`): no entran en medianas, experimentos ni tableros.
- **Aviso oficial** (ayuda de Instagram, «About trial reels», consultada el 28-12-2026): un Reel de prueba puede tener alcance limitado si Instagram detecta que ya has compartido el mismo contenido. No explica cómo lo detecta ni cuánto baja.
- Por eso el orden de subida (`generator/trials_orden.json`) va de la versión más distinta del original a la más parecida. Primero 2 (una de cada); a las 72 horas, si pasan de 300 reproducciones, 2 al día. Si se quedan paradas, se cambian más (escenas, no solo colores) antes de seguir.
- Vídeo nuevo que funcione → otra tanda: añade una función a `trials.py`.

## 3. Subirlos por API (28-12-2026, petición de Pol; pendiente de su visto bueno para publicar)
Meta permite crear Reels de prueba con `trial_params` desde el 3-12-2025. `tools/publicar_trial.py` + workflow `publicar-trial.yml` (solo a mano): `probar` crea el contenedor sin publicarlo; `publicar` lo sube.
- Comprobado el 28-12-2026 con trial-cinco-08: el token `IG_TOKEN` tiene `instagram_content_publish` y Instagram acepta el vídeo como prueba con portada propia. No se publicó.
- Modo `MANUAL`: Instagram no lo pasa solo a los seguidores. No hay API para compartirlo con todos: eso lo hace Pol en la app.
- **28-12-2026, con el visto bueno de Pol**: publicados trial-cinco-08 (12:34) y trial-calendario-07. Salen en la lista de la cuenta y la API deja leer sus comentarios y estadísticas (`publicar_trial.py estado todos`). Falta ver una respuesta automática con un comentario real.
- El resto de la tanda, solo si los dos primeros pasan de 300 reproducciones a las 72 horas (31-12) y con el OK de Pol.

## Por comprobar en la primera
- Si la respuesta automática con la plantilla llega en un Reel de prueba (Pol comenta la palabra desde otra cuenta).
- Si dos versiones casi iguales se frenan entre ellas: por eso se empieza con una sola pareja.

## Registro
| Pareja | A | B | Qué cambia | Resultado |
|---|---|---|---|---|
| 1 | csf-177 (calendario) | csf-184 (personaje y cifra) | escena 1 | pendiente de que Pol las suba |
