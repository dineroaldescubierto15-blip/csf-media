# Respuestas automáticas a comentarios (desde el 09-12-2026, petición de Pol)

> **Sistema en uso: el workflow de GitHub** (`responder-comentarios.yml`: cada ejecución revisa cada 3 min durante ~27 min y se lanza cada 30 min; respuesta en ~3-5 min). ManyChat
> (inmediato) queda aparcado (decisión de Pol, 09-12-2026): Pol tiene cuenta creada; si se retoma, los textos están abajo.

## Textos para ManyChat (aparcado; uno por reto)
- Disparador: comentario en ESE Reel que contiene `PALABRA` (y también `RETO`).
- Respuesta pública (activar "responder al comentario"): `¡Enviada! 📩 Mira tus mensajes privados.`
- Mensaje privado: `¡Aquí tienes la plantilla del <reto>! 📩 Imprímela y marca cada casilla al ahorrar. Un reto nuevo
  cada día en @capital.sin.filtros. Contenido informativo, no es asesoramiento financiero.` + la imagen PNG de la tabla
  + un botón "Descargar PDF" con `https://raw.githubusercontent.com/dineroaldescubierto15-blip/csf-media/main/posts/recursos/<id>.pdf`.


Cada Reel con plantilla tiene **su propia palabra** (para saber qué plantilla enviar cuando hay varios vídeos activos).
Quien la comenta en ese Reel recibe, en unos 3-5 minutos:
- un **mensaje privado** con la plantilla de su reto en imagen (PNG; los PDF de GitHub no se abren en Instagram) (respuesta privada oficial de Instagram: 1 por
  comentario y solo durante los 7 días siguientes al comentario);
- una **respuesta pública** a su comentario, una de 6 frases que varían (algunas con pregunta para abrir conversación;
  lista `PUBLICAS` en `tools/responder_comentarios.py`, 13-12-2026).
- El mensaje privado lleva SIEMPRE texto con el enlace (nunca imagen: una imagen rechazada gasta la única respuesta
  privada del comentario) y acaba con una pregunta ("¿Cuánto quieres ahorrar en 2027?") y una invitación a seguir la
  cuenta sin condiciones (las normas de spam prohíben pedir seguir para recibir algo). Las respuestas las lee Pol.

"RETO" funciona como comodín en todos los Reels de la lista. Solo se responde en los Reels propios.

## Plantillas interactivas (09-12-2026, idea de Pol)
Cada uno adapta la plantilla a su caso: páginas web en `docs/plantillas/` (GitHub Pages):
- `pagate.html`: pones tu sueldo, eliges 5 % o 10 % (y 14 pagas), te calcula lo que apartas y marcas cada mes.
- `redondeo.html`: pones tu objetivo anual, apuntas lo de cada mes y ves el acumulado frente a lo que deberías llevar.
Guardan lo apuntado solo en el móvil de cada persona (localStorage) y se pueden imprimir. En `respuestas/claves.json`,
el campo `"web"` con la dirección hace que el mensaje privado lleve el enlace a la página en vez de la imagen.
Las imágenes imprimibles (`posts/recursos/*.png`) tienen huecos para rellenar a mano. Cada reto nuevo con números
que dependen de la persona (sueldo, objetivo) lleva su página (copia una de las dos y adáptala).

## Piezas
- `respuestas/claves.json`: slug → palabra, nombre del reto y plantilla (PDF de `posts/recursos/`).
- `tools/responder_comentarios.py`: lee los comentarios, responde y no guarda nada de nadie ("ya respondido" se sabe
  porque la cuenta ya contestó al comentario). En el registro de GitHub (público) solo salen cuentas por Reel.
- `.github/workflows/responder-comentarios.yml`: pasadas cada 3 minutos dentro de cada ejecución, una ejecución cada 30 minutos (y a mano, con la opción de solo contar).

## Cada reto nuevo
1. Elige una palabra corta, única y fácil de escribir, ligada al reto (SOBRES, SEMANAS, CENTIMO, PAGATE…). Que no sea una
   palabra que la gente escriba sin querer ("hola", "gracias", "primero").
2. Ponla en el vídeo (escena 2: "Al final, la plantilla gratis"; cierre: "Comenta SOBRES y te llega la plantilla gratis")
   y en el caption ("📩 Comenta SOBRES y te llega la plantilla gratis por mensaje privado.").
3. Añádela a `respuestas/claves.json` con su plantilla en el mismo commit que el post.json.

