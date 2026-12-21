"""Extras visuales y de sonido para generator/reel.py (no toca la voz).

Lo usa reel.py para:
  - head(spec, slug, subs): <base>, GSAP y CSS/JS extra (animaciones, transiciones, fondo, subtítulos).
  - expand(html): componentes de alto nivel -> HTML (iconos, gráficos, titulares, fotos).
  - cues(spec, starts) y sfx_track(cues, total): efectos de sonido sincronizados con lo que aparece.
  - subs_timing(...): subtítulos palabra a palabra sincronizados con la voz.

Componentes (dentro del "html" de una escena):
  <i data-icon="lucide:trending-up" data-size="140" class="g" data-in="0.3" data-a="pop" data-sfx="pop"></i>
      lucide:<nombre> (1.500 iconos de línea, ISC) | si:<marca> (Simple Icons, CC0: si:bitcoin, si:ethereum, si:nvidia...).
      Color: clase .g (dorado), .w (blanco), .m (gris) o style="color:...".
  <div data-chart='{"type":"line","data":[...],"labels":["ene","jun","nov"],"unit":" $","in":0.3,"d":1.6,
                    "mark":-1,"sfx":"riser"}'></div>     -> gráfico SVG con datos reales (line | bar).
      bar: "labels" una por barra; "colors" opcional; "mark": índice destacado en dorado; "vals": textos de las cifras
           encima de cada barra (p. ej. ["12,5", "6,25"]) en lugar del formato con "dec".
  <div data-news='{"medio":"Expansión","fecha":"21/11/2026","titular":"El BCE **sube** los tipos","in":0.2}'></div>
      -> tarjeta de titular (texto citado, sin logos del medio). **palabra** = subrayado dorado animado.
  <div data-photo='{"src":"assets/jensen.jpg","credito":"auto","h":760,"in":0.1}'></div>
      -> foto con marco, zoom lento (Ken Burns) y crédito. Archivos en posts/<slug>/assets/ (tools/assets.py).
      "credito": "auto" toma el texto de posts/<slug>/assets/creditos.json (o escríbelo a mano).

Animaciones extra por atributo (además de up|fade|pop|grow|growy|draw|count de reel.py):
  data-a="slide" (desde la derecha) | "left" | "zoom" (de grande a normal) | "stamp" (golpe) | "blur" | "words"
  (palabra a palabra) | "type" (letra a letra) | "hl" (subrayado dorado que se dibuja) | "kb" (zoom lento toda la
  escena) | "float" (flota suave, continuo) | "shake" (sacudida corta) | "spin" (gira y aparece)
GSAP (timelines deterministas, mismo contrato que HyperFrames): dentro de la escena i,
  <script>const tl = TL(i); tl.from("#x", {y: 80, opacity: 0, duration: .5, ease: "back.out(2)"}, 0.3);</script>
  reel.py hace tl.seek(t) en cada fotograma. Plugins cargados: SplitText, TextPlugin, DrawSVGPlugin, MorphSVGPlugin,
  CustomEase. No uses timers, Date.now() ni Math.random() sin semilla.
Transición de salida por escena: "trans": "fade" (por defecto) | "slide" | "zoom" | "whip" | "cut".
Sonido: data-sfx="pop" en cualquier elemento con data-in (suena cuando aparece), o "sfx": [{"t": 1.2, "s": "impact", "v": 0.8}]
  en la escena. Por defecto suena un whoosh suave en cada cambio de escena ("sfx_transiciones": false lo quita).
  Biblioteca: generator/sfx/*.wav (ver generator/sfx/CREDITS.md). El pico del sonido cae en el instante indicado.
Spec global: "fondo": "grid" (por defecto) | "glow" | "none";  "subtitulos": true (palabra a palabra, abajo) |
"grande" (3 palabras grandes, estilo TikTok) | "karaoke" (estilo v2: 3 palabras, la que suena en una píldora dorada,
las que faltan en gris);  "ritmo": true (golpe de zoom en cada escena + acercamiento continuo);  "grano": true (grano de
película sutil, aspecto menos "plantilla").

Estilo v2 (25-11-2026, adaptado de bloques de hyperframes-registry: caption-pill-karaoke, number-wheel,
caption-kinetic-slam, logo-sting, mk-emphasis-type, grain-overlay):
  data-a="wheel" data-to="3234" data-suf=" €" [data-pre="+"] [data-dec="1"] -> contador de rodillos (cada dígito gira
      hasta su valor; invisible antes de su data-in, así no se ve un "0").
  data-a="punch" -> la cifra cae seca desde grande y desenfocada; la escena tiembla 0,35 s y hay un destello suave.
  data-a="slam" data-dir="left|right" -> igual, entrando de lado (para una palabra sola a pantalla completa).
      data-flash="no" quita el destello. Combínalos con data-sfx="boom" o "impact".
  <div class="bgword">MITO</div> -> palabra enorme casi transparente que se desliza detrás (textura de fondo).
  Sonidos nuevos (earshot): boom (golpe grave), caja (caja registradora), scratch (disco rayado: "mito"),
      swipe (mano que barre), aire (whoosh corto y fino).
"""
import json, re, html as _html, pathlib
import numpy as np

ROOT = pathlib.Path(__file__).resolve().parent.parent
NM = ROOT / "node_modules"
SFX_DIR = ROOT / "generator" / "sfx"
SR = 48000

