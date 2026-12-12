#!/usr/bin/env python3
# Uso: python3 -I tools/nicho_panel.py <carpeta con nicho.json descifrado> <carpeta de salida>  (ambas FUERA del repo)
# Reduce nicho.json (tools/nicho.py, workflow nicho.yml) a filas para el panel: un vídeo por fila y una cuenta por fila.
import json, sys, pathlib
src, out = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2])
d = json.loads((src / "nicho.json").read_text())
code = pathlib.Path(__file__).read_text()
PAIS = {"finanzasya_": "Argentina"}  # por el contenido de sus vídeos (Milei, nafta, dólar)
def dur(v):
    s = v.get("duracion")
    if not s: return None
    return "<15 s" if s < 15 else "15-30 s" if s < 30 else "30-60 s" if s < 60 else "60-120 s" if s < 120 else ">120 s"
cols = ["plataforma", "cuenta", "tipo", "fecha", "dia", "hora", "duracion", "vistas", "likes", "comentarios",
        "compartidos", "guardados", "interacciones", "engagement", "multiplicador", "tema", "gancho_tipo"]
import re, statistics
def limpia(u):  # enlaces de TikTok sin parámetros de seguimiento
    if not u: return None
    m = re.match(r"(https://www\.tiktok\.com/@[^/]+/(?:video|photo)/\d+)", u)
    return m.group(1) if m else u.split("?")[0]
# Búsquedas por palabra clave (ScrapeCreators): sus cuentas no tienen mediana propia; mult_cerca = vistas ÷ mediana de
# vistas de los resultados de esa misma búsqueda y plataforma (>1 = destaca entre los mejores de esa palabra clave).
base = {}
for v in d["videos"]:
    if v["fuente"].startswith("busqueda") and v.get("vistas"):
        base.setdefault((v["plataforma"], v["fuente"]), []).append(v["vistas"])
base = {k: statistics.median(x) for k, x in base.items() if len(x) >= 3}
ANUNCIOS = {"interactivebrokers"}  # anuncios colados en la búsqueda del 12-12-2026
rows = []
for i, v in enumerate(d["videos"]):
    if v["cuenta"] in ANUNCIOS: continue
    r = {k: v.get(k) for k in cols}
    r["id"] = f"{v['plataforma'][:2]}-{v['id']}"
    r["fecha"] = (v.get("fecha") or "")[:10] or None
    r["tramo_duracion"] = dur(v)
    r["con_cifra"] = "sí" if v.get("con_cifra") else "no"
    r["serie"] = "sí" if v.get("serie") else "no"
    r["cta_comenta"] = "sí" if v.get("cta_comenta") else "no"
    r["idioma"] = v.get("idioma") or ("en" if v["cuenta"] in set(json.loads((pathlib.Path(__file__).resolve().parent.parent / "nicho" / "cuentas.json").read_text()).get("ingles", [])) else "es")
    r["pais"] = PAIS.get(v["cuenta"], "España/LatAm" if r["idioma"] == "es" else "EE. UU./R. Unido")
    r["gancho"] = (v.get("gancho") or "")[:160]
    r["url"] = limpia(v.get("url")) if (v.get("url") or "").startswith("https://") else None
    r["origen"] = "cerca" if v["fuente"].startswith("busqueda") else "compte"
    r["cerca"] = v["fuente"].split(": ", 1)[1] if v["fuente"].startswith("busqueda") else None
    b = base.get((v["plataforma"], v["fuente"]))
    r["mult_cerca"] = round(v["vistas"] / b, 2) if b and v.get("vistas") else None
    if r["origen"] == "cerca": r["multiplicador"] = None  # los gráficos de "què funciona" solo usan la mediana de cada cuenta
    rows.append(r)
gen = d["meta"]["generado"][:16].replace("T", " ") + " UTC"
meta = [{"label": "preparar.py", "value": code, "type": "code", "lang": "python"},
        {"label": "Input", "value": "nicho.json (tools/nicho.py, workflow nicho.yml)"},
        {"label": "Recogido", "value": gen},
        {"label": "Métricas", "value": "Búsquedas (ScrapeCreators): mult_cerca = vistas ÷ mediana de esa búsqueda. Instagram (API oficial, business_discovery): likes y comentarios, sin reproducciones de cuentas ajenas. TikTok (yt-dlp, páginas públicas): vistas, likes, comentarios, compartidos y guardados. multiplicador = vistas (TikTok) o interacciones (Instagram) ÷ mediana de esa cuenta."}]
(out / "nicho_videos.json").write_text(json.dumps({"rows": rows, "meta": meta}, ensure_ascii=False))
ING = set(json.loads((pathlib.Path(__file__).resolve().parent.parent / "nicho" / "cuentas.json").read_text()).get("ingles", []))
cu = [{**c, "id": f"{c['plataforma']}-{c['cuenta']}", "idioma": "en" if c["cuenta"] in ING else "es",
       "pais": PAIS.get(c["cuenta"], "EE. UU./R. Unido" if c["cuenta"] in ING else "España/LatAm")} for c in d["cuentas"] if c.get("publicaciones") != 0]
(out / "nicho_cuentas.json").write_text(json.dumps({"rows": cu, "meta": meta[1:3]}, ensure_ascii=False))
print(len(rows), len(cu))

# Formato (tools/formato.py): un vídeo medido por fila, sin el enlace firmado del vídeo.
fp = src / "formato.json"
if fp.exists():
    fr = json.loads(fp.read_text())["rows"]
    keep = ["id", "plataforma", "cuenta", "idioma", "grupo", "multiplicador", "vistas", "tema", "gancho_tipo", "gancho", "url",
            "duracion", "cortes", "cortes_s", "plano_medio_s", "primer_corte_s", "palabras_s", "primera_palabra_s", "voz",
            "texto_inicio", "cara_pct", "movimiento", "brillo", "saturacion", "gancho_voz"]
    rows_f = [{k: r.get(k) for k in keep} | {"url": limpia(r.get("url")) if (r.get("url") or "").startswith("https://") else None} for r in fr]
    (out / "formato_videos.json").write_text(json.dumps({"rows": rows_f, "meta": [
        {"label": "Origen", "value": "tools/formato.py (workflow nicho.yml): de cada cuenta, los vídeos que más y menos se salen de su mediana"},
        {"label": "Métricas", "value": "cortes_s: cambios de plano por segundo (ffmpeg, umbral 0,15); palabras_s: faster-whisper; cara_pct: % de fotogramas con cara (OpenCV); movimiento: diferencia media entre fotogramas a 0,2 s (0-100); texto_inicio: palabras leídas por OCR a los 0,5 s; saturacion y brillo: 0-255."}]}, ensure_ascii=False))
    print("formato:", len(rows_f))