## Puesta en marcha
Comprobado el 09-12-2026: el token actual (`IG_TOKEN`, de inicio de sesión de Facebook) ya tiene `instagram_manage_comments`
e `instagram_manage_messages`, y la prueba sin enviar leyó bien los comentarios (encontró un SOBRES ya respondido).
Lo único que falta confirmar es que Meta deja enviar el mensaje privado a gente sin rol en la app (la app está en modo
desarrollo). Prueba: comenta la palabra en un Reel de la lista desde otra cuenta y espera ~5-15 min. Si el registro de
Actions → "Responder comentarios" da un error de permisos en `responder`, hay que pedir la revisión de la app (App
Review) para `instagram_manage_messages` o usar ManyChat. Al renovar el token (cada 60 días), mantén esos permisos.

## Contestar todos los comentarios de un Reel (13-12-2026, decisión de Pol)
**Desde el 25-12-2026, `"todos": true` en TODOS los Reels con regalo** (un «Completo» en csf-143 se quedó sin contestar): ponlo siempre en los nuevos. Con `"todos": true` en el Reel de `respuestas/claves.json`, se envía la plantilla a **cualquier** comentario de ese Reel,
lleve la palabra o no (mejor contestar a quien no la quería que dejar a alguien sin respuesta). Activo en csf-94
(calendario). Además, las palabras de 8 letras o más se aceptan con hasta 2 faltas ("calendatio", "calendari").

## Mensaje persuasivo de los retos (21-12-2026, opción A aprobada por Pol)
Los retos cierran el privado con `cierre_reto()` en `tools/responder_comentarios.py`: saludo con @usuario, cifra del Reel
(número final del slug o `"total"` en claves.json), reto que lo completa (`COMPLETA`), urgencia real (serie diaria hasta
el 4-1-2027 y fecha de inicio de `INICIO`; desaparece sola cuando deja de ser cierta), motivo para seguir la cuenta y
pregunta. Regla de Pol: persuasivo sí, mentir nunca. Un `"cierre"` propio en claves.json lo sustituye.

## Comentarios sin contestar (25-12-2026)
`comentarios-pendientes.yml` (cada mañana, y a mano) manda a Pol por Telegram los que han quedado sin respuesta, también dentro de los hilos, que el sistema automático no contesta. Solo lee. **Todo Reel que pida comentar una palabra necesita entrada en `respuestas/claves.json`** o que Pol conteste a mano: csf-76 pedía COMPLETO o MITAD y no la tenía. La API no deja leer los comentarios de csf-97: míralos en la app.

## Comentarios que la API no entrega (27-12-2026)
En csf-165 Instagram contaba 273 comentarios y la API devolvía unos 65 menos. Con las capturas de Pol se vio el patrón: **«Cinco» a secas no llega ni una vez**; «5» (65 veces), «Cinco gracias» o «Cinco ❤️», sí. No están ocultos: en la app se ven normales. En csf-97 (MESES) pasó igual: 28 contados y 2 leídos.
No depende de cómo se pida: 5 versiones de la API, filtros, páginas y consulta anidada dan los mismos. Tampoco es por repetirse: «Calendario» (192), «Lunes» (99) y «Fecha» (11) llegan bien. Meta no explica la causa y no se puede saber antes qué palabra fallará.
Sin el id del comentario no se puede contestar ni enviar el privado: hay que hacerlo desde la app. Lo más rápido es responder «Escribe 5 (el número) y te llega» con otra palabra o alias que sí llegue: al comentarla, la plantilla sale sola.
`comentarios_pendientes.py` avisa a Pol cada mañana si en un Reel de los últimos 3 días faltan 5 o más. Diagnóstico: workflow `diag-comentarios.yml`, `modo` = `--vias` o `--completo`.
**Norma (29-12-2026, Pol)**: la palabra para comentar nunca es un número, ni en cifra ni en letras. Comprobado ese día (contados frente a leídos): llegan CALENDARIO (243/241), LUNES (285/283), COLCHÓN (43/42), FECHA (28/28), FINDE (26/26) y EDAD (12/12); no llegan CINCO (faltan 369 en csf-165), SOBRES (40) ni MESES (29).
Los Reels de prueba del 5 pasan a CALENDARIO, los de la edad a EDAD, csf-171 y csf-205 a CALENDARIO y csf-185 a FECHA. Los números quedan como alias. Prefiere una palabra comprobada; si es nueva, mira al día siguiente que lleguen sus comentarios.

