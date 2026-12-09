# Respuestas automáticas a comentarios (desde el 09-12-2026, petición de Pol)

Cada Reel con plantilla tiene **su propia palabra** (para saber qué plantilla enviar cuando hay varios vídeos activos).
Quien la comenta en ese Reel recibe, en menos de ~30 minutos:
- un **mensaje privado** con el enlace a la plantilla de su reto (respuesta privada oficial de Instagram: 1 por
  comentario y solo durante los 7 días siguientes al comentario);
- una **respuesta pública** a su comentario: "¡Enviada! 📩 Mira tus mensajes privados." (más comentarios en el vídeo).

"RETO" funciona como comodín en todos los Reels de la lista. Solo se responde en los Reels propios.

## Piezas
- `respuestas/claves.json`: slug → palabra, nombre del reto y plantilla (PDF de `posts/recursos/`).
- `tools/responder_comentarios.py`: lee los comentarios, responde y no guarda nada de nadie ("ya respondido" se sabe
  porque la cuenta ya contestó al comentario). En el registro de GitHub (público) solo salen cuentas por Reel.
- `.github/workflows/responder-comentarios.yml`: cada 30 minutos (y a mano, con la opción de solo contar).

## Cada reto nuevo
1. Elige una palabra corta, única y fácil de escribir, ligada al reto (SOBRES, SEMANAS, CENTIMO, PAGATE…). Que no sea una
   palabra que la gente escriba sin querer ("hola", "gracias", "primero").
2. Ponla en el vídeo (escena 2: "Al final, la plantilla gratis"; cierre: "Comenta SOBRES y te llega la plantilla gratis")
   y en el caption ("📩 Comenta SOBRES y te llega la plantilla gratis por mensaje privado.").
3. Añádela a `respuestas/claves.json` con su plantilla en el mismo commit que el post.json.

## Puesta en marcha (una vez, la hace Pol)
El token de Instagram necesita dos permisos más: **instagram_business_manage_comments** (leer y responder comentarios)
e **instagram_business_manage_messages** (mensaje privado).
1. developers.facebook.com → Mis apps → la app de las estadísticas → Instagram → **Configuración de la API con inicio
   de sesión de Instagram**.
2. En "Permisos", añade `instagram_business_manage_comments` e `instagram_business_manage_messages` (si piden "acceso
   estándar", acéptalo).
3. **Generar token** al lado de @capital.sin.filtros, acepta los permisos nuevos y copia el token.
4. GitHub → csf-media → Settings → Secrets and variables → Actions → `IG_TOKEN` → Update (el mismo secreto de las
   estadísticas: sirve para las dos cosas).
5. Prueba: comenta tú la palabra en un Reel de la lista desde otra cuenta y espera ~30 min (o Actions → Responder
   comentarios → Run workflow).
Si Meta no deja enviar mensajes privados a gente sin rol en la app (modo desarrollo), el registro lo dirá: entonces hay
que pedir la revisión de la app (App Review) para `instagram_business_manage_messages`, o usar ManyChat.