EXTRA_CSS = """
.w{color:#F5F5F2}.m{color:#8A8A85}
.icon{display:inline-flex;align-items:center;justify-content:center;line-height:0}
.icon svg{width:100%;height:100%}
.row{display:flex;align-items:center;gap:40px}
.col{display:flex;flex-direction:column;gap:24px}
.center{align-items:center;text-align:center}
.chip{align-self:flex-start;display:inline-block;padding:14px 28px;border-radius:999px;background:#1C1C1A;border:2px solid #2E2E2B;font-size:36px;font-weight:600;color:#F5F5F2}
.center .chip,.row .chip{align-self:auto}
.chip.gold{background:#F4C542;color:#0A0A0A;border-color:#F4C542}
.card{background:#151514;border:2px solid #262624;border-radius:28px;padding:44px}
.news{background:#F5F5F2;color:#0A0A0A;border-radius:24px;padding:44px 48px 48px;box-shadow:0 30px 80px rgba(0,0,0,.55)}
.news .nm{display:flex;justify-content:space-between;align-items:center;font-size:30px;font-weight:700;letter-spacing:.06em;text-transform:uppercase;color:#0A0A0A;border-bottom:3px solid #0A0A0A;padding-bottom:18px;margin-bottom:28px}
.news .nm span{font-weight:500;color:#5A5A56;letter-spacing:0;text-transform:none}
.news .nt{font-size:62px;line-height:1.12;font-weight:800;letter-spacing:-.02em}
.news .nq{font-size:28px;color:#5A5A56;margin-top:24px}
.hl{background-image:linear-gradient(#F4C542,#F4C542);background-repeat:no-repeat;background-position:0 88%;background-size:0% 22%}
.news .hl{background-size:0% 30%}
.photo{position:relative;border-radius:28px;overflow:hidden;background:#151514}
.photo img{width:100%;height:100%;object-fit:cover;display:block;transform-origin:50% 40%}
.photo .cr{position:absolute;left:0;right:0;bottom:0;padding:60px 28px 18px;font-size:24px;color:#CFCFCA;background:linear-gradient(transparent,rgba(0,0,0,.75))}
.vseq{position:absolute;inset:0;z-index:0;overflow:hidden;pointer-events:none}
.vseq img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.vseq .vdim{position:absolute;inset:0}
.tag{display:inline-block;font-family:"JetBrains Mono","DejaVu Sans Mono",monospace;font-size:34px;font-weight:600;letter-spacing:.02em;color:#F5F5F2;background:rgba(10,10,10,.72);border:1.5px solid rgba(245,245,242,.18);padding:10px 18px;border-radius:8px}
.tag.g{color:#0A0A0A;background:#F4C542;border-color:#F4C542}
.seg{position:absolute;top:96px;left:90px;right:90px;display:flex;gap:10px;z-index:3}
.seg i{flex:1;height:8px;border-radius:4px;background:rgba(245,245,242,.22)}
.seg i.on{background:#F4C542}
.condensed{font-weight:900;text-transform:uppercase;letter-spacing:-.045em;line-height:.9}
.big2{font-size:132px;font-weight:800;letter-spacing:-.045em;line-height:1}
#bgfx{position:absolute;inset:-200px;pointer-events:none;opacity:.5}
#bgfx.grid{background-image:linear-gradient(rgba(245,245,242,.045) 2px,transparent 2px),linear-gradient(90deg,rgba(245,245,242,.045) 2px,transparent 2px);background-size:120px 120px}
#bgfx.glow{background:radial-gradient(600px 600px at 50% 50%,rgba(244,197,66,.10),transparent 70%)}
#subs{position:absolute;left:90px;right:150px;top:1300px;height:170px;display:flex;align-items:center;justify-content:center;text-align:center;flex-wrap:wrap;gap:0 18px;font-size:58px;font-weight:800;letter-spacing:-.02em;line-height:1.15;color:#F5F5F2;text-shadow:0 4px 18px rgba(0,0,0,.8)}
#subs .on{color:#F4C542}
body.subs-big #subs{top:1120px;height:260px;left:80px;right:140px;font-size:92px;line-height:1.05;gap:0 22px;letter-spacing:-.03em;text-shadow:0 6px 24px rgba(0,0,0,.9)}
body.subs-big #subs span{display:inline-block}
body.subs-big #subs .on{color:#F4C542;transform:scale(1.08)}
body.subs-big.has-subs .scene{padding-bottom:820px}
body.has-subs .scene{padding-bottom:640px}
.w-word,.w-char{display:inline-block;white-space:pre}

/* ---- estilo v2 (25-11-2026): subtítulos karaoke, contador de rodillos, golpe con flash, palabra de fondo, grano ---- */
body.subs-kar #subs{top:1130px;height:250px;left:70px;right:130px;font-size:86px;line-height:1.08;gap:10px 14px;letter-spacing:-.03em;text-shadow:none}
body.subs-kar #subs span{display:inline-block;padding:2px 18px 8px;border-radius:18px;color:#F5F5F2;text-shadow:0 6px 22px rgba(0,0,0,.95)}
body.subs-kar #subs span.fut{opacity:.38}
body.subs-kar #subs span.on{background:#F4C542;color:#0A0A0A;text-shadow:none}
body.subs-kar.has-subs .scene{padding-bottom:820px}
.wheel{display:inline-flex;align-items:flex-end;line-height:1;white-space:nowrap;font-variant-numeric:tabular-nums}
.wheel .wd{display:inline-block;height:1em;overflow:hidden;position:relative}
.wheel .wd>span{display:flex;flex-direction:column}
.wheel .wd>span>i{font-style:normal;height:1em;display:block;text-align:center}
.bgword{position:absolute;left:-40px;top:50%;font-size:420px;font-weight:900;letter-spacing:-.06em;line-height:.9;white-space:nowrap;color:rgba(245,245,242,.045);pointer-events:none;z-index:0}
.scene>*:not(.bgword):not(.vseq):not(.fondo){position:relative;z-index:1}
.fondo{position:absolute;inset:0;z-index:0;pointer-events:none}
.fondo.claro{background:#E7E7E3}
.scene.claro-on h1,.scene.claro-on h2,.scene.claro-on .big2{color:#0A0A0A}
/* subtítulos legibles sobre la slide clara (08-12-2026) */
body.subs-kar:has(.scene.on .fondo.claro) #subs span{color:#0A0A0A;text-shadow:none}
body.subs-kar:has(.scene.on .fondo.claro) #subs span.fut{opacity:.5}
body.subs-kar:has(.scene.on .fondo.claro) #subs span.on{background:#0A0A0A;color:#F4C542}
#flash{position:absolute;inset:0;background:#F5F5F2;opacity:0;pointer-events:none;z-index:50;mix-blend-mode:screen}
#grain{position:absolute;inset:0;pointer-events:none;z-index:40;opacity:.10;mix-blend-mode:overlay}
"""

