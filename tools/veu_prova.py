#!/usr/bin/env python3
"""PRUEBA A CIEGAS de la voz csf (16-12-2026, petición de Pol: "que la veu quedi més professional").
NO cambia la voz de los Reels (VOZ BLOQUEADA): solo genera muestras en voices/prueba/ para que Pol escuche y elija.

Referencia de estilo: 13 vídeos que eligió Pol (tools/prosodia.py): tono estable (rango ~11 st, variación ~5,4 st),
frases que acaban bajando (~77 %), ~6 sílabas/s, pausas ~385 ms. La voz csf actual: rango ~15 st, variación ~7 st,
finales irregulares; además reel.py elige entre 3 tomas la de MÁS rango de tono, lo que la hace más "cantarina".

Tres versiones de las mismas 5 frases:
  A = como ahora (perfil actual + elección actual de tomas)
  B = perfil actual + elección de la toma más parecida a la referencia (estable, final que baja, ritmo ~6 sil/s)
  C = perfil NUEVO: referencia ICL hecha con las mejores tomas de la propia voz csf (mismo timbre: se conserva el
      x-vector del perfil original) + la elección de B
Salida: voices/prueba/muestra_{1,2,3}.mp3 (orden al azar; la clave va en el registro del workflow), métricas y el
perfil C (voices/prueba/perfil_C.pt, inactivo: solo se usaría si Pol lo confirma dos veces).
"""
import json, os, sys, random, pathlib, subprocess, wave
import numpy as np, torch

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "generator"))
import reel as R  # funciones auxiliares de la voz (solo lectura: no se modifican)

OUT = ROOT / "voices" / "prueba"
CAL = [  # frases para calibrar y montar la referencia C (estilo CSF, números en letras)
    "Si ahorras cien euros al mes, en un año tienes mil doscientos.",
    "La hipoteca media en España ronda los ciento setenta y ocho mil euros.",
    "Ojo: una cuenta remunerada no es una inversión.",
    "Hoy vamos a ver cuánto te cuesta de verdad un coche al año.",
    "El reto es sencillo: cada día guardas el número del día.",
    "Con los doce meses del año, al final tienes cinco mil setecientos treinta y ocho euros.",
    "No es magia. Es interés compuesto, y funciona mejor cuanto antes empiezas.",
    "Antes de firmar, mira la letra pequeña: comisiones, plazo y penalizaciones.",
    "La mayoría de la gente no sabe cuánto paga de comisiones cada año.",
    "Y aquí viene lo importante: el dinero parado pierde valor con la inflación.",
]
TEST = [  # frases de la prueba a ciegas (distintas de las de calibración)
    "Nvidia ha caído un treinta y cuatro por ciento este año.",
    "De cada cien euros de tu fondo, unos cinco son de Nvidia.",
    "¿Sabes cuánto te queda limpio de tu sueldo cada mes?",
    "Si ahorras seiscientos euros al mes, en un año son siete mil doscientos.",
    "Envíaselo a quien todavía cree que alquilar es tirar el dinero.",
]
OBJ = dict(rng=11.0, sps=6.0, var=5.4)

def metricas(a, sr, frase):
    import librosa
    rng, dur, end = R.take_metrics(a, sr)
    f0, _, _ = librosa.pyin(a, fmin=70, fmax=400, sr=sr, frame_length=1024, hop_length=256)
    ok = ~np.isnan(f0)
    var = 0.0
    if ok.sum() > 20:
        st = 12 * np.log2(f0[ok] / np.median(f0[ok]))
        k = max(1, int(0.1 * sr / 256))                      # medias de ~100 ms, como "palabra a palabra"
        m = np.array([st[i:i + k].mean() for i in range(0, len(st) - k, k)])
        var = float(np.std(np.diff(m))) * 3 if len(m) > 2 else 0.0   # escala aproximada a la de tools/prosodia.py
    return dict(rng=rng, dur=dur, end=end, sps=R.syllables(frase) / dur, var=var,
                f0=float(np.nanmedian(f0)) if ok.any() else 0.0, ok=R.ending_ok(frase, end))

def puntua(c):
    return (abs(c["rng"] - OBJ["rng"]) / 3 + abs(c["sps"] - OBJ["sps"]) / 0.8 + abs(c["var"] - OBJ["var"]) / 2
            + (0 if c["ok"] else 2.5))

def genera(m, prompt, frase, seed):
    torch.manual_seed(seed)
    wavs, sr = m.generate_voice_clone(text=frase, language="Spanish", voice_clone_prompt=prompt, **R.QWEN_GEN)
    a = R.compress_pauses(np.asarray(wavs[0], dtype=np.float32), sr)
    return a, sr

def tempo(a, sr, frases, rate):
    sps = sum(R.syllables(x) for x in frases) / (len(a) / sr)
    t = float(np.clip(rate / sps, 1.08, 1.12))   # igual que reel.py (speed 1.08)
    if abs(t - 1) < 0.005:
        return a
    i, o = OUT / "_in.wav", OUT / "_out.wav"
    escribe(i, a, sr)
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", str(i), "-af", f"atempo={t:.3f}", str(o)], check=True)
    with wave.open(str(o)) as w:
        b = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float32) / 32768
    i.unlink(); o.unlink()
    return b

