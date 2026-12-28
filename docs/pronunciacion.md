# Pronunciación de la voz en off (desde el 08-12-2026, petición de Pol)

La voz csf lee lo que pone en `"voz"`. Las siglas, cifras y palabras en inglés se leen mal si van tal cual, así que en
`"voz"` va la **grafía fonética** (lo que se dice) y en `"texto"` la **grafía normal** (lo que se lee en los subtítulos).
La voz no se toca (VOZ BLOQUEADA): todo se arregla escribiendo el guion.

## Flujo en cada Reel
1. `python3 tools/diccion.py revisar <spec>`: avisa de dígitos, símbolos, siglas, inglés.
2. `python3 tools/diccion.py aplicar <spec>`: reescribe `"voz"` con el diccionario y guarda la grafía normal en `"texto"`.
3. Tras el render: `python3 tools/diccion.py escuchar <slug>` (faster-whisper): compara lo oído con el guion. Cada
   diferencia se escucha y se corrige (otra grafía o otra palabra) antes de enviar el Reel.
4. Tras el render: `python3 tools/diccion.py tonicas <slug>`: mide volumen y tono de la primera y la última palabra de
   cada cifra y avisa si la tónica parece ir al principio ("DIEZ mil" en vez de "diez MIL"). Es orientativo (la música
   molesta y Whisper a veces parte "1.440" en "1." y "440"): cada aviso se revisa y, si hace falta, se reescribe la frase.
   Antes: `pip install --break-system-packages faster-whisper num2words` y `export HF_HUB_DISABLE_XET=1`.

## Revisión fonética automática (14-12-2026, petición de Pol: "que totes les paraules sonin com han de sonar")
El workflow `render-reel.yml` deja `posts/<slug>/pronuncia.txt` (`tools/pronuncia.py`, sobre la voz sola): cada
palabra del guion pasa 3 pruebas: **PALABRA** (Whisper large-v3-turbo la oye igual), **SONIDOS** (un reconocedor de
fonemas compara lo dicho con los fonemas de espeak-ng) y **TÓNICA** (la sílaba acentuada destaca en volumen y tono).
Antes de enviar cada Reel, léelo: cada aviso se escucha y, si es real, se reescribe la grafía en `"voz"` o la frase y
se relanza el render. "<- CORREGIR" (PALABRA + SONIDOS en la misma palabra) = no se envía así. Solo escucha: la voz no
cambia. Local: `python3 tools/pronuncia.py <slug>` (con `reel.mp4` si no hay `voz.wav`: con música, menos fiable).
Falsos positivos vistos: tónica de "veinticinco" ante vocal ("veinticinco años") y cifras pegadas ("ciento setenta").

## Marcas al principio de frase (16-12-2026, Pol en la prueba a ciegas)
"Nvidia" a principio de frase ("Nvidia ha caído…") salió con un énfasis raro; a final de frase ("…son de Nvidia") sonó
bien. Regla: en `"voz"` escribe la marca como suena ("envidia", ya en el diccionario) y **no la pongas la primera palabra
de la frase**: "Este año, envidia ha caído…" o "Ha caído un treinta y cuatro por ciento: envidia." Vale para cualquier
marca o nombre extranjero (Apple, Microsoft, Tesla…).

## Lo que pide Pol (09-12-2026): que suene profesional
- **Siglas deletreadas letra a letra, sin que se monten**. Elegido por Pol tras escuchar `prueba-pronunciacion-2`
  (09-12-2026): **IRPF = "i-erre-pe-efe"** (con guiones; la variante 3). **S&P 500 = "ese pe quinientos" y AL FINAL DE LA FRASE**
  (variante D de `prueba-pronunciacion-3`, elegida por Pol: así la "pe" no carga la tónica). Ejemplo: "Inviertes en el
  ese pe quinientos." Nunca a mitad de frase ("Un fondo del ese pe quinientos que…").
  Para otras siglas deletreadas, la misma forma con guiones ("i-pe-ce" si "i pe ce" se monta).
- **CENTENA PEGADA AL RESTO (28-12-2026, Pol: «entre 300 i 65 fa una mini pausa»)**: "trescientos sesentaicinco" lleva 55 ms de silencio en medio. Escrito junto, **"trescientossesentaicinco euros"**, sale de un tirón
  (probado con 9 variantes y `tools/junta.py`). Vale para las cifras con centena y decena compuesta: "ochocientosochentaicuatro", "dos mil novecientossesentaidós". `diccion.py aplicar` lo hace solo; en `"texto"`, la cifra normal.
