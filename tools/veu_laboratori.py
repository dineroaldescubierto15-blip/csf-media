#!/usr/bin/env python3
"""LABORATORIO de la voz (29-12-2026, petición de Pol: propuestas de fonética, ritmo y dicción para ESCUCHAR y elegir).
NO cambia la voz de los Reels (VOZ BLOQUEADA): usa el mismo perfil aprobado y solo deja muestras en voices/laboratorio/. Nada de esto se usa en un Reel sin que Pol lo confirme dos veces.

  python3 tools/veu_laboratori.py <metodo> <texto>     metodo: ara | lligada | conversada | blocs | estable | oberta | mixta     texto: repte | explica

Qué se prueba (docs/fraseo.md): hoy cada frase se genera por separado y se elige la toma que MÁS baja al final (reel.py: ending_ok pide ≤ −2,5 st);
en los vídeos del nicho las frases bajan solo −1,7 st y se encadenan. `lligada` genera la escena entera de una vez y elige la toma que acaba suave."""
import json, os, pathlib, subprocess, sys, wave
import numpy as np
ROOT = pathlib.Path(__file__).resolve().parent.parent; sys.path[:0] = [str(ROOT / "generator"), str(ROOT / "tools")]
OUT = ROOT / "voices" / "laboratorio"

TEXTOS = {
 "repte": ["Son cinco mil setecientostreintaiocho euros solo con un calendario. Hay tres maneras de hacerlo.",
           "La normal es guardar cada día su número. El uno un euro y el treintaiuno treintaiún euros.",
           "Pero tiene una trampa y llega a final de mes.",
           "La última semana son cientonoventaiséis euros. Así que dale la vuelta y empieza por treintaiuno el día que cobras.",
           "Guárdate el vídeo y comenta calendario para tener la plantilla."],
 "explica": ["Te suben el sueldo cien euros al mes y a tu cuenta no llegan cien.",
             "Una parte se va a la Seguridad Social y otra a la i-erre-pe-efe.",
             "Pero el tramo nuevo solo se paga por lo que ganas de más y no por todo el sueldo.",
             "Así que es mentira que por saltar de tramo acabes cobrando menos.",
             "¿Quieres saber cuánto te queda a ti? Comenta sueldo y te llega la calculadora."]}
CONV = {
 "repte": ["¿Cuánto dirías que sale de un calendario? Pues son cinco mil setecientostreintaiocho euros y hay tres maneras de hacerlo.",
           "La normal es esta, cada día guardas su número. Hoy es uno pues un euro, y el treintaiuno pues treintaiún euros.",
           "¿Y dónde está la trampa? Pues en que lo más caro te llega cuando ya no te queda nada.",
           "Solo la última semana son cientonoventaiséis euros. ¿Y si le das la vuelta? Empiezas por treintaiuno el día que cobras y listo.",
           "Guárdate el vídeo y comenta calendario que te mando la plantilla."],
 "explica": ["A ver, te suben el sueldo cien euros al mes y a tu cuenta no llegan cien. ¿Dónde están los que faltan?",
             "Pues una parte se va a la Seguridad Social y otra a la i-erre-pe-efe.",
             "Y ojo que aquí casi todo el mundo se lía, porque el tramo nuevo solo se paga por lo que ganas de más.",
             "O sea que eso de que por saltar de tramo acabas cobrando menos es mentira.",
             "¿Y a ti cuánto te queda? Comenta sueldo y te mando la calculadora."]}

def escribe(p, a, sr):
    with wave.open(str(p), "wb") as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes((np.clip(a, -1, 1) * 32767).astype(np.int16).tobytes())

def lee(p):
    with wave.open(str(p)) as w: return np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float32) / 32768, w.getframerate()

def filtro(a, sr, af):
    i, o = OUT / "_i.wav", OUT / f"_o.wav"; escribe(i, a, sr); subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(i), "-af", af, "-ar", str(sr), str(o)], check=True); b, _ = lee(o); i.unlink(); o.unlink(); return b