EXTRA_JS = """
window.__timelines = window.__timelines || {};
(function(){
  // palabra a palabra / letra a letra: partir el texto una vez (words conserva <br> y <span class="g">)
  for (const el of document.querySelectorAll('[data-a="words"],[data-a="type"]')) {
    const chars = el.dataset.a === 'type';
    if (chars) {
      el.innerHTML = [...el.textContent].map(p => /^\\s+$/.test(p) ? p : `<span class="w-char" style="opacity:0">${p}</span>`).join('');
    } else {
      let html = '';
      for (const n of [...el.childNodes]) {
        if (n.nodeType === 3) html += n.textContent.split(/(\\s+)/).map(p => !p ? '' : /^\\s+$/.test(p) ? p : `<span class="w-word" style="opacity:0">${p}</span>`).join('');
        else if (n.nodeName === 'BR') html += '<br>';
        else { n.classList.add('w-word'); n.style.opacity = 0; html += n.outerHTML; }
      }
      el.innerHTML = html;
    }
  }

  // contador de rodillos (data-a="wheel" data-to="3234" data-suf=" €" data-pre="+" data-dec="0"): cada dígito gira hasta su valor
  for (const el of document.querySelectorAll('[data-a="wheel"]')) {
    const dec = +(el.dataset.dec || 0), v = (+el.dataset.to).toFixed(dec);
    let [ip, fp] = v.split('.'); ip = ip.replace(/\\B(?=(\\d{3})+(?!\\d))/g, '.');
    const txt = (el.dataset.pre || '') + ip + (fp ? ',' + fp : '') + (el.dataset.suf || '');
    el.classList.add('wheel'); let k = 0;
    el.innerHTML = [...txt].map(ch => /\\d/.test(ch)
      ? `<span class="wd" data-k="${k++}" data-v="${ch}"><span>${'01234567890'.split('').map(n => `<i>${n}</i>`).join('')}</span></span>`
      : `<span>${ch === ' ' ? '&nbsp;' : ch}</span>`).join('');
    el.style.opacity = 0;
  }
  const base = window.setFrame;
  const ease = p => 1 - Math.pow(1 - p, 3);
  const back = p => { const c = 1.9; p -= 1; return 1 + (c + 1) * p * p * p + c * p * p; };
  window.setFrame = function(idx, t, dur, total, g, last){
    base(idx, t, dur, total, g, last);
    const s = __scenes[idx];
    for (const el of s.querySelectorAll('[data-in]')) {
      const a = el.dataset.a; if (!a) continue;
      const st = +el.dataset.in, d = +(el.dataset.d || 0.5), p = Math.max(0, Math.min(1, (t - st) / d)), e = ease(p);
      if (a === 'slide') { el.style.opacity = e; el.style.transform = `translateX(${(1-e)*160}px)`; }
      else if (a === 'left') { el.style.opacity = e; el.style.transform = `translateX(${-(1-e)*160}px)`; }
      else if (a === 'zoom') { el.style.opacity = e; el.style.transform = `scale(${1.35-0.35*e})`; }
      else if (a === 'stamp') { const b = back(p); el.style.opacity = Math.min(1, p*3); el.style.transform = `scale(${1.8-0.8*b}) rotate(${(1-e)*-6}deg)`; }
      else if (a === 'blur') { el.style.opacity = e; el.style.filter = `blur(${(1-e)*24}px)`; }
      else if (a === 'spin') { el.style.opacity = e; el.style.transform = `rotate(${(1-e)*-180}deg) scale(${0.5+0.5*e})`; }
      else if (a === 'hl') { el.style.backgroundSize = `${e*100}% ${el.closest('.news') ? 30 : 22}%`; }
      else if (a === 'kb') { const q = Math.max(0, Math.min(1, (t - st) / Math.max(0.1, dur - st))); el.style.opacity = Math.min(1, (t-st)/0.4); el.style.transform = `scale(${1.12 - 0.12*q})`; }
      else if (a === 'float') { el.style.opacity = Math.min(1, Math.max(0, (t-st)/0.4)); el.style.transform = `translateY(${Math.sin((t-st)*2.2)*12}px)`; }
      else if (a === 'shake') { const k = Math.max(0, 1 - Math.max(0, t - st) / d); el.style.opacity = t >= st ? 1 : 0; el.style.transform = `translateX(${Math.sin((t-st)*60)*18*k}px)`; }
      else if (a === 'wheel') {
        el.style.opacity = t >= st ? 1 : 0;
        const ds = el.querySelectorAll('.wd'), n = ds.length;
        ds.forEach((w, k) => { const q = Math.max(0, Math.min(1, (t - st - (n - 1 - k) * 0.06) / d)), v = +w.dataset.v;
          const turns = v + 10 * (n - k > 1 ? 1 : 0), raw = turns * ease(q), pos = raw > 10 ? raw % 10 : raw;
          w.firstChild.style.transform = `translateY(${-pos}em)`; });
      }
      else if (a === 'punch' || a === 'slam') {
        // golpe: entra grande y desenfocado y cae seco; la escena tiembla y hay un destello (estilo "logo sting")
        const b = back(p), dir = el.dataset.dir === 'right' ? 1 : el.dataset.dir === 'left' ? -1 : 0;
        el.style.opacity = Math.min(1, p * 4);
        el.style.filter = `blur(${(1 - Math.min(1, p * 2.2)) * 18}px)`;
        el.style.transform = a === 'slam' ? `translateX(${dir * (1 - e) * 420}px) scale(${2.4 - 1.4 * b})` : `scale(${1.9 - 0.9 * b})`;
      }
      else if (a === 'words' || a === 'type') {
        const kids = el.children, n = kids.length, step = +(el.dataset.step || (a === 'type' ? 0.035 : 0.12));
        for (let k = 0; k < n; k++) { const q = Math.max(0, Math.min(1, (t - st - k*step) / (a === 'type' ? 0.01 : 0.25)));
          kids[k].style.opacity = q; if (a === 'words') kids[k].style.transform = `translateY(${(1-ease(q))*30}px)`; }
      }
    }
    for (const ph of s.querySelectorAll('.photo[data-kb] img')) { const q = Math.min(1, t / Math.max(0.1, dur)); ph.style.transform = `scale(${1.14 - 0.14*q})`; }
    // transiciones de salida (reel.py ya funde a negro en los últimos 0,3 s)
    const tr = s.dataset.trans || 'fade';
    if (!last && tr !== 'fade') {
      const k = Math.max(0, Math.min(1, (t - (dur - 0.3)) / 0.3)), q = k * k;
      if (tr === 'slide') s.style.transform = `translateX(${-q*260}px)`;
      else if (tr === 'zoom') s.style.transform = `scale(${1 + q*0.25})`;
      else if (tr === 'whip') { s.style.transform = `translateX(${-q*700}px)`; s.style.filter = `blur(${q*30}px)`; }
      else if (tr === 'cut') s.style.opacity = 1;
    }
    // entrada suave de cada escena
    const ritmo = document.body.classList.contains('ritmo');
    if (ritmo && !(t > dur - 0.3 && tr !== 'fade')) {
      // ritmo: golpe de entrada (1,09 -> 1 en 0,2 s) y acercamiento lento continuo durante la escena
      const k = ease(Math.min(1, t / 0.2)), push = 0.035 * Math.min(1, t / Math.max(0.5, dur));
      s.style.transform = `scale(${1 + 0.09*(1-k) + push})`;
    }
    else if (idx > 0 && t < 0.25 && tr !== 'cut') { const k = ease(t / 0.25); s.style.transform = `scale(${1.04 - 0.04*k})`; }
    else if (!(t > dur - 0.3 && tr !== 'fade')) s.style.transform = '';
    // palabra de fondo que se desliza despacio (textura, estilo "emphasis type")
    for (const bw of s.querySelectorAll('.bgword')) bw.style.transform = `translate(${-t * 38}px, -50%)`;
    // temblor de cámara y destello tras cada golpe (data-a="punch"/"slam")
    let sh = 0, fl = 0;
    for (const el of s.querySelectorAll('[data-a="punch"],[data-a="slam"]')) {
      const dt = t - (+el.dataset.in + 0.12);
      if (dt >= 0 && dt < 0.35) { sh = Math.max(sh, 1 - dt / 0.35); }
      if (dt >= -0.02 && dt < 0.14 && el.dataset.flash !== 'no') { fl = Math.max(fl, 0.15 * (1 - Math.max(0, dt) / 0.14)); }
    }
    if (sh > 0) s.style.transform = (s.style.transform || '') + ` translate(${Math.sin(t * 95) * 16 * sh}px, ${Math.cos(t * 77) * 12 * sh}px)`;
    const fx = document.getElementById('flash'); if (fx) fx.style.opacity = fl;
    const gr = document.getElementById('grain'); if (gr) { const sd = Math.floor(g * 12) % 97; gr.querySelector('feTurbulence').setAttribute('seed', sd); }
    const tl = window.__timelines['s' + idx]; if (tl) tl.seek(t, false);
    // vídeo de fondo (data-video): fotograma determinista y esperar a que la imagen esté decodificada
    const waits = [];
    for (const v of s.querySelectorAll('.vseq')) {
      const n = +v.dataset.n || 1, st = +v.dataset.vin, vel = +v.dataset.vel || 1, d = +v.dataset.d || 0;
      let f = Math.floor((Math.max(0, t - st) * vel + (+v.dataset.off || 0)) * 30);
      f = +v.dataset.loop ? (f % n) : Math.min(n - 1, f);
      const img = v.querySelector('img'), src = v.dataset.dir + String(f + 1).padStart(4, '0') + '.jpg';
      if (!img.src.endsWith(src)) { img.src = src; waits.push(img.decode().catch(() => {})); }
      v.style.opacity = d > 0 ? Math.max(0, Math.min(1, (t - st) / d)) : (t >= st ? 1 : 0);
      const z = +v.dataset.zoom || 1; img.style.transform = `scale(${1 + (z - 1) * Math.min(1, t / Math.max(0.1, dur))})`;
    }
    const bg = document.getElementById('bgfx');
    if (bg) bg.style.transform = `translate(${(g*14)%120}px, ${(g*9)%120}px) scale(${1 + 0.02*Math.sin(g*0.6)})`;
    if (window.__subs) {
      const box = document.getElementById('subs'), W = window.__subs[idx] || [];
      let cur = -1; for (let k = 0; k < W.length; k++) if (t >= W[k][1]) cur = k;
      if (cur < 0 || t > W[W.length-1][2] + 0.6) { box.innerHTML = ''; }
      else { const N = window.__subsN || 4, c0 = Math.floor(cur / N) * N;
        const kar = document.body.classList.contains('subs-kar');
        box.innerHTML = W.slice(c0, c0 + N).map((w, k) => { const j = c0 + k, cls = j === cur ? 'on' : (kar && j > cur ? 'fut' : '');
          const pz = kar && j === cur ? Math.min(1, (t - w[1]) / 0.12) : 1; const st = kar && j === cur ? ` style="transform:scale(${1.18 - 0.1*pz})"` : '';
          return `<span class="${cls}"${st}>${w[0]}</span>`; }).join(' '); }
    }
    return waits.length ? Promise.all(waits) : true;
  };
})();
"""

