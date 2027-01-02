# Visitas y clics de la web (2-1-2027, petición de Pol)
Responde a tres preguntas: ¿entra alguien?, ¿la usa o se va?, ¿pulsa los enlaces de Trade Republic y MyInvestor?
- `docs/cuenta.js` (en `index.html` y en todas las plantillas) suma 1 a un total del día: `v.` abierta, `u.` la ha tocado, `c.<página>.<destino>.<sección>` clic. Solo totales: sin cookies, sin IP y sin el código del enlace personal (por eso no hace falta aviso de cookies; está explicado en `privacidad.html`).
- Servicio: el mismo Worker del progreso (`servidor/progreso`, tabla `clics`). `clics.yml` (03:35 UTC) → `stats/clics.*.enc`. Ver: descifrar con `CSF_CRYPTO_NOMBRE=clics` y `python3 tools/clics.py ver <nicho.json> [días]`.
- Para no contarse uno mismo: abrir una vez la web con `?yo=1` en cada navegador.
- **Prueba del orden**: la mitad de las visitas ve primero «¿Dónde guardas lo que ahorras?» (`index-a`) y la otra mitad los retos (`index-b`). Con ≥ 300 visitas por lado se decide; con menos, es una pista.
- Cuenta visitas, no personas: quien entra tres veces suma tres. Las altas solo se ven en la app de cada entidad.
- Plantilla nueva: añadir `<script src="../cuenta.js" defer></script>` antes de `</body>`.
