# Un regalo en cada Reel (desde el 14-12-2026, petición de Pol)

**Por qué**: csf-94 (el calendario) prometió una plantilla gratis y se disparó: más de 200 comentarios y 10.000
visualizaciones. La promesa hace que la gente se quede hasta el final (retención) y comente (señal fuerte), e
Instagram lo reparte más. Desde hoy, **todos los Reels** (no solo los retos) llevan un regalo útil que se pide
comentando una palabra.

## Regla n.º 0 (17-12-2026, Pol): solo regalos que valgan la pena
"Si fem regals que no serveixen per res, la gent al final no comentarà." Cada regalo tiene que ser **elaborado y muy
útil**: algo que la persona usaría de verdad y guardaría (una herramienta interactiva que calcula SU caso, una plantilla
que se rellena y guarda el progreso, una guía de 1 página con números concretos). Prueba: ¿lo pagaría alguien 2-3 €?
¿Lo usaría más de una vez? Si la respuesta es no, **ese Reel va sin regalo** (CTA de envío o de seguir la cuenta) y no
se gasta tiempo en hacerlo. Nunca regalos de relleno (un PDF que repite el vídeo, una lista genérica).
Los retos siempre llevan plantilla doble (interactiva + imprimir), como el calendario (`docs/formula-calendario.md`).

## Reglas
1. **Regalo real y útil**, ligado al tema del Reel, que funcione en el móvil. Mejor una herramienta interactiva
   (`docs/plantillas/<nombre>.html`, tema claro, misma estructura que `calendario.html`) que un PDF. Cifras calculadas
   con código y comprobadas; "orientativo" y fecha de los datos cuando dependan de impuestos, tipos o precios.
2. **Promesa al principio y pago al final**: en la escena 1 o 2, en texto y en voz ("Al final te regalo la
   calculadora"); en el cierre, "Comenta PALABRA y te la envío gratis". Es un bucle abierto: no lo regales antes.
3. **Palabra única por Reel**: corta, sin tildes, fácil de escribir (ALQUILER, HIPOTECA, SUELDO, INTERES…), distinta
   de las ya usadas en `respuestas/claves.json`. Se aceptan faltas en las de 8+ letras.
4. **Caption**: línea `📩 Comenta PALABRA y te envío <regalo> gratis por privado.` antes de los hashtags.
5. **Registro en `respuestas/claves.json`** (antes de que el Reel se publique), con:
   `palabra`, `regalo` ("tu calculadora de alquilar o comprar"), `web` y/o `recurso` (PNG), `web_desc` (qué hace,
   una frase), `uso` (solo PNG: cómo usarlo) y, si se quiere, `cierre` (pregunta propia para el privado).
   Los retos mantienen `reto`. `"todos": true` si en ese Reel se quiere contestar cualquier comentario.
6. **Probar el regalo** antes de enviar el Reel a Pol: abrir la página (Playwright, móvil 390×844), mirar que
   calcula bien y se ve entera.
7. Nunca condicionar el regalo a seguir la cuenta (normas de spam); la invitación a seguir va al final, sin condición.
8. Bitcoin y productos: el regalo explica o protege (checklist de seguridad, calculadora de comisiones), **nunca**
   recomienda comprar nada.

**Reutilizar (Pol, 14-12-2026)**: si dos Reels tratan el mismo tema, se puede reutilizar un regalo ya hecho siempre que
aporte valor y sea interesante para ese Reel (misma `web`/`recurso` en claves.json, con su propia palabra).

## Banco de regalos por pilar (ideas; reutiliza los que ya existan)
| Pilar | Regalo |
|---|---|
| Ahorro y hábitos | retos (plantillas), presupuesto 50/30/20 interactivo, calculadora de fondo de emergencia |
| Vivienda | alquilar o comprar, cuánta hipoteca te puedes permitir, gastos de comprar un piso (checklist + cálculo) |
| Inversión | interés compuesto (aportación mensual → resultado), "antes de invertir" (checklist) |
| Deuda y crédito | coste real de un préstamo o de pagar a plazos, salir de deudas (bola de nieve) |
| Finanzas personales | cuánto vale tu hora, sueldo bruto a neto (orientativo, con fecha) |
| Mitos y errores | checklist de 1 página con los errores y la alternativa |
| Mercados / actualidad | resumen de 1 página con las cifras clave y qué significan para ti |
| Cripto | checklist de seguridad (frase de recuperación, estafas típicas) |

Las respuestas por privado y en público son automáticas (`tools/responder_comentarios.py`, `docs/respuestas.md`);
en TikTok se contesta en público y se manda a Instagram (`tools/tiktok_comentarios.py`).
