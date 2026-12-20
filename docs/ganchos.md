# Ganchos y retención: lo que dicen los estudios (20-12-2026, petición de Pol)

Pol pidió leer 7 guías sobre ganchos de Instagram (Selfstorming, CreatorFlow, Wheeler, CreatorsJet, Growy, Hootsuite,
Zaps) y aplicar lo útil a todos los Reels. Esto **se suma** a `docs/viralidad.md` §0-§0b, `docs/formula-calendario.md`
y las reglas de gancho de `docs/series.md`; no las sustituye. `tools/storyboard.py` comprueba los puntos marcados con ✔.

Fiabilidad: casi todo son blogs de empresas que venden herramientas. Los únicos datos a escala son los de Growy
(300.000 ganchos, «breakout» = 10 % mejor de su nicho; correlación, no causa) y un análisis de 8 Reels de CreatorFlow
(orientativo). Las cifras de «el 85 % ve sin sonido» o «<20 % de saltos es bueno» no tienen fuente primaria: no las usamos.

## 1. Qué tipo de gancho (por orden de evidencia para un canal educativo de finanzas)
1. **Dato sorpresa** («¿Sabías que…?» o, mejor, el dato a pelo): hasta ×3 de probabilidad de salirse (Growy). La prueba:
   si quitas «¿Sabías que…?», ¿el dato sigue sorprendiendo? Si no, no vale. Se paga rápido.
2. **Cifra en el gancho**: +22-32 % en vídeos educativos (Growy). Ya es nuestra regla (cifra grande en la escena 1).
3. **Resultado primero** (el «después» antes del «antes»): 1,12× la mediana frente a 0,73× del gancho de dolor
   (CreatorFlow). Encaja con «consecuencia primero» del arco moderno.
4. **Problema o error**: +27 % en educativo (Growy), pero rinde menos si quien lo ve aún no sabe que tiene el problema.
   Constructivo y no en todos los Reels (lo mide E1).
5. **Promesa de rapidez** («en 20 segundos»): +18 % si es creíble.
6. **Pregunta**: casi neutra (+2 %). Solo si el vídeo la responde, y nunca una que se conteste sola («¿quieres ahorrar?»).
   Decide antes para qué es: o retención (se responde en el vídeo) o comentarios (se responde abajo), no las dos.
- **Máximo 2 tipos combinados** en un gancho (cifra + error, dato + pregunta). Tres promesas suenan a ruido.
- El vídeo con voz en off y gráficos (nuestro formato) es de los que más se salen (+13 %); los montajes de estilo de
  vida y los «POV» de humor, de los que menos.

## 2. Los 3 primeros segundos
- **Voz**: ✔ ≤ 18 sílabas hasta la palabra de curiosidad (ya en `storyboard.py`); ✔ sin relleno («hola», «hoy te explico»,
  «mira esto»); concreto antes que ingenioso.
- **Texto en pantalla**: 5-9 palabras (los ganchos de 1-3 palabras rinden −11 %), visible en el fotograma 0, grande, en la
  zona segura (tercio central). ✔ **Nada de MAYÚSCULAS** (−11 %): tipo frase con **una** palabra destacada (nuestro dorado).
- **Voz y texto se complementan, no se copian**: el texto da la cifra o la promesa; la voz, el contexto que la hace chocar.
  Las tres capas (voz, texto, imagen) apuntan a la misma promesa; si se contradicen, se van.
- **Imagen**: el sujeto desde el fotograma 0 (nada de rótulo de título, fundido desde negro ni zoom lento); empieza en
  mitad de la acción o en el resultado; algo fuera de lugar llama más que algo bonito.
- **Comprueba que la imagen puede enseñar lo que promete el gancho.** Si el gancho dice «32.000 €» y no hay una tabla o
  un gráfico que lo demuestre, cambia el gancho.
- **Escribe el gancho al final**: con el guion hecho, busca el segundo más convincente (la cifra, el «recibo») y abre ahí.

## 3. Después del gancho: que se queden
- **Cumple lo prometido pronto.** Una caída fuerte a los 5-8 s significa que el gancho prometió algo que el vídeo no da:
  arregla el contenido, no el gancho.
- **Planos de más de 3,5 s, solo sobre un «recibo»**: algo que se pueda comprobar y leer (tabla, antes/después, captura
  de un simulador, dos columnas). Si no hay nada que leer, corta antes.
- Cortar más rápido no es la solución; lo que importa es **qué enseña** cada corte.
- En los vídeos que mejor funcionaron la voz iba a ~2,8-3,4 palabras/s y **callaba sobre la demostración**. Nuestra voz
  está bloqueada (~3 palabras/s), pero podemos dejar el «recibo» en pantalla **0,4-0,8 s sin voz** alargando el `dur`
  de esa escena (no toca la voz). Candidato a experimento cuando se cierre uno de los abiertos (máx. 6).
- Lista numerada o pasos arriba (`"pasos"` en v3-A): le dicen a quien mira cuánto falta.

## 4. El cierre
- ✔ **Una sola petición en la voz** (en el estudio de CreatorFlow, el Reel con 3 peticiones quedó por debajo de la mediana
  en las tres). La nuestra es «Comenta PALABRA…» (E2, adoptado). «Envíaselo a quien…», «sigue la cuenta» y «guárdalo»
  van en el caption o en pequeño en pantalla, no en la voz.
- Nunca urgencia inventada («ahora o nunca», «plazas limitadas»), aunque alguna guía la recomiende: lo prohíbe la marca.

## 5. Caption
- La primera línea es un **segundo gancho de 5-12 palabras** con la palabra clave que se busca: una afirmación concreta o
  una pregunta, nunca un resumen ni «hoy hablamos de…». Instagram solo enseña 2-3 líneas.
- El caption **añade** lo que no cabía en el vídeo (matiz, fuente, ejemplo); no repite el texto de la pantalla.

## 6. De dónde sacar ganchos
Por orden: los comentarios y mensajes que recibimos (dudas reales), los Reels propios con más guardados y envíos, el
autocompletado de la búsqueda de Instagram/Google con la palabra clave y, lo último, la competencia (no copiar frases
literales: dejan de sorprender). Un gancho que retiene a todo el mundo pero no mueve a nadie es demasiado general.

## 7. Medir
- **Tasa de salto** (quien se va antes de 3 s; Instagram la da desde agosto de 2025 con la curva de retención) contra
  **nuestra propia mediana** de los últimos 10 Reels, mirada a las 48 h. No hay referencia oficial de lo que es «bueno».
- Leer la curva (con los puntos que Pol apunta en el Studio, `data/retencio`):
  - salto alto y luego plana → cambia solo el gancho;
  - salto bajo y caída a los 5-8 s → falla el contenido (no se cumple la promesa);
  - salto alto y bajada continua → tema o formato que no interesa a este público;
  - salto bajo, curva plana y poco alcance → faltan envíos: mejor CTA o tema más compartible.
- Señales que más pesan (Mosseri, enero de 2025): tiempo de visionado, **envíos por alcance** y me gusta por alcance.
- Probar ganchos: mismo tema, duración y franja; cambiar solo los 3 primeros segundos. Con los Trial Reels (cuando la
  cuenta los tenga), 2-3 versiones del mismo Reel. Un tipo de gancho que gana en 4 temas distintos pasa a regla.
