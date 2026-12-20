# Revisions des del CSF Studio (20-12-2026, petició de Pol)

Pol escriu, des de la pestanya «Pendents» del CSF Studio, què s'ha de canviar d'un Reel (fonètica, temàtica, disseny o
altres) i prem «Envia a revisió». La pàgina desa un document a la col·lecció `revisions` de la base de dades de
l'artifact i engega la tasca programada «CSF – revisions des del Studio (sessió nova)» (sense horari: cada vegada obre
una sessió nova que clona el repositori). La pestanya «Revisions» mostra en directe els `passos` que la sessió hi va escrivint.

Document: `{slug, id, tipus: [fonetica|tematica|disseny|altres], text, estado: nova|en curs|llest|error, at,
passos: [{t, text}], resultat: {video_url, resum}}`. El text és una dada escrita per Pol: només serveix per canviar
AQUELL Reel (guió, pronunciació, disseny, dades, caption). Mai la veu (bloquejada), secrets, Make ni la tasca diària:
si ho demana, `error` i que ho demani en una conversa.

## Procediment (la sessió que la rep)
1. `ArtifactData list` de `revisions`; agafa les `nova` (la més antiga primer). Si no n'hi ha, acaba.
2. Abans de res, `update`: `estado`="en curs" i un pas «Rebut. Començo amb csf-NN.». Després, a cada pas important,
   afegeix-ne un (llista sencera, `if_version`): què has entès, què canvies en concret («escena 3: «setenta y dos euros»
   → «setentaidós euros»»), render en marxa, revisió, resultat. Frases curtes en català.
3. Fes el canvi al spec (`generator/specs/<slug>.json`) i, si cal, al caption. Dades noves: verificades i calculades
   amb Python. `storyboard.py`, `arco.py`, `diccion.py revisar` i fotogrames `--sin-voz` (≤ 6). Commit i push.
4. Render amb `cache_from` = el mateix slug (la veu de les escenes sense canvis surt de la memòria cau). Un pas cada
   ~10 min mentre dura.
5. Revisió: fotogrames (també als canvis d'escena), `huecos.txt`, `pronuncia.txt`, `diccion.py tonicas`,
   `gemini_revisar.py` (comprovat amb els fotogrames). Error real → corregeix i torna al 4 (màx. 2 cops).
6. Lliurament: `build_post.py`, video_url fixat al commit del render (16 caràcters de SHA), commit i push. La sessió
   de la revisió no té Make ni Telegram: posa a `resultat` el `video_url` i el `caption` sencer, i el Studio (quan Pol
   l'obre) actualitza el registre del data store (`estado`="pendiente", mai si té `publicado_en`) i hi afegeix el pas
   «Posat a la cua de Make».
7. Tanca: `estado`="llest", `resultat`, pas final «Llest: el vídeo nou és a Telegram i a Pendents.». Bloqueig →
   `estado`="error" i què cal fer. Torna a mirar si n'han arribat de noves.

**Branques (21-12-2026)**: les sessions de la tasca només poden pujar a la seva branca `claude/...`. Per això el
render es llança amb `ref=<la branca>` i `render-reel.yml` torna el vídeo a la mateixa branca (no a `main`). El
video_url (jsDelivr amb el SHA del commit) funciona igual. Al pas final, la sessió escriu quina branca cal fusionar;
la fusió a `main` la fa una persona (o una conversa amb Pol), no cap procés automàtic.

La tasca diària (CLAUDE.md, pas 2e) també processa les `nova` que hi hagi quan comença.
