// Tarjeta «sigue la cuenta / pásaselo a alguien» de todas las plantillas (27-12-2026). Sin condiciones: la plantilla funciona igual sin seguir.
// No guarda ni envía nada: solo abre el perfil o el menú de compartir del móvil, con el enlace limpio (sin el progreso de quien comparte).
(function(){
 function pon(){
  var m=document.querySelector("main");if(!m||document.getElementById("seguir"))return;
  var reto=!/reparto/.test(location.pathname)&&/reto|meta|casillas|calendario|semanas|sobres/i.test(document.title+" "+((document.getElementById("tag")||{}).textContent||"")+" "+((document.querySelector("h1")||{}).textContent||""));
  var s=document.createElement("style");
  s.textContent="#seguir{background:#fbfaf6;border:2px solid #0A0A0A;border-radius:14px;padding:18px;margin-top:18px;color:#0A0A0A}#seguir b{display:block;font-weight:900;font-size:19px;letter-spacing:-.01em;line-height:1.25}#seguir p{font-size:14.5px;line-height:1.5;color:#4A4A47;margin:6px 0 14px}#seguir .f{display:flex;flex-wrap:wrap;gap:10px}#seguir a,#seguir button{flex:1 1 180px;min-height:48px;display:flex;align-items:center;justify-content:center;text-align:center;border-radius:10px;font:800 15.5px Inter,system-ui,sans-serif;padding:12px;cursor:pointer;text-decoration:none;border:2px solid #0A0A0A}#seguir a{background:#F4C542;color:#0A0A0A}#seguir button{background:transparent;color:#0A0A0A}#seguir a:focus-visible,#seguir button:focus-visible{outline:3px solid #0A0A0A;outline-offset:2px}#seguir .ok{font-size:13px;margin:10px 0 0}@media print{#seguir{display:none}}";
  document.head.appendChild(s);
  var d=document.createElement("section");d.id="seguir";d.setAttribute("aria-label","Seguir y compartir");
  d.innerHTML="<b>"+(reto?"¿Con quién lo vas a hacer?":"¿A quién le vendría bien?")+"</b><p>"+(reto?"En compañía cuesta menos abandonar. Pásaselo a alguien, y si quieres más retos con plantilla gratis, están en la cuenta.":"Pásaselo a quien le haga falta. En la cuenta hay más herramientas gratis como esta.")+"</p><div class=\"f\"><a href=\"https://www.instagram.com/capital.sin.filtros/\" rel=\"noopener\">Seguir @capital.sin.filtros</a><button type=\"button\">Pasárselo a alguien</button></div><p class=\"ok\" role=\"status\" hidden></p>";
  // Justo después de la tarjeta de progreso o resultado (la primera con cifra grande); si no hay, al final
  var c=[].slice.call(m.querySelectorAll(".card")).filter(function(x){return x.id!=="iab"&&x.querySelector(".big,.bar,.res")})[0];
  if(c&&c.parentNode===m)m.insertBefore(d,c.nextSibling);else{var f=m.querySelector(".src,footer");f&&f.parentNode===m?m.insertBefore(d,f):m.appendChild(d)}
  d.querySelector("button").onclick=function(){
   var q=new URLSearchParams(location.search);["t","j","s"].forEach(function(k){q.delete(k)});   // el tablero personal no se comparte por aquí
   var u=location.origin+location.pathname+(String(q)?"?"+q:""),t=document.title.replace(/ · Capital Sin Filtros.*/,"")+": plantilla gratis",ok=d.querySelector(".ok");
   function copia(){try{navigator.clipboard.writeText(u).then(function(){ok.textContent="Enlace copiado. Pégalo donde quieras.";ok.hidden=false},wa)}catch(e){wa()}}
   function wa(){location.href="https://wa.me/?text="+encodeURIComponent(t+" "+u)}
   if(navigator.share)navigator.share({title:document.title,text:t,url:u}).catch(function(e){if(e&&e.name!=="AbortError")copia()});else copia()};
 }
 document.readyState==="loading"?document.addEventListener("DOMContentLoaded",pon):pon();
})();
