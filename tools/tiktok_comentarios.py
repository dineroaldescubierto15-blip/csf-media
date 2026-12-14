#!/usr/bin/env python3
"""Respuesta pública a los comentarios de TikTok en los Reels de retos (14-12-2026, petición de Pol: que quien comenta
en TikTok no se quede sin respuesta). TikTok no deja enviar privados por API: se contesta en público y se manda a
Instagram, donde la plantilla llega sola (tools/responder_comentarios.py).

Mismas reglas que en Instagram (respuestas/claves.json): la palabra del reto (con hasta 2 faltas si es larga) o
cualquier comentario si el Reel tiene "todos": true. Vía Zernio: GET /inbox/comments/{postId}?accountId=… y
POST /inbox/comments/{postId} {accountId, commentId, message}. Los ya contestados se guardan en
tiktok/comentarios.json para no repetir.
  ZERNIO_API_KEY=... python3 tools/tiktok_comentarios.py [--probar]
"""
import json, os, sys, pathlib
import requests

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
from responder_comentarios import contiene  # noqa: E402
from tiktok_publicar import cuenta_tiktok, API, ESTADO  # noqa: E402

HECHOS = ROOT / "tiktok" / "comentarios.json"
RESPUESTAS = [  # varias, para que no parezcan copiadas
    "¡Te la mandamos por Instagram! 📩 Comenta {p} en este mismo Reel en @capital.sin.filtros y te llega por privado.",
    "📩 La plantilla se envía desde Instagram: comenta {p} en el Reel de @capital.sin.filtros y la recibes al momento.",
    "¡Hecho! Búscanos en Instagram (@capital.sin.filtros), comenta {p} en este Reel y te llega gratis por privado 📩",
    "Por aquí TikTok no nos deja mandarla 😅 Comenta {p} en el Reel de Instagram @capital.sin.filtros y te llega sola.",
    "📩 Gratis en Instagram: @capital.sin.filtros → este mismo Reel → comenta {p}. Te llega por privado (mira «Solicitudes»).",
    "¡Claro! Comenta {p} en el Reel de Instagram @capital.sin.filtros y te enviamos la plantilla por privado 📩",
]


def campo(d, *ks):
    for k in ks:
        v = d.get(k)
        if v not in (None, ""):
            return v
    return None


def main():
    probar = "--probar" in sys.argv
    h = {"Authorization": f"Bearer {os.environ['ZERNIO_API_KEY']}"}
    claves = json.loads((ROOT / "respuestas" / "claves.json").read_text(encoding="utf-8"))
    publicados = json.loads(ESTADO.read_text()).get("publicados", {}) if ESTADO.exists() else {}
    hechos = json.loads(HECHOS.read_text()) if HECHOS.exists() else {"respondidos": []}
    ya = set(hechos.setdefault("respondidos", []))
    cuenta = cuenta_tiktok()
    tot = {"vistos": 0, "con_palabra": 0, "enviados": 0, "errores": 0}
    for slug, info in publicados.items():
        cfg = claves["reels"].get(slug)
        pid = info.get("zernio_id")
        if not cfg or not pid:
            continue
        cursor, n = None, 0
        while True:
            p = {"accountId": cuenta, "limit": 50}
            if cursor: p["cursor"] = cursor
            r = requests.get(f"{API}/inbox/comments/{pid}", headers=h, params=p, timeout=60)
            if r.status_code >= 400:
                print(f"{slug}: leer comentarios: {r.status_code} {r.text[:200]}"); tot["errores"] += 1; break
            d = r.json()
            items = campo(d, "comments", "data") or []
            if items and "--forma" in sys.argv:
                print("forma:", {k: type(v).__name__ for k, v in items[0].items()})
            for c in items:
                tot["vistos"] += 1
                cid = str(campo(c, "id", "commentId", "_id", "platformCommentId") or "")
                autor = campo(c, "from", "author", "user") or {}
                quien = (campo(autor, "username", "name", "displayName") or "") if isinstance(autor, dict) else str(autor)
                if not cid or cid in ya or "capital" in str(quien).lower() or c.get("isOwner") or c.get("fromMe"):
                    continue
                texto = campo(c, "message", "text", "content") or ""
                if not (cfg.get("todos") or any(contiene(texto, w) for w in [cfg["palabra"], *cfg.get("alias", [])]) or contiene(texto, claves.get("comodin", "RETO"))):
                    continue
                tot["con_palabra"] += 1
                msg = RESPUESTAS[sum(map(ord, cid)) % len(RESPUESTAS)].format(p=cfg["palabra"])
                if not cfg.get("reto"):  # regalo que no es plantilla de reto (14-12-2026)
                    msg = msg.replace("Te la mandamos", "Te lo mandamos").replace("La plantilla se envía", "El regalo se envía").replace("mandarla", "mandarlo").replace("te llega sola", "te llega solo").replace("te enviamos la plantilla", "te lo enviamos").replace("la plantilla", "el regalo").replace("la recibes", "lo recibes")
                if probar:
                    print(f"{slug}: respondería a {cid}: {msg}"); continue
                rr = requests.post(f"{API}/inbox/comments/{pid}", headers=h, timeout=60,
                                   json={"accountId": cuenta, "commentId": cid, "message": msg})
                if rr.status_code >= 400:
                    print(f"{slug}: responder {cid}: {rr.status_code} {rr.text[:200]}"); tot["errores"] += 1
                    continue
                ya.add(cid); hechos["respondidos"].append(cid); tot["enviados"] += 1; n += 1
            pag = d.get("pagination") or {}
            cursor = campo(pag, "nextCursor", "cursor") if pag.get("hasMore") else None
            if not cursor:
                break
        print(f"{slug}: {n} respuestas en TikTok")
    if not probar:
        HECHOS.write_text(json.dumps(hechos, ensure_ascii=False, indent=1) + "\n")
    print("TikTok:", ", ".join(f"{k} {v}" for k, v in tot.items()))


if __name__ == "__main__":
    main()
