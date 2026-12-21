#!/usr/bin/env python3
"""Vigilancia de las respuestas automáticas (21-12-2026, Pol: "que no torni a passar mai més").

  vigilancia_respuestas.py hueco        avisa a Pol por Telegram si la pasada anterior acabó hace > 90 min
                                         (el cron de GitHub se saltó 9 h el 21-12-2026 y quedaron comentarios sin respuesta)
  vigilancia_respuestas.py errores N    avisa si N de las 18 pasadas de esta ejecución dieron error (token caducado,
                                         permisos…); como mucho a las 7, 13 y 19 UTC para no repetir el aviso cada hora.

Necesita GH_TOKEN, GITHUB_REPOSITORY, GITHUB_RUN_ID y los secretos CSF_TG_TOKEN y CSF_TG_CHAT (si faltan, solo imprime).
"""
import datetime, json, os, sys, urllib.parse, urllib.request

def avisar(texto):
    print("AVISO:", texto)
    tok, chat = os.environ.get("CSF_TG_TOKEN", "").strip(), os.environ.get("CSF_TG_CHAT", "").strip()
    if not tok or not chat:
        print("Sin CSF_TG_TOKEN/CSF_TG_CHAT: no se envía a Telegram"); return
    data = urllib.parse.urlencode({"chat_id": chat, "text": "⚠️ Respostes automàtiques\n" + texto}).encode()
    try:
        urllib.request.urlopen(f"https://api.telegram.org/bot{tok}/sendMessage", data, timeout=20).read()
    except Exception as e:
        print("Telegram falló:", e)

def gh(path):
    req = urllib.request.Request("https://api.github.com/" + path, headers={
        "Authorization": "Bearer " + os.environ["GH_TOKEN"], "Accept": "application/vnd.github+json"})
    return json.load(urllib.request.urlopen(req, timeout=20))

def hueco():
    print("Telegram configurado:", "sí" if os.environ.get("CSF_TG_TOKEN") and os.environ.get("CSF_TG_CHAT") else "NO (faltan los secretos)")
    repo, yo = os.environ["GITHUB_REPOSITORY"], int(os.environ.get("GITHUB_RUN_ID", "0"))
    runs = gh(f"repos/{repo}/actions/workflows/responder-comentarios.yml/runs?per_page=10&status=completed")["workflow_runs"]
    previas = [r for r in runs if r["id"] != yo and (r.get("conclusion") != "cancelled")]
    if not previas:
        return
    fin = datetime.datetime.fromisoformat(previas[0]["updated_at"].replace("Z", "+00:00"))
    minutos = (datetime.datetime.now(datetime.timezone.utc) - fin).total_seconds() / 60
    print(f"Pasada anterior acabada hace {minutos:.0f} min")
    if minutos > 90:
        avisar(f"Hi ha hagut {minutos / 60:.1f} h sense respondre comentaris (GitHub no va engegar la passada). "
               "Ja torna a funcionar i contesta els pendents ara mateix.")

def errores(n):
    print(f"Pasadas con error: {n}/18")
    if n >= 6 and datetime.datetime.now(datetime.timezone.utc).hour in (7, 13, 19):
        avisar(f"{n} de 18 passades amb error: pot ser que el token d'Instagram hagi caducat o hagi perdut permisos "
               "(docs/respuestas.md). Mentrestant, els comentaris amb paraula no reben la plantilla.")

if __name__ == "__main__":
    if sys.argv[1:2] == ["hueco"]:
        hueco()
    elif sys.argv[1:2] == ["errores"]:
        errores(int(sys.argv[2]))
    else:
        sys.exit(__doc__)