def _icon_svg(ref):
    lib, name = ref.split(":", 1)
    if lib == "lucide":
        f = NM / "lucide-static" / "icons" / f"{name}.svg"
    elif lib == "si":
        f = NM / "simple-icons" / "icons" / f"{name}.svg"
    else:
        raise SystemExit(f"Icono desconocido: {ref} (usa lucide:<nombre> o si:<marca>)")
    if not f.exists():
        raise SystemExit(f"No existe el icono {ref} ({f}). ¿Has hecho `npm ci` en la raíz del repo?")
    svg = f.read_text(encoding="utf-8")
    svg = re.sub(r'<!--.*?-->', '', svg, flags=re.S)
    svg = re.sub(r'\s(width|height)="[^"]*"', '', svg, count=2)
    if lib == "si":
        svg = svg.replace("<svg ", '<svg fill="currentColor" ', 1)
    return svg

def _fmt(v, dec=0):
    s = f"{v:,.{dec}f}".replace(",", "X").replace(".", ",").replace("X", ".")
    return s

def _chart(cfg):
    typ = cfg.get("type", "line"); data = [float(x) for x in cfg["data"]]
    Wd, Hd = cfg.get("w", 840), cfg.get("h", 520); t0 = float(cfg.get("in", 0.3)); d = float(cfg.get("d", 1.4))
    unit = cfg.get("unit", ""); dec = int(cfg.get("dec", 0)); col = cfg.get("color", "#F4C542")
    labels = cfg.get("labels", []); sfx = cfg.get("sfx")
    pad_t, pad_b = 70, 60
    sf = f' data-sfx="{sfx}"' if sfx else ""
    if typ == "bar":
        n = len(data); gap = Wd / n; bw = gap * 0.62; mx = max(data) or 1
        out = []
        colors = cfg.get("colors"); mark = cfg.get("mark")
        for i, v in enumerate(data):
            h = (Hd - pad_t - pad_b) * v / mx; x = i * gap + (gap - bw) / 2; y = Hd - pad_b - h
            c = (colors[i] if colors else ("#F4C542" if mark is None or (mark % n) == i else "#5E5E5A"))
            st = t0 + i * (d / max(1, n))
            out.append(f'<rect x="{x:.0f}" y="{y:.0f}" width="{bw:.0f}" height="{h:.0f}" rx="10" fill="{c}" data-in="{st:.2f}" data-d="0.55" data-a="growy"{sf if i == 0 else ""}/>')
            out.append(f'<text x="{x+bw/2:.0f}" y="{y-16:.0f}" fill="#F5F5F2" font-size="38" font-weight="800" text-anchor="middle" data-in="{st+0.35:.2f}" data-a="fade">{_html.escape(str(cfg["vals"][i])) if cfg.get("vals") else _fmt(v, dec)}{_html.escape(unit)}</text>')
            if i < len(labels):
                out.append(f'<text x="{x+bw/2:.0f}" y="{Hd-14}" fill="#CFCFCA" font-size="28" text-anchor="middle">{_html.escape(str(labels[i]))}</text>')
        return f'<svg viewBox="0 0 {Wd} {Hd}" width="{Wd}" style="overflow:visible">{"".join(out)}</svg>'
    lo = float(cfg.get("min", min(data))); hi = float(cfg.get("max", max(data))); rng = (hi - lo) or 1
    pts = [(i * Wd / (len(data) - 1), pad_t + (Hd - pad_t - pad_b) * (1 - (v - lo) / rng)) for i, v in enumerate(data)]
    path = "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    area = path + f" L{Wd},{Hd-pad_b} L0,{Hd-pad_b} Z"
    mk = cfg.get("mark", -1); mx_, my_ = pts[mk]
    lab = []
    for i, l in enumerate(labels):
        x = i * Wd / max(1, len(labels) - 1)
        anc = "start" if i == 0 else ("end" if i == len(labels) - 1 else "middle")
        lab.append(f'<text x="{x:.0f}" y="{Hd-12}" fill="#CFCFCA" font-size="28" text-anchor="{anc}">{_html.escape(str(l))}</text>')
    vt = cfg.get("mark_label", f"{_fmt(data[mk], dec)}{unit}")
    anc = "end" if mx_ > Wd * 0.6 else "start"; dx = -28 if anc == "end" else 28
    gid = f"ga{abs(hash(path)) % 99999}"
    return (f'<svg viewBox="0 0 {Wd} {Hd}" width="{Wd}" style="overflow:visible">'
            f'<defs><linearGradient id="{gid}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{col}" stop-opacity=".28"/>'
            f'<stop offset="1" stop-color="{col}" stop-opacity="0"/></linearGradient></defs>'
            f'<line x1="0" y1="{Hd-pad_b}" x2="{Wd}" y2="{Hd-pad_b}" stroke="#2E2E2B" stroke-width="3"/>'
            f'<path d="{area}" fill="url(#{gid})" data-in="{t0+d*0.6:.2f}" data-d="0.6" data-a="fade"/>'
            f'<path d="{path}" fill="none" stroke="{col}" stroke-width="8" stroke-linejoin="round" stroke-linecap="round" data-in="{t0:.2f}" data-d="{d:.2f}" data-a="draw"{sf}{f' data-sfx-at="{d:.2f}"' if sfx else ""}/>'
            f'<circle cx="{mx_:.1f}" cy="{my_:.1f}" r="16" fill="{col}" data-in="{t0+d:.2f}" data-d="0.35" data-a="pop"/>'
            f'<text x="{mx_+dx:.0f}" y="{my_-44:.0f}" fill="#F5F5F2" font-size="44" font-weight="800" text-anchor="{anc}" data-in="{t0+d+0.1:.2f}" data-a="fade">{_html.escape(vt)}</text>'
            f'{"".join(lab)}</svg>')

