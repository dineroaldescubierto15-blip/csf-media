#!/usr/bin/env python3
"""Revisión fonética de la voz en off, palabra a palabra (14-12-2026, petición de Pol: "que totes les paraules sonin
com han de sonar"). Solo ESCUCHA: no toca la voz (VOZ BLOQUEADA).

  python3 tools/pronuncia.py <slug> [--audio archivo] [--salida archivo]

Audio: posts/<slug>/voz.wav (la voz sola, que deja reel.py con CSF_VOZ_LIMPIA=1) o, si no está, el reel.mp4 (con
música: menos fiable). Tres pruebas por palabra del guion ("voz" de cada escena):
  1. Palabra: Whisper (faster-whisper, marcas de tiempo por palabra) transcribe y se alinea con el guion. Una palabra
     que no se oye igual (cambiada, comida, montada con la siguiente) → PALABRA.
  2. Sonidos: un reconocedor de fonemas (wav2vec2 xlsr-53-espeak) escucha la ventana de cada palabra y se compara con
     los fonemas que debería tener (espeak-ng, español de España). Demasiados sonidos distintos → SONIDOS.
  3. Tónica: en palabras de 2+ sílabas, volumen y tono de cada vocal; si otra sílaba destaca claramente sobre la que
     lleva el acento → TÓNICA (p. ej. "DIEZ mil", "euribor" con la tónica en la o). Orientativo.
Nota por palabra y resumen. Código de salida: 0 = bien, 2 = hay palabras para corregir (PALABRA + SONIDOS en la misma
palabra, o 3+ avisos), 1 = error. Cada aviso se escucha y, si es real, se reescribe la grafía en "voz"
(docs/pronunciacion.md) o se cambia la frase, y se vuelve a renderizar.
Dependencias: pip install faster-whisper transformers torch num2words; apt install espeak-ng ffmpeg.
"""
import json, re, sys, pathlib, subprocess, unicodedata, difflib

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
SR = 16000
VOC = set("aeiouəɛɔ")
# alófonos que el reconocedor confunde y no cambian la palabra en español
EQ = str.maketrans({"β": "b", "ð": "d", "ɣ": "g", "ɾ": "r", "ʝ": "j", "ʎ": "j", "ɲ": "n", "ŋ": "n", "ʊ": "u", "ɪ": "i",
                    "ɛ": "e", "ɔ": "o", "ə": "e", "z": "s", "v": "b", "ʃ": "s", "x": "h", "χ": "h"})

def norm(s):
    s = unicodedata.normalize("NFD", (s or "").lower())
    return "".join(c for c in s if unicodedata.category(c) != "Mn")

def numeros(t):
    from num2words import num2words
    t = re.sub(r"(\d+),(\d+)", lambda m: f"{m.group(1)} coma {m.group(2)}", t)
    t = re.sub(r"\d[\d.]*\d|\d", lambda m: num2words(int(m.group(0).replace(".", "")), lang="es"), t)
    return t.replace("%", " por ciento").replace("€", " euros")

def palabras(t):
    """[(original, clave)] — clave sin tildes ni guiones para alinear ("i-erre-pe-efe" → "ierrepeefe")."""
    return [(w, norm(w).replace("-", "")) for w in re.findall(r"[\wáéíóúüñ-]+", numeros(t)) if w.strip("-")]

def oidas(t):
    from diccion import FON
    inv = {k.lower(): v for k, v in FON.items()}
    out = []
    for w in re.findall(r"[\w&.%€áéíóúüñ-]+", t):
        w = w.strip(".")
        if w.lower() in inv:
            out += palabras(inv[w.lower()]) if " " in inv[w.lower()] else [(w, norm(inv[w.lower()]).replace("-", ""))]
        else:
            out += palabras(w)
    return out

def ipa(w):
    r = subprocess.run(["espeak-ng", "-v", "es", "-q", "--ipa", w.replace("-", " ")], capture_output=True, text=True)
    return r.stdout.strip().replace(" ", "").replace("ː", "")

def plano(p):
    return re.sub(r"[ˈˌ.]", "", p).translate(EQ)

def silabas(p):
    """Vocales núcleo de la transcripción espeak y cuál lleva la tónica (índice) o None."""
    nuc, ton, marca = [], None, False
    prev_v = False
    for c in p:
        if c == "ˈ": marca = True; continue
        if c in VOC:
            if not prev_v:
                nuc.append(c)
                if marca and ton is None: ton = len(nuc) - 1
                marca = False
            prev_v = True
        else:
            prev_v = c in "jw" and prev_v
    return len(nuc), ton

def lev(a, b, libre=False):
    """Distancia de edición; libre=True: la mejor coincidencia de `a` dentro de `b` (los sonidos de las palabras
    vecinas que caen en la ventana no cuentan)."""
    prev = [0] * (len(b) + 1) if libre else list(range(len(b) + 1))
    for i, ca in enumerate(a, 1):
        cur = [i]
        for j, cb in enumerate(b, 1):
            cur.append(min(prev[j] + 1, cur[j - 1] + 1, prev[j - 1] + (ca != cb)))
        prev = cur
    return min(prev) if libre else prev[-1]

