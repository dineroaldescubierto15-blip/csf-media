#!/usr/bin/env python3
"""Gemini mira vídeos públicos de Instagram y TikTok y explica por qué funcionan (2-1-2027, petición de Pol: «guarda el link… y que faci l'anàlisi»). Los de YouTube los mira directamente por el enlace (docs/youtube.md).
  GEMINI_API_KEY=… IG_TOKEN=… NICHO_DIR=<temporal> python3 tools/mira.py <enlace>[,@cuenta] …     → nicho.json (se cifra como stats/mira*.enc)
Instagram: el vídeo sale de la API oficial (business_discovery: solo cuentas profesionales y sus últimas ~60 publicaciones). TikTok: yt-dlp sin sesión. Los vídeos se borran; solo queda el análisis. Se copia la idea, nunca el guion ni los dibujos."""
import base64, json, os, pathlib, re, subprocess, sys, tempfile, time, urllib.error, urllib.parse, urllib.request
V = "https://graph.facebook.com/v22.0"; UID = os.environ.get("IG_USER_ID", "").strip() or "17841428832055293"; M = os.environ.get("GEMINI_MODEL", "gemini-flash-lite-latest")
P = """Eres analista de vídeo corto para una cuenta pequeña española de finanzas personales hecha con dibujos y voz sintética. Mira el vídeo ENTERO con sonido y responde SOLO JSON con: {"tema":"","tipo_imagen":"cara a cámara|dibujos|mano/objeto real|texto|IA|mixto","narrador":"voz en off|persona|sin voz","gancho_0_3s":"qué se ve y la frase exacta","estructura":["bloque con su segundo"],"cada_cuanto_cambia_la_imagen_s":0,"texto_en_pantalla":"","cierre":"qué pide al final","por_que_engancha":["3 razones"],"por_que_se_comparte":"","problemas":"datos dudosos o cosas que no copiaríamos","idea_para_nosotros":"una adaptación concreta para España, con gancho propio, sin copiar el guion","se_puede_hacer_con_dibujos":"si|no|en parte"}"""
def pide(u, d=None, h=None, t=90):
    with urllib.request.urlopen(urllib.request.Request(u, data=json.dumps(d).encode() if d is not None else None, headers={"User-Agent": "Mozilla/5.0", "Content-Type": "application/json", **(h or {})}), timeout=t) as r: return json.load(r)
IG = {}
def cuenta(c):
    if c not in IG:
        f = f"business_discovery.username({c}){{username,followers_count,media_count,media.limit(60){{permalink,media_url,like_count,comments_count,timestamp,media_product_type,caption}}}}"
        try: IG[c] = pide(f"{V}/{UID}?" + urllib.parse.urlencode({"fields": f, "access_token": os.environ["IG_TOKEN"]}))["business_discovery"]
        except urllib.error.HTTPError as e: IG[c] = {"_e": e.code}
    return IG[c]
def gemini(f):
    b = {"contents": [{"parts": [{"inline_data": {"mime_type": "video/mp4", "data": base64.b64encode(f.read_bytes()).decode()}}, {"text": P}]}], "generationConfig": {"response_mime_type": "application/json", "temperature": .2}}
    for k in range(5):
        try: x = json.loads(pide(f"https://generativelanguage.googleapis.com/v1beta/models/{M}:generateContent", b, {"x-goog-api-key": os.environ["GEMINI_API_KEY"]}, 240)["candidates"][0]["content"]["parts"][0]["text"]); return x if isinstance(x, dict) else x[0]
        except urllib.error.HTTPError as e:
            if e.code in (400, 403): return {"error": f"Gemini {e.code}"}
            time.sleep(30)
        except Exception as e: err = type(e).__name__; time.sleep(8)
    return {"error": "Gemini no responde"}
R = []
for a in sys.argv[1:]:
    u, _, c = a.partition(",@"); o = {"url": u}; 
    if not re.match(r"https://(www\.)?(instagram|tiktok)\.com/", u): continue
    with tempfile.TemporaryDirectory() as td:
        f, g = pathlib.Path(td) / "a.mp4", pathlib.Path(td) / "b.mp4"
        try:
            if "instagram" in u:
                d = cuenta(c); k = u.rstrip("/").split("/")[-1]; o.update(cuenta=c, seguidores=d.get("followers_count")); m = next((x for x in (d.get("media") or {}).get("data", []) if k in (x.get("permalink") or "")), None)
                if not m: o["error"] = f"cuenta no disponible ({d['_e']})" if "_e" in d else "no está entre sus últimas 60"
                else:
                    o.update(likes=m.get("like_count"), comentarios=m.get("comments_count"), fecha=m.get("timestamp"), caption=(m.get("caption") or "")[:300])
                    if m.get("media_url"): f.write_bytes(urllib.request.urlopen(m["media_url"], timeout=90).read())
                    else: o["error"] = "sin vídeo en la API"
            else:
                r = subprocess.run(["yt-dlp", "-q", "--no-warnings", "-f", "mp4/best", "-o", str(f), "--print-json", u], capture_output=True, text=True, timeout=150); i = json.loads(r.stdout or "{}"); o.update(cuenta=i.get("uploader"), vistas=i.get("view_count"), likes=i.get("like_count"), compartidos=i.get("repost_count"), caption=(i.get("description") or "")[:300])
                if not f.exists(): o["error"] = "no se pudo bajar"
            if f.exists():
                subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(f), "-t", "150", "-vf", "scale=-2:640", "-c:v", "libx264", "-preset", "veryfast", "-crf", "31", "-c:a", "aac", "-b:a", "48k", "-ac", "1", str(g)], check=True); o["analisis"] = gemini(g)
        except Exception as e: o["error"] = type(e).__name__
    R.append(o); print(u.split("/")[-1] or u, o.get("error") or (o.get("analisis") or {}).get("error") or "ok", flush=True)
q = pathlib.Path(os.environ["NICHO_DIR"]); q.mkdir(parents=True, exist_ok=True); (q / "nicho.json").write_text(json.dumps({"videos": R}, ensure_ascii=False), encoding="utf-8")