def _news(cfg):
    t0 = float(cfg.get("in", 0.2)); sfx = cfg.get("sfx", "paper")
    tit = _html.escape(cfg["titular"]).replace(" %", "\u00a0%").replace(" $", "\u00a0$").replace(" €", "\u00a0€")
    k = [0]
    def hl(m):
        k[0] += 1
        return f'<span class="hl" data-in="{t0 + 0.6 + 0.25*k[0]:.2f}" data-d="0.45" data-a="hl">{m.group(1)}</span>'
    tit = re.sub(r"\*\*(.+?)\*\*", hl, tit)
    q = f'<div class="nq">{_html.escape(cfg["nota"])}</div>' if cfg.get("nota") else ""
    return (f'<div class="news" data-in="{t0:.2f}" data-d="0.5" data-a="{cfg.get("a","slide")}" data-sfx="{sfx}">'
            f'<div class="nm">{_html.escape(cfg["medio"])}<span>{_html.escape(cfg.get("fecha",""))}</span></div>'
            f'<div class="nt">{tit}</div>{q}</div>')

CUR_SLUG = None

def _auto_credit(src):
    f = ROOT / "posts" / (CUR_SLUG or "") / "assets" / "creditos.json"
    if CUR_SLUG and f.exists():
        cr = json.loads(f.read_text(encoding="utf-8")).get(pathlib.Path(src).stem)
        if cr: return cr.get("credito", "")
    return ""

def _photo(cfg):
    t0 = float(cfg.get("in", 0.1)); h = int(cfg.get("h", 760)); sfx = cfg.get("sfx", "camera")
    if cfg.get("credito") == "auto":
        cfg = {**cfg, "credito": _auto_credit(cfg["src"])}
    cr = f'<div class="cr">{_html.escape(cfg["credito"])}</div>' if cfg.get("credito") else ""
    pos = cfg.get("pos", "50% 40%")
    return (f'<div class="photo" data-kb style="height:{h}px" data-in="{t0:.2f}" data-d="0.5" data-a="{cfg.get("a","zoom")}" data-sfx="{sfx}">'
            f'<img src="{_html.escape(cfg["src"])}" style="object-position:{pos}">{cr}</div>')

def _video(cfg):
    """Vídeo de fondo a pantalla completa (tomas 3D de Blender u otro clip): se extraen sus fotogramas una vez
    (posts/<slug>/.seq/<nombre>/NNNN.jpg, fuera de git) y cada fotograma del Reel muestra el que toca, de forma
    determinista. cfg: src (relativo a posts/<slug>/), in (s), velocidad (1), dim (0-1, oscurece), pos ("50% 50%"),
    zoom (escala final, p. ej. 1.08: acercamiento lento), loop (false), desde (s del clip donde empieza)."""
    import subprocess
    src = ROOT / "posts" / (CUR_SLUG or "") / cfg["src"]
    name = pathlib.Path(cfg["src"]).stem
    out = ROOT / "posts" / (CUR_SLUG or "") / ".seq" / name
    if src.exists() and not (out / "0001.jpg").exists():
        out.mkdir(parents=True, exist_ok=True)
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(src), "-vf", "scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920",
                        "-q:v", "3", str(out / "%04d.jpg")], check=True)
    n = len(list(out.glob("*.jpg"))) if out.exists() else 0
    dim = float(cfg.get("dim", 0.0))
    return (f'<div class="vseq" data-dir=".seq/{name}/" data-n="{n}" data-in="{float(cfg.get("in", 0)):.2f}" data-vin="{float(cfg.get("in", 0)):.2f}" '
            f'data-vel="{float(cfg.get("velocidad", 1))}" data-off="{float(cfg.get("desde", 0))}" data-zoom="{float(cfg.get("zoom", 1.0))}" data-loop="{1 if cfg.get("loop") else 0}" data-a="vfade" data-d="{float(cfg.get("fade", 0.0)):.2f}">'
            f'<img src=".seq/{name}/0001.jpg" style="object-position:{cfg.get("pos", "50% 50%")}">'
            f'<div class="vdim" style="background:linear-gradient(180deg,rgba(10,10,10,{min(1, dim + 0.25):.2f}) 0%,rgba(10,10,10,{dim:.2f}) 38%,rgba(10,10,10,{dim:.2f}) 62%,rgba(10,10,10,{min(1, dim + 0.35):.2f}) 100%)"></div></div>')

