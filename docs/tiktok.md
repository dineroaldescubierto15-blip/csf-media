# TikTok de Capital Sin Filtros (desde el 13-12-2026, decisión de Pol)

Mismo sistema que `mustang-media`: **Zernio** (API oficial de TikTok, plan gratuito: 2 cuentas conectadas, posts sin
límite). Cada Reel que sale en Instagram se publica solo en TikTok, en público, con su texto.

## Lo que hace Pol (una vez)
1. App de TikTok: cuenta `capital.sin.filtros`, cambiar a **cuenta de empresa** (Configuración y privacidad → Cuenta),
   foto y bio como en Instagram.
2. zernio.com (la misma cuenta que Mustang si solo tiene 1 cuenta conectada; si ya tiene 2, una cuenta nueva de Zernio
   con otro correo): **Connect account → TikTok** e inicia sesión con el TikTok de CSF.
3. GitHub → repo `csf-media` → Settings → Secrets and variables → Actions → **New repository secret**:
   nombre `ZERNIO_API_KEY`, valor = la API key de Zernio (Settings → API keys; la misma que usa Mustang si es la misma
   cuenta). Nunca en el repo ni en el chat.

## Lo automático
- Workflow `tiktok-publicar.yml`, cada hora de 8 a 22 (Madrid): `tools/tiktok_publicar.py` mira los últimos Reels de
  Instagram, los empareja con `posts/<slug>/post.json` y publica en TikTok los de < 26 h que no estén en
  `tiktok/publicados.json`.
- Texto: `posts/<slug>/tiktok.txt` si existe (la tarea diaria puede escribirlo); si no, sale del caption (sin la línea
  📩, hasta 6 hashtags y el aviso legal). En los retos, "comenta PALABRA en Instagram" (la respuesta automática solo
  existe en Instagram).
- Varias cuentas de TikTok en el mismo Zernio: elige la que contiene "capital" (o el secreto/variable ZERNIO_TIKTOK_ID).
- Prueba sin publicar: lanzar el workflow con `probar = si`; ver cuentas conectadas: `cuentas = si`.

## Comentarios en TikTok (14-12-2026, petición de Pol)
TikTok no deja enviar privados por API. `tools/tiktok_comentarios.py` (dentro del workflow `responder-comentarios.yml`,
cada ~9 min) contesta **en público** a los comentarios de los retos con la palabra (o a todos si el Reel tiene
`"todos": true`) y los manda a Instagram a comentar la palabra, donde la plantilla llega sola. Vía Zernio
(`/inbox/comments/{postId}`); contestados en `tiktok/comentarios.json`. Ojo: Zernio dice que algunas acciones de
comentarios en TikTok solo van con cuentas conectadas por la app "TikTok for Business"; si responder da error, reconectar.
