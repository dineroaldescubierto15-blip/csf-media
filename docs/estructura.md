# Estructura de los Reels que no son reto (26-12-2026, petición de Pol: «no vull que canviïs el número perquè sí, modifica analitzant l'estructura»)
El índice de `docs/test-viralidad.md` casi solo distingue si un vídeo es un reto. Para los demás se mira **la retención real** (segundos vistos de media) y qué tienen distinto.

## Qué dicen los datos (63 Reels sin reto, 26-12-2026)
Un juez clasificó las dos primeras frases sin ver resultados. Mediana de segundos vistos:
| Comienzo | Reels | Segundos vistos | Desde el 5-12 |
|---|---|---|---|
| **Historia concreta con un hueco** («9.000 bitcoins llevaban 17 años sin moverse. Alguien los movió») | 13 | 7,0 | 6,6 |
| **Equivalencia** («ese móvil son 115 horas de tu vida») | 11 | 6,3 | 8,1 |
| Concepto | 12 | 7,2 (antiguos, más largos) | 5,6 |
| Dato o noticia | 15 | 5,7 | 5,3 |
| **Aviso de un error o una pérdida** («¿por qué pagarás casi el doble…?») | 12 | 3,8 | **2,8** |
- Historia o equivalencia frente a aviso: +2,9 s (permutación, p ≈ 0,002). Hueco aún abierto tras dos frases: 7,4 s frente a 5,2 s si ya se ha respondido.
- La duración no manda y preguntar o no preguntar da igual: importa **qué** se pregunta y cuándo se contesta.
- **Límite**: aguantar más no ha traído más alcance hasta ahora: los que no son reto se quedan en ~110 personas con cualquier comienzo. Es una condición, no una garantía. Muestra pequeña y sin control de tema.

## La estructura
1. **Escena 1: algo le pasa a alguien o a algo concreto** (persona, objeto, cifra) y falta una pieza. Nunca un aviso ni la conclusión. Si es un ejemplo inventado, se rotula «De ejemplo».
2. **Escena 2: la pregunta en voz alta** o un detalle que la agranda («el mismo banco, el mismo interés, ¿qué hizo distinto?»).
3. **Escalones**: una pieza nueva por escena, cada una cambia lo que creías. Nada de repetir el dato de la portada.
4. **La respuesta, a partir de la mitad** (≥ 40-50 % del guion) y con un giro. En pruebas para quien mira, antes: que conteste primero.
5. **Lección en una frase** y pregunta fácil: A o B, una cifra, un nombre de la historia. Nada de «¿lo sabías?».
6. Lo que se ve cuenta la historia sin sonido: el objeto cambia de estado en cada escena.

Herramienta: `tools/estructura.py <guiones.json> [<antiguos.json>]` (tipo de comienzo, en qué punto se responde, y duelo a ciegas). El duelo es un modelo de lenguaje: orienta, no demuestra.

## Primera tanda (E14)
csf-24, 93, 108, 128, 131, 133, 134 y 164, rehechos sobre el mismo registro. Se compara a los 7 días: segundos vistos de media frente a 5,9 s (mediana de los que no son reto). **Funciona si la mediana de los 8 pasa de 7,5 s**; no funciona si baja de 6.

## Bucles y mapa que se destapa (29-12-2026, dos vídeos que envió Pol; en prueba E20)
Los dos explican lo mismo: **gancho → promesa (qué te llevas) → valor 1 → bucle → valor 2 → bucle → valor 3 → acción**. Un bucle es una frase que deja algo pendiente justo cuando se iría la gente («pero tiene una trampa», «y aún falta la más fácil»), y se paga en la escena siguiente. Nunca un bucle que no se paga.
Lo que hacen ellos y no dicen:
- **El mapa entero desde el fotograma 0** (8 bloques, una rueda), cerrado, y se destapa pieza a pieza: se ve lo que falta.
- **Barra de progreso** por bloques y un color por bloque.
- Sin cortes secos: la cámara entra en una pieza y vuelve al mapa; el final enlaza con el principio.
- La acción es **guardar**: el de los 8 bloques llevaba 25.500 guardados frente a 11.400 me gusta.
Qué dicen nuestros datos: en 95 Reels propios, los que tenían una frase de tensión en medio se ven algo más (25,5 % de mediana frente a 20 %), pero dos no mejoran (23 %) y no es un experimento. Los de más retención son retos con una regla y un objeto. Por eso se prueba, no se da por bueno.
Cómo se hace: plano `tres_caminos` (o `cuatro_retos`), `personaje.barra: 1` y un bucle hablado al 35 % y otro al 65 %. Ejemplo: `generator/trials_bucles.py`.