## Plantilla en dos mensajes, con botón (27-12-2026, idea de Pol; probada y ACTIVA EN csf-175)
`responder_comentarios.py` envía el primer mensaje en los Reels con `"boton": true` en `respuestas/claves.json`: invita a seguir, con «Seguir la cuenta» (abre el perfil) y «Quiero mi plantilla».
`tools/dm_boton.py --toques` corre de fondo en `responder-comentarios.yml`: cada ~3 s mira qué conversaciones han cambiado y a quien ha tocado el botón le envía la plantilla del Reel y el enlace a todas; si Instagram dice que aún no nos sigue (`is_user_follow_business`), se lo recuerda.
**Llega a todo el que lo toca, siga o no**: las normas de spam prohíben condicionar un regalo a seguir. Si Instagram rechaza los botones, sale el mensaje de siempre.
Prueba real de Pol (27-12): botones aceptados y segundo mensaje 16 s después del toque (con el bucle de 10 s). Un «BOTON» a secas no llegó por la API (mismo fallo que «Cinco»); una frase, sí.
El registro solo guarda recuentos: `con_boton` (primeros mensajes), `toques`, `siguen`, `no_siguen`. Para probar sin público: `probar-boton.yml` con `modo` = `--prueba` y la palabra BOTON.
Ampliar a todos los Reels si toca el botón ≥ 60 % de quien recibe el primer mensaje; si toca menos, vuelve el mensaje único.
**Una palabra, varios regalos (29-12-2026, Pol)**: la palabra puede repetirse; el regalo lo decide el Reel donde se comenta (principio del caption → slug → `claves.json`). `tools/comprobar_regalo.py <slug>` lo comprueba antes de que un Reel llegue a pendientes. Con botón, cada regalo tiene su texto (`boton_texto`, ≤ 20 caracteres: «Quiero el calendario», «Quiero el del cinco») y el propio toque dice cuál enviar: dos regalos distintos no pueden compartir texto. Motivo: la API devuelve sin texto nuestros mensajes con botones (`--formas`), y hasta ese día quien tocaba recibía el enlace a todas, no su plantilla.

**Prueba E19 en los Reels de prueba (29-12-2026, Pol)**: ¿el mensaje con botón trae seguidores o no sirve? Vídeos del calendario y del 5 alternados: la mitad con `"boton": true`, la otra mitad con el mensaje de siempre (los de la edad, siempre sin botón). Si se añaden vídeos nuevos de esas dos familias, sigue alternando.
La API no da los seguidores ganados por Reel: Pol los mira en la app (estadísticas de cada Reel). Apoyo automático: `probar-boton.yml` con `modo` = `--balance` (solo lee): invitados, cuántos tocan, cuántos no seguían al tocar y cuántos de esos siguen ahora. Se decide con ≥ 5 vídeos por grupo: gana el que dé más seguidores por cada 1.000 cuentas, siempre que toque el botón ≥ 60 %. Riesgo asumido: quien no toca se queda sin plantilla (Instagram solo permite un privado por comentario).

## Comentarios que la API no entrega: causa probable y plan (27-12-2026)
csf-175: Instagram contaba 7 y la API devolvía 0 por todas las vías (`diag_comentarios.py 1 --uno <id del reel>`: 6 versiones, órdenes, anidada). Causa probable, sin confirmar: la app de Meta está en **modo desarrollo** (otros desarrolladores describen la misma lista vacía sin error).
1. **Gratis**: pasar la app a modo Activo (Live), con la política `docs/privacidad.html`. Se comprueba con `--uno`: si pasan a verse los comentarios, resuelto. Es reversible.
2. **Zernio** (6 $/mes por la tercera cuenta: las 2 gratis son los TikTok de Mustang y CSF): app ya aprobada por Meta, aviso inmediato por webhook y repaso cada 10 min; automatización con `keywords` vacío (cualquier comentario) y `followGate` con `tapToUnlock: true` (= nuestro mensaje con botón, sin exigir seguir). Antes de activarla: comprobar que ve los comentarios que faltan y apagar la nuestra para no contestar dos veces.

**Resultado (27-12)**: app publicada en modo Activo y sigue igual (un «SOBRES» nuevo cuenta, pero la API no lo entrega; los «5» sí): el modo desarrollo no era la causa. Opciones gratuitas, por orden:
1. **Meta Business Suite** (herramienta de Meta, gratis, solo en ordenador): Bandeja de entrada → Automatizaciones → «Comentario a mensaje». Hasta 5 palabras por automatización, exactas (distingue mayúsculas): pon las variantes. Prueba en csf-175.
2. **ReplyRush** plan gratuito (1.500 mensajes al mes según su web): app externa con acceso a la cuenta.
3. **Webhook propio** en Cloudflare Workers (gratis; p. ej. `theChitranshM/ig-comment-dm`, sin revisar): aviso inmediato con nuestra app, pero podría perder los mismos comentarios.
Nunca dos robots contestando el mismo Reel.

