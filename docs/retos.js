// «Encuentra tu reto» (27-12-2026): lista de retos con página. t: nombre · r: regla en una frase · e: total 2027 completo · u: página · d: fecha desde la que se enseña (cuando sale su Reel) · p: 1 = entre dos
// Totales: cálculos propios de docs/retos.md. Los que dependen de ti (dado, pasos, batería…) son una media: a:1
window.RETOS=[
{t:"Calendario",r:"Cada día, el número del día.",e:5738,u:"calendario.html"},
{t:"Medio calendario",r:"Cada día, la mitad del número del día.",e:2869,u:"calendario-versiones.html?v=mitad",d:"2027-01-01"},
{t:"Calendario al revés",r:"El día 1, 31 €; el último, 1 €.",e:5738,u:"calendario-versiones.html?v=reves",d:"2027-01-05"},
{t:"Domingos libres",r:"El número del día, menos los domingos.",e:4897,u:"calendario-versiones.html?v=domingo",d:"2026-12-30"},
{t:"Cinco",r:"Solo los días que acaban en 5 o en 0.",e:1230,u:"calendario-versiones.html?v=cinco"},
{t:"Lunes a viernes",r:"El número del día, y el finde libre.",e:4077,u:"laborables.html"},
{t:"Finde",r:"Solo sábados y domingos, el número del día.",e:1661,u:"finde.html"},
{t:"Meses",r:"Cada día, el número del mes.",e:2382,u:"meses.html"},
{t:"Céntimo",r:"Cada día, un céntimo más.",e:668,u:"calendario-versiones.html?v=centimo"},
{t:"Viernes",r:"Cada viernes, el número del día.",e:829,u:"calendario-versiones.html?v=viernes",d:"2026-12-31"},
{t:"Días 10, 20 y 30",r:"Solo tres días al mes.",e:690,u:"calendario-versiones.html?v=diez",d:"2027-01-08"},
{t:"4 en raya (para dos)",r:"Una ficha cada domingo, 10 € cada una.",e:420,p:1,u:"raya.html",d:"2027-01-09"},
{t:"Rebajas",r:"Lo que dejas en la tienda, al bote (10 cosas de 30 €).",e:300,a:1,u:"rebajas.html",d:"2027-01-07"},
{t:"100 casillas",r:"Pintas una cada vez que guardas 10 €.",e:1000,u:"casillas.html?v=mil",d:"2027-01-06"},
{t:"Primera semana",r:"Del 1 al 7, el número del día.",e:336,u:"calendario-versiones.html?v=semana",d:"2027-01-10"},
{t:"Enero",r:"Solo 31 días: el número del día.",e:496,u:"calendario-versiones.html?v=enero",d:"2026-12-30"},
{t:"100 sobres",r:"Abres un sobre y metes su número.",e:5050,u:"casillas.html?v=sobres",d:"2026-12-29"},
{t:"45 casillas",r:"Eliges un número, lo guardas y lo tachas.",e:1035,u:"casillas.html?v=colchon",d:"2026-12-28"},
{t:"Edad",r:"Cada lunes, tu edad en euros (con 25 años).",e:1300,a:1,u:"edad.html"},
{t:"Zapato",r:"Cada domingo, tu número de pie (con un 40).",e:2080,a:1,u:"zapato.html"},
{t:"Dado",r:"Tiras un dado y guardas lo que sale.",e:1278,a:1,u:"dado.html"},
{t:"Pasos",r:"1 € por cada 1.000 pasos (con 10.000 al día).",e:3650,a:1,u:"pasos.html"},
{t:"Batería",r:"1 € por cada 10 % de batería al acostarte.",e:1825,a:1,u:"bateria.html",d:"2026-12-27"},
{t:"Semáforo",r:"1 € por cada semáforo en rojo (4 al día).",e:1460,a:1,u:"contador.html?v=semaforo",d:"2026-12-29"},
{t:"Series",r:"1 € por cada capítulo que ves (2 al día).",e:730,a:1,u:"contador.html?v=serie",d:"2027-01-09"},
{t:"Bip",r:"1 € cada vez que pagas con tarjeta (3 al día).",e:1095,a:1,u:"contador.html?v=bip",d:"2026-12-31"},
{t:"Matrícula",r:"El último número de la primera matrícula del día.",e:1642,a:1,u:"contador.html?v=matricula",d:"2027-01-02"},
{t:"52 semanas en pareja",r:"Cada domingo, los dos el número de la semana.",e:2756,p:1,u:"casillas.html?v=semanas",d:"2027-01-02"},
{t:"Los 53",r:"Uno sube 1 € por semana y el otro baja.",e:2756,p:1,u:"pareja.html?r=juntos"},
{t:"Piedra, papel o tijera",r:"Una partida cada noche: 3 € al bote.",e:1095,p:1,u:"pareja.html?r=tijera"},
{t:"Pares contra impares",r:"Los pares, uno; los impares, el otro.",e:5738,p:1,u:"pareja.html?r=pares",d:"2027-01-03"}
];
(function(){
 var $=function(i){return document.getElementById(i)},hoy=new Date(),iso=hoy.getFullYear()+"-"+("0"+(hoy.getMonth()+1)).slice(-2)+"-"+("0"+hoy.getDate()).slice(-2);
 var L=RETOS.filter(function(x){return !x.d||x.d<=iso}),dos=false,f=function(n){return String(Math.round(n)).replace(/\B(?=(\d{3})+(?!\d))/g,".")+" €"};
 function pinta(){
  var m=+$("meta").value;$("metav").textContent=f(m);$("alsemana").textContent="unos "+f(m/52)+" por semana";
  var C=[];L.filter(function(x){return !!x.p===dos}).forEach(function(x){C.push([x,1,x.e]);C.push([x,.5,x.e/2])});
  C.sort(function(a,b){return Math.abs(a[2]-m)-Math.abs(b[2]-m)});var ya={},R=C.filter(function(c){if(ya[c[0].t])return false;ya[c[0].t]=1;return true}).slice(0,3);
  $("tusretos").innerHTML=R.map(function(c){var x=c[0];return '<a class="c" href="plantillas/'+x.u+'"><div class="t">'+x.t+(c[1]<1?' <small>a la mitad</small>':'')+'<span>'+(x.a?"~":"")+f(c[2])+'</span></div><p>'+x.r+'</p></a>'}).join("");
  $("solo").setAttribute("aria-pressed",!dos);$("dos").setAttribute("aria-pressed",dos);
 }
 $("meta").oninput=pinta;$("solo").onclick=function(){dos=false;pinta()};$("dos").onclick=function(){dos=true;pinta()};pinta();
})();
