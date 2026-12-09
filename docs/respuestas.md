# Respuestas automáticas a comentarios (desde el 09-12-2026, petición de Pol)

> **Desde el 09-12-2026 se prueba ManyChat** (respuesta inmediata; decisión de Pol). Pol crea en ManyChat una automatización
> por reto (Reel concreto + su palabra). Cada reto nuevo: en el mensaje de revisión de Telegram va el bloque
> **"ManyChat:"** con la palabra, la respuesta pública y el mensaje privado (formato abajo, "Textos para ManyChat") y
> se manda el PNG de la tabla. El workflow de GitHub (`responder-comentarios.yml`, cada 5 min) queda de respaldo: salta
> los comentarios que la cuenta ya ha contestado, así que no duplica si ManyChat responde también en público. Si ManyChat
> funciona bien unos días, se desactiva el workflow.

## Textos para ManyChat (uno por reto)
- Disparador: comentario en ESE Reel que contiene `PALABRA` (y también `RETO`).
- Respuesta pública (activar "responder al comentario"): `¡Enviada! 📩 Mira tus mensajes privados.`
- Mensaje privado: `¡Aquí tienes la plantilla del <reto>! 📩 Imprímela y marca cada casilla al ahorrar. Un reto nuevo
  cada día en @capital.sin.filtros. Contenido informativo, no es asesoramiento financiero.` + la imagen PNG de la tabla
  + un botón "Descargar PDF" con `https://raw.githubusercontent.com/dineroaldescubierto15-blip/csf-media/main/posts/recursos/<id>.pdf`.


Cada Reel con plantilla tiene **su propia palabra** (para saber qué plantilla enviar cuando hay varios vídeos activos).
Quien la comenta en ese Reel recibe, en menos de ~5-15 minutos:
- un **mensaje privado** con el enlace a la plantilla de su reto (respuesta privada oficial de Instagram: 1 por
  comentario y solo durante los 7 días siguientes al comentario);
- una **respuesta pública** a su comentario: "¡Enviada! 📩 Mira tus mensajes privados." (más comentarios en el vídeo).

"RETO" funciona como comodín en todos los Reels de la lista. Solo se responde en los Reels propios.

## Piezas
- `respuestas/claves.json`: slug → palabra, nombre del reto y plantilla (PDF de `posts/recursos/`).
- `tools/responder_comentarios.py`: lee los comentarios, responde y no guarda nada de nadie ("ya respondido" se sabe
  porque la cuenta ya contestó al comentario). En el registro de GitHub (público) solo salen cuentas por Reel.
- `.github/workflows/responder-comentarios.yml`: cada 5 minutos (y a mano, con la opción de solo contar).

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
