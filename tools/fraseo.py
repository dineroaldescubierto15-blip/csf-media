#!/usr/bin/env python3
"""Fraseo y entonación, frase a frase (28-12-2026, petición de Pol). Solo MIDE: no toca la voz (VOZ BLOQUEADA). Guía y conclusiones: docs/fraseo.md

  IG_TOKEN=… REF_DIR=<carpeta temporal> python3 tools/fraseo.py corpus [n]   baja por la API oficial de Instagram los Reels con más «me gusta» de cuentas de finanzas de España, mide su voz y la nuestra
  python3 tools/fraseo.py medir <video|audio> […]                            JSON de un archivo
  python3 tools/fraseo.py guion <spec> […]                                   ANTES de renderizar: sílabas por tramo del texto de "voz" (avisa si va a golpes)
  python3 tools/fraseo.py revisar <slug> […]                                 marca en un Reel nuestro las frases que se salen de docs/fraseo.json

Cómo: Demucs separa la voz de la música, Whisper da las palabras con su tiempo y Praat (parselmouth) la melodía. Tono en semitonos (st) respecto a la mediana de cada voz: así se comparan voces distintas.
Los vídeos ajenos se borran al medirlos; sus datos van CIFRADOS (stats/voces.*.enc). En el repo solo quedan medianas del conjunto."""
import json, os, pathlib, re, subprocess, sys, tempfile, statistics as st, urllib.parse, urllib.request
import numpy as np
ROOT = pathlib.Path(__file__).resolve().parent.parent; VER = "v25.0"
CUENTAS = "metododinero mispropiasfinanzas finanzasya_ franromerooriginal proyectostriunfadores dmj_finance invertirjoven finect br.entrenadorfinanciero kevin_vidaenequilibrio tu_blog_fiscal dani_invierte joseluislopezalvarez.0 economipedia memoriasdepez academiaplay".split()
_W = None

def silabas(w):
    return max(1, len(re.findall(r"[aeiouáéíóúü]+", re.sub(r"(?<=[qg])u(?=[eiéí])", "", w.lower()))))

def solo_voz(f, td, seg=55):
    if str(f).endswith(".wav"): return str(f)   # ya es la voz sola (posts/<slug>/voz.wav, durante el render)
    a = os.path.join(td, "a.wav"); subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(f), "-t", str(seg), "-ac", "2", "-ar", "44100", a], check=True)
    r = subprocess.run([sys.executable, "-m", "demucs", "--two-stems", "vocals", "-n", "htdemucs", "-o", td, a], capture_output=True)
    v = pathlib.Path(td) / "htdemucs" / "a" / "vocals.wav"
    return str(v) if v.exists() else a

