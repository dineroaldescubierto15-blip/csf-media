# Análisis de csf-94 (reto N.º 9, el calendario) y sus 5 variaciones (24-12-2026)
Medido sobre el mp4 con ffmpeg y numpy, comparado con csf-104 (misma estructura, se quedó en la mitad), csf-97 y csf-118 (segundo mejor).

| | csf-94 | csf-104 | csf-97 | csf-118 |
|---|---|---|---|---|
| Duración | 29,7 s | 28,9 s | 28,5 s | 34,2 s |
| Palabras (por segundo) | 82 (2,76) | 76 (2,63) | 83 (2,91) | 98 (2,87) |
| Escenas | 7 | 7 | 7 | 8 |
| Primer cambio de imagen | **4,3 s** | 4,8 s | 4,7 s | 3,6 s |
| Fotogramas con movimiento | 24 % | 20 % | 25 % | 27 % |
| Movimiento 0-3 s (0-255) | 1,03 | 0,88 | 1,16 | 1,21 |
| Pausas de voz ≥ 0,12 s | 0 | 0 | 0 | 0 |
| Volumen / variación | −14,4 LUFS / 1,6 LU | −14,8 / 1,9 | −14,6 / 2,0 | −14,7 / 1,8 |

## Qué tiene
- **Audio**: voz sin una sola pausa, volumen plano y alto. No hay respiro para deslizar.
- **Gancho**: cifra + «solo mirando el calendario» en ~2,5 s. La portada enseña el calendario: hace la pregunta «¿cómo?» y da la pista a la vez.
- **Ritmo**: **no es rápido**. La primera imagen aguanta 4,3 s y luego hay un cambio cada ~2-4 s. Ritmo de voz alto + imagen tranquila = se entiende a la primera.
- **Movimiento**: 3 de cada 4 fotogramas están quietos; se mueve lo que la voz nombra (el día que se marca, la barra que crece) y nada más.
- **Contenido**: una regla de seis palabras, cifras que crecen (1 → 13 → 496 → 5.738), versión fácil y regalo útil.
- **Límite del análisis**: con cuatro vídeos no se demuestra la causa. Duración, ritmo y volumen son casi iguales en los que funcionaron y en los que no; lo que más cambia es el gancho y el objeto. Por eso las
  variaciones cambian una cosa cada vez.

## Las 5 variaciones (misma estructura de 7 escenas, ~30-35 s, un plano cada 2-4 s y primera imagen larga)
| Reel | Qué cambia | Qué aprendemos |
|---|---|---|
| csf-148 | La **imagen**: mismo guion palabra por palabra, con el personaje | Si el personaje retiene igual, mejor o peor que la interfaz |
| csf-149 | La **cifra**: 2.869 € en portada y la grande como sorpresa | Si «alcanzable» gana a «enorme» |
| csf-150 | La **mecánica**: de 31 € a 1 € | Si un giro útil (guardar al cobrar) mejora guardados y envíos |
| csf-151 | La **regla**: sumar las cifras de la fecha | Si vale otro objeto igual de cotidiano |
| csf-152 | El **esfuerzo**: domingos libres | Si dar descanso trae más «yo también puedo» |

Todas llevan personaje, así que csf-148 es el control de las otras cuatro. Compararlas a los 7 días con % visto, «pasan de largo», guardados y envíos; con un Reel por variante es una pista, no una prueba.
