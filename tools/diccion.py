#!/usr/bin/env python3
"""Dicción de la voz en off: revisa el guion antes de renderizar y escucha el Reel después.

  python3 tools/diccion.py revisar generator/specs/<slug>.json
      Antes de renderizar. Avisa de lo que la voz csf puede leer mal en "voz":
      cifras con dígitos, símbolos (% € $ & + /), siglas en mayúsculas, palabras en inglés y grafías ambiguas.
      Propone la grafía fonética de docs/pronunciacion.md. En la escena: "voz" = grafía fonética (lo que se dice),
      "texto" = grafía normal (lo que se lee en los subtítulos).
  python3 tools/diccion.py aplicar generator/specs/<slug>.json
      Reescribe "voz" con las grafías del diccionario y guarda la grafía normal en "texto" (si no la tenía).
  python3 tools/diccion.py tonicas <slug>       (después del render) tónica de las cifras: avisa de "DIEZ mil".
  python3 tools/diccion.py escuchar <slug>      (necesita faster-whisper y num2words)
      Después del render. Transcribe posts/<slug>/reel.mp4 en español y lo compara con el guion palabra a palabra:
      lo que el reconocedor no entiende igual suele ser una palabra mal pronunciada, una sigla mal leída o un número
      dicho de otra forma. Revisa cada diferencia; no confirma la sílaba tónica (eso se cuida con la ortografía:
      tildes correctas, frases cortas y la palabra clave al final de la frase).
"""
import json, re, sys, pathlib, unicodedata

ROOT = pathlib.Path(__file__).resolve().parent.parent
# Grafías fonéticas probadas con la voz csf (prueba del 08-12-2026, ver docs/pronunciacion.md).
FON = {
    "ITV": "i te uve", "ITP": "i te pe", "IVA": "iva", "IRPF": "i-erre-pe-efe", "IPC": "i pe ce",
    "SMI": "ese eme i", "BCE": "Banco Central Europeo", "TAE": "tae", "TIN": "tin", "ETF": "e te efe", "ETFs": "e te efes",
    "S&P": "ese pe", "MyInvestor": "mai invéstor", "OCU": "ocu", "INE": "ine", "NSA": "Agencia de Seguridad Nacional",
    "FGD": "Fondo de Garantía de Depósitos", "RACE": "Real Automóvil Club", "IA": "inteligencia artificial", "UE": "unión europea",
    "EE. UU.": "Estados Unidos", "IBEX": "íbex", "MSCI": "eme ese ce i", "DAC8": "dac ocho",
    "BTC": "bitcoins", "PIB": "pib", "IBI": "ibi", "IVTM": "impuesto de circulación", "ERE": "ere",
    "SEPE": "sepe", "DNI": "de ene i", "NIF": "nif", "CNMV": "ce ene eme uve", "OK": "okey", "Nvidia": "envidia", "NVIDIA": "envidia",
}
MARCAS = {"nvidia", "envidia", "apple", "microsoft", "tesla", "amazon", "google", "meta", "netflix", "revolut",
          "myinvestor", "mai", "trade", "openbank", "spotify", "ikea", "zara", "mercadona", "inditex"}
EN = {"bio": "perfil", "trading": "tráding", "crypto": "cripto", "online": "onláin", "app": "aplicación", "stock": "stock"}

def norm(s):
    s = unicodedata.normalize("NFD", s.lower())
    return "".join(c for c in s if unicodedata.category(c) != "Mn")

NUM = set("""cero uno dos tres cuatro cinco seis siete ocho nueve diez once doce trece catorce quince dieciséis
diecisiete dieciocho diecinueve veinte veintiún veintiuno veintiuna veintidós veintitrés veinticuatro veinticinco veintiséis
veintisiete veintiocho veintinueve treinta cuarenta cincuenta sesenta setenta ochenta noventa cien ciento doscientos
doscientas trescientos trescientas cuatrocientos cuatrocientas quinientos quinientas seiscientos seiscientas setecientos
setecientas ochocientos ochocientas novecientos novecientas mil millón millones coma""".split())

