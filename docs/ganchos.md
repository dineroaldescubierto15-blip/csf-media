# Ganchos y retención: lo que dicen los estudios (20-12-2026, petición de Pol)

Pol pidió leer 7 guías sobre ganchos de Instagram (Selfstorming, CreatorFlow, Wheeler, CreatorsJet, Growy, Hootsuite,
Zaps) y aplicar lo útil a todos los Reels. Esto **se suma** a `docs/viralidad.md` §0-§0b, `docs/formula-calendario.md`
y las reglas de gancho de `docs/series.md`; no las sustituye. `tools/storyboard.py` comprueba los puntos marcados con ✔.

Fiabilidad: casi todo son blogs de empresas que venden herramientas. Los únicos datos a escala son los de Growy
(300.000 ganchos, «breakout» = 10 % mejor de su nicho; correlación, no causa) y un análisis de 8 Reels de CreatorFlow
(orientativo). Las cifras de «el 85 % ve sin sonido» o «<20 % de saltos es bueno» no tienen fuente primaria: no las usamos.

## 0. Recerca a fons del 20-12-2026 (manda sobre el resto de este archivo)
Informe completo (privado, fuera del repo): «Ganxos per a Reels de finances». Base: 71 Reels propios con su tasa de
salto, 1.972 vídeos del nicho, datos de plataforma y estudios académicos. Lo esencial:
- Lo que más pesa no es el tipo de gancho en abstracto, sino que sea **concreto** y **creíble para alguien que viene a
  aprender**: el público de la marca castiga lo que suena a alarma, a sermón o a noticia ajena.
- Datos propios (correlación, n pequeño): retos 49,7 % de salto (n=12) frente a 67,8 % del resto (n=59); la tasa de
  salto va ligada al alcance (−0,65). Fuera de los retos: resultado primero vrel 1,88 (n=5); marco de ganancia 1,49 (n=6)
  frente a pérdida 0,89 (n=36); actualidad 0,59 y 75 % de salto (n=11); «Mito:» 0,76 (n=8).
- Las cifras de Growy («300.000 ganchos», «×3», «−11 % mayúsculas») **no se han podido verificar**: se mantienen como
  orientación, no como hechos. Lo de ≤ 18 sílabas no se relaciona con el salto en nuestros datos (n=59): se queda como
  regla de claridad.

## 0a. Gancho directo (22-12-2026, Pol; manda en la escena 1)
Pregunta o frase directa con consecuencia para quien mira, demostrada con una cifra en pantalla en el fotograma 0 y pagada en la
escena 2. Ejemplos: «¿Por qué no deberías comprar lotería?» (+ «98 de 100 pierden dinero»), «¿Por qué pierdes dinero con la
tarjeta?», «Tienes 1 entre 100.000 de que te toque el Gordo», «Si cobras en 14 pagas, esto te interesa». Siempre con datos
verdaderos y calculados; ≤ 18 sílabas en la voz. Modelo: `generator/specs/csf-130_reel-por-que-no-comprar-loteria.json`.

## 0b. Fórmulas nuevas (21-12-2026, Pol; de un repositorio de skills de Instagram revisado, MIT)
**Prueba E9 (decisión de Pol: «ho hauríem de provar com a mínim»)**, 1 de cada 4 Reels que no sean reto, alternando con control:
- **Primera persona verdadera**: «He hecho los números de…», «Este error me habría costado 3.200 €». La marca puede hablar
  de lo que ha calculado o comprobado ella misma. **Nunca** inventar una experiencia personal («perdí 18.000 €», «mi
  sueldo»): la voz es sintética y sería un testimonio falso (engaña al público y lo prohíbe la publicidad). Un caso de
  otra persona, en tercera persona y con fuente (E5).
- **«Nadie te cuenta…»**: solo si va seguido de un hecho verificable con fuente en pantalla. Sigue prohibido el tono de
  conspiración («los bancos no quieren que sepas»).
- **Fecha límite real**: «Hasta el 31 de diciembre puedes…» con la fecha oficial citada. La urgencia inventada sigue prohibida.
En el spec: `plan.experimentos` con "E9" y `plan.ganxo_tipus` = "primera_persona" | "nadie_te_cuenta" | "fecha_limite".

**Fórmulas que encajan sin prueba** (añádelas al test de 3 ganchos): «El sustituto» (esto sustituye a X por Y €),
«Permiso» (no necesitas X para…), «Antes/después en pantalla» (se enseña el cambio y luego se explica), «Lista con
favorito» (5 cosas…, la n.º 3 es la que nadie usa; serie Top 5).

**Texto en pantalla ≠ voz**: el texto de pantalla se escribe aparte, ≤ 6 palabras, más seco que la frase dicha.

