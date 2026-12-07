#!/usr/bin/env python3
"""Poly Haven (CC0): HDRIs, texturas PBR y modelos 3D gratis para las escenas de Blender de los Reels.

Uso:
  python3 tools/polyhaven.py buscar <hdris|textures|models> [palabra ...]     -> lista ids (más descargados primero)
  python3 tools/polyhaven.py bajar <hdris|textures|models> <id> <carpeta> [1k|2k|4k]
       hdris   -> <carpeta>/<id>.hdr (o .exr)
       textures-> <carpeta>/<id>/{diff,rough,nor_gl,disp,arm}.jpg|png (los mapas que existan)
       models  -> <carpeta>/<id>/<id>.blend (+ texturas que incluye)
  python3 tools/polyhaven.py primero <tipo> <carpeta> <res> <id1> [id2 ...]  -> baja el primero que exista

Todo Poly Haven es CC0 (no hace falta crédito; se agradece en el caption: "Recursos 3D: Poly Haven").
La API pide un User-Agent propio. Desde la sesión de la tarea, api.polyhaven.com está bloqueado: se usa en
GitHub Actions (workflow render-3d.yml). Si falla, las escenas de generator/blender3d.py tienen materiales
y luz procedurales de reserva.
"""
import json, sys, pathlib, urllib.request, urllib.parse

API = "https://api.polyhaven.com"
UA = {"User-Agent": "csf-media/1.0 (Capital Sin Filtros; Reels educativos; github.com/dineroaldescubierto15-blip/csf-media)"}

def get(path, params=None):
    url = API + path + ("?" + urllib.parse.urlencode(params) if params else "")
    with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60) as r:
        return json.load(r)

def download(url, dest):
    dest = pathlib.Path(dest); dest.parent.mkdir(parents=True, exist_ok=True)
    if dest.exists() and dest.stat().st_size > 0:
        return dest
    with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=300) as r:
        dest.write_bytes(r.read())
    return dest

def buscar(tipo, palabras):
    assets = get("/assets", {"type": tipo})
    pal = [p.lower() for p in palabras]
    out = []
    for aid, a in assets.items():
        txt = " ".join([aid, a.get("name", "")] + a.get("tags", []) + a.get("categories", [])).lower()
        if all(p in txt for p in pal):
            out.append((a.get("download_count", 0), aid, a.get("name", "")))
    return [(aid, name) for _, aid, name in sorted(out, reverse=True)]

def _pick(d, res):
    order = [res, "1k", "2k", "4k", "8k"]
    for r in order:
        if r in d:
            return d[r]
    return next(iter(d.values()))

def bajar(tipo, aid, carpeta, res="1k"):
    files = get(f"/files/{aid}")
    carpeta = pathlib.Path(carpeta)
    if tipo == "hdris":
        r = _pick(files["hdri"], res)
        fmt = "hdr" if "hdr" in r else "exr"
        return download(r[fmt]["url"], carpeta / f"{aid}.{fmt}")
    if tipo == "textures":
        out = {}
        for key in ("Diffuse", "Rough", "nor_gl", "Displacement", "arm", "AO", "Metal"):
            if key not in files:
                continue
            r = _pick(files[key], res)
            fmt = "jpg" if "jpg" in r else ("png" if "png" in r else next(iter(r)))
            out[key] = str(download(r[fmt]["url"], carpeta / aid / f"{key}.{fmt}"))
        (carpeta / aid / "maps.json").write_text(json.dumps(out, indent=1))
        return carpeta / aid
    if tipo == "models":
        r = _pick(files["blend"], res)["blend"]
        main = download(r["url"], carpeta / aid / f"{aid}.blend")
        for rel, inc in r.get("include", {}).items():
            download(inc["url"], carpeta / aid / rel)
        return main
    raise SystemExit("tipo: hdris | textures | models")

if __name__ == "__main__":
    a = sys.argv[1:]
    if not a:
        sys.exit(__doc__)
    if a[0] == "buscar":
        for aid, name in buscar(a[1], a[2:])[:30]:
            print(aid, "-", name)
    elif a[0] == "bajar":
        print(bajar(a[1], a[2], a[3], a[4] if len(a) > 4 else "1k"))
    elif a[0] == "primero":
        tipo, carpeta, res = a[1], a[2], a[3]
        for aid in a[4:]:
            try:
                print(bajar(tipo, aid, carpeta, res)); break
            except Exception as e:
                print(f"  {aid}: {e}", file=sys.stderr)
        else:
            sys.exit("Ninguno disponible")
    else:
        sys.exit(__doc__)
