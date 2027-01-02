// Recuento anónimo de visitas y clics (2-1-2027, petición de Pol). Guía: docs/clics.md
// Suma 1 a un total del día en nuestro servicio. No envía ni guarda quién eres: ni código, ni cookies, ni enlace personal.
// v.<página> = abierta · u.<página> = la ha tocado · c.<página>.<destino> = clic en un enlace. Con ?yo=1 una vez, ese navegador deja de contar.
(function(){
 var API="https://csf-progreso.capitalsinfiltros.workers.dev/c",Q=new URLSearchParams(location.search),L=function(t){return (t||"").toLowerCase().replace(/[^a-z0-9-]/g,"").slice(0,40)};
 try{if(Q.get("yo"))localStorage.setItem("csf-yo","1");if(localStorage.getItem("csf-yo"))return}catch(e){}
 if(navigator.webdriver||location.protocol!=="https:")return;
 var f=location.pathname.split("/").pop().replace(/\.html$/,"")||"index",v=Q.get("v")||Q.get("m")||Q.get("r"),P=L(f)+(window.CSFVariante?"-"+window.CSFVariante:"")+(v&&L(v)?"."+L(v):""),usado=0;
 if(P.length<2)return;
 function di(x){try{navigator.sendBeacon?navigator.sendBeacon(API,x):fetch(API,{method:"POST",body:x,keepalive:true})}catch(e){}}
 function uso(){if(!usado){usado=1;di("u."+P)}}
 di("v."+P);
 document.addEventListener("click",function(e){
  var t=e.target&&e.target.closest?e.target:null;if(!t)return;var a=t.closest("a[href]");
  if(a){var h=a.getAttribute("href")||"",d=/trade\.re/.test(h)?"trade":/myinvestor/.test(h)?"myinvestor":/revolut/.test(h)?"revolut":/instagram\.com/.test(h)?"instagram":/plantillas\/|\.html/.test(h)?"r-"+L(h.split("/").pop().replace(/\.html.*$/,"")):/^#/.test(h)?"":"otro";
   if(d){var s=a.closest("section");di("c."+P.split(".")[0]+"."+d+(s&&s.id&&L(s.id)?"."+L(s.id):""))}return}
  if(t.closest("main")&&t.closest("button,input,select,label,td,[role=button],[tabindex],[onclick]"))uso();
 },true);
 document.addEventListener("input",uso,true);
})();