- **MISMA CIFRA DOS VECES SEGUIDAS (20-12-2026, Pol, csf-118)**: "Viernes veintinueve, veintinueve." no se entiende y suena igual.
  La segunda vez lleva una palabra distinta delante y "euros" detrás: "El viernes veintinueve, **guardas veintinueve euros**."
  (o "…, son veintinueve euros."). Vale para cualquier ejemplo "día N, N €" de los retos.
- **TÓNICA DE LAS CIFRAS COMPUESTAS (19-12-2026, prueba de Pol con 8 variantes; error muy frecuente)**: la tónica va SIEMPRE
  a la última palabra ("setenta y DOS", "trescientos sesenta y SIETE", "treinta y dos MIL"). Lo que Pol dio por bueno:
  1. la cifra cierra la frase, detrás de una palabra: "Y el número uno: los regalos. **Son trescientos sesenta y siete.**";
     "Cuatro: las fiestas. **Setenta y siete.**";
  2. si tiene que ir seguida de "euros", la última parte junta (grafía válida de la RAE): "la lotería, **setentaidós euros**".
  No valen: "setenta y dos euros", "Trescientos sesenta y siete euros.", "Treinta y dos mil menos." `tools/diccion.py
  revisar` avisa de cada cifra compuesta que no cierra la frase.
- **Tónica de los números en su sitio**: el acento principal de una cifra cae en su **última** palabra ("diez MIL",
  "mil trescientos setenta y OCHO", "trescientos cuarenta MILLONES"). Si la voz lo dice al revés, reescribe: la cifra al
  final de la frase y seguida de punto ("Al final, son diez mil."), o redondea con "unos" ("unos diez mil euros").
  En la prueba del 09-12-2026 Pol dio por buenas "diez mil", "diezmil" y el resto de cifras (1.378, 5.050, 100.000,
  340 millones, 60 %, 2027). **Nunca tildes inventadas en los números** ("diez míl" sonó mal).
- **Tónicas de las palabras**: tildes siempre correctas (euríbor, invéstor, cripto); si una palabra sale con el acento
  cambiado, se escribe con tilde o se cambia por otra.
- Todo esto se comprueba en **cada** Reel antes de enviarlo (escuchar + tónicas); si algo falla, no se envía.

## Siglas (prueba del 08-12-2026, `generator/specs/prueba-diccion.json`, comprobada con transcripción)
- **IBI se dice como palabra: «ibi» (i-bi), nunca «i-be-i»** (24-12-2026, Pol, csf-153).
| Sigla | En "voz" | Resultado |
|---|---|---|
| ITV | i te uve | Bien. "itv" tal cual sonaba "i te ibe". |
| ITP | i te pe | Bien |
| IVA | iva | Bien (se dice como palabra) |
| IRPF | i erre pe efe | Bien. Tal cual sonaba "IRDPF". |
| IPC | i pe ce | Bien |
| SMI | ese eme i | Bien |
| TAE / TIN | tae / tin | Bien (como palabra) |
| ETF | e te efe | Bien |
| S&P 500 | ese pe quinientos (al final de la frase) | Elegido por Pol el 09-12-2026 (antes "ese and pi") |
| MyInvestor | mai invéstor | Bien |
| OCU / INE | ocu / ine | Bien (como palabra) |
| BCE | **Banco Central Europeo** | "be ce e" se oía "BC": se pierde la última letra |
| FGD | **Fondo de Garantía de Depósitos** | "efe ge de" se entendía a medias |
| NSA | **Agencia de Seguridad Nacional** | "ene ese a" se oía "la INE se a" |
| RACE | **Real Automóvil Club** | "rráce" se oía "RAZ" |

Regla general: si una sigla de 3+ letras deletreadas falla, se dice el nombre completo (también se entiende mejor).
Lista completa en `FON` dentro de `tools/diccion.py`.

## Números, tónicas y énfasis
- Números siempre en letras en la voz ("mil trescientos setenta y ocho euros"); decimales con "coma".
- Porcentajes: "dos por ciento". Años: "dos mil veintisiete".
- Tónicas: tildes correctas (euríbor, invéstor). Si una palabra sale con la tónica cambiada, reescríbela con tilde.
- Énfasis: la palabra clave al **final** de la frase y frases cortas; el "." baja y cierra, "?" sube.
- Inglés: evitarlo ("bio" → "perfil"); si hace falta, grafía española ("mai invéstor").
