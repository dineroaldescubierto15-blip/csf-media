# Series de Reels y ganchos de intriga (17-12-2026, Pol)

Pol (17-12-2026), tras el análisis del nicho: le parecen bien los temas y añade:
- **los errores** ("no cometas este error", "si cometes este error…");
- **los ganchos son lo más importante**: que no dejen indiferente, que no dejen irse del vídeo y que mantengan la intriga hasta el final.

El análisis del nicho le da la razón: el gancho de **aviso/error** rinde ×1,31 sobre la media de cada cuenta y solo lo supera la serie/reto (×1,41).
El informe completo, con enlaces, es un artifact privado de Pol ("Formats virals de finances"); no se sube al repo porque sale de los datos cifrados del nicho.

## 1. Ganchos de intriga: reglas (mandan en TODOS los Reels, retos incluidos)

### Qué tiene que hacer el gancho
1. **Consecuencia primero, causa después.** Se dice lo que pasa ("le devolvieron 400 €", "acabó pagando 3.571 €"), nunca cómo ni por qué: eso es el bucle que se paga más tarde.
2. **Hueco de información.** Una cifra concreta y una pieza que falta: "…y no es el alquiler", "…el n.º 1 casi nadie lo cuenta", "te lo digo al final".
3. **Choca con lo que creen.** "Ahorrar en la cuenta te hace perder dinero."
4. **Te señala.** "Si cobras 1.500 €…", "si tienes tarjeta…", "si te casas este año…": quien lo ve tiene que pensar "esto va conmigo".
5. **Se paga exactamente lo que se promete**, y lo más tarde posible sin que se haga largo (≥ 60 % del vídeo). Es "clickbait honesto": intriga sí, mentira nunca.

### Cómo se monta
- **Re-gancho cada 3-5 s** con frases puente: "pero eso no es lo peor", "y aquí viene lo raro", "el tercero es el que más cuesta", "espera al final".
- **Forma**: ≤ 18 sílabas, dicho en ≤ 2,5 s, con cifra o pregunta, y visible ENTERO en pantalla a los 2,5 s, porque es la portada.
- **Imagen**: el objeto de la historia desde el fotograma 0, con algo tapado o a medias. Una tarjeta con "???", la cifra que gira sin parar o una casilla vacía: la imagen también deja el hueco abierto.

### Prohibido
- "Hola", "hoy te explico", "¿sabías que…?" sin cifra, contexto primero ("En 2008…") y preguntas de sí/no sin número.
- Además, lo que prohíbe la marca: "los bancos no quieren que sepas", "el secreto", urgencia inventada, prometer rentabilidades y miedo sin solución. Un error siempre lleva su arreglo.

Además (20-12-2026): qué tipo de gancho tiene más evidencia, cuántas palabras, mayúsculas y cierre con una sola
petición, en `docs/ganchos.md`.

### Test del gancho (en `plan.ganchos` de cada spec)
Escribe 3 ganchos y puntúa cada uno de 1 a 5 en:
- **Intriga**: ¿hay un hueco que obliga a quedarse?
- **Concreción**: cifra, persona o cosa concreta.
- **Me toca**: ¿quien lo ve se siente señalado?

Elige el que sume ≥ 12/15; si ninguno llega, reescríbelos. Léelo en voz alta: si suena a anuncio o a clase, no vale.

Ejemplos (de flojo a fuerte):
- "Hoy te explico la TAE" → "Este préstamo al 6 % sale más caro que el del 7 %. ¿Por qué?"
- "Consejos para ahorrar" → "Este error le cuesta 1.200 € al año a quien cobra 1.500 €."
- "El reto de los 52 sobres" → "5.050 euros. Con cien sobres." (fórmula del calendario)

## 2. Las series

Cada serie lleva:
- número de episodio en la portada ("ERRORES CON EL DINERO · N.º 3");
- la misma estructura en todos los episodios;
- regalo solo si vale la pena (`docs/regalos.md`);
- **series nuevas de la pestaña «Recerca» del Studio (23-12-2026, Pol): SIEMPRE con regalo**, porque sube la retención: se diseñan
  con él (calculadora o plantilla que guarda el progreso, `panel/recerca.json` → campo `r`), se promete en la escena 2 y se paga
  en el cierre con su palabra (`k`) en `respuestas/claves.json`. Sin regalo listo y probado, el episodio no se envía;
- palabra propia por episodio en `respuestas/claves.json`.

Lleva un registro de episodios al final de este archivo.