def cifras_compuestas(v):
    """[(cifra, palabra que la sigue o "")] para cifras de 2 o más palabras ("setenta y dos", "dos mil")."""
    toks = re.findall(r"[\wáéíóúüñÁÉÍÓÚÜÑ]+|[.?!…,;:]", v)
    # "setentaidós", "treintaiocho"…: la última parte ya va junta (forma correcta); cuenta como cifra
    juntas = lambda t: bool(re.fullmatch(r"(?:ciento|(?:dos|tres|cuatro|seis|sete|ocho|nove)cientos|quinientos)?(treinta|cuarenta|cincuenta|sesenta|setenta|ochenta|noventa)i\w+", t.lower()))
    NUMX = NUM | {t.lower() for t in toks if juntas(t)}
    out, k = [], 0
    while k < len(toks):
        if toks[k].lower() in NUMX:
            j = k
            while j + 1 < len(toks) and (toks[j + 1].lower() in NUMX or (toks[j + 1].lower() == "y" and j + 2 < len(toks) and toks[j + 2].lower() in NUMX)):
                j += 2 if toks[j + 1].lower() == "y" else 1
            run = toks[k:j + 1]
            if len([t for t in run if t.lower() != "y"]) >= 2:
                sig = toks[j + 1] if j + 1 < len(toks) else ""
                out.append((" ".join(run), sig if re.match(r"\w", sig) else ""))
            k = j + 1
        else:
            k += 1
    return out

CIENTOS = re.compile(r"\b(ciento|(?:dos|tres|cuatro|seis|sete|ocho|nove)cientos|quinientos) (?=((?:treinta|cuarenta|cincuenta|sesenta|setenta|ochenta|noventa)i\w+))", re.I)

def revisar(spec):
    avisos = []
    for i, sc in enumerate(spec["scenes"], 1):
        v = sc.get("voz", "")
        if re.search(r"\d", v): avisos.append((i, "cifra con dígitos (escríbela en letras)", v))
        for sym in "%€$&+/=@#":
            if sym in v: avisos.append((i, f"símbolo «{sym}» en la voz", v))
        for m in re.findall(r"\b[A-ZÁÉÍÓÚÑ&]{2,}[a-z]?\b|\bEE\. UU\.|\bMyInvestor\b", v):
            avisos.append((i, f"sigla o marca «{m}» → «{FON.get(m, '¿?')}»", v))
        for w in re.findall(r"\b\w+\b", v):
            if w.lower() in EN: avisos.append((i, f"palabra «{w}» (puede leerse mal) → «{EN[w.lower()]}»", v))
        # Frase de la versión fácil de los retos (prueba de variantes de Pol, 16-12-2026)
        if re.search(r"¿Mucho\?\s*Hazlo a la mitad", v):
            avisos.append((i, "usa «¿Te parece mucho? Hazlo a la mitad y son …» (la elegida por Pol; la de ahora a veces corta tras «hazlo»)", v))
        # Tónica de las cifras compuestas (Pol, 19-12-2026: "72" y "367" mal dichos en csf-116 y "32.000" en csf-113):
        # la tónica va siempre a la ÚLTIMA palabra ("setenta y DOS", "trescientos sesenta y SIETE", "treinta y dos MIL").
        # La voz solo lo hace bien si la cifra acaba la frase: nada detrás ("euros", "menos"…), solo el punto.
        for c in cifras_compuestas(v):
            junta = re.fullmatch(r"(?:ciento|(?:dos|tres|cuatro|seis|sete|ocho|nove)cientos|quinientos)?(treinta|cuarenta|cincuenta|sesenta|setenta|ochenta|noventa)i\w+", c[0].split()[-1].lower())
            if junta and c[1].lower() == "euros":   # "mil doscientos setentaiocho euros": forma correcta
                continue
            if c[1] and c[1].lower() != "por":   # "… por ciento" se queda como está
                avisos.append((i, f"cifra «{c[0]}» seguida de «{c[1]}»: acaba la frase con la cifra tras una palabra (\"Son {c[0]}.\") o junta la última parte (\"setentaidós euros\"): la tónica va a la última palabra", v))
        # Micro pausa entre la centena y el resto (Pol, 28-12-2026: «entre 300 i 65 fa una mini pausa»): escrito junto sale de un tirón
        for m in CIENTOS.finditer(v):
            avisos.append((i, f"cifra «{m[1]} {m[2]}»: escríbela junta, «{m[1]}{m[2]}», o la voz hace una micro pausa (aplicar lo hace solo)", v))
        # Marcas al principio de frase: énfasis raro (prueba a ciegas de Pol, 16-12-2026: "Nvidia ha caído…")
        for fr in re.findall(r"(?:^|[.?!…]\s+)(\w+)", v):
            if fr.lower() in MARCAS:
                avisos.append((i, f"marca «{fr}» a principio de frase: muévela (\"Este año, {fr} …\" o al final)", v))
    return avisos

