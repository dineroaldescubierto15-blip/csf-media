#!/usr/bin/env python3
"""Cuántos días le quedan al permiso de Instagram (IG_TOKEN). No imprime nunca el token ni ningún identificador: los registros de Actions son públicos.
  python3 tools/caducidad_permisos.py   (lo lanza .github/workflows/caducidad-permisos.yml; falla con menos de 10 días)"""
import json, os, sys, time, urllib.error, urllib.parse, urllib.request
t = os.environ.get("IG_TOKEN", "").strip()
if not t: sys.exit("Falta IG_TOKEN")
if t.startswith("IG"): print("Tipo: inicio de sesión de Instagram; la API no dice la fecha de caducidad (60 días desde que se creó o renovó)"); sys.exit(0)
q = urllib.parse.urlencode({"input_token": t, "access_token": t})
try:
    d = json.load(urllib.request.urlopen(f"https://graph.facebook.com/v23.0/debug_token?{q}", timeout=30))["data"]
except urllib.error.HTTPError as e:
    m = json.loads(e.read() or b"{}").get("error", {})
    try: urllib.request.urlopen("https://graph.facebook.com/v23.0/me?" + urllib.parse.urlencode({"fields": "id", "access_token": t}), timeout=30); print("El permiso funciona hoy. Meta no deja leer la fecha de caducidad con este tipo de permiso: mírala en el Access Token Debugger."); sys.exit(0)
    except urllib.error.HTTPError: sys.exit("EL PERMISO NO FUNCIONA: renuévalo")
dias = lambda k: "no caduca" if not d.get(k) else f"{(d[k] - time.time()) / 86400:.0f} días ({time.strftime('%d-%m-%Y', time.gmtime(d[k]))})"
print("Tipo:", d.get("type"), "· válido:", d.get("is_valid")); print("Caduca en:", dias("expires_at")); print("Acceso a datos hasta:", dias("data_access_expires_at")); print("Permisos:", ", ".join(sorted(d.get("scopes", []))))
if not d.get("is_valid") or any(d.get(k) and d[k] - time.time() < 10 * 86400 for k in ("expires_at", "data_access_expires_at")): sys.exit("RENUEVA EL PERMISO: quedan menos de 10 días")