| # | Serie | Gancho tipo (≤ 18 sílabas) | Estructura | Regalo |
|---|---|---|---|---|
| 0 | **Retos de ahorro 2027** (ya en marcha) | "5.738 euros. Solo mirando el calendario." | fórmula del calendario | plantilla doble |
| ★ | **Tu meta en 12 meses** (elegida por Pol, 23-12-2026) | "Tu próxima Navidad, ya pagada. Por 2 euros y pico al día." | **Desde el 26-12-2026 (Pol: «tots estan en potencial baix»): cada meta es un juego**: «CIFRA. Solo + acción cotidiana» → regla de una frase → 2 ejemplos → la cifra crece hasta la meta (dato con fuente) → mitad → pregunta que se contesta con un dato propio; ~32 s, objeto a pantalla completa. Nunca «total ÷ días» (índice 43-48 frente a ~80) | plantilla propia de cada juego: `contador.html?v=…` o `casillas.html?v=…` |
| ★ | **Reto en pareja o con amigos** (elegida por Pol, 23-12-2026) | "Cada semana ponéis una cifra distinta. Y siempre suma 53." | regla → ejemplo → giro → cifra anual → pregunta para etiquetar; 40-60 s con personaje | `pareja.html?r=…` (marcador para dos o para el grupo) |
| 1 | **Errores con el dinero** (pedida por Pol) | "Este error le cuesta 1.200 € al año a Lucía." / "Si haces esto con tu nómina, pierdes 300 € al año." / "No firmes la hipoteca sin mirar esta línea." | coste del error a la vista → quién lo comete (caso en 3.ª persona) → por qué cuesta (la cuenta) → "pero lo peor es…" (re-gancho) → el arreglo en una frase → "¿Lo habías hecho?" | checklist "10 errores que te cuestan dinero" (web con casillas) o la calculadora del error concreto |
| 2 | **Te deben dinero** | "Si tu vuelo llegó 3 horas tarde, te deben 400 €." | dinero que te pertenece → caso → cuándo sí y cuándo no → cómo se reclama | plantilla de reclamación rellenable |
| 3 | **25 años del euro** (desde finales de diciembre) | "En 2002 esto costaba [X] €. Hoy, [Y]." (datos del INE) | precio de 2002 → ahora → frente a los sueldos → "¿y en 2052?" | calculadora "¿cuánto valen hoy tus euros de 2002?" |
| 4 | **¿A o B?** | Las dos opciones en pantalla: "Mitad o proporcional. Uno de los dos pierde 300 € al mes." | dilema con cifras → la cuenta de cada opción → qué cambia → "Comenta A o B" | calculadora del caso |
| 5 | **Hacienda te devuelve** | "Si pagas guardería, Hacienda te devuelve hasta [X] €." | deducción → 3 requisitos → ejemplo → dónde se marca | checklist de deducciones por comunidad |
| 6 | **Adivina la cifra** | "¿Cuánto crees que gasta cada español en Lotería? Al final te lo digo." | pregunta → 3 pistas → respuesta al final → "comenta tu número" | — (entretenimiento) |
| 7 | **Paradojas del dinero** | "Un billete de 100 € paga las deudas de todo un pueblo. ¿Dónde está el truco?" | adivinanza → historia en 15 s → solución → lección práctica | — |
| 8 | **Parecer rico vs ser rico** | "Mismo sueldo. Uno conduce 40.000 €; el otro los tiene invertidos." | dos personas → dónde están en 10 años (ejemplo, sin prometer) → matiz | calculadora "¿y si lo invirtieras?" |
| 9 | **Top 5 que no ves** | "5 gastos que te cuestan más de 1.000 € al año. El n.º 1 casi nadie lo cuenta." | cuenta atrás del 5 al 1 → el 1, la sorpresa | checklist imprimible |
| 10 | **Tu sueldo al desnudo** | "Con 1.800 € brutos te llegan… esto." | nómina real → a dónde va cada euro → neto al mes y al año → "comenta tu bruto" | calculadora de sueldo neto 2027 |
| 11 | **Historias de dinero en 30 s** | "Pagó dos pizzas con 10.000 bitcoins. Hoy serían unos 400 millones." | desenlace en portada → el momento tenso → qué pasó → lección | — |

Alternancia: el reto del día sigue fijo (prioridad 1) y los otros 2 Reels del día salen de estas series, sin repetir serie dos días seguidos. Bitcoin: lunes y jueves, mejor como "Historias" o "Errores".

