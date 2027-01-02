// Progreso de las plantillas (28-12-2026, petición de Pol). Cloudflare Worker + D1. Guía: docs/progreso.md
// Guarda SOLO un código (t), el nombre de la plantilla (k) y las casillas marcadas (d). Ni nombres, ni correos, ni usuarios, ni IP.
//   GET    /p/<t>/<k>[?v=<versión que ya tienes>]   → {v,d} · {v} si no ha cambiado · {v:0,d:{}} si aún no existe
//   PATCH  /p/<t>/<k>  cuerpo = cambios (JSON Merge Patch: null borra)  → {v,d}. Es atómico: dos personas marcando a la vez no se pisan.
//   DELETE /p/<t>/<k>                               → lo borra
//   POST   /c  cuerpo = id (v.<página> visita · u.<página> la ha usado · c.<página>.<destino> clic)  → suma 1 al total del día. Sin código, sin IP y sin cookies: solo sumas.
const CLIC = /^[vuc]\.[a-z0-9-]{2,40}(\.[a-z0-9-]{1,40}){0,2}$/;
const RUTA = /^\/p\/([A-Za-z0-9_-]{16,40})\/([a-z0-9-]{3,48})$/, MAX = 4096, MAX_DOC = 16384;
const plano = o => o !== null && typeof o === "object" && !Array.isArray(o);

export default {
  async fetch(req, env) {
    const o = req.headers.get("Origin") || "", ok = (env.ORIGENES || "").split(",").includes(o);
    const H = { "Content-Type": "application/json; charset=utf-8", "Cache-Control": "no-store", "Vary": "Origin", "X-Content-Type-Options": "nosniff", ...(ok ? { "Access-Control-Allow-Origin": o, "Access-Control-Allow-Methods": "GET, PATCH, DELETE, POST", "Access-Control-Allow-Headers": "Content-Type", "Access-Control-Max-Age": "86400" } : {}) };
    const di = (x, s = 200) => new Response(JSON.stringify(x), { status: s, headers: H });
    if (req.method === "OPTIONS") return new Response(null, { status: ok ? 204 : 403, headers: H });
    const u = new URL(req.url); if (u.pathname === "/") return di({ ok: 1 });
    if (u.pathname === "/c") {
      if (!ok || req.method !== "POST") return di({ error: "origen" }, 403);
      const id = (await req.text()).slice(0, 130); if (!CLIC.test(id)) return di({ error: "id" }, 400);
      const dia = new Intl.DateTimeFormat("sv-SE", { timeZone: "Europe/Madrid" }).format(new Date());
      // como mucho 400 nombres distintos al día: nadie puede llenar la base con ids inventados
      try { await env.DB.prepare("INSERT INTO clics (dia,id,n) SELECT ?1,?2,1 WHERE EXISTS(SELECT 1 FROM clics WHERE dia=?1 AND id=?2) OR (SELECT count(*) FROM clics WHERE dia=?1)<400 ON CONFLICT(dia,id) DO UPDATE SET n=n+1").bind(dia, id).run() } catch (e) { return di({ error: "servicio" }, 503) }
      return di({ ok: 1 });
    }
    const m = u.pathname.match(RUTA); if (!m) return di({ error: "ruta" }, 404);
    if (!ok) return di({ error: "origen" }, 403);
    const [, t, k] = m, db = env.DB;
    try {
      if (req.method === "GET") {
        const r = await db.prepare("SELECT v,d FROM progreso WHERE t=? AND k=?").bind(t, k).first();
        if (!r) return di({ v: 0, d: {} });
        return di(String(r.v) === u.searchParams.get("v") ? { v: r.v } : { v: r.v, d: JSON.parse(r.d) });
      }
      if (req.method === "PATCH") {
        const s = await req.text(); if (s.length > MAX) return di({ error: "grande" }, 413);
        let p; try { p = JSON.parse(s) } catch { return di({ error: "json" }, 400) }
        if (!plano(p)) return di({ error: "json" }, 400);
        const n = Date.now(), r = await db.prepare(
          "INSERT INTO progreso (t,k,d,v,u) VALUES (?1,?2,json_patch('{}',?3),1,?4) ON CONFLICT(t,k) DO UPDATE SET d=json_patch(d,?3), v=v+1, u=?4 WHERE length(json_patch(d,?3))<=?5 RETURNING v,d").bind(t, k, JSON.stringify(p), n, MAX_DOC).first();
        return r ? di({ v: r.v, d: JSON.parse(r.d) }) : di({ error: "grande" }, 413);
      }
      if (req.method === "DELETE") { await db.prepare("DELETE FROM progreso WHERE t=? AND k=?").bind(t, k).run(); return di({ v: 0, d: {} }) }
      return di({ error: "método" }, 405);
    } catch (e) { return di({ error: "servicio" }, 503) }   // p. ej. límite diario gratuito: la plantilla sigue en el móvil y lo reintenta
  },
  // una vez al día: borra lo que nadie ha tocado en 400 días
  async scheduled(ev, env) { await env.DB.prepare("DELETE FROM progreso WHERE u<?").bind(Date.now() - 400 * 864e5).run() }
};
