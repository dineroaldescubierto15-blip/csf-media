#!/usr/bin/env python3
"""Genera la voz de un vídeo largo repartida entre varias máquinas (29-12-2026). NO cambia la voz: llama a reel.qwen_clone_synth tal cual, con los parámetros bloqueados, y cada toma sale igual que en serie
(la semilla depende del número de escena). Cada máquina hace sus escenas y deja los .npy en generator/.voice_cache, que render-reel.yml reutiliza.
  python3 tools/veu_paralela.py <slug> <k> <K>"""
import hashlib, json, pathlib, sys
import numpy as np
R = pathlib.Path(__file__).resolve().parent.parent; sys.path.insert(0, str(R / "generator")); import reel as G
slug, k, K = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]); spec = json.loads((R / f"generator/specs/{slug}.json").read_text(encoding="utf-8")); T = [s["voz"] for s in spec["scenes"] if s.get("voz")]
P = json.loads((R / "voices/VOZ_BLOQUEADA.json").read_text(encoding="utf-8"))["parametros"]; seed = spec.get("voice_seed", 0); perfil = (R / "voices/csf_voz_oficial.pt").read_bytes()
if hashlib.sha256(perfil).hexdigest() != json.loads((R / "voices/VOZ_BLOQUEADA.json").read_text(encoding="utf-8"))["perfil_sha256"]: sys.exit("VOZ BLOQUEADA: el perfil no es el aprobado")
C = R / "generator/.voice_cache"; C.mkdir(exist_ok=True); prof = hashlib.sha1(perfil).hexdigest()[:12]
clave = lambda n, t: C / (hashlib.sha1(f"v3|{prof}|{'|'.join(G.split_sentences(t))}|{P['voice_speed']}|{seed}|{P['voice_takes']}|{P['voice_rate']}|{n}".encode()).hexdigest()[:20] + ".npy")   # misma clave que reel.py
otras = [clave(n, t) for n, t in enumerate(T) if n % K != k and not clave(n, t).exists()]
for f in otras: np.save(f, np.zeros(10, dtype=np.float32))   # las de otras máquinas se saltan
G.qwen_clone_synth(T, P["voice_speed"], seed, P["voice_takes"], P["voice_rate"])
for f in otras: f.unlink()
mias = [clave(n, t) for n, t in enumerate(T) if n % K == k]
if not all(f.exists() for f in mias): sys.exit("La clave de la caché no coincide con la de reel.py")
print("escenas", [n + 1 for n in range(len(T)) if n % K == k])