## Registro de episodios
| Serie | N.º | Reel | Tema |
|---|---|---|---|
| Tu meta en 12 meses | 1 | csf-138 | Navidad 2027 pagada: 818 € (OCU) = 2,24 €/día · NAVIDAD |
| Tu meta en 12 meses | 2 | csf-139 | Reto del termómetro: lunes, miércoles y viernes, los grados de máxima (Madrid: 1.500 € a primeros de julio, +3.000 € en 2027) · PLAYA |
| Tu meta en 12 meses | 3 | csf-140 | 45 casillas: eliges un número del 1 al 45, lo guardas y lo tachas (1.035 €) · COLCHON |
| Tu meta en 12 meses | 4 | csf-141 | Matrícula: el último número de la primera que ves (1.200 € el 24-9 de media; 1.642 € en 2027) · CARNET |
| Tu meta en 12 meses | 5 | csf-142 | Pinta tu piso: 5 € = 1 cuadrito de 365; baño en enero … entrada en diciembre (1.825 €) · LLAVES |
| Tu meta en 12 meses | 6 | csf-181 | Táper: cada día que comes de táper, 4 €; con 4 por semana, 16 € y 832 € en un año (un móvil al contado); a la mitad, 416 € · TÁPER |
| Reto en pareja | 1 | csf-143 | 52 semanas cruzadas: siempre 53 €, 2.756 € · JUNTOS |
| Reto en pareja | 2 | csf-144 | Pares 2.850 € contra impares 2.888 € · PARES |
| Reto en pareja | 3 | csf-145 | Piedra, papel o tijera: 1.095 € · TIJERA |
| Reto en pareja | 4 | csf-146 | 6 amigos, 5 €/semana: 1.560 € · VIAJE |
| Reto en pareja | 5 | csf-147 | Duelo de caprichos de enero: 100 € cada uno · DUELO |
| Errores con el dinero | 1 | csf-113 | La comisión del 1 % de un fondo: ≈ 32.000 € en 30 años (versión corta, E1+E4) |
| Errores con el dinero | 2 | csf-114 | Pagar solo la cuota mínima de la tarjeta (2.000 € → 3.724 €) · TARJETA |
| Top 5 que no ves | 1 | csf-116 | Gastos de Navidad (OCU 2026): 818 € por persona; el n.º 1, regalos 367 € · LIMITE (calculadora de presupuesto) |
| 25 años del euro | 1 | csf-119 | El menú del día: como mucho 1.000 pesetas (6 €) → 14,70 € (×2,4) frente al IPC ×1,8 · cierre A/B menú o táper (E7, E8) |
| Errores con el dinero | 3 | csf-120 | Décimo compartido cobrado por uno solo: Hacienda lo ve suyo (Gordo 328.000 € netos → 82.000 € ×4) · DÉCIMO |
| Adivina la cifra | 1 | csf-121 | Lotería: Gordo 1 entre 100.000, algo ≈ 1 de cada 7; de cada 20 € vuelven 14 · SUERTE |
| Historias de dinero en 30 s | 1 | csf-122 | Sodeto 2011: 120 millones a todo el pueblo menos a Costis; Hacienda 0 € (impuesto desde 2013) |
| 25 años del euro | 2 | csf-123 | El Gordo de 2002 (300.000 €) hoy serían 540.000 €; el de hoy deja 328.000 €; el décimo, 20 € desde 2002 |
| Top 5 que no ves | 2 | csf-124 | Lo que se lleva Hacienda de cada premio de Navidad (cuarto: 0 €; Gordo: 72.000 €) · PREMIO |
| Adivina la cifra | 2 | csf-125 | Lotería: 4.100 M€ jugados, 2.870 M€ vuelven, 1.230 M€ no; impuesto hasta 187 M€ |
| Paradojas | 1 | csf-126 | El billete de 100 € que paga 500 € de deudas y vuelve a su dueño: compensar saldos · CUENTAS (herramienta de gastos en grupo) |
| Hacienda te devuelve | 1 | csf-131 | Donativos: donar 250 € te cuesta 50 € (80 % de los primeros 250 €; 40-45 % del resto), antes del 31-12 · DONAR (calculadora de donativos) (E9, idea I28) |
| Te deben dinero | 1 | csf-133 | Fianza: pasado un mes desde la entrega de llaves, genera el interés legal (LAU 36.4, 3,25 %); cierre SÍ/NO (E4) |
| Historias de dinero en 30 s | 2 | csf-134 | La paga de John D. Rockefeller 3.º (1920): 1,50 $/semana con reglas (apuntar, 20 % ahorro, 20 % donar, el padre iguala); cierre A/B (E5, E7, idea I03) |
| ¿A o B? | 1 | csf-153 | Piso para alquilar (6,5 % bruto, idealista 2T-2026) o fondo indexado mundial (9,1 % anual en 20 años, caída máx. −55,7 % y 13 años; Curvo); cierre «Comenta A o B» (E7, idea I01) |
| Errores con el dinero | 4 | csf-136 | «Sin intereses» con comisión de apertura: 600 € en 3 cuotas + 3 % (18 €) = TAE 20,1 %; cierre SÍ/NO (E1, E4) |
| Paradojas | 2 | csf-164 | Cae un 50 % y sube un 50 %: de 1.000 € a 750 €; para recuperar un −50 % hace falta +100 % (−25 % → +33 %); cierre SÍ/NO (E7) |
| Errores con el dinero | 5 | csf-166 | Ahorrar lo que sobra: sin apartar 50 €/mes faltan 6.000 € en 10 años (sin intereses); arreglo, transferencia automática el día de cobro; 20 € → 2.400 € (E1, idea I06) |
| Historias de dinero en 30 s | 3 | csf-172 | Ronald Read: gasolinero 25 años y conserje 17; 95 empresas, no vendía; casi 8 M$ al morir, 6 M$ al hospital y la biblioteca (Wikipedia, NBC); cierre SÍ/NO (E5) |
| ¿A o B? | 2 | csf-174 | 100.000 € hoy o un céntimo que se duplica 30 días: día 24 aún pierde (83.886 €), día 30 5.368.709 €; interés compuesto; cierre «Comenta A o B» (E7) |
