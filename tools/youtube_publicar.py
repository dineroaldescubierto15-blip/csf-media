#!/usr/bin/env python3
"""Publica Shorts en YouTube con la API oficial de Google (1-1-2027, elegido por Pol; docs/youtube.md §5). Activo desde el 2-1-2027; se apaga en youtube/config.json → "activo": false.

  python3 tools/youtube_publicar.py --probar        enseña el siguiente vídeo con su título y descripción, sin publicar
  python3 tools/youtube_publicar.py --permiso       comprueba que Google acepta las claves, sin subir nada
  python3 tools/youtube_publicar.py --oculto        sube un clip de 6 s como «oculto» para probar la conexión (Pol lo borra después)
  python3 tools/youtube_publicar.py                 publica UNO, si está activo

Claves (secretos de GitHub, nunca en el repo ni en el chat): YT_CLIENT_ID, YT_CLIENT_SECRET, YT_REFRESH_TOKEN. Permiso mínimo: youtube.upload.
Solo sale lo que esté en youtube/cola.json, en ese orden (lista de slugs que Pol ha aprobado). Cada uno necesita posts/<slug>/youtube.json: {"titulo", "descripcion", "etiquetas"}.
El vídeo es posts/<slug>/reel.mp4. No sale nada de azar, ni con «Comenta PALABRA» en la voz: en YouTube no existe la respuesta por privado, así que se usan las versiones yt-* con otro cierre."""
import datetime as D, json, os, pathlib, re, subprocess, sys, tempfile
import requests
from zoneinfo import ZoneInfo
sys.path.insert(0, str(pathlib.Path(__file__).parent)); import tiktok_publicar as TK   # AZAR
ROOT = pathlib.Path(__file__).resolve().parent.parent; Y = ROOT / "youtube"
leer = lambda n: json.loads((Y / n).read_text(encoding="utf-8"))

def motivo(r):
    """Error de Google en una línea, sin claves."""
    try: e = r.json().get("error"); d = r.json().get("error_description", "")
    except ValueError: return f"HTTP {r.status_code}"
    return f"HTTP {r.status_code}: {e.get('message')} ({', '.join(x.get('reason', '') for x in e.get('errors', []))})" if isinstance(e, dict) else f"HTTP {r.status_code}: {e} {d}"

def permiso():
    k = {n: os.environ.get("YT_" + n.upper(), "").strip() for n in ("client_id", "client_secret", "refresh_token")}
    if falta := [n for n in k if not k[n]]: sys.exit("Faltan secretos en GitHub: " + ", ".join("YT_" + n.upper() for n in falta))
    r = requests.post("https://oauth2.googleapis.com/token", data={**k, "grant_type": "refresh_token"}, timeout=60)
    if r.status_code != 200: sys.exit("Google no acepta las claves. " + motivo(r) + (" → permiso caducado o retirado: hay que volver a autorizar (docs/youtube.md)" if "invalid_grant" in r.text else ""))
    if "youtube.upload" not in r.json().get("scope", ""): sys.exit("El permiso no incluye youtube.upload")
    return r.json()["access_token"]

def subir(tok, f, m, visibilidad, sintetica):
    """Subida reanudable; devuelve la respuesta de YouTube. Un fallo a medias no se reintenta solo: podría duplicar el vídeo."""
    cuerpo = {"snippet": {"title": m["titulo"], "description": m["descripcion"], "tags": m.get("etiquetas", []), "categoryId": "27", "defaultLanguage": "es", "defaultAudioLanguage": "es"},
              "status": {"privacyStatus": visibilidad, "selfDeclaredMadeForKids": False, "containsSyntheticMedia": sintetica}}
    r = requests.post("https://www.googleapis.com/upload/youtube/v3/videos", params={"uploadType": "resumable", "part": "snippet,status"}, json=cuerpo, timeout=60,
        headers={"Authorization": f"Bearer {tok}", "X-Upload-Content-Type": "video/mp4", "X-Upload-Content-Length": str(f.stat().st_size)})
    if r.status_code != 200: sys.exit("YouTube no acepta la subida. " + motivo(r))
    with f.open("rb") as h: r = requests.put(r.headers["Location"], data=h, headers={"Content-Type": "video/mp4"}, timeout=900)
    if r.status_code not in (200, 201): sys.exit("La subida ha fallado: mira en YouTube Studio si el vídeo está antes de repetir. " + motivo(r))
    return r.json()

