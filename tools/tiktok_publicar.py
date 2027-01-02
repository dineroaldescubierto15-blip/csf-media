#!/usr/bin/env python3
"""Publica en TikTok (vía Zernio, plan gratuito, API oficial auditada) cada Reel que acaba de salir en Instagram.
Mismo sistema que mustang-media (decisión de Pol, 13-12-2026). Sin trabajo manual:
  1. Lee los últimos Reels publicados en Instagram (API oficial, IG_TOKEN).
  2. Los empareja con su posts/<slug>/post.json por el caption.
  3. Si salió hace < 72 h y aún no está en tiktok/publicados.json: sube posts/<slug>/reel.mp4 a Zernio y lo publica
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
INICIO = datetime.datetime(2026, 12, 13, 12, 0, tzinfo=datetime.timezone.utc)  # TikTok conectado
LEGAL = "Contenido informativo, no es asesoramiento financiero."
# 22-12-2026: TikTok eliminó csf-125 (lotería) por sus normas sobre juegos de azar y restringió publicar hasta el 24-12 20:45.
# Pausa hasta pasada la restricción y, para siempre, nada de lotería/apuestas en TikTok (Pol): se marcan como omitidos.
PAUSA_HASTA = datetime.datetime(2026, 12, 22, 14, 0, tzinfo=datetime.timezone.utc)  # restricción levantada tras la formación de Pol (22-12, 14:56)
AZAR = re.compile(r"loter|d[ée]cimos\b|d[ée]cimo[ -](de|compartid|premiad)|el gordo|sorteo|apuesta|casino|bingo|quiniela|euromill|primitiva|tragaperr|apostar|juegos? de azar|rasca|cup[óo]n|ruleta|p[óo]ker|\bbote\b", re.I)
# 2-1-2027: la serie «Retos de inversión» y las cuentas remuneradas llevan publicidad en el regalo: solo Instagram.
SOLO_IG = re.compile(r"_reel-inversion-|cuenta-remunerada")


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
            if "--probar" in sys.argv:
                for m in r.json().get("data", [])[:6]:
                    print("IGMEDIA", m.get("timestamp"), m.get("media_product_type"), (m.get("caption") or "")[:40].replace("\n", " "))
            return [m for m in r.json().get("data", []) if m.get("media_product_type") == "REELS"]
    raise SystemExit(f"Instagram no responde: {r.status_code} {r.text[:200]}")


def posts_por_caption():
    out = {}
    for p in (ROOT / "posts").glob("*/post.json"):
        if p.parent.name.startswith("trial-"):  # Reels de prueba (28-12-2026): nunca se publican en TikTok
            continue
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
                               "allow_stitch": False, "content_preview_confirmed": True, "express_consent_given": True,
                               "video_made_with_ai": True},  # voz sintética: TikTok pide etiquetarla (Pol, 2-1-2027; docs/tiktok.md)
            "publishNow": True}
    post = zernio("POST", "/posts", json=body).get("post") or {}
    print("   etiqueta de IA según Zernio:", "sí" if '"video_made_with_ai": true' in json.dumps(post) else "no consta en la respuesta")
    return post.get("_id", "ok")


def main():
    probar = "--probar" in sys.argv
    if "--cuentas" in sys.argv:
        for a in zernio("GET", "/accounts").get("accounts", []):
            print(a.get("platform"), a.get("_id"), a.get("username") or a.get("displayName"))
        return
    estado = json.loads(ESTADO.read_text()) if ESTADO.exists() else {"publicados": {}}
    hechos = estado.setdefault("publicados", {})
    if not probar and datetime.datetime.now(datetime.timezone.utc) < PAUSA_HASTA:
        print("TikTok en pausa hasta", PAUSA_HASTA.isoformat(), "(restricción de TikTok)"); return
    # Como mucho uno por franja (14-12-2026): las franjas las lanza el cron y también responder-comentarios.yml a la
    # hora exacta; si ya salió uno hace < 100 min, no se publica otro (FORZAR=1 para saltárselo a mano).
    ult = max((datetime.datetime.fromisoformat(v["fecha"]) for v in hechos.values() if v.get("fecha")), default=None)
    if not probar and ult and not os.environ.get("FORZAR") and \
            (datetime.datetime.now(datetime.timezone.utc) - ult).total_seconds() < 100 * 60:
        print("Ya se publicó uno en TikTok hace menos de 100 min:", ult.isoformat()); return
    # Vídeos hechos para TikTok (29-12-2026, docs/virales.md): tiktok/cola.json, solo los que Pol ha aprobado y en ese orden. Pasan delante de los Reels de Instagram.
    f = ROOT / "tiktok" / "cola.json"
    for slug in (json.loads(f.read_text()).get("cola", []) if f.exists() else []):
        c = ROOT / "posts" / slug
        if slug in hechos or not re.fullmatch(r"[a-z0-9_-]+", slug): continue
        if not (c / "reel.mp4").exists() or not (c / "tiktok.txt").exists() or AZAR.search(slug + " " + (c / "tiktok.txt").read_text()):
            print("No se puede publicar (falta vídeo o texto, o es azar):", slug); continue
        print("→ propio de TikTok:", slug)
        if probar: break
        try:
            hechos[slug] = {"propio": True, "zernio_id": publicar(c, texto_tiktok(c, ""), cuenta_tiktok()), "fecha": datetime.datetime.now(datetime.timezone.utc).isoformat()}
            print("Publicado en TikTok:", slug)
        except Exception as e:
            print("ERROR:", slug, e); continue
        ESTADO.write_text(json.dumps(estado, ensure_ascii=False, indent=1) + "\n"); return
    idx = posts_por_caption()
    ahora = datetime.datetime.now(datetime.timezone.utc)
    cuenta = None
    # Del más antiguo al más nuevo y UNO por pasada (14-12-2026): si hay varios pendientes, salen en las franjas siguientes (14:00, 18:00, 20:30)
    # en lugar de todos de golpe.
    reels = sorted(reels_instagram(), key=lambda m: m["timestamp"])
    if probar:   # qué ha salido en Instagram en las últimas 30 h y si se ha emparejado con su post.json
        for m in reels:
            t = datetime.datetime.strptime(m["timestamp"], "%Y-%m-%dT%H:%M:%S%z")
            if (ahora - t).total_seconds() < 30 * 3600:
                c = idx.get(norm(m.get("caption")))
                print("IG", m["timestamp"], c.name if c else "SIN post.json: " + (m.get("caption") or "")[:50].replace("\n", " "),
                      "| TikTok: sí" if c and c.name in hechos else "")
    for m in reels:
        t = datetime.datetime.strptime(m["timestamp"], "%Y-%m-%dT%H:%M:%S%z")
        carpeta = idx.get(norm(m.get("caption")))
        # Solo lo que salió en Instagram desde que existe el TikTok (csf-94 en adelante): los anteriores colaban delante
        # (14-12-2026 salió csf-74, del día 12, en lugar de csf-92)
        if not carpeta or carpeta.name in hechos or (ahora - t).total_seconds() > 72 * 3600 or t < INICIO:
            continue
        if SOLO_IG.search(carpeta.name):
            print("Solo en Instagram (lleva publicidad):", carpeta.name); continue
        if AZAR.search(carpeta.name) or AZAR.search(m.get("caption") or ""):
            print("Omitido en TikTok (lotería/azar):", carpeta.name)
            if not probar:
                hechos[carpeta.name] = {"instagram": m.get("permalink"), "omitido": "azar", "fecha": None}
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
        except Exception as e:  # se reintenta en la siguiente pasada (mientras tenga < 72 h)
            print("ERROR:", carpeta.name, e)
    ESTADO.write_text(json.dumps(estado, ensure_ascii=False, indent=1) + "\n")


if __name__ == "__main__":
    main()
