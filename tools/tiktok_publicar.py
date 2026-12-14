#!/usr/bin/env python3
"""Publica en TikTok (vía Zernio, plan gratuito, API oficial auditada) cada Reel que acaba de salir en Instagram.
Mismo sistema que mustang-media (decisión de Pol, 13-12-2026). Sin trabajo manual:
  1. Lee los últimos Reels publicados en Instagram (API oficial, IG_TOKEN).
  2. Los empareja con su posts/<slug>/post.json por el caption.
  3. Si salió hace < 26 h y aún no está en tiktok/publicados.json: sube posts/<slug>/reel.mp4 a Zernio y lo publica
     en el TikTok de la cuenta (público). Texto: posts/<slug>/tiktok.txt si existe; si no, sale del caption.
  4. Lo apunta en tiktok/publicados.json (el workflow lo guarda en el repo) para no repetirlo nunca.
En los retos, el "Comenta PALABRA" solo funciona en Instagram: el texto de TikTok manda a Instagram a por la plantilla.
  ZERNIO_API_KEY=... IG_TOKEN=... python3 tools/tiktok_publicar.py [--probar] [--cuentas]
Cuenta de TikTok: la de Zernio cuyo usuario contiene ZERNIO_TIKTOK_MATCH (por defecto "capital") o ZERNIO_TIKTOK_ID.
"""
import json, os, re, sys, pathlib, datetime, unicodedata
import requests

ROOT = pathlib.Path(__file__).resolve().parent.parent
API = "https://zernio.com/api/v1"
VER = "v22.0"
ESTADO = ROOT / "tiktok" / "publicados.json"
LEGAL = "Contenido informativo, no es asesoramiento financiero."


def zernio(method, path, **kw):
    r = requests.request(method, API + path, headers={"Authorization": f"Bearer {os.environ['ZERNIO_API_KEY']}"},
                         timeout=120, **kw)
    if r.status_code >= 400:
        raise RuntimeError(f"Zernio {path}: {r.status_code} {r.text[:300]}")
    return r.json()


def cuenta_tiktok():
    if os.environ.get("ZERNIO_TIKTOK_ID"):
        return os.environ["ZERNIO_TIKTOK_ID"]
    patron = os.environ.get("ZERNIO_TIKTOK_MATCH", "capital").lower()
    cs = [a for a in zernio("GET", "/accounts").get("accounts", []) if a.get("platform") == "tiktok"]
    for a in cs:
        if patron in f"{a.get('username', '')} {a.get('displayName', '')}".lower():
            return a["_id"]
    raise SystemExit(f"No hay ninguna cuenta de TikTok con '{patron}' en Zernio: conecta el TikTok de CSF en Zernio "
                     f"(cuentas vistas: {[a.get('username') for a in cs]})")


def norm(t):
    t = unicodedata.normalize("NFKD", t or "").encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9]+", " ", t).strip()[:90]


def reels_instagram():
    tok = os.environ["IG_TOKEN"]
    uid = os.environ.get("IG_USER_ID", "").strip() or "17841428832055293"
    for base, who in ((f"https://graph.instagram.com/{VER}", "me"), (f"https://graph.facebook.com/{VER}", uid)):
        r = requests.get(f"{base}/{who}/media", params={"fields": "caption,timestamp,media_product_type,permalink",
                                                         "limit": 12, "access_token": tok}, timeout=60)
        if r.ok:
            return [m for m in r.json().get("data", []) if m.get("media_product_type") == "REELS"]
    raise SystemExit(f"Instagram no responde: {r.status_code} {r.text[:200]}")


def posts_por_caption():
    out = {}
    for p in (ROOT / "posts").glob("*/post.json"):
        try:
            d = json.loads(p.read_text())
        except Exception:
            continue
        if d.get("type") == "reel" and d.get("caption"):
            out[norm(d["caption"])] = p.parent
    return out


def texto_tiktok(carpeta, caption):
    f = carpeta / "tiktok.txt"
    if f.exists():
        return f.read_text().strip()[:2200]
    claves = json.loads((ROOT / "respuestas" / "claves.json").read_text()).get("reels", {})
    lineas = [l for l in caption.splitlines() if not l.startswith("📩") and LEGAL not in l]
    tags = " ".join(dict.fromkeys(re.findall(r"#\w+", caption) + ["#finanzaspersonales", "#ahorro", "#educacionfinanciera"]))
    cuerpo = re.sub(r"#\w+", "", "\n".join(lineas)).strip()
    cuerpo = re.sub(r"\n{3,}", "\n\n", cuerpo)
    extra = ""
    if carpeta.name in claves:
        extra = (f"\n\n📩 La plantilla gratis está en Instagram: comenta {claves[carpeta.name]['palabra']} en este "
                 f"Reel en @capital.sin.filtros y te llega por privado.")
    return f"{cuerpo}{extra}\n\n{' '.join(tags.split()[:6])}\n\n{LEGAL}"[:2200]


