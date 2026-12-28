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
- Ritmo propuesto: 2 al día (una de cada) y revisar a los 3 días. No sabemos si Instagram frena los vídeos casi iguales; si las últimas caen de golpe frente a las primeras, se para.
- Vídeo nuevo que funcione → otra tanda: añade una función a `trials.py`.

## Por comprobar en la primera
- Si la respuesta automática con la plantilla llega en un Reel de prueba (Pol comenta la palabra desde otra cuenta).
- Si dos versiones casi iguales se frenan entre ellas: por eso se empieza con una sola pareja.

## Registro
| Pareja | A | B | Qué cambia | Resultado |
|---|---|---|---|---|
| 1 | csf-177 (calendario) | csf-184 (personaje y cifra) | escena 1 | pendiente de que Pol las suba |
