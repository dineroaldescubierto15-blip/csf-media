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

## Lo que pide Pol (09-12-2026): que suene profesional
- **Siglas deletreadas letra a letra, sin que se monten**: IRPF = "I, R, P, F" (no "irpf" de corrido). S&P 500 en
  inglés bien dicho o, si no, "ese pe quinientos". La grafía elegida sale de la prueba `prueba-pronunciacion-2`
  (variantes con comas, guiones, español/inglés): hasta que Pol elija, usa la variante con comas para IRPF y
  "ese pe quinientos" para el S&P 500.
- **Tónica de los números en su sitio**: el acento principal de una cifra cae en su **última** palabra ("diez MIL",
  "mil trescientos setenta y OCHO", "trescientos cuarenta MILLONES"). Si la voz lo dice al revés, reescribe: la cifra al
  final de la frase y seguida de punto ("Al final, son diez mil."), o redondea con "unos" ("unos diez mil euros").
- **Tónicas de las palabras**: tildes siempre correctas (euríbor, invéstor, cripto); si una palabra sale con el acento
  cambiado, se escribe con tilde o se cambia por otra.
- Todo esto se comprueba en **cada** Reel antes de enviarlo (escuchar + tónicas); si algo falla, no se envía.

## Siglas (prueba del 08-12-2026, `generator/specs/prueba-diccion.json`, comprobada con transcripción)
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
| S&P 500 | ese and pi quinientos | Bien |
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
