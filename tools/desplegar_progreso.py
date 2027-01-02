#!/usr/bin/env python3
"""Despliega el servicio de progreso (servidor/progreso, Cloudflare Worker + D1). Lo lanza desplegar-progreso.yml. Guía: docs/progreso.md
Necesita CLOUDFLARE_API_TOKEN y CLOUDFLARE_ACCOUNT_ID (secretos de GitHub). Crea la base la primera vez, aplica el esquema, despliega, comprueba y escribe la dirección en docs/plantillas/sync.js."""
import json, os, pathlib, re, secrets, subprocess, sys, time, urllib.error, urllib.request
R = pathlib.Path(__file__).resolve().parent.parent; D = R / "servidor/progreso"; N = "csf-progreso"; OR = "https://dineroaldescubierto15-blip.github.io"
tok, acc = os.environ.get("CLOUDFLARE_API_TOKEN", "").strip(), os.environ.get("CLOUDFLARE_ACCOUNT_ID", "").strip()
if not tok or not re.fullmatch(r"[0-9a-f]{32}", acc): sys.exit("Faltan los secretos CLOUDFLARE_API_TOKEN o CLOUDFLARE_ACCOUNT_ID (32 letras y números), o el ID de cuenta no es correcto.")

def api(m, p, d=None):
    q = urllib.request.Request(f"https://api.cloudflare.com/client/v4/accounts/{acc}{p}", method=m, data=json.dumps(d).encode() if d is not None else None, headers={"Authorization": f"Bearer {tok}", "Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(q, timeout=60) as r: return json.load(r)["result"]
    except urllib.error.HTTPError as e:
        try: x = json.load(e).get("errors")
        except Exception: x = ""
        raise RuntimeError(f"{m} {p}: {e.code} {x}") from None

def web(m, u, d=None, origen=OR):
    q = urllib.request.Request(u, method=m, data=json.dumps(d).encode() if d is not None else None, headers={"Origin": origen, "Content-Type": "application/json", "User-Agent": "csf"})
    with urllib.request.urlopen(q, timeout=20) as r: return json.load(r)

def main():
    db = next((x for x in api("GET", f"/d1/database?name={N}") if x["name"] == N), None)
    if not db:
        try: db = api("POST", "/d1/database", {"name": N, "jurisdiction": "eu"}); print("Base de datos creada (Unión Europea)")
        except RuntimeError as e: print("Sin jurisdicción UE:", e); db = api("POST", "/d1/database", {"name": N, "primary_location_hint": "weur"}); print("Base de datos creada (Europa occidental)")
    try: sub = (api("GET", "/workers/subdomain") or {}).get("subdomain")
    except RuntimeError: sub = None
    if not sub:
        for s in ("capitalsinfiltros", "capital-sin-filtros", f"csf-{secrets.token_hex(3)}"):
            try: sub = api("PUT", "/workers/subdomain", {"subdomain": s})["subdomain"]; break
            except RuntimeError as e: print(e)
    if not sub: sys.exit("No se ha podido crear la dirección workers.dev: entra una vez en Workers y Pages en el panel de Cloudflare y vuelve a lanzar este workflow.")
    w = D / "wrangler.toml"; w.write_text(re.sub(r'database_id = "[^"]*"', f'database_id = "{db["uuid"]}"', w.read_text()))
    for c in (["d1", "execute", N, "--remote", "--yes", "--file", "schema.sql"], ["deploy"]): subprocess.run(["npx", "--yes", "wrangler@4.177.0", *c], cwd=D, check=True)
    url = f"https://{N}.{sub}.workers.dev"; p = f"{url}/p/{secrets.token_urlsafe(18)}/prueba-despliegue"
    for i in range(20):   # la dirección tarda unos segundos en responder la primera vez
        try:
            assert web("PATCH", p, {"hechos": {"a": 1, "b": 1}})["v"] == 1 and web("PATCH", p, {"hechos": {"a": None}})["d"] == {"hechos": {"b": 1}} and web("GET", p)["v"] == 2; web("DELETE", p); assert web("GET", p)["v"] == 0; break
        except (urllib.error.URLError, OSError) as e:
            if i == 19: sys.exit(f"El servicio no responde bien: {e}")
            time.sleep(10)
    try: web("GET", p, origen="https://example.com"); sys.exit("Responde a otras páginas: revisa ORIGENES")
    except urllib.error.HTTPError as e: assert e.code == 403
    q = urllib.request.Request(url + "/c", method="POST", data=b"v.prueba-despliegue", headers={"Origin": OR, "Content-Type": "text/plain", "User-Agent": "csf"})
    with urllib.request.urlopen(q, timeout=20) as r: assert json.load(r) == {"ok": 1}
    api("POST", f"/d1/database/{db['uuid']}/query", {"sql": "DELETE FROM clics WHERE id='v.prueba-despliegue'"}); print("Contador de clics comprobado")
    f = R / "docs/plantillas/sync.js"; f.write_text(re.sub(r'var API="[^"]*"', f'var API="{url}"', f.read_text(encoding="utf-8"), count=1), encoding="utf-8"); print("Servicio en marcha y comprobado:", url)

if __name__ == "__main__": main()
