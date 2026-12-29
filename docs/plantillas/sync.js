// Progreso guardado en el enlace personal (28-12-2026). Va ANTES del script de la plantilla. Guía: docs/progreso.md
// ?t=<código> = tablero de una persona (llega por mensaje privado) · &j=1 = tablero compartido por otra persona
// Sin servicio (API vacía, sin conexión o caído), la plantilla funciona como siempre: en el móvil. Los cambios sin enviar se mandan al volver.
window.CSFSync=(function(){
 var API="https://csf-progreso.capitalsinfiltros.workers.dev",Q=new URLSearchParams(location.search),RE=/^[A-Za-z0-9_-]{16,40}$/,T=RE.test(Q.get("t")||"")?Q.get("t"):"",J=Q.get("j")==="1",K0="",KP="",con=null,base={},v=0,enviando=false,otra=false,toque=Date.now(),caja,est,seme=null;
 var ls=function(k,x){try{if(x===undefined)return localStorage.getItem(k);if(x===null)localStorage.removeItem(k);else localStorage.setItem(k,x)}catch(e){}return null};
 var leeJ=function(k){try{return JSON.parse(ls(k)||"null")}catch(e){return null}},copia=function(o){return JSON.parse(JSON.stringify(o))},pl=function(o){return o&&typeof o==="object"&&!Array.isArray(o)};
 function dif(a,b){var p={},k;for(k in b)if(pl(b[k])){var s=dif(pl(a[k])?a[k]:{},b[k]);if(Object.keys(s).length||!(k in a))p[k]=s}else if(JSON.stringify(a[k])!==JSON.stringify(b[k]))p[k]=b[k];for(k in a)if(!(k in b))p[k]=null;return p}
 function aplica(o,p){o=pl(o)?copia(o):{};for(var k in p)if(p[k]===null)delete o[k];else if(pl(p[k]))o[k]=aplica(o[k],p[k]);else o[k]=p[k];return o}
 function nuevo(){var b=crypto.getRandomValues(new Uint8Array(16));return btoa(String.fromCharCode.apply(null,b)).replace(/\+/g,"-").replace(/\//g,"_").replace(/=+$/,"")}
 function dir(j){var q=new URLSearchParams(location.search);q.set("t",T);q.delete("j");if(j)q.set("j","1");return location.origin+location.pathname+"?"+q}
 function barra(){try{history.replaceState(null,"",dir(J))}catch(e){}}
 function vacio(o){return !Object.keys(o||{}).some(function(k){return pl(o[k])?Object.keys(o[k]).length:Array.isArray(o[k])&&o[k].length})}
 // clave de guardado en este móvil. Si en el móvil ya había progreso, «seme» lo guarda aparte: entra solo si el tablero está por estrenar; si no, se pregunta.
 function clave(k,plantilla){K0=k;KP=plantilla;if(!API)return k;if(!T&&RE.test(ls(k+":t")||""))T=ls(k+":t");if(!T)return k;
  if(!J&&ls(k+"#"+T)===null){var de=ls(k+":t");seme=leeJ(de&&de!==T?k+"#"+de:k);if(vacio(seme))seme=null}
  barra();return k+"#"+T}
 function activo(){return !!(API&&T)}
 function di(x,mal){if(est){est.textContent=x;est.style.color=mal?"#e8a08f":"#F4C542"}}
 function pide(m,c,q){var a=new AbortController,x=setTimeout(function(){a.abort()},9000);return fetch(API+"/p/"+T+"/"+KP+(q||""),{method:m,signal:a.signal,cache:"no-store",referrerPolicy:"no-referrer",headers:c?{"Content-Type":"application/json"}:{},body:c}).then(function(r){clearTimeout(x);if(!r.ok)throw new Error(r.status);return r.json()},function(e){clearTimeout(x);throw e})}
 function recibe(r){var p=dif(base,con.leer());v=r.v;if(r.d){base=r.d;var n=aplica(r.d,p);if(JSON.stringify(dif(con.leer(),n))!=="{}")con.poner(n)}ls(K0+"#"+T+":b",JSON.stringify(base))}
 function manda(){if(!activo()||!con)return;if(enviando){otra=true;return}var p=dif(base,con.leer());if(!Object.keys(p).length){di("Guardado ✓");return}enviando=true;di("Guardando…");
  pide("PATCH",JSON.stringify(p)).then(function(r){enviando=false;base=aplica(base,p);recibe(r);di("Guardado ✓");if(otra){otra=false;manda()}},function(){enviando=false;otra=false;di("Sin conexión: guardado en este móvil. Se enviará al volver.",1)})}
 function mira(){if(!activo()||!con||enviando||document.hidden)return;pide("GET",null,v?"?v="+v:"").then(function(r){if(enviando)return;recibe(r);if(seme){if(r.v)ofrece();else suma()}if(!J)ls(K0+":t",T);manda()},function(){di("Sin conexión: guardado en este móvil. Se enviará al volver.",1)})}
 function suma(){if(!seme)return;con.poner(aplica(seme,con.leer()));seme=null;manda()}
 function ofrece(){if(!Object.keys(dif(con.leer(),aplica(con.leer(),seme))).length){seme=null;return}if(document.getElementById("sumar")||!caja)return;var b=boton("Sumar lo que tenía en este móvil",function(){suma();b.remove()},1);b.id="sumar";caja.insertBefore(b,est.nextSibling)}
 var tm;function cambio(){toque=Date.now();if(!API||!con)return;if(!T){if(vacio(con.leer()))return;T=nuevo();ls(K0+":t",T);if(con.clave)con.clave(K0+"#"+T);barra();pinta()}clearTimeout(tm);tm=setTimeout(manda,700)}
 function boton(t,f,oro){var b=document.createElement("button");b.type="button";b.textContent=t;b.className="btn";b.style.marginTop="10px";if(!oro)b.style.cssText+=";background:transparent;color:#F5F5F2;border:2px solid #4a4a46";b.onclick=f;return b}
 function envia(u,txt,av){function c(){try{navigator.clipboard.writeText(u).then(function(){av("Enlace copiado.")},p)}catch(e){p()}}function p(){prompt("Copia el enlace:",u)}if(txt&&navigator.share)navigator.share({text:txt,url:u}).catch(function(e){if(e&&e.name!=="AbortError")c()});else c()}
 function pinta(){if(!activo()||caja)return;var c=document.getElementById("copiar"),viejo=c&&c.closest(".card"),ia=document.getElementById("iab"),m=document.querySelector("main");if(ia)ia.style.display="none";
  caja=document.createElement("div");caja.className="card";caja.id="enlace";
  caja.innerHTML='<b style="font-size:17px">'+(J?"Tablero compartido":"Tu tablero se guarda solo")+'</b><p style="color:#B9B9B4;font-size:14.5px;line-height:1.5;margin:6px 0 4px">'+(J?"Lo que marques aquí lo ve la persona que te lo ha pasado, y al revés.":"Abre tu enlace desde cualquier móvil u ordenador y verás siempre lo mismo. Lo tienes en el mensaje de Instagram o guárdalo aquí.")+'</p><p role="status" style="font-size:14px;font-weight:700;margin:0 0 2px"></p>';
  est=caja.querySelector("[role=status]");var av=document.createElement("p");av.setAttribute("role","status");av.style.cssText="font-size:13.5px;color:#F4C542;margin-top:10px;min-height:1px";var a=function(x){av.textContent=x};
  caja.appendChild(boton("Copiar mi enlace",function(){envia(dir(J),"",a)},1));caja.appendChild(boton("Hacerlo con alguien",function(){envia(dir(1),"¿Hacemos este reto juntos? Marcamos los dos en el mismo tablero:",a)}));
  var n=document.createElement("p");n.style.cssText="color:#B9B9B4;font-size:13px;line-height:1.5;margin-top:12px";n.innerHTML="Quien tenga tu enlace puede ver y cambiar este tablero. Solo guardamos un código y tus casillas: ni tu nombre ni tu usuario. ";
  var x=document.createElement("button");x.type="button";x.textContent="Borrar este tablero";x.style.cssText="all:unset;cursor:pointer;text-decoration:underline;color:#F5F5F2;padding:8px 0";x.onclick=function(){if(!confirm("¿Borrar este tablero para siempre? No se puede recuperar."+(J?" También se borra para la otra persona.":"")))return;pide("DELETE").then(function(){ls(K0+"#"+T,null);ls(K0+"#"+T+":b",null);if(!J){ls(K0+":t",null);ls(K0,null)}var q=new URLSearchParams(location.search);q.delete("t");q.delete("j");location.replace(location.pathname+(String(q)?"?"+q:""))},function(){a("No se ha podido borrar. Prueba con conexión.")})};
  n.appendChild(x);caja.appendChild(av);caja.appendChild(n);if(viejo)viejo.replaceWith(caja);else m.appendChild(caja);
  var w=document.createTreeWalker(m,NodeFilter.SHOW_TEXT),q;while(q=w.nextNode())if(/se guarda en tu móvil/.test(q.nodeValue))q.nodeValue=q.nodeValue.replace("se guarda en tu móvil","se guarda en tu enlace")}
 // con = {leer:()=>estado, poner:nuevo=>…, clave:k=>… (cambia la clave de guardado del móvil)}
 function conecta(c){con=c;if(!API)return;if(T){base=leeJ(K0+"#"+T+":b")||{};pinta();mira()}
  document.addEventListener("visibilitychange",function(){if(!document.hidden){toque=Date.now();mira()}});window.addEventListener("online",mira);["pointerdown","keydown"].forEach(function(e){document.addEventListener(e,function(){toque=Date.now()},{passive:true})});
  setInterval(function(){if(Date.now()-toque<3e5)mira()},25000)}
 return{clave:clave,conecta:conecta,cambio:cambio,activo:activo}
})();