def medir(f):
    global _W
    import parselmouth
    from faster_whisper import WhisperModel
    if _W is None: _W = WhisperModel(os.environ.get("WHISPER", "small"), device="cpu", compute_type="int8")
    with tempfile.TemporaryDirectory() as td:
        v = solo_voz(f, td); raw = subprocess.run(["ffmpeg", "-v", "error", "-i", v, "-ac", "1", "-ar", "16000", "-f", "s16le", "-"], capture_output=True, check=True).stdout   # sin av: su versión cambia entre entornos
        segs, info = _W.transcribe(np.frombuffer(raw, dtype=np.int16).astype(np.float32) / 32768, language="es", word_timestamps=True, vad_filter=True)
        ws = [(w.word.strip(), w.start, w.end) for s in segs for w in s.words if w.word.strip()]
        if len(ws) < 20: return {"error": "poca voz"}
        snd = parselmouth.Sound(v).convert_to_mono(); p0 = snd.to_pitch_ac(time_step=.01, pitch_floor=70, pitch_ceiling=450).selected_array["frequency"]; p0 = p0[p0 > 0]
        if len(p0) < 100: return {"error": "sin tono"}
        q1, q3 = np.percentile(p0, [25, 75]); P = snd.to_pitch_ac(time_step=.01, pitch_floor=max(60, .75 * q1), pitch_ceiling=min(600, 1.5 * q3)); hz = P.selected_array["frequency"]; T = P.xs()
        I = snd.to_intensity(minimum_pitch=75); med = float(np.median(hz[hz > 0]))
    S = np.where(hz > 0, 12 * np.log2(np.maximum(hz, 1) / med), np.nan)
    def tramo(a, b): x = S[(T >= a) & (T < b)]; return x[~np.isnan(x)]
    fr, act = [], []
    for i, (w, a, b) in enumerate(ws):
        act.append(i); hueco = ws[i + 1][1] - b if i + 1 < len(ws) else 9
        if re.search(r"[.?!…:]$", w) or hueco > .28 or (re.search(r",$", w) and hueco > .12): fr.append(act); act = []
    if act: fr.append(act)
    out = []
    for k, idx in enumerate(fr):
        a, b = ws[idx[0]][1], ws[idx[-1]][2]; x = tramo(a, b); n = sum(silabas(ws[i][0]) for i in idx)
        if len(x) < 12 or n < 3: continue
        ult = tramo(max(a, b - .22), b + .05); ini = tramo(a, a + max(.18, (b - a) * .18)); pal = [(float(np.percentile(tramo(ws[i][1], ws[i][2]), 90)) if len(tramo(ws[i][1], ws[i][2])) > 3 else -99) for i in idx]
        t = np.linspace(a, b, 21); g = [tramo(t[j], t[j + 1]) for j in range(20)]; c = [float(np.median(y)) if len(y) else np.nan for y in g]
        txt = " ".join(ws[i][0] for i in idx)
        out.append({"t": round(a, 2), "texto": txt, "tipo": "pregunta" if "?" in txt or "¿" in txt else "cifra" if re.search(r"\d", txt) else "frase", "dur": round(b - a, 2), "silabas": n, "sil_s": round(n / max(.1, b - a), 2),
                    "pausa_ms": round(1000 * (ws[idx[-1] + 1][1] - b)) if idx[-1] + 1 < len(ws) else None, "rango_st": round(float(np.percentile(x, 90) - np.percentile(x, 10)), 1), "inicio_st": round(float(np.median(ini)), 1) if len(ini) else None,
                    "final_st": round(float(np.median(ult)), 1) if len(ult) > 2 else None, "pico_pos": round(float(np.argmax(pal)) / max(1, len(idx) - 1), 2) if len(idx) > 1 else None, "contorno": [None if np.isnan(y) else round(y, 1) for y in c]})
    if len(out) < 4: return {"error": "pocas frases"}
    # melodía repetida: parecido medio entre frases seguidas (1 = siempre la misma cantinela)
    def corr(u, v):
        u, v = np.array([np.nan if y is None else y for y in u]), np.array([np.nan if y is None else y for y in v]); m = ~np.isnan(u) & ~np.isnan(v)
        return float(np.corrcoef(u[m], v[m])[0, 1]) if m.sum() > 8 and u[m].std() > .2 and v[m].std() > .2 else None
    cs = [c for c in (corr(out[i]["contorno"], out[i + 1]["contorno"]) for i in range(len(out) - 1)) if c is not None]
    M = lambda L: round(float(np.median(L)), 2) if len(L) else None
    e = lambda tipo: [o for o in out if o["tipo"] == tipo]; fin = lambda L: M([o["final_st"] for o in L if o["final_st"] is not None])
    pz = [o["pausa_ms"] for o in out if o["pausa_ms"] is not None]; gan = [o for o in out if o["t"] < out[0]["t"] + 3.5]; vel = [o["sil_s"] for o in out if o["silabas"] >= 5]
    r = {"tono_hz": round(med), "sil_s": M(vel), "sil_s_gancho": M([o["sil_s"] for o in gan]), "variacion_ritmo_pct": round(100 * float(np.std(vel) / np.mean(vel))) if len(vel) > 3 else None, "silabas_frase": M([o["silabas"] for o in out]),
         "variacion_largo_pct": round(100 * float(np.std([o["silabas"] for o in out]) / np.mean([o["silabas"] for o in out]))), "pausa_ms": M(pz), "pausas_largas_pct": round(100 * float(np.mean([z > 450 for z in pz]))) if pz else None,
         "habla_pct": round(100 * sum(o["dur"] for o in out) / max(.1, out[-1]["t"] + out[-1]["dur"] - out[0]["t"])), "rango_st": M([o["rango_st"] for o in out]), "rango_gancho_st": M([o["rango_st"] for o in gan]), "inicio_st": M([o["inicio_st"] for o in out if o["inicio_st"] is not None]),
         "final_frase_st": fin(e("frase") + e("cifra")), "final_cifra_st": fin(e("cifra")), "final_pregunta_st": fin(e("pregunta")), "pico_pos": M([o["pico_pos"] for o in out if o["pico_pos"] is not None]), "melodia_repetida": M(cs), "frases": len(out)}
    return {"resumen": r, "frases": out}