def expand(h):
    if CUR_SPEC.get("estilo") == "v3a":
        h = v3a_expand(h)
    def icon(m):
        tag = m.group(0); a = {k: (v1 or v2) for k, v1, v2 in re.findall(r'([\w-]+)=(?:"([^"]*)"|\'([^\']*)\')', tag)}
        size = a.pop("data-size", "120"); ref = a.pop("data-icon")
        style = f'width:{size}px;height:{size}px;' + a.pop("style", "")
        cls = "icon " + a.pop("class", "")
        rest = "".join(f' {k}="{_html.escape(v)}"' for k, v in a.items())
        return f'<span class="{cls.strip()}" style="{style}"{rest}>{_icon_svg(ref)}</span>'
    h = re.sub(r'<i\s[^>]*data-icon=[^>]*>\s*</i>', icon, h)
    for key, fn in (("data-chart", _chart), ("data-news", _news), ("data-photo", _photo), ("data-video", _video)):
        def rep(m, key=key, fn=fn):
            attrs = m.group(1); raw = re.search(key + r"='([^']*)'", attrs)
            cfg = json.loads(raw.group(1)); rest = attrs.replace(raw.group(0), "").strip()
            return f'<div {rest}>{fn(cfg)}</div>' if rest else fn(cfg)
        h = re.sub(r"<div\s([^>]*" + key + r"='[^']*'[^>]*)>\s*</div>", rep, h)
    return h

