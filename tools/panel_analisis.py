#!/usr/bin/env python3
"""Base de la pestanya "Anàlisi i propostes" del Panell CSF (17-12-2026). Llegeix els JSON que fa tools/panel_csf.py
(carpeta FORA del repo) i hi escriu analisis.json: files {seccio: meta|avui|proposta|exit|regla, ordre, titol, text}, en català.
Les xifres surten de les dades; els textos són els del 17-12-2026: la tasca diària els ha de REVISAR i reescriure cada dia
(conclusions noves, propostes noves i l'anàlisi a fons de cada Reel que es dispari, com csf-94).
  python3 tools/panel_analisis.py <carpeta de panel_csf.py>"""
import json, statistics as st, sys
out = sys.argv[1]
R = json.load(open(out + "/reels.json")); AUD = json.load(open(out + "/audiencia.json")); C = json.load(open(out + "/cuenta.json")); SEG = json.load(open(out + "/seguidores.json"))
r = [x for x in R if x["edad_h"] >= 24]
def n(v): return f"{v:,.0f}".replace(",", ".")
def d1(v): return f"{v:.1f}".replace(".", ",")
def med(a, k):
    v = [x[k] for x in a if x.get(k) is not None]; return st.median(v) if v else 0
ret = [x for x in r if x["tipo"] == "Repte"]; alt = [x for x in r if x["tipo"] != "Repte"]
c94 = next(x for x in R if x["id"] == "csf-94"); c104 = next((x for x in R if x["id"] == "csf-104"), None)
rec = sorted(alt, key=lambda x: x["publicado"])[-10:]
crip = [x for x in r if x["pilar"] == "Cripto"]
f = {s["foto"][:10]: s["seguidores"] for s in SEG}
rows = []
def add(sec, titol, text): rows.append({"seccio": sec, "ordre": len(rows), "titol": titol, "text": text})
add("meta", "", "17 de desembre de 2026 (dades fins al 16-12)")
add("avui", "Els reptes d'estalvi fan el compte",
    f"Mediana d'un repte: {n(med(ret,'views'))} visualitzacions i {n(med(ret,'pct_visto'))} % vist ({len(ret)} Reels). "
    f"Mediana de la resta: {n(med(alt,'views'))} visualitzacions i {n(med(alt,'pct_visto'))} % vist ({len(alt)} Reels). "
    f"Un repte típic fa unes {d1(med(ret,'views')/med(alt,'views'))} vegades més visualitzacions.")
p24 = (c94["views_24h"] / c94["views"] * 100) if c94.get("views_24h") else None
if p24 is not None: add("avui", "Un Reel es decideix en les primeres 24 hores",
    f"El calendari (csf-94) ja tenia {n(c94['views_24h'])} de les seves {n(c94['views'])} visualitzacions a les 24 h ({n(p24)} %). "
    "Passa el mateix amb tots: després del primer dia gairebé no creixen. Per tant, el que mana és el ganxo dels 3 primers segons, la portada i els comentaris de la primera hora.")
add("avui", "Els vídeos que no són reptes estan estancats",
    f"Els 10 darrers que no són reptes: mediana de {n(med(rec,'views'))} visualitzacions i {n(med(rec,'pct_visto'))} % vist. "
    f"Cripto ({len(crip)} Reels): mediana de {n(med(crip,'views'))}. Cap tema fora dels reptes ha passat de 600 visualitzacions des de finals de novembre.")
add("avui", "Els seguidors arriben amb el repte que explota",
    f"Seguidors: {f.get('2026-12-12','—')} el 12-12, {f.get('2026-12-13','—')} el 13-12 (dia del calendari) i {f.get('2026-12-14','—')} el 14-12. "
    f"Després, gairebé pla: {f.get('2026-12-15','—')} el 15-12 i {f.get('2026-12-16','—')} el 16-12. Sense un repte que es comparteixi, el compte no creix.")