def http(url, p):
    with urllib.request.urlopen(url + "?" + urllib.parse.urlencode(p), timeout=60) as r: return json.load(r)

def corpus(n):
    OUT = pathlib.Path(os.environ["REF_DIR"]); OUT.mkdir(parents=True, exist_ok=True); tok = os.environ["IG_TOKEN"].strip(); uid = os.environ.get("IG_USER_ID", "").strip() or "17841428832055293"; L, res = [], []
    for c in CUENTAS:
        try: d = http(f"https://graph.facebook.com/{VER}/{uid}", {"fields": f"business_discovery.username({c}){{followers_count,media.limit(40){{caption,like_count,comments_count,media_product_type,permalink,media_url}}}}", "access_token": tok})["business_discovery"]
        except Exception as e: print(f"@{c}: no disponible ({getattr(e, 'code', '')})"); continue
        m = [x for x in d.get("media", {}).get("data", []) if x.get("media_product_type") == "REELS" and x.get("media_url")]
        if len(m) < 5: print(f"@{c}: {len(m)} Reels con vídeo"); continue
        md = st.median([x.get("like_count") or 0 for x in m]) or 1; m.sort(key=lambda x: -(x.get("like_count") or 0)); L.append([(c, x, round((x.get("like_count") or 0) / md, 1)) for x in m[:6]])
    cola = [q[i] for i in range(6) for q in L if i < len(q)]; hechos = {}
    for c, x, mult in cola:
        if len(res) >= n: break
        if hechos.get(c, 0) >= 3: continue
        try:
            with tempfile.TemporaryDirectory() as td:
                f = os.path.join(td, "v.mp4"); urllib.request.urlretrieve(x["media_url"], f); r = medir(f)
        except Exception as e: r = {"error": str(e)[:120]}
        print(f"@{c} ×{mult}: {r.get('error') or r['resumen']}", flush=True)
        if "error" not in r: hechos[c] = hechos.get(c, 0) + 1; res.append({"cuenta": c, "url": x["permalink"], "multiplo": mult, **r})
    ours = []
    for s in sorted((ROOT / "posts").glob("csf-*/reel.mp4")):
        k = int(re.match(r"csf-(\d+)", s.parent.name)[1])
        if k in (94, 118, 138, 143, 165, 175) or k >= 193:
            try: r = medir(s)
            except Exception as e: r = {"error": str(e)[:120]}
            print(f"{s.parent.name[:7]}: {r.get('error') or r['resumen']}", flush=True)
            if "error" not in r: ours.append({"slug": s.parent.name, **r})
    (OUT / "voces.json").write_text(json.dumps({"ref": res, "csf": ours}, ensure_ascii=False), encoding="utf-8")
    for k in (res[0]["resumen"] if res else {}):
        a = [x["resumen"][k] for x in res if x["resumen"][k] is not None]; b = [x["resumen"][k] for x in ours if x["resumen"][k] is not None]
        if a and b: print(f"TABLA {k:22s} ref {np.median(a):7.2f}  [{np.percentile(a, 25):6.2f} – {np.percentile(a, 75):6.2f}]   csf {np.median(b):7.2f}")