# ---- Estilo v3-A (12-12-2026, elegido por Pol para TODOS los Reels): interfaz clara ----
# Spec: "estilo": "v3a" (+ opcional "pasos": ["Precio", "Tu hora", "Horas"]). Así el CSS va UNA vez en la página y no
# en cada escena (ahorra tokens). Atajos dentro del "html" de una escena:
#   <div data-dock="0"></div>            indicador de pasos arriba con el paso 0 activo (usa "pasos" del spec)
#   <div data-win="título">…</div>       tarjeta-ventana negra con los tres puntos y el título (900 px de ancho)
#   clases: v3c (tarjeta), v3chip (+ w), v3big (cifra), v3row, v3bar><i style="width:%">, v3btn y|n, v3mono, v3phone,
#           lst + ck (lista con ✓), dark (texto negro grande sobre el fondo claro), bub (burbuja de chat), tg (interruptor)
# Ejemplo completo: generator/specs/csf-92_reel-pareja-alquiler-proporcional-714.json. Guía: docs/estilo-v3a.md.
V3A_CSS = """.scene:has(.fondo.claro){background:radial-gradient(ellipse 900px 700px at 50% 30%,rgba(244,197,66,.22),transparent 70%),#E7E7E3!important}
.scene:has(.fondo.claro)::before{background-image:radial-gradient(rgba(10,10,10,.10) 1.5px,transparent 1.6px)!important}
.scene:has(.fondo.claro) .v3c{background:#111110;border-color:#0A0A0A;box-shadow:0 24px 60px rgba(10,10,10,.28)}
.scene:has(.fondo.claro) .v3phone{border-color:#0A0A0A;box-shadow:0 30px 70px rgba(10,10,10,.35)}
.scene:has(.fondo.claro) .v3big{color:#0A0A0A;text-shadow:none}
.scene:has(.fondo.claro) .v3c .v3big{color:#F4C542;text-shadow:0 0 40px rgba(244,197,66,.4)}
.scene:has(.fondo.claro) .v3chip{background:#0A0A0A;color:#F4C542;border-color:#0A0A0A;box-shadow:none}
.scene:has(.fondo.claro) .v3dock div{background:rgba(10,10,10,.06);border-color:rgba(10,10,10,.12);color:#6F6F6B}
.scene:has(.fondo.claro) .v3dock div.on{background:#0A0A0A;color:#F5F5F2;border-color:#0A0A0A}
.scene:has(.fondo.claro) h2,.scene:has(.fondo.claro)>.col>div[style*="color:#CFCFCA"]{color:#0A0A0A!important}
.scene:has(.fondo.claro) .src{color:#5A5A57}
.scene:has(.fondo.claro) .col>div[style*="font:800 56px"]{color:#0A0A0A}
.scene{background:radial-gradient(ellipse 900px 700px at 50% 30%,rgba(244,197,66,.13),transparent 70%),radial-gradient(ellipse 700px 600px at 80% 95%,rgba(244,197,66,.06),transparent 70%),#0A0A0A}
.scene::before{content:'';position:absolute;inset:0;background-image:radial-gradient(rgba(245,245,242,.07) 1.5px,transparent 1.6px);background-size:44px 44px;-webkit-mask-image:radial-gradient(ellipse at 50% 40%,#000 30%,transparent 75%);pointer-events:none;z-index:0}
.v3c{position:relative;background:linear-gradient(180deg,rgba(255,255,255,.06),rgba(255,255,255,.02));border:2px solid rgba(244,197,66,.32);border-radius:34px;box-shadow:0 0 60px rgba(244,197,66,.14),inset 0 1px 0 rgba(255,255,255,.08);padding:34px 38px}
.v3c.dim{border-color:rgba(245,245,242,.14);box-shadow:0 0 40px rgba(0,0,0,.4)}
.v3h{display:flex;align-items:center;gap:12px;font:600 26px/1 ui-monospace,Menlo,monospace;color:#8A8A85;margin-bottom:26px}
.v3h i.d{width:16px;height:16px;border-radius:50%;background:#3A3A37;display:inline-block}
.v3h i.d:first-child{background:#F4C542}
.v3h span{margin-left:auto}
.v3chip{display:inline-flex;align-items:center;gap:12px;padding:12px 24px;border-radius:999px;border:2px solid rgba(244,197,66,.55);color:#F4C542;font:700 30px/1 Inter,sans-serif;letter-spacing:.06em;background:rgba(244,197,66,.08);box-shadow:0 0 24px rgba(244,197,66,.18)}
.v3chip.w{border-color:rgba(245,245,242,.25);color:#F5F5F2;background:rgba(255,255,255,.04);box-shadow:none}
.v3big{font:800 200px/1 Inter,sans-serif;letter-spacing:-.05em;color:#F4C542;text-shadow:0 0 50px rgba(244,197,66,.45);white-space:nowrap}
.v3mono{font:600 34px/1.5 ui-monospace,Menlo,monospace;color:#CFCFCA}
.v3row{display:flex;justify-content:space-between;align-items:center;padding:22px 0;border-bottom:1px solid rgba(245,245,242,.08);font-size:40px;color:#CFCFCA}
.v3row b{font-weight:800}
.v3bar{height:30px;border-radius:15px;background:#1E1E1C;overflow:hidden;position:relative}
.v3bar>i{position:absolute;inset:0 auto 0 0;border-radius:15px;background:linear-gradient(90deg,#C99A1E,#F4C542);box-shadow:0 0 24px rgba(244,197,66,.6);display:block}
.scene>.v3dock,.v3dock{position:absolute!important;top:205px;left:90px;right:90px;display:flex;gap:14px;z-index:3}
.v3dock div{flex:1;display:flex;align-items:center;gap:12px;padding:16px 18px;border-radius:18px;border:2px solid rgba(245,245,242,.1);background:rgba(255,255,255,.03);font:700 25px/1 Inter,sans-serif;color:#6F6F6B}
.v3dock div b{width:38px;height:38px;border-radius:50%;display:grid;place-items:center;background:#1E1E1C;color:#8A8A85;font-size:22px;flex:none}
.v3dock div.on{border-color:rgba(244,197,66,.6);color:#F5F5F2;background:rgba(244,197,66,.08);box-shadow:0 0 24px rgba(244,197,66,.2)}
.v3dock div.on b{background:#F4C542;color:#0A0A0A}
.v3dock div.ok b{background:#3A3A37;color:#F4C542}
.v3phone{width:430px;height:780px;border-radius:64px;border:3px solid #3A3A37;background:linear-gradient(180deg,#151513,#0E0E0D);box-shadow:0 30px 80px rgba(0,0,0,.6),0 0 70px rgba(244,197,66,.12);position:relative;padding:70px 34px 34px;display:flex;flex-direction:column;gap:22px}
.v3phone::before{content:'';position:absolute;top:22px;left:50%;width:130px;height:34px;margin-left:-65px;border-radius:20px;background:#000}
.v3btn{padding:24px;border-radius:22px;text-align:center;font:800 36px/1 Inter,sans-serif}
.v3btn.y{background:#F4C542;color:#0A0A0A;box-shadow:0 0 34px rgba(244,197,66,.5)}
.v3btn.n{background:#1E1E1C;color:#CFCFCA;border:2px solid #2E2E2B}
.scene>.v3cur,.v3cur{position:absolute!important;top:0;left:0;width:56px;height:56px;z-index:5}
.av{width:120px;height:120px;border-radius:50%;display:grid;place-items:center;font:800 54px Inter;flex:none}
.av.g{background:#F4C542;color:#0A0A0A}.av.w{background:#3A3A37;color:#F5F5F2}
.tg{display:flex;background:#1E1E1C;border-radius:999px;padding:8px;gap:6px;font:800 34px Inter}
.tg span{flex:1;text-align:center;padding:18px 10px;border-radius:999px;color:#8A8A85}
.tg span.on{background:#F4C542;color:#0A0A0A;box-shadow:0 0 24px rgba(244,197,66,.5)}
.lst{display:flex;align-items:center;gap:20px;padding:20px 0;border-bottom:1px solid rgba(245,245,242,.08);font:700 40px Inter;color:#CFCFCA}
.lst .ck{width:54px;height:54px;border-radius:14px;background:#F4C542;color:#0A0A0A;display:grid;place-items:center;font:900 36px Inter;flex:none}
.dark{font:800 64px Inter;color:#0A0A0A;text-align:center}
.bub{align-self:flex-end;margin-left:auto;max-width:660px;background:#F4C542;color:#0A0A0A;border-radius:30px 30px 8px 30px;padding:26px 30px;font:800 44px/1.2 Inter}"""
CUR_SPEC = {}

def v3a_expand(html):
    """Atajos del estilo v3-A (ver arriba)."""
    pasos = CUR_SPEC.get("pasos") or []
    def dock(m):
        on = int(m.group(1))
        return '<div class="v3dock">' + "".join(
            f'<div class="{"on" if i == on else ("ok" if i < on else "")}"><b>{i + 1}</b>{x}</div>' for i, x in enumerate(pasos)) + "</div>"
    html = re.sub(r'<div data-dock="(\d+)"\s*></div>', dock, html)
    def win(m):
        t, attrs = m.group(1), m.group(2)
        if "style=" not in attrs:
            attrs += ' style="width:900px"'
        return (f'<div class="v3c"{attrs}><div class="v3h"><i class="d"></i><i class="d"></i><i class="d"></i>'
                f'<span>{t}</span></div>')
    html = re.sub(r'<div data-win="([^"]*)"([^>]*)>', win, html)
    return '<div class="fondo claro"></div>' + html

def head(spec, slug):
    base = (ROOT / "posts" / slug).as_uri() + "/"
    js = ""
    for f in ("gsap.min.js", "SplitText.min.js", "TextPlugin.min.js", "DrawSVGPlugin.min.js", "MorphSVGPlugin.min.js", "CustomEase.min.js"):
        p = NM / "gsap" / "dist" / f
        if p.exists():
            js += f'<script src="{p.as_uri()}"></script>'
    js += ("<script>window.__timelines={};window.TL=function(i){const tl=gsap.timeline({paused:true});"
           "window.__timelines['s'+i]=tl;return tl;};if(window.gsap){for(const n of ['SplitText','TextPlugin',"
           "'DrawSVGPlugin','MorphSVGPlugin','CustomEase'])if(window[n])gsap.registerPlugin(window[n]);}</script>")
    v3 = f"<style>{V3A_CSS}</style>" if spec.get("estilo") == "v3a" else ""
    return f'<base href="{base}"><style>{EXTRA_CSS}</style>{v3}{js}'

