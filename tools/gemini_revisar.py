#!/usr/bin/env python3
"""Revisión de un Reel con Gemini: ve el vídeo ENTERO con sonido y devuelve los fallos con su segundo.
Claude solo ve fotogramas sueltos y una transcripción; Gemini mira el vídeo y oye la voz y los efectos.

  python3 tools/gemini_revisar.py <slug | ruta.mp4> [--spec generator/specs/<slug>.json] [--out salida.json]

La clave NO está en el repo: es un secreto de red del entorno (host generativelanguage.googleapis.com, cabecera
x-goog-api-key); el proxy la pone en cada petición. Aquí se manda un valor ficticio. Modelo: GEMINI_MODEL
(por defecto gemini-flash-latest). Sale con código 0 si el veredicto es OK, 2 si hay que corregir, 1 si falla.
El vídeo es público (va a Instagram), así que mandarlo a Google no expone nada privado.
"""
import base64, json, os, pathlib, sys, time
import requests

ROOT = pathlib.Path(__file__).resolve().parent.parent
API = "https://generativelanguage.googleapis.com"
MODEL = os.environ.get("GEMINI_MODEL", "gemini-flash-latest")
H = {"x-goog-api-key": os.environ.get("GEMINI_API_KEY") or "puesta-por-el-proxy"}  # en GitHub Actions, el secreto

PROMPT = """Eres el revisor de calidad de los Reels de @capital.sin.filtros (finanzas personales para jóvenes de España,
español de España, voz en off sintética, sin caras). Mira el vídeo ENTERO con sonido y busca fallos concretos:
1. Texto: solapes, textos cortados o fuera de la zona segura (no tapar abajo ni el lado derecho), letra ilegible,
   faltas de ortografía o tildes, subtítulos que no coinciden con lo que se dice.
2. Sincronía: cada cifra o palabra clave debe aparecer en pantalla cuando la voz la dice; señala desfases > 0,3 s.
3. Voz: siglas mal leídas (deben ir letra a letra: IRPF = i-erre-pe-efe), números mal dichos o con la tónica en
   la sílaba equivocada, palabras en inglés mal pronunciadas, cortes, saltos de volumen, frases que suenan robóticas.
4. Sonido: efectos demasiado fuertes o que tapan la voz, silencios raros, clics.
5. Movimiento: animaciones a tirones, elementos que aparecen y desaparecen sin transición, parpadeos, saltos.
6. Gancho: ¿a los 0 s y a los 2,5 s se ve y se entiende el gancho completo? ¿Hay algo que haga deslizar?
7. Marca: nada de promesas de rentabilidad, urgencia falsa ni recomendaciones personalizadas; aviso legal al final.
No inventes: si algo está bien, no lo pongas. Sé concreto (segundo exacto y qué se ve/oye).
Sé exigente, como un editor de una cuenta con millones de seguidores: aunque el vídeo esté bien, añade siempre
las 2-3 mejoras más útiles para retener más (gravedad "baja"), p. ej. un momento donde el ritmo cae o la pantalla
se queda quieta demasiado tiempo.
Responde SOLO JSON con esta forma:
{"veredicto": "OK" | "CORREGIR", "resumen": "1-2 frases",
 "problemas": [{"t": segundos, "tipo": "texto|sincronia|voz|sonido|movimiento|gancho|marca",
                "gravedad": "alta|media|baja", "detalle": "qué pasa", "arreglo": "cómo arreglarlo"}],
 "puntos_fuertes": ["..."]}
"CORREGIR" solo si hay al menos un problema de gravedad alta o media."""