def guion(specs):
    """Fraseo escrito, por tramos. La voz csf hace una pausa (~0,3 s) en CADA signo, también en la coma y los dos puntos: un tramo = lo que se dice de un tirón."""
    mal = 0
    for f in specs:
        d = json.loads(pathlib.Path(f).read_text(encoding="utf-8")); t = [x.strip() for e in d["scenes"] for x in re.split(r"[.?!…,:;]+", e.get("voz") or "") if x.strip()]
        n = [sum(silabas(w) for w in re.findall(r"[\wáéíóúüñ]+", x)) for x in t]; av = []; racha = 0
        for x, k in zip(t, n):
            racha = racha + 1 if k <= 5 else 0
            if racha == 3: av.append(f"tres golpes seguidos hasta «{x}»: únelos con «y», «que» o «si», sin coma")
            if k > 26: av.append(f"{k} sílabas de un tirón: «{x[:60]}…»")
        med, cort = st.median(n), round(100 * sum(k <= 5 for k in n) / len(n))
        if med < 8: av.append(f"mediana de {med:g} sílabas por tramo (objetivo 9-14)")
        if cort > 30: av.append(f"{cort} % de tramos de 5 sílabas o menos (máximo 30 %)")
        print(f"{pathlib.Path(f).stem}: {'Fraseo OK' if not av else 'REVISAR'} · {len(t)} tramos · mediana {med:g} sílabas · {cort} % golpes"); [print("  -", a) for a in av]; mal += bool(av)
    return mal

def revisar(slugs):
    R = json.loads((ROOT / "docs" / "fraseo.json").read_text(encoding="utf-8")); lo, hi = R["pausa_ms"]; mal = 0
    for s in slugs:
        f = next((x for p in ("voz.wav", "reel.mp4") for x in sorted((ROOT / "posts").glob(f"{s}*/{p}"))), None)
        if not f: print(f"{s}: falta reel.mp4"); continue
        r = medir(f); L = r.get("frases", []); av = []
        for i, o in enumerate(L):
            fs = o["final_st"]
            if o["tipo"] != "pregunta" and fs is not None and fs > R["final_frase_max_st"] and re.search(r"[.!]$", o["texto"]): av.append((o["t"], o["texto"], f"acaba arriba ({fs:+.1f} st): no cierra"))
            if o["rango_st"] < R["rango_min_st"] and o["silabas"] >= 6: av.append((o["t"], o["texto"], f"plana ({o['rango_st']} st)"))
            if o["silabas"] >= 6 and not R["sil_s"][0] <= o["sil_s"] <= R["sil_s"][1]: av.append((o["t"], o["texto"], f"{o['sil_s']} sílabas/s"))
            if o["pausa_ms"] is not None and o["pausa_ms"] > hi: av.append((o["t"], o["texto"], f"pausa de {o['pausa_ms']} ms"))
        print(f"== {f.parent.name}: {len(av)} avisos en {len(L)} frases · {r.get('resumen')}"); [print(f"  {t:5.1f} s «{x}» {m}") for t, x, m in av]; mal += len(av)
    return mal

if __name__ == "__main__":
    a = sys.argv[1:]
    if a[:1] == ["corpus"]: corpus(int(a[1]) if len(a) > 1 else 24)
    elif a[:1] == ["medir"]: print(json.dumps({x: medir(x) for x in a[1:]}, ensure_ascii=False, indent=1))
    elif a[:1] == ["guion"]: sys.exit(1 if guion(a[1:]) else 0)
    elif a[:1] == ["revisar"]: revisar(a[1:])
    else: sys.exit(__doc__)
