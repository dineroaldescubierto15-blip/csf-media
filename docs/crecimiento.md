# Plan de crecimiento de @capital.sin.filtros

Cuenta nueva (0 seguidores, noviembre 2026). Objetivo: crecer con contenido útil y presencia real,
**sin automatizar interacciones en cuentas ajenas** (Instagram lo trata como spam y limita el alcance o bloquea la cuenta).

## 0. Perfil desde el 09-12-2026 (aprobado por Pol: serie de retos)
- **Bio** (≤ 150 caracteres): `Finanzas sin humo para tus 20 en España.` / `Un reto de ahorro nuevo cada día 📩 Comenta RETO en cualquier reto y te llega la plantilla.` / `Informativo, no asesoramiento`
- **Fijados**: csf-65 (52 semanas), csf-75 (100 sobres) y el siguiente reto que funcione.
- **Destacada** "Retos 2027" con las tablas (PNG de `posts/recursos/`).

## 0b. Perfil desde el 27-12-2026 (manda sobre §0 y §1)
- **Nombre**: `Capital Sin Filtros | Retos de ahorro`
- **Bio** (133 caracteres): `Un reto de ahorro nuevo cada día 💸` / `Reglas de una frase, sin vivir peor` / `🎁 Todas las plantillas, gratis 👇` / `Informativo, no asesoramiento`. No digas «para seguidores»: las recibe todo el mundo.
- **Foto**: `perfil/03.jpg`. **Fijados**: csf-165, csf-118 y csf-94; cuando un «Reto en pareja» funcione, sustituye a csf-118.
- **Historias**: 1 al día, `destacadas/stories-<lunes>/01-07.jpg` (spec con `"sueltas": 1`); Pol añade la pegatina.

## 1. Perfil (hacer una vez, a mano)
- **Nombre** (campo "Nombre", sale en búsquedas): `Capital Sin Filtros | Finanzas personales`
- **Bio** (elige una; ≤ 150 caracteres):
  - A: `Finanzas claras, directas y sin humo 💡` / `Ahorro · Inversión · Vivienda · Impuestos` / `Para tus 20 en España` / `Contenido informativo, no asesoramiento`
  - B: `Tu dinero explicado sin humo.` / `Ahorro, inversión, hipoteca e impuestos en 1 minuto.` / `Para jóvenes en España 🇪🇸` / `Informativo, no asesoramiento`
  - C: `Lo que nadie te explicó del dinero, sin humo.` / `Nómina · Ahorro · Invertir · Vivienda` / `Nuevo contenido cada día` / `No es asesoramiento financiero`
- **Foto**: el logo CSF dorado sobre negro, grande y legible en pequeño.
- **Categoría**: "Educación" o "Creador de contenido digital" (cuenta profesional, para ver estadísticas).
- **Fijados** (cuando estén publicados): 1 Reel que enganche (csf-07, empezar a invertir), 1 mito (csf-05, IRPF),
  1 básico útil (csf-03, fondo de emergencia). Explican en 3 posts de qué va la cuenta.
- **Destacadas** (cuando haya historias): "Empieza aquí", "Mitos", "Ahorro".

## 2. Rutina diaria de Pol (15-20 min)
1. Aprobar/rechazar en Telegram el contenido del día.
2. Al publicarse cada post: compartirlo en historias (con encuesta o pregunta: "¿Lo sabías? Sí / No").
3. Responder **todos** los comentarios propios en la primera hora (el borrador lo puede hacer Claude, ver 3).
4. Comentar 5-10 posts de cuentas similares (finanzas personales, ahorro, vivienda en España, de 1.000 a 100.000
   seguidores) en los primeros 30-60 min tras publicarse. Para encontrarlas: buscar en Instagram "finanzas personales",
   "ahorro", "euríbor", "invertir" y mirar quién comenta en esas cuentas (ese es el público).
   Reglas del comentario: aporta algo (un matiz, una cifra con fuente, una pregunta buena), 1-3 frases, sin enlaces,
   sin "sígueme", sin pedir nada. Nunca el mismo texto dos veces.

## 3. Claude como ayudante (por Telegram, sin gastar operaciones extra)
Escribe al bot de Telegram mensajes que empiecen por:
- `comenta: <texto del post o lo que dice el vídeo> (@cuenta)` → al día siguiente recibes 2 borradores de comentario.
- `respon: <comentario que te han dejado> (post: <tema>)` → recibes un borrador de respuesta.
- `stats: <números de la semana>` (alcance, seguidores, guardados, compartidos, top posts) → Claude ajusta temas y formatos.
La tarea diaria los procesa cada mañana y te contesta por Telegram. Tú publicas a mano.
(Instagram no deja leer ni responder comentarios por API sin el permiso `instagram_manage_comments`;
si algún día se añade a la conexión de Make, se puede automatizar la parte de leer comentarios propios.)

## 4. Contenido pensado para crecer
- **El alcance a no seguidores viene de los Reels** y de que la gente envíe el post a amigos.
  Por eso: gancho en el primer segundo (texto en pantalla + voz), y CTA de "envíaselo a…" cuando el tema lo pida.
- **Series reconocibles**: "Mito o realidad", "Tu primer sueldo", "Explicado en 40 segundos", "El dato de la semana".
- **Búsqueda**: Instagram indexa el texto del caption. Primera línea con la palabra clave que la gente busca
  (Euríbor, IRPF, renta, fondo de emergencia, interés compuesto, cuenta remunerada).
- **Actualidad**: cuando hay noticia (BCE, Euríbor, IPC, renta), publicar ese mismo día; es cuando más se busca.
- **Colaboraciones**: cuando haya algo de base (~500 seguidores), proponer posts "colab" a cuentas pequeñas afines.

## 5. Medir (cada semana)
Mirar en Estadísticas: cuentas alcanzadas (seguidores vs. no seguidores), seguidores nuevos, guardados,
compartidos y reproducciones de Reels. Enviar `stats:` por Telegram. Decidir con datos tras 2-3 semanas
(p. ej. si probar días con 2 Reels).

## Borradores automáticos para posts recién publicados del nicho (22-12-2026, Pol)
`tools/comentar_nicho.py`, dentro de `responder-comentarios.yml` cada ~30 min (9-23 h): posts de ≤ 60 min de las cuentas en
español de `nicho/cuentas.json`, borrador con Gemini (secreto `GEMINI_API_KEY`), máx. 5 por tanda y 20 al día, por Telegram.
**Nunca comenta**: Pol copia y publica a mano (regla de CLAUDE.md). Estado en `nicho/comentados.json`.