if c104:
    add("avui", "El repte dels findes (csf-104) va quedar a mig camí",
        f"Mateixa estructura que el calendari, però {n(c104['pct_visto'])} % vist contra {n(c94['pct_visto'])} %: el ganxo trigava més a dir la xifra i la portada era menys clara. "
        "És la prova que no n'hi ha prou amb copiar l'estructura: la xifra i l'objecte han d'entrar en el primer segon.")
sk_r, sk_a = med([x for x in ret if x.get("skip_rate") is not None], "skip_rate"), med([x for x in alt if x.get("skip_rate") is not None], "skip_rate")
if sk_r and sk_a:
    add("avui", "Als 3 segons ja es veu qui funcionarà",
        f"Instagram ja dona quanta gent passa de llarg en els 3 primers segons. Reptes: en salta un {n(sk_r)} % (mediana); la resta: un {n(sk_a)} %. "
        f"El calendari, {n(c94['skip_rate'] or 0)} %. Per sota del 50 % el Reel té opcions; per sobre del 60 %, l'algoritme el deixa de moure.")
def dist(met, br):
    rs = [x for x in AUD if x["metrica"] == met and x["desglose"] == br]; t = sum(x["n"] or 0 for x in rs)
    return {x["valor"]: 100 * (x["n"] or 0) / t for x in rs} if t else {}
fa, ea = dist("follower_demographics", "age"), dist("engaged_audience_demographics", "age")
if fa:
    jove_f = fa.get("18-24", 0) + fa.get("25-34", 0); gran_f = sum(v for k, v in fa.items() if k in ("45-54", "55-64", "65+"))
    jove_e = ea.get("18-24", 0) + ea.get("25-34", 0)
    add("avui", "Els seguidors són més grans que el públic de la marca",
        f"De 18 a 34 anys només hi ha el {n(jove_f)} % dels seguidors; de 45 anys o més, el {n(gran_f)} %. "
        f"En canvi, entre els que interactuen, els de 18 a 34 són el {n(jove_e)} %. Els reptes d'estalvi atreuen famílies i gent gran (estalviar per a l'any que ve), no només joves.")
    add("proposta", "7. Decidir per a qui parlem",
        "Dues opcions: a) acceptar el públic real (35-54 anys, famílies) i fer reptes i temes per a ells (hipoteca, fills, jubilació); b) mantenir els 18-30 i fer reptes pensats per a ells (primer sou, pis compartit, viatges). Proposta: b amb un 30 % de temes a) com a prova durant dues setmanes, i mirar quin grup dona més seguidors.")
add("avui", "La franja de les 17:00 era la pitjor",
    "Mediana més baixa en visualitzacions i en % vist; ja s'ha canviat per les 9:30. De les 9:30 encara hi ha massa pocs Reels per jutjar-la (cal arribar a 5).")
add("proposta", "1. Dos reptes al dia mentre duri l'interès pel 2027",
    "Fins a mitjans de gener la gent busca reptes per al 2027. Proposta: repte a les 9:30 i un altre a les 19:30, i el tema del dia a les 13:30. Cal que cada repte tingui una regla d'una frase i una xifra rodona; si no, millor no fer-lo.")
add("proposta", "2. Convertir els altres pilars en format 'repte'",
    "Els temes que no són reptes tenen el sostre a ~100 visualitzacions. Es poden reconvertir: 'Repte 30 dies sense delivery', 'Repte de la compra a 50 €', 'Repte de les suscripcions'... amb la mateixa fórmula: xifra anual a la portada + objecte + versió fàcil + plantilla que calcula el seu cas.")
add("proposta", "3. Apuntar la retenció dels 5 millors a la pestanya Vídeos",
    "L'API no dona la corba. Si apuntes per a csf-94, 75, 97, 65 i 104 el % als 3 s i el segon on queda el 50 %, l'anàlisi diària podrà dir exactament en quina escena marxa la gent i aplicar-ho al guió.")
add("proposta", "4. Ganxo: xifra + objecte en el primer segon, sempre",
    "Com al calendari: '5.738 euros. Només mirant el calendari.' Dues frases, menys de 18 síl·labes, la xifra en daurat i l'objecte a la pantalla des del fotograma 0. Cap Reel no s'envia si el ganxo triga més de 2,5 s a dir la xifra.")