def aplicar(path):
    p = pathlib.Path(path); spec = json.loads(p.read_text(encoding="utf-8")); n = 0
    for sc in spec["scenes"]:
        v = sc.get("voz", ""); nv = CIENTOS.sub(lambda m: m[1], v)
        for k in sorted(FON, key=len, reverse=True):
            nv = re.sub(r"(?<![\w&])" + re.escape(k) + r"(?![\w&])", FON[k], nv)
        if nv != v:
            sc.setdefault("texto", v); sc["voz"] = nv; n += 1
    p.write_text(json.dumps(spec, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"{n} escenas con grafía fonética")

def escuchar(slug):
    import subprocess, difflib
    import numpy as np
    from faster_whisper import WhisperModel
    from num2words import num2words
    spec = json.loads((ROOT / "generator" / "specs" / f"{slug}.json").read_text(encoding="utf-8"))
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(ROOT / "posts" / slug / "reel.mp4"), "-ac", "1", "-ar", "16000",
                          "-f", "s16le", "-"], capture_output=True, check=True).stdout
    x = np.frombuffer(raw, dtype=np.int16).astype(np.float32) / 32768
    m = WhisperModel("small", device="cpu", compute_type="int8")
    segs, _ = m.transcribe(x, language="es", beam_size=5)
    oido = " ".join(s.text for s in segs)
    def palabras(t, numeros=False):
        if numeros:
            t = re.sub(r"(\d+),(\d+)", lambda mm: f"{mm.group(1)} coma {mm.group(2)}", t)
            t = re.sub(r"\d[\d.]*", lambda mm: num2words(int(mm.group(0).replace(".", "")), lang="es"), t)
            t = t.replace("%", " por ciento").replace("€", " euros")
        return [norm(w) for w in re.findall(r"[\wáéíóúüñ]+", t)]
    esperado = palabras(" ".join(sc.get("texto") or sc["voz"] for sc in spec["scenes"]), True)
    esperado_voz = palabras(" ".join(sc["voz"] for sc in spec["scenes"]), True)
    o = palabras(oido, True)
    print("OÍDO:", oido)
    sm = difflib.SequenceMatcher(None, esperado_voz, o, autojunk=False)
    difs = [(a, b) for op, i1, i2, j1, j2 in sm.get_opcodes() if op != "equal"
            for a, b in [(" ".join(esperado_voz[i1:i2]), " ".join(o[j1:j2]))]]
    print(f"Coincidencia: {sm.ratio()*100:.1f} %")
    for a, b in difs:
        print(f"  guion «{a}»  →  oído «{b}»")
    return difs

NUMW = set("""uno una dos tres cuatro cinco seis siete ocho nueve diez once doce trece catorce quince dieciseis diecisiete
dieciocho diecinueve veinte veintiuno veintiuna veintidos veintitres veinticuatro veinticinco veintiseis veintisiete
veintiocho veintinueve treinta cuarenta cincuenta sesenta setenta ochenta noventa cien ciento doscientos doscientas
trescientos trescientas cuatrocientos cuatrocientas quinientos quinientas seiscientos seiscientas setecientos setecientas
ochocientos ochocientas novecientos novecientas mil millon millones y coma""".split())

def _f0(seg, sr=16000):
    """F0 aproximada (autocorrelación) de un trozo de voz; None si no es sonoro."""
    import numpy as np
    seg = seg - seg.mean()
    if len(seg) < 800 or np.sqrt((seg ** 2).mean()) < 1e-3: return None
    ac = np.correlate(seg, seg, "full")[len(seg) - 1:]
    lo, hi = sr // 400, sr // 70
    k = lo + int(np.argmax(ac[lo:hi]))
    return sr / k if ac[k] > 0.3 * ac[0] else None