def revisar(v, visibilidad, canal):
    a = []
    if v["snippet"].get("channelId") != canal: a.append("se ha subido a OTRO canal: hay que autorizar de nuevo eligiendo Capital Sin Filtros")
    if v["status"].get("privacyStatus") != visibilidad: a.append(f"ha quedado como {v['status'].get('privacyStatus')} y no como {visibilidad}")
    return a

def errores(slug):
    c = ROOT / "posts" / slug; e = []
    if not re.fullmatch(r"[a-z0-9_-]+", slug): return ["slug no válido"]
    if not (c / "reel.mp4").exists(): e.append("falta reel.mp4")
    if not (c / "youtube.json").exists(): return e + ["falta youtube.json"]
    m = json.loads((c / "youtube.json").read_text(encoding="utf-8")); t, d = m.get("titulo", ""), m.get("descripcion", "")
    if not 15 <= len(t) <= 100: e.append(f"título de {len(t)} caracteres (15-100)")
    if re.search(r"[<>]", t + d): e.append("YouTube no admite < ni >")
    if len(d.encode()) > 5000: e.append("descripción demasiado larga")
    if "no es asesoramiento financiero" not in d.lower(): e.append("falta el aviso legal")
    if TK.AZAR.search(slug.replace("-", " ") + " " + t + " " + d): e.append("azar o lotería")
    for s in (ROOT / "generator" / "specs").glob(f"{slug}.json"):
        if re.search(r"\bcomenta\b", " ".join(x.get("voz") or "" for x in json.loads(s.read_text(encoding="utf-8"))["scenes"]), re.I): e.append("la voz dice «Comenta…»: en YouTube no llega ningún privado")
    return e

def main():
    cfg, hechos = leer("config.json"), leer("publicados.json"); P = hechos["publicados"]; probar = "--probar" in sys.argv
    if "--permiso" in sys.argv: permiso(); print("Google acepta las claves (permiso para subir vídeos)"); return
    if "--oculto" in sys.argv:
        tok = permiso(); f = pathlib.Path(tempfile.mkdtemp()) / "prueba.mp4"
        subprocess.run(["ffmpeg", "-v", "error", "-i", str(ROOT / "posts/curt-01/reel.mp4"), "-t", "6", "-c:v", "libx264", "-c:a", "aac", str(f)], check=True)
        v = subir(tok, f, {"titulo": "Prueba de conexión (se puede borrar)", "descripcion": "Prueba interna."}, "unlisted", cfg["voz_sintetica"])
        print("Subido en oculto: https://youtu.be/" + v["id"])
        if e := revisar(v, "unlisted", cfg["canal"]): sys.exit("; ".join(e))
        print("Canal y visibilidad correctos"); return
    slug = next((s for s in leer("cola.json")["cola"] if s not in P), None)
    if not slug: print("Cola vacía"); return
    e = errores(slug)
    if e: sys.exit(f"{slug}: " + "; ".join(e))
    m = json.loads((ROOT / "posts" / slug / "youtube.json").read_text(encoding="utf-8")); print(f"→ {slug}\n{m['titulo']}\n\n{m['descripcion']}\n")
    if probar: return
    if not cfg["activo"]: print("YouTube está apagado (youtube/config.json)"); return
    ahora = D.datetime.now(D.timezone.utc); dia = ahora.astimezone(ZoneInfo("Europe/Madrid")).date()
    F = [D.datetime.fromisoformat(v["fecha"]) for v in P.values()]; hoy = sum(f.astimezone(ZoneInfo("Europe/Madrid")).date() == dia for f in F)
    local = ahora.astimezone(ZoneInfo("Europe/Madrid")); tope = cfg["al_dia"] if local.hour >= 16 else 1   # por la mañana, como mucho uno: el segundo es el de la tarde
    if hoy >= tope: print(f"Hoy ya han salido {hoy} (tope: {tope})"); return
    if any(ahora - f < D.timedelta(minutes=45) for f in F): print("Ha salido uno hace menos de 45 minutos"); return
    v = subir(permiso(), ROOT / "posts" / slug / "reel.mp4", m, cfg["visibilidad"], cfg["voz_sintetica"])
    P[slug] = {"fecha": ahora.isoformat(), "id": v["id"]}; (Y / "publicados.json").write_text(json.dumps(hechos, ensure_ascii=False, indent=1) + "\n", encoding="utf-8"); print("Publicado en YouTube:", slug, "https://youtu.be/" + v["id"])
    for x in revisar(v, cfg["visibilidad"], cfg["canal"]): print("::warning::" + x)

if __name__ == "__main__": main()
