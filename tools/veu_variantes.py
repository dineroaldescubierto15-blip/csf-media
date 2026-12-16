#!/usr/bin/env python3
"""Pruebas de ESCRITURA de una frase con la voz csf de siempre (16-12-2026, petición de Pol). No cambia la voz:
usa la misma función que los Reels (reel.qwen_clone_synth, perfil y parámetros aprobados); solo prueba cómo escribir
el texto para que suene bien (pausas raras, énfasis, tónicas). Frases separadas por «|» en VARIANTES.
Salida: voices/variantes/<n>.mp3 + informe.txt con lo que oye Whisper y las pausas entre palabras (> 150 ms)."""
import os, sys, pathlib, subprocess, wave
import numpy as np
ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "generator"))
import reel as R

OUT = ROOT / "voices" / "variantes"
frases = [f.strip() for f in os.environ["VARIANTES"].split("|") if f.strip()]
OUT.mkdir(parents=True, exist_ok=True)
clips = R.qwen_clone_synth(frases)          # misma voz, misma elección de tomas y tempo que los Reels
from faster_whisper import WhisperModel
w = WhisperModel("small", device="cpu", compute_type="int8")
inf = []
for n, (f, a) in enumerate(zip(frases, clips), 1):
    wav = OUT / f"{n}.wav"
    with wave.open(str(wav), "wb") as h:
        h.setnchannels(1); h.setsampwidth(2); h.setframerate(R.SR)
        h.writeframes((np.clip(a / max(1e-9, np.abs(a).max()) * 0.9, -1, 1) * 32767).astype(np.int16).tobytes())
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", str(wav), "-b:a", "160k", str(OUT / f"{n}.mp3")], check=True)
    wav.unlink()
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(OUT / f"{n}.mp3"), "-ac", "1", "-ar", "16000", "-f", "s16le", "-"],
                         capture_output=True, check=True).stdout   # sin av (versión incompatible con la de la voz)
    segs, _ = w.transcribe(np.frombuffer(raw, dtype=np.int16).astype(np.float32) / 32768, language="es", word_timestamps=True)
    ws = [x for s in segs for x in s.words]
    pausas = [f"{ws[i].word.strip()}→{ws[i+1].word.strip()} {1000*(ws[i+1].start-ws[i].end):.0f} ms"
              for i in range(len(ws) - 1) if ws[i + 1].start - ws[i].end > 0.15]
    inf.append(f"{n}. «{f}»\n   oído: {' '.join(x.word.strip() for x in ws)}\n   pausas: {', '.join(pausas) or 'ninguna'}")
(OUT / "informe.txt").write_text("\n".join(inf) + "\n", encoding="utf-8")
print("\n".join(inf))
