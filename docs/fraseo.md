# Fraseo y entonación (28-12-2026, petición de Pol)

Pol pidió una herramienta que mire vídeos de Instagram y sirva para mejorar la entonación y el fraseo de la voz.
**La voz no se toca (VOZ BLOQUEADA)**: aquí solo se cambia cómo se escribe `"voz"` (palabras, puntuación) y, si hace falta, `voice_seed`.

## Herramienta: `tools/fraseo.py` (workflow `fraseo.yml`)
- `corpus`: elige por la API oficial de Instagram los Reels con más «me gusta» de 16 cuentas de finanzas de España, separa la voz de la música (Demucs),
  saca las palabras con su tiempo (Whisper) y la melodía (Praat), y hace lo mismo con nuestros Reels. Los vídeos se borran; los datos por frase quedan cifrados en `stats/voces.*.enc`.
  No copia ninguna voz: solo mide.
- `guion <spec>`: **antes** de renderizar. Cuenta las sílabas de cada tramo (lo que va entre signos) y avisa si el texto va a golpes.
- `revisar <slug>`: el render lo pasa solo y deja `posts/<slug>/fraseo.txt`. Avisos, no bloquea.

## Qué sale (28-12-2026: 24 Reels de 9 cuentas contra 17 nuestros; medianas)
| | Nicho | Nosotros |
|---|---|---|
| Sílabas que se dicen de un tirón | 13,5 | **6** |
| Tiempo hablando (el resto, silencio) | 88 % | **71 %** |
| Final de frase (semitonos respecto al tono medio) | −1,7 | **−5** |
| Subidas y bajadas dentro de la frase (semitonos) | 7,6 | **11,5** |
| Velocidad (sílabas por segundo) | 6,8 | 6,3 |
| Pausa | 300 ms | 340 ms |

Lectura: la voz va bien de velocidad y de tono, pero **se para cada 6 sílabas y cierra cada trozo como si acabara el vídeo**. La causa es la escritura: la voz csf
hace una pausa de unos 0,3 s en **cada signo**, también en la coma y en los dos puntos.

Frase a frase (404 del nicho y 362 nuestras):
- En la **coma**, ellos se quedan arriba (0 semitonos) y siguen; nuestra voz baja casi 3, como si acabara.
- Tramos de 6 sílabas o menos: 21 % ellos, **53 % nosotros**. De 12 o más: 54 % y 10 %.
- La primera frase: 20 sílabas de un tirón ellos; nosotros, 4 («Son…» y la cifra).
- Comprobado el 28-12-2026 con la voz csf: el mismo guion sin comas ni dos puntos sale sin una sola pausa dentro de la frase.

Lo que **no** sabemos: que esto dé más alcance. Los cuatro Reels que mejor han ido (csf-94, 118, 165, 175) tienen el mismo fraseo cortado que los demás. Entre los vídeos del nicho,
los que más destacan solo se separan en pausas algo más cortas (245 ms frente a 330 ms). Es una mejora de cómo suena, no una promesa de visualizaciones.

## Cómo escribir `"voz"` (en prueba hasta que Pol elija de oído)
1. **Un tramo, una idea: 9-14 sílabas.** Une con «y», «que», «si» o «porque» y sin coma: «Con una al día en dos meses ya llevas ciento veinte.»
2. **La coma cuesta una pausa.** Ponla solo donde quieras que se pare. «La regla: si te dan…» son dos paradas; «Cada moneda de dos euros que te den…», ninguna.
3. **El punto, para cerrar de verdad**: tras la cifra que importa y al final de la escena. No tres seguidos en frases de 5 sílabas o menos.
4. **El golpe corto se guarda para un momento** («Va al bote.»): uno o dos por Reel.
5. La portada no cambia: «Son X euros.» lenta y cerrada. Es lo que tienen en común los Reels que han funcionado.
6. Siguen mandando las reglas de cifras y siglas de `docs/pronunciacion.md`: la cifra, al final del tramo, o seguida de «euros».