def escribe(p, a, sr):
    with wave.open(str(p), "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr)
        w.writeframes((np.clip(a, -1, 1) * 32767).astype(np.int16).tobytes())

def main():
    from qwen_tts import Qwen3TTSModel
    from qwen_tts.inference.qwen3_tts_model import VoiceClonePromptItem
    OUT.mkdir(parents=True, exist_ok=True)
    torch.set_num_threads(max(1, os.cpu_count() or 1))
    m = Qwen3TTSModel.from_pretrained("Qwen/Qwen3-TTS-12Hz-1.7B-Base", device_map="cpu", dtype=torch.float32)
    payload = torch.load(ROOT / "voices" / "csf_voz_oficial.pt", map_location="cpu", weights_only=True)
    P0 = [VoiceClonePromptItem(**d) for d in payload["items"]]
    informe = {"calibracion": [], "test": {}}

    # 1) Calibración: 6 tomas por frase con el perfil actual; la mejor (puntuación) va a la referencia C
    mejores = []
    for j, f in enumerate(CAL):
        cands = []
        for k in range(6):
            a, sr = genera(m, P0, f, 7000 + j * 10 + k)
            c = metricas(a, sr, f); c["a"] = a; cands.append(c)
        b = min(cands, key=puntua)
        mejores.append((f, b["a"], sr))
        informe["calibracion"].append({"frase": f, "elegida": {k: round(v, 2) for k, v in b.items() if k not in ("a", "ok")},
                                       "ok": b["ok"]})
        print(f"cal {j + 1}: rng {b['rng']:.1f} var {b['var']:.1f} sps {b['sps']:.1f} end {b['end']:+.1f} ok={b['ok']}", flush=True)

    # 2) Perfil C: referencia de ~25-30 s con esas tomas; se conserva el x-vector (timbre) del perfil original
    gap = np.zeros(int(0.18 * sr), dtype=np.float32)
    ref = np.concatenate([x for f, a, _ in mejores for x in (a, gap)][:-1])
    ref_text = " ".join(f for f, _, _ in mejores)
    escribe(OUT / "referencia_C.wav", ref, sr)
    PC = m.create_voice_clone_prompt(ref_audio=(ref, sr), ref_text=ref_text, x_vector_only_mode=False)
    for it, orig in zip(PC, P0):
        it.ref_spk_embedding = orig.ref_spk_embedding
    torch.save({"items": [dict(ref_code=i.ref_code, ref_spk_embedding=i.ref_spk_embedding, x_vector_only_mode=i.x_vector_only_mode,
                                icl_mode=i.icl_mode, ref_text=i.ref_text) for i in PC]}, OUT / "perfil_C.pt")

    # 3) Las 5 frases de prueba en A, B y C (3 tomas cada una, como en los Reels)
    salida = {}
    for var, prompt in (("A", P0), ("B", P0), ("C", PC)):
        piezas, met = [], []
        for j, f in enumerate(TEST):
            cands = []
            for k in range(3):
                a, sr = genera(m, prompt, f, 9000 + j * 10 + k)
                c = metricas(a, sr, f); c["a"] = a; cands.append(c)
            if var == "A":   # la elección actual de reel.py: final correcto y, entre ellas, más ritmo y MÁS rango
                pool = [c for c in cands if c["ok"]] or cands
                b = max(pool, key=lambda c: c["sps"] / 5.8 + c["rng"] / 18)
            else:
                b = min(cands, key=puntua)
            piezas += [tempo(b["a"], sr, [f], 5.8), np.zeros(int(0.55 * sr), dtype=np.float32)]
            met.append({k: round(v, 2) for k, v in b.items() if k not in ("a", "ok")} | {"ok": b["ok"]})
            print(f"{var} {j + 1}: rng {b['rng']:.1f} var {b['var']:.1f} sps {b['sps']:.1f} end {b['end']:+.1f}", flush=True)
        salida[var] = np.concatenate(piezas[:-1]); informe["test"][var] = met
    orden = ["A", "B", "C"]; random.Random(int.from_bytes(os.urandom(4), "big")).shuffle(orden)
    for n, var in enumerate(orden, 1):
        w = OUT / f"_m{n}.wav"; escribe(w, salida[var], sr)
        subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", str(w), "-b:a", "160k", str(OUT / f"muestra_{n}.mp3")], check=True)
        w.unlink()
    print("CLAVE (no se lo digas a Pol hasta que elija):", {f"muestra_{n}": v for n, v in enumerate(orden, 1)}, flush=True)
    informe["frases_test"] = TEST
    (OUT / "informe.json").write_text(json.dumps(informe, ensure_ascii=False, indent=1))

if __name__ == "__main__":
    main()