**Patrón confirmado en csf-175 (28-12-2026)**: Instagram contaba 27 y entregaba 3: «Sobres... Gracias», «Sobres !!!» y «Sobres, gracias 😊». «Sobres» a secas, ninguno (unos 21). Igual que «Cinco», «Meses» y «Boton»; «Calendario», «Lunes», «Fecha» y «5» a secas sí llegan.
Salida: un comentario nuestro que pida «Sobres, gracias» (`avisar-comentarios.yml`, con el visto bueno de Pol) y, con los nombres que Pol vea en la app, una respuesta que los mencione.

## Freno cuando Instagram limita los envíos (31-12-2026)
El 30-12, con csf-167 disparado, Instagram empezó a rechazar los envíos con «(#4) Application request limit reached» (las lecturas seguían bien) y el contestador reintentaba cientos de comentarios por pasada. Ahora, al primer rechazo por límite se para y prueba con **un** comentario al cabo de 10 min y luego cada 20. La causa, medida el 31-12: la app iba al 2.388 % de su límite de llamadas por hora (cabecera `x-app-usage`), casi todo por los propios reintentos; ahora deja de enviar al llegar al 75 %. Al recuperarse envía como mucho 15 por pasada, con 4 s entre envíos, y nadie se pierde mientras el comentario tenga menos de 7 días. El registro dice `FRENO`, `pendientes de enviar` y qué envío falla (`rechazado messages` = privado, `rechazado replies` = respuesta pública).

**Modo pico (31-12-2026, Pol: «preparem el nou sistema»)**: con más de 15 personas esperando se envían hasta 30 por pasada, alternando el comentario más nuevo y el más antiguo. **Lo que manda es el tiempo de proceso** (`total_time` de `x-app-usage`), no el número de llamadas: con el token actual salen entre 25 y 50 privados por hora. Las respuestas públicas van por otro límite y casi no gastan. `respuestas/enviados.json` guarda huellas firmadas (sin datos de nadie, 8 días) para no repetir. Si los regalos llevan más de 15 min parados, aviso por Telegram con el comentario listo para fijar (de 8 a 24 h, uno cada 6 h). Para probar un solo envío: `diagnostico-envios.yml`.

## Aviso público de retraso (31-12-2026, aprobado por Pol para csf-167)
Con más de 15 regalos esperando, si el Reel tiene `"retraso": "<texto>"` en `respuestas/claves.json`, el contestador pone ese texto como respuesta pública a quien lleva
más de 30 min esperando: una vez por comentario, 8 por pasada, empezando por los que más tardarán. **No cuenta como regalo enviado**: el privado les llega igual cuando les toca.
Antes comprueba que el enlace del perfil es la página de plantillas. Un rechazo de Instagram lo para hasta la ejecución siguiente. El texto lo aprueba Pol, Reel a Reel; para pararlo, borra `"retraso"`
solo cuando ya no quede nadie esperando (si no, esos avisos contarían como respuesta y no les llegaría el privado).

## Permiso de página (1-1-2027)
El secreto **`IG_PAGE_TOKEN`** (token de la página de Facebook «Capital Sin Filtros», app CSF) sustituye a `IG_TOKEN` en todos los workflows. No caduca, pero Meta pide **renovar el acceso a los datos antes del 1-4-2027** (aviso puesto para el 22-3).
- Los privados salen por la página (`pagina()`), con `pages_messaging`: los dos primeros no gastaron `x-app-usage`. Falta medir cuántos por hora admite.
- **No cambies ni borres `IG_TOKEN`**: aunque caduque, es la clave (`CSF_FIRMA`) que firma los enlaces personales de los tableros.
- Antes de cambiar de permiso: `probar-permiso.yml` (8 comprobaciones, no publica ni envía). Make usa el mismo token en la conexión HTTP de la portada.
- Renovar: Graph API Explorer → app CSF, los mismos permisos sin `business_management` → solo la página Capital Sin Filtros y la cuenta capital.sin.filtros → Access Token Debugger «Extend» → `<id de la página>?fields=name,access_token`.