def guarda(nombre, a, sr):
    w = OUT / f"{nombre}.wav"; escribe(w, a, sr); subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(w), "-af", "loudnorm=I=-14:TP=-1.5:LRA=11", "-ar", "48000", "-b:a", "160k", str(OUT / f"{nombre}.mp3")], check=True)
    import fraseo
    try: r = fraseo.medir(str(w))
    except Exception as e: r = {"error": str(e)[:150]}
    (OUT / f"{nombre}.json").write_text(json.dumps({"dur": round(len(a) / sr, 1), **r}, ensure_ascii=False, indent=1), encoding="utf-8"); w.unlink(); print(nombre, round(len(a) / sr, 1), "s", r.get("resumen") or r, flush=True)

def main(met, tx):
    import torch, reel as R
    OUT.mkdir(parents=True, exist_ok=True); T = (CONV if met in ("conversada", "mixta") else TEXTOS)[tx]; hueco = lambda s, sr: np.zeros(int(s * sr), dtype=np.float32)
    if met == "ara":
        C = R.qwen_clone_synth(T); return guarda(f"{tx}_ara", np.concatenate([x for c in C for x in (c, hueco(.30, R.SR))][:-1]), R.SR)
    from qwen_tts import Qwen3TTSModel
    from qwen_tts.inference.qwen3_tts_model import VoiceClonePromptItem
    torch.set_num_threads(os.cpu_count() or 1); m = Qwen3TTSModel.from_pretrained("Qwen/Qwen3-TTS-12Hz-1.7B-Base", device_map="cpu", dtype=torch.float32)
    P = [VoiceClonePromptItem(**d) for d in torch.load(ROOT / "voices" / "csf_voz_oficial.pt", map_location="cpu", weights_only=True)["items"]]
    G = dict(R.QWEN_GEN); 
    if met == "estable": G.update(temperature=.65, subtalker_temperature=.65)
    if met == "blocs": T = [" ".join(T[:2]), " ".join(T[2:4]), T[4]]
    if met in ("oberta", "mixta"): T = [x[:-1] + "," if x.endswith(".") and i < len(T) - 1 else x for i, x in enumerate(T)]   # la coma final deja la frase abierta: solo la última cierra
    piezas = []
    for n, frase in enumerate(T):
        cands = []
        for k in range(4):
            torch.manual_seed(5000 + n * 10 + k); wavs, sr = m.generate_voice_clone(text=frase, language="Spanish", voice_clone_prompt=P, **G)
            a = R.compress_pauses(np.asarray(wavs[0], dtype=np.float32), sr, max_gap=.18); rng, dur, end = R.take_metrics(a, sr); cands.append(dict(a=a, rng=rng, dur=dur, end=end, sps=R.syllables(frase) / dur))
        med = float(np.median([c["dur"] for c in cands])); pool = [c for c in cands if .75 * med <= c["dur"] <= 1.25 * med] or cands
        obj = 1.0 if frase.endswith(",") else 2.5 if frase.endswith("?") else -4.0 if n == len(T) - 1 else -1.7      # el nicho acaba en -1,7 st; solo la última frase cierra del todo
        b = min(pool, key=lambda c: abs(c["end"] - obj) / 2 + abs(c["rng"] - 11) / 4 + max(0, 5.6 - c["sps"])); print(f"  {n + 1}: {b['sps']:.1f} sil/s, final {b['end']:+.1f} st, rango {b['rng']:.0f}", flush=True)
        piezas += [b["a"], hueco(.16, sr)]
    a = np.concatenate(piezas[:-1]); sps = sum(R.syllables(x) for x in T) / (len(a) / sr); t = float(np.clip((6.4 if met == "mixta" else 5.9) / sps, 1.0, 1.15)); base = filtro(a, sr, f"atempo={t:.3f}") if t > 1.005 else a
    guarda(f"{tx}_{met}", base, sr)
    if met == "lligada":
        t = float(np.clip(6.7 / sps, 1.0, 1.25)); guarda(f"{tx}_agil", filtro(a, sr, f"atempo={t:.3f}"), sr)
        guarda(f"{tx}_presencia", filtro(base, sr, "highpass=f=75,equalizer=f=220:t=q:w=1:g=1.5,equalizer=f=3200:t=q:w=1.2:g=2.5,deesser=i=0.3,acompressor=threshold=-20dB:ratio=2.5:attack=8:release=120:makeup=2"), sr)

if __name__ == "__main__":
    if len(sys.argv) != 3 or sys.argv[2] not in TEXTOS or sys.argv[1] not in ("ara", "lligada", "conversada", "blocs", "estable", "oberta", "mixta"): sys.exit(__doc__)
    main(*sys.argv[1:])
