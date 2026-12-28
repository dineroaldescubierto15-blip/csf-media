# Método viral para los Reels (desde el 25-11-2026)

Este documento **manda sobre `docs/reels.md`** cuando se contradigan. Nace de la revisión del 25-11-2026: con 12
seguidores, pocas interacciones y una retención media por debajo de 10 s en vídeos de 45-58 s, el formato
"explicación completa y bonita" no funciona para crecer. Hay que hacer vídeos **más cortos, que enganchen en el
fotograma 0, den la respuesta pronto y se envíen**.

## 0. ESTRUCTURA OBLIGATORIA: el arco moderno (desde el 07-12-2026, decisión de Pol)
Fuente: el Reel de referencia que mandó Pol ("The reason your videos don't hold attention", bart.explains.ai). El arco
del colegio (planteamiento → nudo que sube → clímax en medio → desenlace) es demasiado lento para el móvil: Facebook
midió que la gente mira una publicación unos 1,7 s en el móvil y la mayoría se va antes de que la historia "suba".
Objetivo n.º 1 de Pol desde el 07-12-2026: **seguidores**, y para eso, retención.

Tres movimientos (el tercero es el que casi nadie hace):
1. **Empieza a 70, no a 0.** Los primeros 5 s tienen que sentirse como caer en una historia que ya ha empezado: el
   final, el resultado o el momento más tenso primero ("Día 365. Ya llevas 667 € en la hucha."). Nada de contexto.