def tonicas(slug):
    """Revisa la tónica de las cifras dichas: en español el acento principal de un número cae en su ÚLTIMA palabra
    ("diez MIL", "mil trescientos setenta y OCHO"). Mide volumen (dB) y tono (Hz) de cada palabra con las marcas de
    tiempo de Whisper y avisa si la primera palabra destaca claramente sobre la última (p. ej. "DIEZ mil").
    Es orientativo (la música de fondo molesta): cada aviso hay que escucharlo."""
    import subprocess
    import numpy as np
    from faster_whisper import WhisperModel
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(ROOT / "posts" / slug / "reel.mp4"), "-ac", "1", "-ar", "16000",
                          "-af", "highpass=f=120,lowpass=f=4000", "-f", "s16le", "-"], capture_output=True, check=True).stdout
    x = np.frombuffer(raw, dtype=np.int16).astype(np.float32) / 32768
    m = WhisperModel("small", device="cpu", compute_type="int8")
    segs, _ = m.transcribe(x, language="es", beam_size=5, word_timestamps=True)
    words = [w for s in segs for w in s.words]
    def mide(w):
        a, b = int(w.start * 16000), int(w.end * 16000); seg = x[a:b]
        db = 20 * np.log10(np.sqrt((seg ** 2).mean()) + 1e-9) if len(seg) else -99
        f0s = [f for f in (_f0(seg[i:i + 1024]) for i in range(0, max(1, len(seg) - 1024), 256)) if f]
        return db, (float(np.median(f0s)) if f0s else 0.0)
    from num2words import num2words
    def sil(t): return max(1, len(re.findall(r"[aeiouáéíóú]+", t)))
    def corte(a, b):
        seg = x[int(a * 16000):int(b * 16000)]
        db = 20 * np.log10(np.sqrt((seg ** 2).mean()) + 1e-9) if len(seg) else -99
        f0s = [f for f in (_f0(seg[i:i + 1024]) for i in range(0, max(1, len(seg) - 1024), 256)) if f]
        return db, (float(np.median(f0s)) if f0s else 0.0)
    avisos = 0
    for w in words:
        t = w.word.strip(" ,.¿?¡!%€")
        if not re.search(r"\d", t): continue
        try:
            n = float(t.replace(".", "").replace(",", ".")) if "," in t else int(t.replace(".", ""))
            dicho = num2words(n, lang="es")
        except Exception:
            continue
        ps = [p_ for p_ in dicho.replace(" y ", " ").split() if p_ not in ("punto", "coma")]
        if len(ps) < 2: continue
        tot = sum(sil(p_) for p_ in ps); dur = w.end - w.start
        a0 = w.start; b0 = a0 + dur * sil(ps[0]) / tot
        a1 = w.end - dur * sil(ps[-1]) / tot; b1 = w.end
        (d0, f0), (d1, f1) = corte(a0, b0), corte(a1, b1)
        mal = d0 - d1 >= 4 and (f1 == 0 or f0 >= f1 * 1.12)
        avisos += mal
        print(f"{w.start:6.2f} s  {t:>10} ({dicho:<40}) «{ps[0]}» {d0:5.1f} dB {f0:4.0f} Hz | «{ps[-1]}» {d1:5.1f} dB {f1:4.0f} Hz  "
              + ("<- ESCUCHAR: la tónica parece caer en la primera palabra" if mal else "ok"))
    print("Tónicas OK" if not avisos else f"{avisos} cifras para escuchar")

if __name__ == "__main__":
    if len(sys.argv) < 3: sys.exit(__doc__)
    cmd, arg = sys.argv[1], sys.argv[2]
    if cmd == "revisar":
        av = revisar(json.loads(pathlib.Path(arg).read_text(encoding="utf-8")))
        for i, q, v in av: print(f"escena {i}: {q}\n    {v}")
        print("Dicción OK" if not av else f"{len(av)} avisos"); sys.exit(1 if av else 0)
    elif cmd == "aplicar": aplicar(arg)
    elif cmd == "escuchar": escuchar(arg)
    elif cmd == "tonicas": tonicas(arg)
    else: sys.exit(__doc__)