def publicar(carpeta, texto, cuenta):
    mp4 = carpeta / "reel.mp4"
    pre = zernio("POST", "/media/presign", json={"filename": f"{carpeta.name}.mp4", "contentType": "video/mp4",
                                                  "size": mp4.stat().st_size})
    with mp4.open("rb") as fh:
        requests.put(pre["uploadUrl"], data=fh, headers={"Content-Type": "video/mp4"}, timeout=600).raise_for_status()
    body = {"content": texto, "mediaItems": [{"type": "video", "url": pre["publicUrl"]}],
            "platforms": [{"platform": "tiktok", "accountId": cuenta}],
            "tiktokSettings": {"privacy_level": "PUBLIC_TO_EVERYONE", "allow_comment": True, "allow_duet": False,
                               "allow_stitch": False, "content_preview_confirmed": True, "express_consent_given": True},
            "publishNow": True}
    return (zernio("POST", "/posts", json=body).get("post") or {}).get("_id", "ok")


def sondear_comentarios():
    """¿Deja Zernio leer y responder comentarios de TikTok? (14-12-2026). Solo imprime códigos y nombres de campos."""
    h = {"Authorization": f"Bearer {os.environ['ZERNIO_API_KEY']}"}
    for url in ("https://zernio.com/api/v1/openapi.json", "https://zernio.com/openapi.json", "https://zernio.com/api/openapi.json",
                "https://docs.zernio.com/openapi.json", "https://zernio.com/llms.txt", "https://docs.zernio.com/llms.txt",
                "https://docs.zernio.com/llms-full.txt"):
        try:
            r = requests.get(url, headers=h, timeout=30)
            print("DOC", url, r.status_code, len(r.text))
            if r.ok:
                for l in r.text.splitlines():
                    if re.search(r"comment|inbox", l, re.I):
                        print("   ", l.strip()[:220])
        except Exception as e:
            print("DOC", url, "error", type(e).__name__)
    cuenta = cuenta_tiktok()
    pid = next(iter(json.loads(ESTADO.read_text()).get("publicados", {}).values()), {}).get("zernio_id", "x")
    for path in ("/inbox/comments", f"/inbox/comments?accountId={cuenta}", "/comments", f"/comments?accountId={cuenta}",
                 f"/posts/{pid}/comments", f"/posts/{pid}", f"/inbox/comments/{pid}", f"/accounts/{cuenta}/comments", "/inbox"):
        r = requests.get(API + path.replace(cuenta, cuenta), headers=h, timeout=30)
        try:
            j = r.json(); forma = list(j.keys())[:10] if isinstance(j, dict) else f"lista {len(j)}"
        except Exception:
            forma = r.text[:80]
        msg = j.get("error") or j.get("message") if isinstance(j, dict) and not r.ok else ""
        print("API", path.replace(cuenta, "<cuenta>").replace(pid, "<post>"), r.status_code, forma, str(msg)[:160])


def main():
    probar = "--probar" in sys.argv
    if "--cuentas" in sys.argv:
        for a in zernio("GET", "/accounts").get("accounts", []):
            print(a.get("platform"), a.get("_id"), a.get("username") or a.get("displayName"))
        sondear_comentarios()
        return
    estado = json.loads(ESTADO.read_text()) if ESTADO.exists() else {"publicados": {}}
    hechos = estado.setdefault("publicados", {})
    idx = posts_por_caption()
    ahora = datetime.datetime.now(datetime.timezone.utc)
    cuenta = None
    # Del más antiguo al más nuevo y UNO por pasada (14-12-2026): si hay varios pendientes, salen espaciados (~1 h)
    # en lugar de todos de golpe.
    reels = sorted(reels_instagram(), key=lambda m: m["timestamp"])
    for m in reels:
        t = datetime.datetime.strptime(m["timestamp"], "%Y-%m-%dT%H:%M:%S%z")
        carpeta = idx.get(norm(m.get("caption")))
        if not carpeta or carpeta.name in hechos or (ahora - t).total_seconds() > 26 * 3600:
            continue
        if not (carpeta / "reel.mp4").exists():
            print("Sin reel.mp4:", carpeta.name); continue
        texto = texto_tiktok(carpeta, m.get("caption") or "")
        print(f"→ {carpeta.name} (Instagram {m['timestamp']})\n{texto}\n")
        if probar:
            continue
        cuenta = cuenta or cuenta_tiktok()
        try:
            pid = publicar(carpeta, texto, cuenta)
            hechos[carpeta.name] = {"instagram": m.get("permalink"), "zernio_id": pid, "fecha": ahora.isoformat()}
            print("Publicado en TikTok:", carpeta.name, pid)
            break
        except Exception as e:  # se reintenta en la siguiente pasada (mientras tenga < 26 h)
            print("ERROR:", carpeta.name, e)
    ESTADO.write_text(json.dumps(estado, ensure_ascii=False, indent=1) + "\n")


if __name__ == "__main__":
    main()
