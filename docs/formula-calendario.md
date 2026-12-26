# La fórmula csf-94 (el reto del calendario) — MANDA en todos los retos y se adapta al resto (17-12-2026, Pol)

> **27-12-2026**: lo que separa los éxitos del resto está en `docs/formula-exitos.md` (tablero numerado). Corrección medida con la transcripción: en csf-94 «solo» suena a los 2,7 s y «calendario» a los 3,5 s; antes lo explica la imagen.

**Por qué**: csf-94 es, con diferencia, el mejor Reel de la cuenta: 11.884 reproducciones, 8.634 de alcance, **59 % visto
de media**, 371 comentarios, 270 guardados y 86 envíos (a 16-12-2026). Retención (gráfico de Instagram, dato de Pol):
el 50 % se va entre los **6 y 7 s** y el 60 % hacia el **segundo 20**. Con la misma estructura, csf-104 (el reto del
finde) perdió el 50 % a los **3 s** y el 60 % a los 5 s (35 % visto): Instagram lo cortó tras la primera tanda (~1.400
personas). **Objetivo: retener a la mayoría durante 1/3-1/2 del vídeo**; es lo que hace que Instagram lo enseñe a más gente.

## La estructura (7 escenas, ~30 s) — copiar tal cual
| # | Tiempo | Voz (csf-94) | Pantalla | Para qué |
|---|---|---|---|---|
| 1 | 0-3 s | "Cinco mil setecientos treinta y ocho euros. Solo mirando el calendario." | Tarjeta negra con la **cifra en dorado grande** + **el objeto que explica la regla** (los 31 días) + "Retos de ahorro 2027 · N.º 9" | Cifra grande + "¿cómo?" en < 2,5 s |
| 2 | 3-6 s | "Es el reto del calendario. Al final, la plantilla gratis para hacerlo." | Nombre del reto + sello "AL FINAL: PLANTILLA GRATIS" | Promesa: motivo para quedarse hasta el final |
| 3 | 6-11 s | "La regla: guardas el número del día. Día uno, un euro. Día trece, trece euros." | El objeto otra vez, con los ejemplos marcados | La regla en una frase + 2 ejemplos (uno fácil, uno del día de hoy si se puede) |
| 4 | 11-15 s | "Un mes de treinta y un días suma cuatrocientos noventa y seis." | La suma de un mes | Escalón intermedio: la cifra crece delante de ti |
| 5 | 15-20 s | "Doce meses de dos mil veintisiete: cinco mil setecientos treinta y ocho euros." | Los 12 meses + la cifra final | Paga la cifra del gancho |
| 6 | 20-25 s | "¿Te parece mucho? Hazlo a la mitad y son dos mil ochocientos sesenta y nueve." | Interruptor Completo / A la mitad | Versión fácil: nadie se va pensando "no puedo" |
| 7 | 25-29 s | "Comenta calendario y te llega la plantilla gratis." | "COMENTA «CALENDARIO»" + plantilla | Paga la promesa: comentario + privado |

## Lo que hizo que funcionara (y lo que falló en csf-104)
1. **La palabra de la curiosidad llega antes de ~2,5 s**. csf-94: "…solo mirando el **calendario**" (~2,5 s).
   csf-104: "…**en dos mil veintisiete**. Solo los **findes**" → la curiosidad llegó a los 3,5 s, cuando ya se había ido
   el 50 %. Regla: escena 1 ≤ 18 sílabas, **sin el año en la voz** (va en pantalla). `tools/storyboard.py` lo avisa.
2. **La portada enseña la regla**: el calendario entero dentro de la tarjeta hace la pregunta "¿cómo?" sin decir nada.
   csf-104 enseñaba una cifra negra sobre gris y unos botones L-D pequeños: poco contraste, poca curiosidad.
3. **Cifra grande, redonda en la mente y en dorado sobre negro** (5.738 € > 1.661 €) y **un objeto que tiene todo el
   mundo** (el calendario, el mes, el sueldo, el móvil, la cesta de la compra…): "yo también puedo".
4. **Regalo de verdad**: plantilla interactiva que guarda el progreso + versión para imprimir. Por eso 371 comentarios.
5. **Nunca pantalla vacía**: los dos (csf-94 y csf-104) tenían un hueco de ~0,3 s a los 4,5-5 s (entre escena 1 y 2). Desde
   el 17-12-2026: `tools/storyboard.py` avisa antes de renderizar y `tools/huecos.py` mira el vídeo después
   (`posts/<slug>/huecos.txt`). Con un hueco, el Reel no se envía.

## Cómo replicarlo en otros temas (no solo retos)
La forma es: **"CIFRA GRANDE + solo haciendo ALGO COTIDIANO"** → regla en una frase → 2 ejemplos → la cifra crece →
la cifra final → versión fácil → regalo. Ejemplos de adaptación:
- Ahorro: "3.650 € solo con el café de casa" (regla: lo que cuesta el café fuera, cada día).
- Finanzas personales: "Tu hora vale 11,20 €: solo mirando tu nómina" (regalo: calculadora de cuánto vale tu hora).
- Vivienda: "48.000 € de intereses solo con mirar la letra pequeña de la hipoteca" (regalo: calculadora de hipoteca).
- Inversión: "120.000 € con 100 € al mes: solo dejando pasar el tiempo" (regalo: calculadora de interés compuesto).
Siempre: dato calculado con código, fuente en pantalla, sin prometer rentabilidades.

## Checklist antes de renderizar
- [ ] Escena 1: cifra + palabra de curiosidad en ≤ 18 sílabas, sin el año en la voz, tarjeta negra con la cifra en dorado y el objeto de la regla visible desde el fotograma 0.
- [ ] Escena 2: promesa del regalo, con la frase principal visible desde el fotograma 0 (sin hueco).
- [ ] Regla en una frase + 2 ejemplos antes de los 11 s.
- [ ] Escalón intermedio + cifra final + versión fácil ("¿Te parece mucho? Hazlo a la mitad y son…").
- [ ] Regalo elaborado y útil (ver `docs/regalos.md`), probado en el móvil.
- [ ] `storyboard.py` sin avisos de gancho ni de hueco; tras el render, `huecos.txt` = "Sin huecos".
