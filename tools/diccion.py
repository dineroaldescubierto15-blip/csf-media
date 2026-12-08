#!/usr/bin/env python3
"""Dicción de la voz en off: revisa el guion antes de renderizar y escucha el Reel después.

  python3 tools/diccion.py revisar generator/specs/<slug>.json
      Antes de renderizar. Avisa de lo que la voz csf puede leer mal en "voz":
      cifras con dígitos, símbolos (% € $ & + /), siglas en mayúsculas, palabras en inglés y grafías ambiguas.
      Propone la grafía fonética de docs/pronunciacion.md. En la escena: "voz" = grafía fonética (lo que se dice),
      "texto" = grafía normal (lo que se lee en los subtítulos).
  python3 tools/diccion.py aplicar generator/specs/<slug>.json
      Reescribe "voz" con las grafías del diccionario y guarda la grafía normal en "texto" (si no la tenía).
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
    "ITV": "i te uve", "ITP": "i te pe", "IVA": "iva", "IRPF": "i erre pe efe", "IPC": "i pe ce",
    "SMI": "ese eme i", "BCE": "Banco Central Europeo", "TAE": "tae", "TIN": "tin", "ETF": "e te efe", "ETFs": "e te efes",
    "S&P": "ese and pi", "MyInvestor": "mai invéstor", "OCU": "ocu", "INE": "ine", "NSA": "Agencia de Seguridad Nacional",
    "FGD": "Fondo de Garantía de Depósitos", "RACE": "Real Automóvil Club", "IA": "inteligencia artificial", "UE": "unión europea",
    "EE. UU.": "Estados Unidos", "IBEX": "íbex", "MSCI": "eme ese ce i", "DAC8": "dac ocho",
    "BTC": "bitcoins", "PIB": "pib", "IBI": "ibi", "IVTM": "impuesto de circulación", "ERE": "ere",
    "SEPE": "sepe", "DNI": "de ene i", "NIF": "nif", "CNMV": "ce ene eme uve", "OK": "okey",
}
EN = {"bio": "perfil", "trading": "tráding", "crypto": "cripto", "online": "onláin", "app": "aplicación", "stock": "stock"}

def norm(s):
    s = unicodedata.normalize("NFD", s.lower())
    return "".join(c for c in s if unicodedata.category(c) != "Mn")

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
    return avisos

def aplicar(path):
    p = pathlib.Path(path); spec = json.loads(p.read_text(encoding="utf-8")); n = 0
    for sc in spec["scenes"]:
        v = sc.get("voz", ""); nv = v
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

if __name__ == "__main__":
    if len(sys.argv) < 3: sys.exit(__doc__)
    cmd, arg = sys.argv[1], sys.argv[2]
    if cmd == "revisar":
        av = revisar(json.loads(pathlib.Path(arg).read_text(encoding="utf-8")))
        for i, q, v in av: print(f"escena {i}: {q}\n    {v}")
        print("Dicción OK" if not av else f"{len(av)} avisos"); sys.exit(1 if av else 0)
    elif cmd == "aplicar": aplicar(arg)
    elif cmd == "escuchar": escuchar(arg)
    else: sys.exit(__doc__)