def body_before(spec):
    fondo = spec.get("fondo", "grid")
    return f'<div id="bgfx" class="{fondo}"></div>' if fondo in ("grid", "glow") else ""

def body_after(spec):
    """Subtítulos y modo de ritmo. "subtitulos": true (4 palabras, abajo) | "grande" (3 palabras, grandes, centro-abajo,
    estilo TikTok: para quien ve sin sonido). "ritmo": true = golpe de zoom al entrar en cada escena y acercamiento lento
    continuo (sensación de cámara en movimiento todo el rato)."""
    out, cls = "", []
    if spec.get("subtitulos"):
        out += '<div id="subs"></div>'
        if spec.get("subtitulos") == "grande":
            cls.append("subs-big"); out += "<script>window.__subsN=3;</script>"
        elif spec.get("subtitulos") == "karaoke":
            cls.append("subs-kar"); out += "<script>window.__subsN=3;</script>"
    if spec.get("grano"):
        out += ('<svg id="grain" width="1080" height="1920"><filter id="grf"><feTurbulence type="fractalNoise" '
                'baseFrequency="0.9" numOctaves="2" seed="1" stitchTiles="stitch"/><feColorMatrix type="saturate" values="0"/>'
                '</filter><rect width="100%" height="100%" filter="url(#grf)"/></svg>')
    if spec.get("flash", True):
        out += '<div id="flash"></div>'
    if spec.get("ritmo"):
        cls.append("ritmo")
    if cls:
        out += "<script>document.body.classList.add(" + ",".join(repr(c) for c in cls) + ");</script>"
    return out

def scene_attrs(sc):
    return f' data-trans="{sc["trans"]}"' if sc.get("trans") else ""

def _syl(w):
    core = re.sub(r"[^\wÁÉÍÓÚÑÜáéíóúñü&]", "", w)
    if len(core) >= 2 and core.isupper():          # siglas en los subtítulos (ITV, IRPF): una sílaba por letra
        return len(core)
    return max(1, len(re.findall(r"[aeiouáéíóúü]+", w.lower())))

def subs_timing(scenes, voice_durs, lead):
    """Si la escena tiene "texto", los subtítulos muestran ese texto (grafía normal) en lugar de la grafía fonética de "voz". Reparte cada palabra de "voz" en el tiempo de su clip, en proporción a sus sílabas (y pausas en la puntuación)."""
    out = []
    for i, (sc, vd) in enumerate(zip(scenes, voice_durs)):
        # Portada limpia (21-12-2026, Pol): sin subtítulos en la escena 1, que da el fotograma de 2,5 s de la portada
        # (thumb_offset 2500); el título ya dice lo mismo. "subs": true en la escena 1 los recupera.
        if i == 0 and not sc.get("subs"):
            out.append([]); continue
        # "texto": lo que se lee en los subtítulos cuando la voz usa una grafía fonética (p. ej. voz "i te uve", texto "ITV")
        words = (sc.get("texto") or sc.get("voz") or "").split()
        if not words or not vd:
            out.append([]); continue
        wts = [_syl(w) + (1.2 if w[-1] in ".?!" else 0.5 if w[-1] in ",:;…" else 0) for w in words]
        tot = sum(wts); t = lead; row = []
        for w, k in zip(words, wts):
            d = vd * k / tot; row.append([_html.escape(w), round(t, 3), round(t + d, 3)]); t += d
        out.append(row)
    return out

def subs_script(timing):
    return f"<script>window.__subs={json.dumps(timing, ensure_ascii=False)};document.body.classList.add('has-subs');</script>"

VOL = {"tick": 0.35, "type": 0.45, "pop": 0.6, "click": 0.6, "whoosh": 0.55, "swoosh": 0.5, "impact": 0.6,
       "riser": 0.5, "cash": 0.6, "coin": 0.6, "ding": 0.55, "glitch": 0.5, "error": 0.6, "success": 0.6,
       "camera": 0.55, "paper": 0.6, "boom": 0.7, "caja": 0.55, "scratch": 0.6, "swipe": 0.55,
       "aire": 0.5}

def cues(spec, starts, durs):
    out = []
    for i, (sc, st) in enumerate(zip(spec["scenes"], starts)):
        h = expand(sc.get("html", ""))
        for tag in re.findall(r"<[^>]*data-sfx=[^>]*>", h):
            a = {k: (v1 or v2) for k, v1, v2 in re.findall(r'([\w-]+)=(?:"([^"]*)"|\'([^\']*)\')', tag)}
            if a.get("data-sfx") and "data-in" in a:
                out.append({"t": round(st + float(a["data-in"]) + float(a.get("data-sfx-at", 0.05)), 3), "s": a["data-sfx"],
                            "v": float(a.get("data-sfx-v", 1)), "escena": i})
        for c in sc.get("sfx", []):
            out.append({"t": round(st + float(c["t"]), 3), "s": c["s"], "v": float(c.get("v", 1)), "escena": i})
        if i > 0 and spec.get("sfx_transiciones", True) and sc.get("trans", "fade") != "cut":
            out.append({"t": round(st - 0.05, 3), "s": "whoosh", "v": 0.45, "escena": i})
    return sorted(out, key=lambda c: c["t"])

_cache = {}
def _load(name):
    if name not in _cache:
        f = SFX_DIR / f"{name}.wav"
        if not f.exists():
            print(f"  aviso: no existe generator/sfx/{name}.wav, se omite"); _cache[name] = None
        else:
            import soundfile as sf
            a, sr = sf.read(str(f), dtype="float32", always_2d=True); a = a.mean(axis=1)
            if sr != SR:
                a = np.interp(np.linspace(0, len(a) - 1, int(len(a) * SR / sr)), np.arange(len(a)), a).astype(np.float32)
            env = np.convolve(np.abs(a), np.ones(240) / 240, mode="same")
            _cache[name] = (a / max(1e-9, np.abs(a).max()), int(env.argmax()))
    return _cache[name]

def sfx_track(cs, total, gain=0.32):
    tr = np.zeros(int(total * SR) + SR, dtype=np.float32)
    for c in cs:
        got = _load(c["s"])
        if got is None: continue
        a, pk = got
        p0 = int(c["t"] * SR) - pk
        if p0 < 0: a = a[-p0:]; p0 = 0
        n = min(len(a), len(tr) - p0)
        if n > 0: tr[p0:p0 + n] += a[:n] * VOL.get(c["s"], 0.6) * c.get("v", 1) * gain
    return tr
