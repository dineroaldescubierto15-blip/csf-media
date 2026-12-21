# Estilo v3-A: interfaz clara (POR DEFECTO en todos los Reels desde el 12-12-2026, decisión de Pol)

Fondo claro #E7E7E3, tarjetas negras de interfaz (móvil, ventanas, nómina, chat, encuesta, interruptor), el dorado
#F4C542 solo en la cifra o palabra clave e indicador de pasos arriba. Movimiento suave: apariciones, contadores,
barras que se llenan, un clic suelto si ayuda. **Sin giros 3D ni sonidos extra** (Pol los probó y prefiere la versión
tranquila). Ejemplo completo y corto: `generator/specs/csf-92_reel-pareja-alquiler-proporcional-714.json`.

## En el spec
```json
"estilo": "v3a", "pasos": ["A medias", "Proporcional", "¿Cuál?"], "fondo": "none",
"subtitulos": "karaoke", "ritmo": true, "grano": true
```
El CSS lo pone `generator/reel_fx.py` una sola vez (no lo copies en las escenas: gasta tokens) y cada escena ya lleva
el fondo claro. Usa `"trans": "cut"` entre escenas (parece un solo lienzo).

## Piezas (dentro del "html" de cada escena)
- `<div data-dock="1"></div>`: indicador de pasos con el paso 1 activo (los nombres salen de `"pasos"`).
- `<div data-win="nomina_diciembre.pdf"> … </div>`: ventana negra con los tres puntos y el título (900 px).
- `<div class="v3c">`: tarjeta negra libre. `<div class="v3chip">TEXTO</div>` (y `v3chip w`): píldora.
- `<div class="v3big" style="font-size:150px">115 h</div>`: cifra dorada (fuera de tarjeta sale negra).
- `<div class="v3row"><span>Precio</span><b>1.000 €</b></div>`: fila de tabla.
- `<div class="v3bar"><i style="width:42%"></i></div>`: barra (anímala con GSAP `tl.from('#id',{width:'0%'})`).
- `<div class="v3btn y">Pagar</div>` / `v3btn n`: botones. `<div class="v3mono">`: texto de calculadora o código.
- `<div class="v3phone">…</div>`: móvil. `<div class="lst"><span class="ck">✓</span>Texto</div>`: lista con ✓.
- `<div class="dark">texto</div>`: texto negro grande sobre el fondo claro. `<div class="bub">…</div>`: burbuja de chat.
- Interruptor: `<div class="tg"><span class="on">A medias</span><span>Proporcional</span></div>`.
- Siguen valiendo `data-in`/`data-a` (wheel, punch, slam, stamp, type…), `data-icon`, `data-chart` y `TL(i)`.

## Reglas
- Fotograma 0 completo en la escena 1 (sin `data-in`) y portada legible a los 2,5 s.
- Cada escena = una pieza de interfaz que enseña lo que dice la voz; una sola idea por pantalla.
- Revisa con `--sin-voz --frames` (≤ 8 fotogramas, mosaico pequeño) antes de renderizar.

## Portada sin subtítulos (21-12-2026, Pol)
El karaoke empieza en la escena 2: en la escena 1 (portada, fotograma de 2,5 s) solo se ve el título y la tarjeta.
La voz de la escena 1 se sigue oyendo; si la escena 1 necesita subtítulos, `"subs": true` en esa escena.
