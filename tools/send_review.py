#!/usr/bin/env python3
"""Envía a Telegram el álbum de revisión de un post con botones Aprobar / Rechazar.

Uso:
  CSF_TG_TOKEN=... CSF_TG_CHAT=... python3 tools/send_review.py <slug> "<titulo>" ["<mensaje>"]

Lee posts/<slug>/post.json (generado con tools/build_post.py).
El token NUNCA se guarda en este repositorio (es público): se pasa por variable de entorno.
No consume operaciones de Make.
"""
import json, os, sys, pathlib, urllib.request, html

def api(token, method, payload):
    req = urllib.request.Request(
        f"https://api.telegram.org/bot{token}/{method}",
        data=json.dumps(payload).encode(), headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=60) as r:
        res = json.load(r)
    if not res.get("ok"):
        sys.exit(f"Telegram error en {method}: {res}")
    return res["result"]

def main():
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    slug, titulo = sys.argv[1], sys.argv[2]
    mensaje = sys.argv[3] if len(sys.argv) > 3 else ""
    token, chat = os.environ.get("CSF_TG_TOKEN"), os.environ.get("CSF_TG_CHAT")
    if not token or not chat:
        sys.exit("Faltan CSF_TG_TOKEN / CSF_TG_CHAT")
    post = json.loads((pathlib.Path(__file__).resolve().parent.parent / "posts" / slug / "post.json").read_text())
    # 29-12-2026 (Pol): antes de llegar a pendientes, comprobar que el Reel enviará SU regalo y no el de otro con la misma palabra (docs/respuestas.md)
    sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent)); import comprobar_regalo
    errores, avisos = comprobar_regalo.comprueba(slug)
    for x in avisos: print("aviso (regalo):", x)
    import caption_check   # lo que se lee antes de «… más» y texto de robot (29-12-2026)
    vista, e2, a2 = caption_check.revisa(post["caption"]); print("se lee primero:", vista); [print("aviso (caption):", x) for x in a2]
    if e2: sys.exit(f"NO ENVIADO: arregla el caption de {slug}:\n- " + "\n- ".join(e2))
    if errores: sys.exit(f"NO ENVIADO: {slug} no enviaría bien su regalo:\n- " + "\n- ".join(errores))
    buttons = {"inline_keyboard": [[
        {"text": "✅ Aprobar", "callback_data": f"ok:{slug}"},
        {"text": "❌ Rechazar", "callback_data": f"no:{slug}"}]]}
    if post.get("type") == "reel":
        # 27-12-2026 (Pol): un Reel de potencial bajo no se envía; antes se rehace (docs/formula-exitos.md §7)
        f = pathlib.Path(__file__).resolve().parent.parent / "viralidad" / "puntuaciones.json"
        x = (json.loads(f.read_text(encoding="utf-8")).get("reels", {}) if f.exists() else {}).get(slug, {}).get("indice")
        if (x is None or x < 50) and not os.environ.get("CSF_BAJO_MOTIVO"):
            sys.exit(f"NO ENVIADO: {slug} tiene índice {x} (mínimo 50). Rehazlo como en docs/formula-exitos.md §7 y puntúa otra vez. "
                     "Solo si es una noticia o un plazo real que no admite otra mecánica: CSF_BAJO_MOTIVO=\"motivo\" (se añade al mensaje a Pol).")
        if x is None or x < 50: mensaje += f"\n\nPotencial bajo ({x}) a propósito: {os.environ['CSF_BAJO_MOTIVO']}"
        cap = f"<b>🎬 {html.escape(titulo)}</b>" + (f"\n\n{html.escape(mensaje)}" if mensaje else "")
        api(token, "sendVideo", {"chat_id": chat, "video": post["video_url"], "caption": cap[:1024],
                                 "parse_mode": "HTML", "supports_streaming": True, "disable_notification": True})
        texto = f"<b>Caption del Reel:</b>\n{html.escape(post['caption'])}"
        api(token, "sendMessage", {"chat_id": chat, "text": texto[:4096], "parse_mode": "HTML",
                                   "disable_web_page_preview": True, "reply_markup": buttons})
        print(f"Aviso enviado (reel): {slug}")
        return
    media = [{"type": "photo", "media": f["image_url"]} for f in post["files"]][:10]
    api(token, "sendMediaGroup", {"chat_id": chat, "media": media, "disable_notification": True})
    texto = f"<b>{html.escape(titulo)}</b>\n\n"
    if mensaje:
        texto += f"{html.escape(mensaje)}\n\n"
    texto += f"<b>Caption:</b>\n{html.escape(post['caption'])}"
    api(token, "sendMessage", {
        "chat_id": chat, "text": texto[:4096], "parse_mode": "HTML", "disable_web_page_preview": True,
        "reply_markup": buttons})
    print(f"Aviso enviado: {slug}")

if __name__ == "__main__":
    main()
