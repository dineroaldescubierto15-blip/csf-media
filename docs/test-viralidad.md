# Test de potencial de viralidad (24-12-2026, petición de Pol)
Ordena los Reels **antes de publicarlos** de más a menos potencial. Herramienta: `tools/viralidad_test.py`; predicciones fechadas en `viralidad/puntuaciones.json`. **No predice reproducciones: ordena y pone en un grupo.**

## 1. Qué dice la investigación
| Hallazgo | Fuente | Fiabilidad |
|---|---|---|
| Instagram ordena por tiempo visto, «me gusta» por alcance y envíos por alcance; los envíos pesan sobre todo para llegar a quien no te sigue | Mosseri, enero de 2025 (recogido por [Sprout](https://sproutsocial.com/insights/Instagram-algorithm/) y [SEJ](https://www.searchenginejournal.com/instagram-algorithm-shift-why-sends-matter-more-than-ever/521389/)) | Alta en las tres señales; los pesos exactos («3-5 veces») no están confirmados |
| Se comparte más lo que activa (asombro, ira, ansiedad) y lo útil, interesante o sorprendente; menos lo triste | [Berger y Milkman, 2012](https://faculty.wharton.upenn.edu/wp-content/uploads/2011/11/Virality.pdf) (artículos del NYT) | Alta, pero son artículos por email, no Reels |
| Emoción positiva y activación predicen la intención de compartir vídeos cortos | [ScienceDirect, 2026](https://www.sciencedirect.com/science/article/abs/pii/S0747563226001573) (28 personas) | Baja: muestra mínima |
| Mucha estimulación no es mejor: la relación con la interacción es una U invertida | [arXiv 2604.19995](https://arxiv.org/pdf/2604.19995) | Media. Coincide con csf-94, que es un vídeo tranquilo |
| **Dentro de una misma cuenta, ningún rasgo del contenido predijo qué vídeo superaría su media** | [Estudio prerregistrado, 2.812 vídeos de TikTok](https://github.com/lou1sxluv2302/short-video-virality) | Media. Es el aviso más importante: hay mucho azar |
| Pasa de largo el 65,5 % de media en cuentas de 1.000-5.000 seguidores | Socialinsider, 2026 (vía [Creator Tribune](https://creatortribune.com/instagram-skip-rate/)) | Media: las fuentes no coinciden en la muestra |
| En nuestro nicho, el reto es el gancho que más supera la media de cada cuenta (×1,86) | Radar propio, 2.335 vídeos de 79 cuentas | Media |

## 2. Qué dicen nuestros datos (82 Reels, 23-12-2026)
Un juez a ciegas (Gemini, solo ve portada y guion; ni fecha, ni número, ni resultado) puntuó 15 criterios. Comparado con el alcance real:
- **Lo que separa**: ser un reto con regla de una frase (Spearman +0,64), «es un juego en el que quiero participar» (+0,45), «puedo empezar hoy» (+0,40), «lo guardaré» (+0,37), sencillez (+0,34). Y el calendario o la semana como objeto: 4 de los 6
  Reels de esa familia pasaron de 1.000 personas.
- **Lo que no separa o va al revés**: sorpresa (−0,40) y «se lo enviaría a alguien» (−0,39). No significa que perjudiquen: los puntúan alto los Reels de noticias y trampas, que aquí no funcionan. La literatura decía lo contrario, así que pesan poco.
- El modelo ajustado con todos los criterios predice **peor** que uno sencillo (validación dejando uno fuera): por eso el índice es sencillo.

## 3. El índice (0-100)
| Parte | Puntos | Qué mide |
|---|---|---|
| Mecánica | 45 | Reto o juego con una regla de una frase. Si no lo es, solo una parte según «puedo empezar hoy» y «juego» |
| Objeto | 15 | Calendario o semana = 15; otro objeto cotidiano, según el juez |
| Hazlo tú | 15 | Accionable + juego + sencillez + guardable |
| Cifra | 10 | Cifra en la portada, en escala logarítmica |
| Gancho | 10 | Claridad y curiosidad |
| Social | 5 | Compartible, comentable, emoción y regalo |

**Validación con los 82 publicados** (el índice se construyó viendo estos datos: es una cota optimista):
| Índice | Reels | Alcance mediano | Pasaron de 1.000 personas |
|---|---|---|---|
| Muy alto (85-100) | 6 | 1.203 | 4 |
| Alto (72-84) | 8 | 310 | 3 |
| Medio (50-71) | 0 | – | – |
| Bajo (35-49) | 17 | 114 | 0 |
| Muy bajo (0-34) | 51 | 80 | 0 |

Spearman con el alcance 0,45 (intervalo del 95 %: 0,23-0,63); acierta 12 de los 15 mejores. **Dentro de los retos casi no distingue**: csf-107 (94 puntos) llegó a 338 personas y csf-75 (83) a 1.326.

## 4. Cómo se usa
1. Al acabar el guion: `python3 tools/viralidad_test.py puntuar <slug>`. Menos de 72 en un Reel que quiera alcance → cambia la mecánica (regla de una frase + objeto cotidiano + cifra), no los adornos.
2. La predicción queda fechada antes de publicar: es la única prueba limpia.
3. Cada lunes, con las estadísticas descifradas fuera del repo: `python3 tools/viralidad_test.py validar <reels.json>`. Mira solo «puntuados antes de publicar», con 7 días de datos por Reel.
4. **Se adopta** si con ≥ 20 Reels nuevos el Spearman es ≥ 0,35 y los de 72 o más tienen al menos el doble de alcance mediano. **Se descarta** si baja de 0,15. Entre medias, se reajustan los pesos y se vuelve a probar.
Límites: un Reel puede salir en mala hora o tener mala primera tanda; la cuenta crece; el juez cambia si Google cambia el modelo. El índice no ve el vídeo terminado (imagen, voz, ritmo).

## 5. Prueba en pareja (E13, 25-12-2026, petición de Pol)
Un Reel de índice bajo se rehace cambiando la mecánica, no los adornos, y salen los dos: el original es el control. Primera pareja: csf-140 (44, dividir 1.000 € entre 365 días, 60 s) y csf-167 (91, guardar la última cifra del día, ~35 s).
Misma franja, en días distintos, con ≥ 3 días entre los dos; comparar a los 7 días alcance, % visto, guardados y seguidores. **Una pareja es una pista**: hacen falta 5 para una lectura. «Última cifra del día» cuenta como regla de calendario en `rasgos()` desde este día.
Segunda pareja: csf-139 (48, 7,08 € al día para las vacaciones) y csf-168 (85, 1 € por cada 10 % de batería). Aquí también cambia la puesta en escena (objeto a pantalla completa), así que mide el conjunto, no solo la mecánica.
Parejas 3-5: csf-138 (48) y csf-169, el bip (83) · csf-141 (44) y csf-170, el semáforo (83) · csf-142 (43) y csf-171, el día cero (83). Con las cinco parejas publicadas hay una primera lectura.
**26-12-2026**: Pol pidió rehacer csf-139, 140, 141 y 142 como juegos (termómetro, 45 casillas, matrícula y plano del piso; índice ~80). Ya no sirven de control: de las cinco parejas solo queda csf-138 frente a csf-169.

## 6. Cambio del 27-12-2026
El objeto puntúa 15 también cuando hay un tablero numerado (`tablero` en `rasgos()`), no solo con el calendario. Los índices guardados antes de esta fecha no se han recalculado salvo los pendientes. Aciertos con predicción fechada antes: csf-165 (muy alto) y 4 de 5 bajos; fallos dentro de los altos: csf-145 y csf-76.
