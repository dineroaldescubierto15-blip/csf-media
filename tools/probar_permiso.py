#!/usr/bin/env python3
"""Prueba un permiso nuevo de Instagram antes de usarlo (1-1-2027). Solo lee y crea un borrador que no se publica; no envía mensajes ni imprime el token ni identificadores.
  IG_TOKEN=... python3 tools/probar_permiso.py"""
import os, subprocess, sys
import responder_comentarios as R
tok = os.environ.get("IG_TOKEN", "").strip(); ig = "17841428832055293"; mal = 0
if not tok: sys.exit("Falta el secreto IG_PAGE_TOKEN")
R.BASE = f"https://graph.facebook.com/{R.VER}"
def prueba(nombre, f):
    global mal
    try: print("OK   ", nombre, "·", f())
    except Exception as e: mal += 1; print("FALLA", nombre, "·", str(e).replace(tok, "***")[:220])
med = []
def cuenta(): return R.call("GET", ig, {"fields": "username"}, tok)["username"]
def reels(): med.extend(R.call("GET", f"{ig}/media", {"fields": "id", "limit": 5}, tok)["data"]); return f"{len(med)} Reels leídos"
def coment(): return f"{len(R.call('GET', med[0]['id'] + '/comments', {'fields': 'id', 'limit': 10}, tok).get('data', []))} comentarios leídos"
def stats(): return f"{len(R.call('GET', med[0]['id'] + '/insights', {'metric': 'views,reach,reels_skip_rate'}, tok)['data'])} métricas"
def pag(): return "encontrada" if R.pagina(tok, ig) else (_ for _ in ()).throw(RuntimeError("no se encuentra la página vinculada"))
def conv():
    import dm_boton; ig2, c, ids, t = dm_boton.entrar(tok); return f"{len(R.call('GET', c + '/conversations', {'platform': 'instagram', 'fields': 'id', 'limit': 3}, t).get('data', []))} conversaciones leídas"
def nicho(): return "cuenta pública leída" if R.call("GET", ig, {"fields": "business_discovery.username(instagram){followers_count}"}, tok).get("business_discovery") else 1 / 0
def borra():
    r = subprocess.run([sys.executable, "tools/publicar_trial.py", "probar", "trial-cinco-11"], capture_output=True, text=True); t = (r.stdout + r.stderr).replace(tok, "***").strip().splitlines()
    if r.returncode: raise RuntimeError(t[-1] if t else "sin detalle")
    return t[-1][:160]
for n, f in (("cuenta", cuenta), ("lista de Reels", reels), ("comentarios", coment), ("estadísticas", stats), ("página (privados)", pag), ("botones (conversaciones)", conv), ("cuentas del nicho", nicho), ("borrador con portada, sin publicar", borra)): prueba(n, f)
sys.exit(1 if mal else 0)