2. **Sube a 90 entre los 3 y los 10 s.** Un contraste, una opinión contraria o un dato que choca ("Y empezaste con un
   céntimo."). Deja respirar un instante y vuelve a subir.
3. **Sin clímax en medio: picos pequeños apilados** hasta el final. Cada 3-5 s, un dato, un giro o una pregunta nueva
   (re-gancho). Nada de escenas de "explicación" planas: si una escena es baja, lleva movimiento (toma 3D, chips que
   se escriben, contador).
Además:
- **Bucle abierto**: al principio se promete algo ("al final, el truco para no abandonar") y se paga al final.
  Shakespeare lo hacía: el prólogo de Romeo y Julieta cuenta en 14 versos que mueren. Empezaba a 70.
- **Final que empalma** con el principio cuando se pueda (para que se vea dos veces).
- **Revisión antes de renderizar** ("¿dónde está mi 70, mi 90 y dónde se aplana?"): en el spec, `plan.arco` con el
  nivel de cada escena (70, 90, pico, respiro, cierre), `plan.bucle` y `plan.donde_se_aplana`; y
  `python3 tools/arco.py <spec> <curva.png>` tiene que dar "Arco OK" (mira la curva).
- **Seguidores**: el CTA alterna "Envíaselo a quien…" (alcance) con **seguir con un motivo** ("Un reto nuevo cada
  semana: sigue la cuenta"), sobre todo en las series (Retos de ahorro 2027, Mito o realidad…). Una serie reconocible
  es la mejor razón para seguir: mismo rótulo de serie en el fotograma 0 y en el cierre.

## 0b. LOS 3 PRIMEROS SEGUNDOS (13-12-2026, petición de Pol: "si marxa la gent perdem tot l'engagement")
Si se van en los 3 primeros segundos, Instagram no enseña el Reel. Además del gancho completo en el fotograma 0
(cifra o frase concreta, con la portada de 2,5 s intacta), en la ESCENA 1 de cada Reel:
1. **Movimiento desde el fotograma 0**: el elemento principal entra ya visible pero moviéndose (escala .9 → 1, un poco de
   giro o desplazamiento, ~0,4 s con `TL(0).from(...)`; nunca desde opacidad 0). Nada de pantalla quieta al empezar.
2. **Algo nuevo cada ~0,3-0,5 s** hasta los 2 s: chips, iconos o datos que aparecen al ritmo de la voz (stagger), y la
   cifra clave que late cuando se dice.
3. **Un sello o golpe hacia 1,5-1,8 s** con la idea que hace quedarse (el resultado, el contraste o la promesa), visible
   en la portada.
4. **Primer cambio de plano antes de ~3,2 s** (escena 1 corta) y un bucle abierto que se paga al final.
5. Nunca una pantalla vacía en un cambio de escena: el contenido nuevo entra en el instante 0 de su escena.
Referencias de Pol (13-12-2026): Dg4kkL3ItcQ y Dg4nN6SNMZ3 (objeto que entra de golpe, 4-5 elementos nuevos en 2 s,
sello "NO FUE SUERTE" a 2,5 s, corte a 3,2 s, barra de progreso con las partes del vídeo).
Revisión: `tools/gemini_revisar.py` mira también el gancho a 0 y 2,5 s.

## 0c. GANCHOS CON EVIDENCIA (20-12-2026, petición de Pol)
Resumen de 7 guías y de los datos de Growy (300.000 ganchos) en `docs/ganchos.md`: tipo de gancho por evidencia (dato
sorpresa, cifra, resultado primero), texto de 5-9 palabras sin mayúsculas, una sola petición en la voz del cierre,
planos largos solo sobre un «recibo» y cómo leer la curva de retención. `tools/storyboard.py` avisa de lo comprobable.

## 1. Lo que premia Instagram (con fuentes)
- Lo que Adam Mosseri (jefe de Instagram) ha dicho en público: las señales clave de los Reels son el **tiempo de
  visualización**, los **"me gusta" por alcance** y los **envíos por alcance** (sends per reach). Para llegar a gente que
  no te sigue, los **envíos por DM** son lo que más pesa. No hay pesos oficiales: no te creas cifras exactas.
- Lo que dicen los datos disponibles (de calidad media, hay que comprobarlo con nuestras estadísticas):
  - Una voz que habla en los primeros 3 s retiene más que la música sola (+11,7 % de retención a 3 s, Emplifi).
  - El texto en pantalla ayuda algo (+5 %).
  - Los Reels cortos (menos de 15-30 s) se completan más y se repiten más.
  - Los de 45-60 s tienen algo más de interacción, pero solo si ya retienen.
- Conclusión práctica para una cuenta nueva:
  - Retención y envíos antes que interacción.
  - Vídeos cortos que se vean enteros (o dos veces) y que la gente quiera mandar a alguien.

## 2. Diagnóstico de nuestros Reels (csf-07 a csf-33)
| Problema | Por qué hace perder gente | Regla nueva |
|---|---|---|
| Duran 45-58 s | Con <10 s de media, el 80 % del vídeo no lo ve nadie | 20-35 s (máx. 40 s en series) |
| El fotograma 0 está medio vacío (el título entra palabra a palabra) | El primer fotograma decide si paras de hacer scroll | Gancho **completo y quieto** en el fotograma 0; el movimiento lo da el zoom (`"ritmo"`) |
| Ganchos en pregunta genérica ("¿Podrías…?", "¿Es el café…?") | Una pregunta se responde mentalmente con "no" y sigues | Afirmación con **cifra concreta** o consecuencia para ti |
| La respuesta llega al final | Quien no aguanta no se lleva nada y no lo comparte | Respuesta antes del **40 %** del vídeo; luego, el giro |
| Pantallas con mucho texto pequeño | En el móvil no se lee y se ve "presentación" | 1 cifra grande por escena; el resto, en los subtítulos grandes |
| Subtítulos pequeños abajo | Mucha gente ve sin sonido | `"subtitulos": "karaoke"` (3 palabras grandes, la que suena en píldora dorada; estilo v2 por defecto) |
| Final largo: conclusión + "Síguenos" + aviso | Los últimos 4-5 s se van, y "síguenos" no lo pide el algoritmo | Cierre de ≤ 3 s con CTA de **envío** ("Envíaselo a quien…") |
| Temas "de manual" (fondo de emergencia, TIN vs TAE) | Útiles, pero nadie los manda a un amigo | Temas que **tocan la vida real** del público y dan un dato para discutir |
| Mismo esqueleto visual en todos | El ojo se acostumbra | Alternar formatos (sección 5) |

La voz está bloqueada (no se toca): el ritmo se gana con guiones más cortos, frases de 6-10 palabras y menos escenas
lentas, no cambiando la voz.

## 3. Reglas duras de un Reel (checklist antes de renderizar)
1. **Duración 20-35 s**: guion de **60-100 palabras** (formato Rápido 60-85, Explicado ≤ 100). Series: ≤ 110 por parte.
2. **Fotograma 0 = portada viva**: la escena 1 no lleva `data-in` (todo visible desde el principio). Contiene la cifra
   o la frase gancho en grande (≥ 150 px) y nada más que distraiga. Mira el fotograma 0 **y** el de 2,5 s (portada de Make).
3. **Primera frase**:
   - ≤ 14 palabras, dicha en ~3 s.
   - Afirmación concreta: cifra, consecuencia o contraste.
   - Nunca empieces con "Hoy te explico", "¿Sabías que…?", "En este vídeo", "Hola" ni con el nombre de la cuenta.
4. **Promesa clara en 3 s**: tiene que entenderse qué se va a llevar quien mire ("la cuenta", "el dato", "el error").
5. **Respuesta antes del 40 %**, después el giro ("¿Y con el salario mínimo?", "Pero en Madrid…").
6. **Re-gancho cada 6-8 s**: pregunta corta, "Haz la cuenta", "Ojo", "Y aquí viene lo bueno".
7. **Cambio visual cada 1,5-2,5 s**: escenas cortas (2-5 s) y `"ritmo": true` (golpe de zoom en cada escena); con `"ritmo"` el silencio entre escenas baja de 0,5 a 0,25 s.
8. **1 idea por vídeo, 1 cifra por escena**: el número va enorme y el texto pequeño queda solo para la fuente.
9. **Cierre ≤ 3 s**:
   - Remate de una frase y CTA de **envío** ("Envíaselo a quien está buscando piso").
   - El aviso legal va en pequeño en esa misma escena.
   - "Síguenos" solo de vez en cuando (o en el caption).
10. **Bucle** cuando se pueda: que la última frase empalme con la primera, para que se vea dos veces.
11. **Spec**:
    - Activa el estilo v2: `"subtitulos": "karaoke"`, `"ritmo": true` y `"grano": true`; cifras con `wheel`, 1-3 golpes `punch`/`slam`.
    - En el `plan`, añade `formato` y `por_que_se_comparte`.
12. **Datos**: igual que siempre (fuente consultada hoy, cifras calculadas con Python, fuente en pequeño en pantalla).

## 4. Banco de ganchos (adaptados a la marca: sin FOMO, sin "secretos", sin prometer)
**Desde el 17-12-2026 (Pol): ganchos de INTRIGA, reglas y test de 3 ganchos en `docs/series.md` §1** (consecuencia primero, hueco de información, te señala, se paga lo prometido; re-gancho cada 3-5 s). Mandan sobre las plantillas de abajo.
Plantillas (rellena con datos reales):
- **Cifra choque**:
  - "Para [algo normal] necesitas cobrar [cifra]."
  - "[Cifra] es lo que [algo cotidiano] te cuesta al año."
- **Contraste**:
  - "Mismo sueldo, [X] € más al mes. La diferencia es [cosa]."
  - "[A] y [B] cobran igual. Uno acaba con [X] € más."
- **Tu caso**:
  - "Si cobras [sueldo], esto es lo que te queda de verdad."
  - "Con [edad/sueldo], así se reparte tu nómina."
- **Error común**:
  - "El error de [situación] que cuesta [cifra]."
  - "Casi nadie calcula esto antes de [decisión]."
- **Mito**: "'[Frase que se oye mucho].' Es mentira, y te lo enseño con números." (Mito o realidad)
- **Haz la cuenta**:
  - "[Cifra A] entre [B]: el resultado no te va a gustar."
  - "Haz esta cuenta antes de [decisión]."
- **Actualidad**:
  - "[Noticia] cambia esto en tu bolsillo: [cifra]."
  - "Ayer [hecho con fecha]. Esto es lo que significa para ti."
- **Comparación con fuera**: "En [país] cobran [X] por lo mismo. Pero ojo con [matiz]."
- **Tiempo de vida**: "Esto son [N] horas de tu trabajo."
- **Ranking**: "3 gastos que más pesan en tu sueldo (el primero no es el que crees)."

Prohibido (marca y retención):
- "Los bancos no quieren que sepas", "el secreto", "hazte rico", urgencia inventada.
- Preguntas de sí/no sin cifra.
- Empezar con contexto ("En 2008…") en lugar de con la consecuencia.

## 5. Formatos (alternarlos; cada uno con su esqueleto)
| Formato | Duración | Esqueleto |
|---|---|---|
| **Haz la cuenta** | 20-30 s | Cifra gancho → de dónde sale (2 datos) → la cuenta en pantalla → giro → envío |
| **Mito en 20 segundos** | 15-25 s | Frase del mito → "MITO" en sello → la prueba con un número → remate |
| **Lo que cuesta de verdad** | 25-35 s | Precio que ves → lo que pagas al final → el coste escondido → consejo neutro |
| **Sueldo real** | 25-35 s | "Si cobras X brutos…" → reparto de la nómina (gráfico) → lo que queda → comparación |
| **A vs B** | 20-30 s | Dos opciones → elige → resultado en euros → matiz |
| **Actualidad en 30 s** | 25-35 s | Titular con fecha → qué cambia para ti (cifra) → qué vigilar |
| **Serie en partes** | 30-40 s c/u | Cada parte con su gancho propio y un final que deja la siguiente abierta |

## 6. Banco de temas con potencial de envío (público 18-30, España)
- **Vivienda**:
  - Cuánto hay que cobrar para alquilar sin ahogarse.
  - Cuánto ahorro hace falta para la entrada.
  - Compartir piso frente a vivir solo, en euros al año.
  - Cuánto subió el alquiler desde que tenías 18 años.
- **Sueldo**:
  - Bruto frente a neto con tu sueldo.
  - Qué se lleva cada parte de tu nómina.
  - El salario mínimo de 2026 en mano.
  - Pagas prorrateadas: ¿sí o no?
  - Primer sueldo: los 3 números que hay que mirar.
- **Gastos**:
  - Lo que cuestan de verdad las suscripciones (al año y en horas de trabajo).
  - El coste real del coche.
  - Comer fuera frente a llevar tupper en un año.
  - Black Friday: el descuento real.
- **Deuda**:
  - "Paga en 3 plazos sin intereses": cuándo sí y cuándo no.
  - Tarjeta revolving.
  - El préstamo para el móvil.
- **Impuestos**:
  - La declaración de la renta a los 20.
  - El mito del tramo del IRPF.
  - Qué pasa si vendes en Wallapop.
  - Cuánto se queda Hacienda de un premio.
- **Inversión**:
  - Interés compuesto con 50 € al mes desde los 20.
  - Comisiones de un fondo en 30 años.
  - Qué pasa si inviertes justo antes de una caída.
- **Actualidad**:
  - Euríbor.
  - BCE.
  - IPC frente a sueldo.
  - Bitcoin (solo explicar). **Desde el 27-11-2026, 1 Reel de bitcoin al día: banco propio en `docs/bitcoin.md`.**
  - Grandes empresas como el caso Nvidia.
- **Generacional**:
  - Lo que podía comprar un sueldo en 2006 frente a 2026.
  - Edad media de emancipación.
  - Cuántos años de sueldo cuesta un piso.

## 7. Lenguaje del guion
- Tú directo, frases de 6-10 palabras, una idea por frase. Verbos de acción ("haz", "mira", "fíjate").
- Muletillas que funcionan (con medida): "Haz la cuenta.", "Ojo.", "Y aquí viene lo bueno.", "Pero.",
  "¿El resultado?", "De media.", "En tu bolsillo.".
- Números en letras en la voz (regla de la voz) y en cifras enormes en pantalla.
- Cero jerga sin explicar. Si sale una sigla (TAE, IRPF), en la misma frase va lo que significa para ti.
- Nada de introducciones ni despedidas largas. Si una frase se puede quitar sin perder la idea, se quita.

## 8. Caption (para los envíos y los comentarios)
1. Primera línea: palabra clave que se busca + la cifra del gancho ("Alquiler: necesitas 3.500 € netos para…").
2. 2-4 líneas de desarrollo con la cuenta y el matiz.
3. Una **pregunta concreta** que se responda en una palabra ("¿En tu ciudad cuánto pagas por m²?").
4. CTA de envío: "Envíaselo a quien…".
5. 3-5 hashtags específicos. Al final, la línea legal fija.

## 9. Medir y ajustar
- Pide a Pol cada semana, por Telegram (`stats:`), por cada Reel:
  - Reproducciones y tiempo medio de visualización.
  - % que pasa de 3 s.
  - Envíos, guardados y seguidores ganados.
- Lo que funcione se convierte en serie; lo que no pase de 3 s, cambia de gancho, no de tema.
- Prueba A/B barata: el mismo tema con dos ganchos distintos en días distintos.

## 10. Herramientas que ayudan
| Herramienta | Para qué |
|---|---|
| `reel_fx.py` | estilo v2 (`"subtitulos": "karaoke"`, `"grano"`, `wheel`, `punch`, `slam`, `.bgword`), `"ritmo": true`, `data-chart`, `data-news`, `data-photo`, `count`, `stamp`, `type` (la cuenta escrita en pantalla) |
| `hyperframes-registry` | ~450 bloques: tipografía cinética, subtítulos animados, transiciones. Inspírate o pórtalos a una escena con GSAP (`TL(i)`) |
| `earshot` | Revisa `escucha.txt`: voz desde el segundo 0 y efectos sincronizados |
| `real-sfx` / `real-sound` | Efectos reales si los sintéticos se quedan cortos |
| `reverse-any-video` | Si Pol manda un Reel de referencia (archivo), reconstruir su estructura escena a escena y aplicarla con nuestros datos |
| `agent-reach` (solo lectura) | Leer YouTube, Reddit o X cuando el entorno tenga salida a esas webs; ahora no la tiene, se usa la búsqueda web |
| `skill-inspector` + `tools/scan_skills.py` | Escanear cualquier skill antes de instalarla (`docs/seguridad-skills.md`) |

Fuentes:
- [Reelxo, señales oficiales de Reels](https://www.reelxo.tech/blog/instagram-reels-algorithm)
- [Reeldrop, algoritmo de Reels 2026](https://www.reeldrop.io/blog/instagram-reels-algorithm/)
- [Emplifi, datos de Reels](https://emplifi.io/resources/facebook-reels-data/)
- [Socialinsider, duración de Reels](https://www.socialinsider.io/blog/instagram-reels-length/)
- [Revid, duración de Reels](https://www.revid.ai/blog/how-long-should-reel-be)
- [CapCut, pattern interrupts](https://www.capcut.com/create/pattern-interrupt-technique-short-form-video)
- Prensa sobre vídeos virales de sueldo y alquiler en España:
  - [Cronista](https://www.cronista.com/espana/economia-finanzas/una-joven-argentina-en-espana-se-decepciona-al-recibir-su-primer-sueldo-asegura-que-no-le-alcanza-ni-para-pagar-el-alquiler)
  - [Qué!](https://www.que.es/2026/06/06/trabajar-noruega-salario-asistente-infantil/)

## 11. Qué funciona y qué no (revisión del 07-12-2026)
Datos: las estadísticas automáticas están caídas desde el 26-11 (token de Instagram caducado, error 190). Pol dice que
de los últimos Reels **solo csf-65 (reto de las 52 semanas, 1.378 €)** ha funcionado; el resto, no.

Qué tenía csf-65 que no tenían los demás:
| csf-65 (funcionó) | Los demás (no funcionaron) |
|---|---|
| **Ganancia**: "un euro más cada semana → 1.378 €" | **Pérdida o miedo**: "te cuesta", "pierdes", "cae un 15 %", "Hacienda se queda" |
| **Algo que puedes hacer mañana** (un reto, con pasos) | Un dato para saber (noticia, impuesto, coste) sin acción |
| De **muy poco a mucho** (1 € → 1.378 €): sorpresa matemática | Cifras grandes ajenas (millones liquidados, precio de bitcoin) |
| Se propone a alguien ("¿lo hacemos?") y cae en fecha (propósitos de enero) | CTA "envíaselo a quien…" genérico |
| Giro útil al final (el truco de hacerlo al revés) | Final de advertencia ("ojo, no garantiza nada") |

Reglas que salen de aquí (hasta tener estadísticas que digan otra cosa):
1. **Al menos 1 de cada 3 Reels es "accionable en positivo"**: reto, hábito, truco o cuenta que el espectador puede
   aplicar ya y que acaba en una cifra que gana (no que pierde). Serie reconocible: **"Retos de ahorro 2027"**.
2. Gancho en **ganancia o curiosidad** antes que en pérdida ("Cien sobres. 5.050 €." mejor que "Esto te cuesta…").
3. Cierra con un **truco útil**, no con un aviso. El aviso legal sigue, en pequeño.
4. Bitcoin: desde el 09-12-2026, 2 por semana (lunes y jueves), con ángulos de curiosidad o historia (decisión de Pol).
   Desde el 09-12-2026, **1 reto al día** con prioridad 1 (`docs/retos.md`).
5. Calidad visual: escenas 3D reales (Blender + Poly Haven) detrás del dato cuando el tema tenga un objeto
   (`docs/skills-video.md`). Primera prueba: csf-75 (reto de los 100 sobres).
6. Cuando vuelvan las estadísticas: comparar csf-65 y csf-75 con el resto (% visto, envíos) y ajustar esta tabla.
   **Hecho el 09-12-2026** (estadísticas de nuevo en marcha): desde el 27-11, los 2 retos publicados (csf-65, csf-75)
   tienen 47 % visto de media, ~944 de alcance y 12 envíos; los 8 de bitcoin, 24 % visto, ~67 de alcance y 0 envíos;
   los otros 18, 27 % visto, ~68 de alcance y 2 envíos. csf-75 (100 sobres, toma 3D) llega al 61 % visto. Se confirma:
   reto accionable en positivo, como mínimo 1 de cada 3 Reels; bitcoin no supera al resto.

## 12. Experimentos adoptados
- **E2 (19-12-2026)**: fuera de los retos, los Reels que cierran con una palabra para comentar tuvieron una mediana de 146 reproducciones frente a 80 sin ella (5 contra 5, +82 %). Regla fija: **todos los Reels cierran con «Comenta PALABRA…»** (palabra única en `respuestas/claves.json`); con regalo útil cuando lo haya (`docs/regalos.md`) y, si no, con una pregunta de una palabra o una decisión A/B.

- **E3 (28-12-2026)**: desde el 13-12, los 12 Reels de sábado y domingo tuvieron una mediana de 513 reproducciones frente a 173 entre semana (28 Reels, +197 %). Regla fija: **el sábado y el domingo salen el reto con más potencial de la cola (13:30) y el mejor Reel del día**; al programar, guarda para el finde los de índice más alto. Ojo: en parte ya se hacía así (los mejores retos iban al finde), así que la cifra exagera el efecto del día.

## 13. Los primeros segundos mandan (28-12-2026, 94 Reels propios)
El porcentaje de gente que pasa de largo al principio (`reels_skip_rate`) es lo que más se relaciona con el alcance: correlación de rangos −0,62 (tiempo medio visto, +0,53; % visto, +0,48; duración, +0,11).
Alcance mediano: menos del 45 % pasa de largo, ~1.300 (7 Reels); 45-55 %, ~210 (24); 55-65 %, ~120 (23); más del 65 %, ~85 (40).
Bajan ese porcentaje las primeras frases «CIFRA. Solo + acción cotidiana» y «Tu X, ya pagada»; lo suben las noticias, «Nunca…», las preguntas con «¿Por qué…?» de temas ajenos y las cifras de otros.
Objetivo: por debajo del 45 %. Es una relación, no una prueba de causa: la confirma el test de ganchos con Reels de prueba.