def subir(mp4: pathlib.Path) -> dict:
    """Files API (vídeos > 18 MB): subida resumable y espera a que esté ACTIVE."""
    n = mp4.stat().st_size
    r = requests.post(f"{API}/upload/v1beta/files", headers={**H, "X-Goog-Upload-Protocol": "resumable",
                      "X-Goog-Upload-Command": "start", "X-Goog-Upload-Header-Content-Length": str(n),
                      "X-Goog-Upload-Header-Content-Type": "video/mp4", "Content-Type": "application/json"},
                      json={"file": {"display_name": mp4.parent.name}}, timeout=60)
    r.raise_for_status()
    url = r.headers["X-Goog-Upload-URL"]
    r = requests.post(url, headers={**H, "X-Goog-Upload-Offset": "0", "X-Goog-Upload-Command": "upload, finalize"},
                      data=mp4.read_bytes(), timeout=300)
    r.raise_for_status()
    f = r.json()["file"]
    for _ in range(60):
        if f.get("state") == "ACTIVE":
            return {"file_data": {"mime_type": "video/mp4", "file_uri": f["uri"]}}
        time.sleep(5)
        f = requests.get(f"{API}/v1beta/{f['name']}", headers=H, timeout=30).json()
    raise SystemExit("Gemini no terminó de procesar el vídeo")


def revisar(mp4: pathlib.Path, spec: pathlib.Path | None) -> dict:
    if mp4.stat().st_size < 18_000_000:
        video = {"inline_data": {"mime_type": "video/mp4", "data": base64.b64encode(mp4.read_bytes()).decode()}}
    else:
        video = subir(mp4)
    texto = PROMPT
    if spec and spec.exists():
        s = json.loads(spec.read_text())
        guion = [{"voz": e.get("voz") or e.get("texto"), "texto": e.get("texto")} for e in s.get("scenes", s.get("escenas", []))]
        texto += "\n\nGuion previsto (lo que DEBE decir la voz; compáralo con lo que oyes):\n" + json.dumps(guion, ensure_ascii=False)
    body = {"contents": [{"parts": [video, {"text": texto}]}],
            "generationConfig": {"response_mime_type": "application/json", "temperature": 0.2}}
    for intento in range(3):
        r = requests.post(f"{API}/v1beta/models/{MODEL}:generateContent", headers=H, json=body, timeout=600)
        if r.status_code in (429, 500, 503) and intento < 2:
            time.sleep(20 * (intento + 1)); continue
        break
    if r.status_code in (400, 401, 403) and "API key" in r.text:
        raise SystemExit("Gemini rechaza la clave: falta el secreto de red de generativelanguage.googleapis.com "
                         "(cabecera x-goog-api-key) en el entorno, o la clave no es válida.")
    r.raise_for_status()
    out = r.json()["candidates"][0]["content"]["parts"][0]["text"]
    return json.loads(out)


def main():
    a = sys.argv[1:]
    if not a:
        raise SystemExit(__doc__)
    arg = a[0]
    spec = pathlib.Path(a[a.index("--spec") + 1]) if "--spec" in a else None
    out = pathlib.Path(a[a.index("--out") + 1]) if "--out" in a else None
    if arg.endswith(".mp4"):
        mp4 = pathlib.Path(arg)
    else:
        mp4 = ROOT / "posts" / arg / "reel.mp4"
        spec = spec or next((ROOT / "generator" / "specs").glob(f"{arg}.json"), None)
    if not mp4.exists():
        raise SystemExit(f"No existe {mp4}")
    res = revisar(mp4, spec)
    if out:
        out.write_text(json.dumps(res, ensure_ascii=False, indent=1))
    print(f"Gemini ({MODEL}): {res.get('veredicto')} · {res.get('resumen', '')}")
    for p in sorted(res.get("problemas", []), key=lambda p: float(p.get("t") or 0) if str(p.get("t") or 0).replace(".", "", 1).isdigit() else 0):
        fix = f" → {p['arreglo']}" if p.get("arreglo") else ""
        print(f"  {str(p.get('t', 0)):>5}s [{p.get('gravedad')}/{p.get('tipo')}] {p.get('detalle')}{fix}")
    sys.exit(0 if res.get("veredicto") == "OK" else 2)


if __name__ == "__main__":
    main()