**Responder con un Reel**: si una pregunta se repite en nuestros comentarios, el Reel responde a ese comentario (Pol
elige «Responder con un Reel» al publicar; en el spec `plan.responde_a` con el texto del comentario). Es un gancho ya
escrito con demanda demostrada.

**Radar (lunes)**: al leer los vídeos que más se salen del nicho, clasifica su gancho con estas fórmulas (Confesión de
coste, Orden negativa, Nadie te cuenta, Sustituto, Colapso de tiempo, Recibos, Mal/bien, Filtración, Roba esto, Si te
pasa X, Lista con favorito, Objeción, Antes/después, Llamada a un grupo, Fracasos, Pregunta literal, A vs B, Demo en
frío, Fecha límite, Permiso, Empezar a media frase, Refrán invertido, Estadística, Revelación, Resultado ajeno,
Superlativo) y anota en `nicho/conclusiones.json` cuáles dominan en español.

## 1. Reglas del gancho (por orden de evidencia)
1. **Retos: «CIFRA €. Solo + acción cotidiana.» en el fotograma 0**, cifra en ganancia y el objeto de la regla a la
   vista («Solo mirando el calendario» es la mejor variante). Propia + nicho (series/retos ×1,3-1,4).
2. **Fuera de los retos, contraste interno: dos datos que chocan en ≤ 2 frases** («420 € para caprichos. Y aun así,
   ahorras.»). Es la forma por defecto. Propia (los 5 mejores no-reto lo llevan) + curiosidad (académica).
3. **Resultado o consecuencia primero**; nunca contexto, saludo ni «oye», «el otro día». Propia + nicho.
4. **Ganancia o curiosidad por defecto.** Si el tema es una pérdida, dale la vuelta («esto te devuelve», «aun así
   ahorras») o conviértelo en **«error que cuesta X € + el arreglo en una frase»**. Nunca una pérdida sola.
5. **Ninguna noticia de mercado como gancho**: la noticia va dentro; el gancho es lo que significa para quien mira
   («tu hipoteca, 58 € más al mes», no «el BCE sube los tipos»).
6. **Preguntas, solo de paradoja o con cifra** («Si bitcoin es tan escaso, ¿por qué se desploma?»). Nada de «¿Sabías
   que…?» retórico ni preguntas que filtran («¿Tienes hipoteca variable?»: 78 % de salto).
7. **Nada de «Mito:» ni «Nunca…» de entrada.** El mito puede ir dentro si el gancho es el dato que lo desmonta.
   (El nicho dice lo contrario del aviso útil: lo mide E1 reformulado.)
8. **«Me toca» con una situación concreta** («Si cobras 1.500 €…»), no con «tú» en cada frase.
9. **Cifra o palabra clave grande; subtítulo pequeño y secundario** (voz + clave en pantalla ayuda; repetir toda la
   voz como elemento principal, no: principios de Mayer).
10. **Responde pronto el «¿cómo?» del gancho (antes del 40 %) y guarda para el final un pago mayor ya prometido en la
   escena 2** (la cifra final, la versión fácil o el regalo). Así se resuelve el choque entre «respuesta antes del 40 %»
   y «pagar la promesa al final» (csf-94 lo hace).
11. **Nada que la marca o la CNMV no permitan** (guía «Finfluencers», 25-05-2026): urgencia, «secreto», «nadie te
   dice», rentabilidades, «duplica», «el mejor».
12. **Frases propias, no plantillas copiadas del nicho** (las más usadas rinden peor por saturación).
- Máximo 2 tipos combinados en un gancho. Nuestro formato (voz en off + gráficos) no necesita cara si el fotograma 0
  ya lleva la cifra y el hueco de información se abre en ~1,5 s.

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
  una pregunta, nunca un resumen ni «hoy hablamos de…». Instagram solo enseña **los primeros ~125 caracteres** antes de
  «más»: el gancho y la palabra clave caben ahí (compruébalo con `len()`).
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
- **Etiqueta cada spec**: `plan.ganxo_tipus` (resultado, contraste, dato, pregunta-paradoja, caso, A/B, error+arreglo,
  reto) y `plan.marc` (ganancia / pérdida / neutro); `tools/experimentos.py` los usa.
- **Tamaño de muestra**: la tasa de salto varía ~12 puntos entre Reels. Con 5 por grupo solo se ven diferencias de
  ~20 puntos (lectura preliminar); para adoptar, ≥ 10 por grupo, y ≥ 20 si la diferencia es < 15 puntos. Métricas
  siempre a la misma edad del Reel (72 h) y el alcance en vrel (contra la mediana de los Reels de esos días).
- Probar ganchos: mismo tema, duración y franja; cambiar solo los 3 primeros segundos. Con los Trial Reels (cuando la
  cuenta los tenga), 2-3 versiones del mismo Reel. Un tipo de gancho que gana en 4 temas distintos pasa a regla.