add("proposta", "5. Portada amb la xifra gegant",
    "La portada (fotograma de 2,5 s) és el que es veu a la quadrícula i a Explorar. Proposta: xifra a tota amplada + paraula clau (p. ex. '5.738 € · calendari'), sense text petit.")
add("proposta", "6. Una segona part del calendari",
    "És el millor Reel amb molta diferència. Una continuació ('El calendari, a la meitat: 2.869 €' o 'Com no abandonar el calendari al febrer') aprofita la gent que ja el va desar i el va comentar. Quan arribis a 200 seguidors, prova'l també com a Trial Reel.")
add("exit", "Les xifres",
    f"{n(c94['views'])} visualitzacions, {n(c94['reach'])} comptes, {n(c94['pct_visto'])} % vist ({d1(c94['media_vista_s'])} s de {d1(c94['duracion_s'])} s), "
    f"{n(c94['comments'])} comentaris, {n(c94['shares'])} compartits, {n(c94['saved'])} desats, {n(c94['likes'])} m'agrada. "
    f"Per cada 1.000 comptes: {d1(c94['comments_1000'])} comentaris i {d1(c94['saved_1000'])} desats (la mediana del compte és {d1(med(r,'comments_1000'))} i {d1(med(r,'saved_1000'))}).")
add("exit", "1. Un ganxo que és una xifra i un mecanisme",
    f"'{c94['gancho']}' La xifra concreta (no rodona) desperta 'com pot ser?' i 'només mirant el calendari' promet que és fàcil. Tot entra en ~2 s i es veu a la portada.")
add("exit", "2. Una regla que la persona calcula sola",
    "Cada dia s'aparta el número del dia. Qui ho mira fa el càlcul mental del seu dia ('avui em toquen 17 €'): és interacció dins del cap, i per això retenen fins al final.")
add("exit", "3. La versió fàcil treu l'excusa",
    "'¿Te parece mucho? Hazlo a la mitad' respon l'objecció just quan apareix, i és el moment on al csf-104 es perdia gent.")
add("exit", "4. Un regal que val la pena",
    "Una plantilla que guarda el progrés i una per imprimir. 'Comenta CALENDARIO' va fer 371 comentaris: aquest senyal és el que va disparar la distribució el primer dia.")
add("exit", "5. El moment i el dia",
    "Diumenge a les 13:30 de mitjans de desembre: la gent pensa en el 2027 i té temps. Tema de temporada + dia tranquil.")
add("exit", "6. Com repetir-ho (checklist)",
    "1) Xifra no rodona + objecte en el fotograma 0. 2) Regla d'una frase que es pugui calcular de cap. 3) Versió 'a la meitat' a l'escena 3-4. 4) Regal útil promès a l'escena 2 i pagat al final amb una paraula única. 5) 7 escenes, ~80 paraules, ~30 s, sense pantalla buida. 6) Publicar-lo quan la gent planifica (diumenge, inici de mes, gener). Detall complet a docs/formula-calendario.md.")
for i, (t, x) in enumerate([
    ("Fórmula del calendari en tots els reptes", "Escena 1 amb la xifra en daurat sobre targeta negra i l'objecte que explica la regla; ganxo ≤ 18 síl·labes; mai pantalla buida."),
    ("Regals només si valen la pena", "Eina que calcula el seu cas o plantilla que guarda el progrés; si no n'hi ha cap de bona, el Reel va sense regal."),
    ("Estil v3-A", "Interfície clara, targetes negres, daurat a la xifra, moviment suau, sense girs 3D."),
    ("Bitcoin 2 cops per setmana", "Dilluns i dijous; la resta de dies, altres pilars."),
    ("Franges 9:30, 13:30 i 19:30", "La de les 17:00 es va treure el 13-12 perquè rendia la meitat."),
]):
    add("regla", t, x)
json.dump(rows, open(out + "/analisis.json", "w"), ensure_ascii=False, indent=0)
print(len(rows))