def f0(seg):
    import numpy as np
    seg = seg - seg.mean()
    if len(seg) < 600 or np.sqrt((seg ** 2).mean()) < 1e-3: return 0.0
    ac = np.correlate(seg, seg, "full")[len(seg) - 1:]
    lo, hi = SR // 400, SR // 70
    k = lo + int(np.argmax(ac[lo:hi]))
    return SR / k if ac[k] > 0.3 * ac[0] else 0.0

def main():
    import numpy as np
    args = sys.argv[1:]
    if not args: sys.exit(__doc__)
    slug = args[0]
    opt = lambda k: args[args.index(k) + 1] if k in args else None
    spec = json.loads((ROOT / "generator" / "specs" / f"{slug}.json").read_text(encoding="utf-8"))
    audio = pathlib.Path(opt("--audio") or (ROOT / "posts" / slug / "voz.wav"))
    if not audio.exists(): audio = ROOT / "posts" / slug / "reel.mp4"
    limpio = audio.suffix == ".wav"
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(audio), "-ac", "1", "-ar", str(SR)]
                         + ([] if limpio else ["-af", "highpass=f=100,lowpass=f=5000"]) + ["-f", "s16le", "-"],
                         capture_output=True, check=True).stdout
    x = np.frombuffer(raw, dtype=np.int16).astype(np.float32) / 32768

    # 1. Whisper con marcas de tiempo por palabra
    from faster_whisper import WhisperModel
    guion = " ".join(sc.get("voz", "") for sc in spec["scenes"] if sc.get("voz"))
    wm = WhisperModel("large-v3-turbo", device="cpu", compute_type="int8")
    def transcribe(vad):
        segs, _ = wm.transcribe(x, language="es", beam_size=5, word_timestamps=True, vad_filter=vad,
                                condition_on_previous_text=False)
        return list(segs)
    class W:  # palabra con marcas de tiempo (para el plan B)
        def __init__(self, word, start, end): self.word, self.start, self.end = word, start, end
    class S:
        def __init__(self, words): self.words = words
    try:
        segs = transcribe(False)
    except IndexError:
        # Fallo conocido de faster-whisper (find_alignment con un trozo de 0 fotogramas): frase a frase y, si una
        # frase también falla, sus palabras repartidas por letras dentro del tiempo de la frase.
        base, _ = wm.transcribe(x, language="es", beam_size=5, condition_on_previous_text=False)
        segs = []
        for sg in list(base):
            a, b = sg.start, sg.end
            try:
                sub, _ = wm.transcribe(x[int(a * SR):int(b * SR) + SR // 10], language="es", beam_size=5,
                                       word_timestamps=True, condition_on_previous_text=False)
                segs.append(S([W(w.word, a + w.start, a + w.end) for s2 in sub for w in s2.words]))
            except IndexError:
                ws = sg.text.split(); tot = sum(len(w) for w in ws) or 1; acc = 0
                segs.append(S([W(w, a + (b - a) * acc / tot, a + (b - a) * (acc := acc + len(w)) / tot) for w in ws]))
    crudas = [[w.word.strip(), w.start, w.end] for s in segs for w in s.words]
    j = []   # Whisper parte las cifras ("5." + "300", "178." + "000"): se juntan
    for w in crudas:
        pv = j[-1][0] if j else ""
        if pv and w[0][:1] in ".," and pv.rstrip(".,").endswith(w[0].strip(".,")):   # "5.300." + ".300." (eco de Whisper)
            j[-1][2] = w[2]; continue
        if (re.fullmatch(r"\d{1,3}([.,]\d{3})*[.,]?", pv) and re.fullmatch(r"[.,]?\d{3}([.,]\d{3})*[.,%€]?", w[0])
                and (pv[-1:] in ".," or w[0][:1] in ".,")):
            j[-1][0] += w[0]; j[-1][2] = w[2]
        else:
            j.append(w)
    heard = []  # (texto, clave, ini, fin): si una palabra oída da varias (una cifra), su tiempo se reparte por sílabas
    for txt, a, b in j:
        ps = oidas(txt)
        sil = [max(1, len(re.findall(r"[aeiou]+", k))) for _, k in ps]; tot = sum(sil) or 1; acc = 0
        for (o, k), n in zip(ps, sil):
            heard.append((o, k, a + (b - a) * acc / tot, a + (b - a) * (acc + n) / tot)); acc += n
    if "--debug" in sys.argv: print("CRUDAS:", [w[0] for w in crudas])
    exp = palabras(guion)
    sm = difflib.SequenceMatcher(None, [k for _, k in exp], [h[1] for h in heard], autojunk=False)
    t = [None] * len(exp); oido = [None] * len(exp)
    for op, i1, i2, j1, j2 in sm.get_opcodes():
        if op == "equal":
            for d in range(i2 - i1):
                t[i1 + d] = (heard[j1 + d][2], heard[j1 + d][3]); oido[i1 + d] = heard[j1 + d][0]
        elif j2 > j1:   # cambiadas: reparte la ventana de lo oído entre las palabras del guion
            a, b = heard[j1][2], heard[j2 - 1][3]; n = max(1, i2 - i1)
            txt = " ".join(h[0] for h in heard[j1:j2])
            for d in range(i2 - i1):
                t[i1 + d] = (a + (b - a) * d / n, a + (b - a) * (d + 1) / n); oido[i1 + d] = "≠ " + txt
    for i in range(len(t)):   # palabras no oídas: ventana entre las vecinas
        if t[i] is None:
            a = next((t[j][1] for j in range(i - 1, -1, -1) if t[j]), 0.0)
            b = next((t[j][0] for j in range(i + 1, len(t)) if t[j]), a + 0.3)
            t[i] = (a, max(a + 0.08, b)); oido[i] = "(no se oye)"

    # 2. Fonemas: CTC de wav2vec2 sobre todo el audio, una sola pasada por trozos de 20 s
    import torch
    from transformers import AutoProcessor, AutoModelForCTC
    mid = "facebook/wav2vec2-xlsr-53-espeak-cv-ft"
    proc = AutoProcessor.from_pretrained(mid); mdl = AutoModelForCTC.from_pretrained(mid).eval()
    ids, paso = [], None
    for a in range(0, len(x), 20 * SR):
        with torch.no_grad():
            lg = mdl(proc(x[a:a + 20 * SR], sampling_rate=SR, return_tensors="pt").input_values).logits[0]
        ids.append(lg.argmax(-1))
        paso = paso or (min(len(x), 20 * SR) / SR) / lg.shape[0]
    ids = torch.cat(ids).tolist()
    voc = {v: k for k, v in proc.tokenizer.get_vocab().items()}
    blank = proc.tokenizer.pad_token_id
    def fonos(a, b):
        out, prev = [], None
        for f in range(int(a / paso), min(len(ids), int(b / paso) + 1)):
            if ids[f] != prev and ids[f] != blank: out.append((voc.get(ids[f], ""), f * paso))
            prev = ids[f]
        return out

    lineas, malas, avisos = [], 0, 0
    for i, (w, k) in enumerate(exp):
        a, b = t[i]
        p = ipa(w); esp = plano(p)
        fs = fonos(max(0, a - 0.06), b + 0.06)
        rec = plano("".join(f for f, _ in fs))
        per = lev(esp, rec, libre=True) / max(1, len(esp))
        flags = []
        if oido[i] != w and norm(oido[i] or "").replace("-", "") != k:
            flags.append(f"PALABRA: oído «{oido[i]}»")
        elif oido[i] and oido[i].lower() != w.lower() and norm(oido[i]) == norm(w) and not w.isupper():
            flags.append(f"TÓNICA: Whisper escribe «{oido[i]}»")   # p. ej. "Daní": la oye con el acento en otra sílaba
        if len(esp) >= 3 and per > 0.5:
            flags.append(f"SONIDOS: /{esp}/ → /{rec}/ ({per:.0%})")
        n, ton = silabas(p)
        if n >= 2 and ton is not None and b - a > 0.15:
            nucs = [tt for f, tt in fs if f and f[0] in VOC]
            if len(nucs) == n:
                med = []
                for tt in nucs:
                    seg = x[int(tt * SR) - 800:int(tt * SR) + 1200]
                    db = 20 * np.log10(np.sqrt((seg ** 2).mean()) + 1e-9) if len(seg) else -99
                    hz = f0(seg); med.append(db + (12 * np.log2(hz / 120) if hz else 0) * 0.5)
                top = int(np.argmax(med))
                if top != ton and med[top] - med[ton] >= 4:
                    flags.append(f"TÓNICA: debería caer en la sílaba {ton + 1} de {n}; destaca la {top + 1} (+{med[top] - med[ton]:.0f})")
        if flags:
            avisos += len(flags)
            grave = any(f.startswith("PALABRA") for f in flags) and any(f.startswith("SONIDOS") for f in flags)
            malas += grave
            lineas.append(f"{a:6.2f} s  «{w}»  " + " | ".join(flags) + ("   <- CORREGIR" if grave else ""))
    ok = len(exp) - len(lineas)
    nota = 100 * ok / max(1, len(exp))
    out = [f"# Pronunciación de {slug} ({'voz sola' if limpio else 'reel.mp4 con música: menos fiable'})",
           f"Palabras del guion: {len(exp)} · sin avisos: {ok} ({nota:.0f} %) · avisos: {avisos} · para corregir: {malas}",
           "Oído (Whisper): " + " ".join(h[0] for h in heard), ""] + (lineas or ["Todas las palabras suenan como deben."])
    txt = "\n".join(out)
    print(txt)
    if opt("--salida"): pathlib.Path(opt("--salida")).write_text(txt + "\n", encoding="utf-8")
    sys.exit(2 if malas or avisos >= 3 else 0)

if __name__ == "__main__":
    main()
