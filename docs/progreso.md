# Progreso guardado en el enlace personal (28-12-2026, petición de Pol)

Pol: que los regalos queden guardados siempre, se puedan compartir y todo el mundo vea lo mismo sin depender del navegador. **ACTIVO desde el 29-12-2026 (probado con las páginas publicadas en Chromium y WebKit de iPhone: `probar-progreso.yml`). En dos plantillas: `calendario.html` y `calendario-versiones.html` (el reto del 5 y sus variantes).**

## Cómo va
- Cada tablero vive en `…/plantillas/<plantilla>?t=<código>`. Quien abre ese enlace, desde donde sea, ve y marca lo mismo.
- El mensaje privado lleva el enlace personal (`con_tablero` en `tools/responder_comentarios.py`). Es siempre el mismo para la misma persona y plantilla: si comenta dos veces, recupera su tablero.
- «Hacerlo con alguien» comparte el mismo tablero (`&j=1`). «Pasárselo a alguien» (`seguir.js`) comparte la plantilla vacía.
- Quien entra sin enlace estrena uno al marcar la primera casilla. El progreso antiguo del móvil entra solo en un tablero por estrenar; si el tablero ya tiene datos, se pregunta («Sumar lo que tenía en este móvil»).
- Sin conexión o con el servicio caído, se guarda en el móvil y se envía al volver. Con `API=""` en `sync.js`, todo funciona como antes.

## Piezas
`docs/plantillas/sync.js` (la parte de la página) · `servidor/progreso/` (Cloudflare Worker + base D1) · `tools/desplegar_progreso.py` + workflow `desplegar-progreso.yml` (crea la base, despliega, comprueba y activa la dirección).
Secretos de GitHub: `CLOUDFLARE_API_TOKEN` (permisos de cuenta: Workers Scripts · Edit y D1 · Edit) y `CLOUDFLARE_ACCOUNT_ID`.
Plan gratuito: 100.000 filas escritas y 5 millones leídas al día. Si se pasa, falla hasta el día siguiente y las plantillas siguen en el móvil.

## Privacidad
Se guarda un código, el nombre de la plantilla y las casillas. Ni nombre, ni usuario, ni correo, ni IP, y los registros del servicio están apagados. El código del mensaje sale de una firma con el token de Instagram: nadie puede deducir de él quién es, pero nosotros podríamos volver a calcularlo.
El enlace es la llave: quien lo tiene puede ver y cambiar el tablero (se avisa en la página). Botón «Borrar este tablero». Lo que nadie toca en 400 días se borra solo. Las calculadoras con sueldos o deudas **no** se conectan.

## Conectar otra plantilla
1. `<script src="sync.js"></script>` antes de su script. 2. `K=CSFSync.clave(K0,"nombre-corto")`. 3. `CSFSync.cambio()` al guardar y, con `CSFSync.activo()`, no escribir `#p=`. 4. `CSFSync.conecta({leer,poner,clave})` al final. Copia lo que hace `calendario.html`.
Las casillas, mejor en un objeto (`{"0-5":1}`) que en una lista: así dos personas marcando a la vez no se pisan.
