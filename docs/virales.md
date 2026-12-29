# Vídeos virales de cuentas pequeñas (29-12-2026, petición de Pol)

Herramienta: `tools/virales.py` (workflow `virales.yml`). Busca en YouTube y TikTok, se queda con cuentas pequeñas y vídeos muy por encima de lo normal, y mide forma, transcripción y voz. Los vídeos ajenos se borran; sus datos van cifrados.
**Se copia la estructura, nunca el guion, los personajes ni los dibujos.** Ojo con la lectura: solo vemos los que han funcionado, no los que hicieron lo mismo y fallaron. Son hipótesis para probar.

## TikTok (250 vídeos de 56 cuentas de menos de 70.000 seguidores)
| Tema | Vídeos | Cuentas | Visualizaciones (mediana) | Veces sus seguidores |
|---|---|---|---|---|
| En pareja | 26 | 13 | 435.000 | 28 |
| Entrada de un piso | 11 | 10 | 328.000 | 9 |
| Reglas del dinero | 6 | 5 | 94.000 | 18 |
| Repartir el sueldo, sobres | 63 | 20 | 14.900 | 0,4 |
| Otros retos de ahorro | 49 | 21 | 11.600 | 3 |

La mediana de «en pareja» está inflada: parte sale de búsquedas ordenadas por «me gusta». Aun así es el tema que más se repite entre los ganadores (16 de 57).

**A finales de diciembre de 2026 los que explotan son vídeos animados con un personaje, como los nuestros**: cuentas de 500 a 65.000 seguidores, de 136.000 a 4,6 millones de visualizaciones. La animación no es el problema.

### Estructura que comparten (los de 60-90 s)
1. **0-6 s · Promesa con fecha o injusticia, dicha a «tú»**: «si empezáis el 1 de enero, en diciembre…» o «uno de los dos está perdiendo». Una frase larga, sin saludo.
2. **6-10 s · Bucle**: «tiene truco, lo cuento al final».
3. **10-25 s · La regla con números**, uno por plano.
4. **25-50 s · Los problemas de verdad, uno por bloque**: diciembre es caro, uno cobra menos, se os olvida. Es lo que los separa de los nuestros: nosotros damos la regla y la cifra, ellos resuelven por qué la gente lo deja.
5. **Final · El truco prometido, la suma y «envíaselo a quien lo haría contigo»**. Nunca «comenta una palabra».

### Imagen
- Dos personajes o dos cosas que comparar. Un objeto grande por idea y una etiqueta de 2-4 palabras.
- **Fondo de color vivo que cambia en cada bloque** (saturación 130-210; la nuestra, 20-56). No es imprescindible: uno en blanco y negro pasó de 1,5 millones.
- Casi sin cortes: la imagen se transforma. Gráficos muy simples: torres de monedas, balanza, barras que suben y bajan, tabla que se tacha, dos carteras.
- También funciona, sin voz, una mano que rellena una tabla de 12 meses (18 s, casi un millón).

## YouTube Shorts (canales de menos de 1.000 suscriptores que se han disparado)
Solo hemos visto título, visualizaciones y tamaño del canal: YouTube no deja bajar los vídeos desde el servidor. Curiosidad con un objeto cotidiano: el truco de los precios en 99, el timo del cambio, cuánto dura un billete, el mismo sueldo con dos finales, parecer rico o serlo. Y **series por días** («guardo 10 € al día: día 9», 30.000 con 28 suscriptores).
La mediana por Short de esos canales es de unas 1.200 visualizaciones; la de los de 1.000 a 10.000 suscriptores, 3.200.

## YouTube largo (canales con menos de 8.000 visualizaciones de mediana)
10-25 minutos. Se salen: comparar con números (alquilar o comprar), «cómo organizo mi dinero» con plantilla, listas de 7-12 cosas y la historia de una persona. En la búsqueda, los de 15 a 21 minutos tienen una mediana de 11.900 visualizaciones; los de 8 a 15, 1.900; los de 4 a 8, 100.

## Lo que aplicamos (prueba E21)
`generator/curts.py` → `curt-01` a `curt-06`: guion propio para TikTok y Shorts, sin «Comenta», con problemas resueltos por bloques y fondos de color (`personaje.look.viu`). Salen por `tiktok/cola.json` y `youtube/cola.json` cuando Pol los apruebe.

## Voz (24 vídeos medidos, medianas)
6,7 sílabas por segundo, 9,5 sílabas de un tirón, pausas de 320 ms y final de frase −2,7 semitonos. La nuestra: 6-6,5, 11-20, 320-360 ms y **−6 a −7**. Lo que nos separa es cuánto baja al acabar cada frase. Pruebas para escuchar en `voices/laboratorio/` (`tools/veu_laboratori.py`):
generar la escena de una vez quita pausas pero no sube el final; el guion escrito como una conversación (preguntas, «pues», «y ojo») lo deja en −4,2 en un texto y −6,5 en el otro. La mejor media de los dos textos: `mixta` (conversación + frases del medio acabadas en coma), −1,4 y −5,0. Es una sola toma por versión; decide Pol de oído.
