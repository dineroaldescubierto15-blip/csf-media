/* Acciones añadidas a las 16 de la primera serie. Cada una es una ficha con pistas propias (t = segundos desde que empieza). Cómo crear una: docs/personaje.md §4.
   dur y clave (instante que cae en "evento") los lee también render.py: escríbelos como  nombre:{dur:1.6,clave:.7,  en la misma línea.
   Pistas [[t, valor, duración del paso], …]: R/L = muñecas (cuerpo: x hombros ±222, y −1457 hombros, −1000 cintura, −1600 barbilla); HR/HL = postura de la mano;
   aR/aL = hacia dónde apuntan los dedos (rad, −1.57 arriba); fR/fL = 1 palma, −1 dorso; bR/bL = colza (0 hacia cámara, 1 hacia fuera);
   yaw/pit = cabeza (+ derecha / + abajo), tilt; lx/ly = mirada; brow/browT/browA = cejas; wide = ojos abiertos; sm = sonrisa callado; gesto = vida al hablar.
   mesa: true → la mesa del entorno delante. detras(t,p) dibuja entre el fondo y el chico; delante(t,p) por encima de la mesa. objeto: lo sostiene la mano derecha. */
const RD=V(246,-962),LD=V(-246,-962);
const ACCIONES={
 mirar_objeto:{dur:2.0,clave:.95,z:1.42,x:440,objeto:1,// lo mira de su lado y en «evento» le da la vuelta y lo enseña
  R:[[0,V(362,-1306)],[.02,V(350,-1326),.4,.04],[.82,V(396,-1392),.4,.08]],L:[[0,LD]],HR:[[0,'grip']],HL:[[0,'relax']],aR:[[0,-1.25],[.82,-1.42,.4]],fR:[[0,-1],[.9,1,.16]],bR:[[0,.7]],
  yaw:[[0,.24],[.95,0,.35]],pit:[[0,.2],[.95,-.02,.3]],lx:[[0,.7],[.86,0,.1],[1.15,.7,.1],[1.5,0,.1]],ly:[[0,1],[.86,0,.1],[1.15,.35,.1],[1.5,0,.1]],brow:[[0,.1],[.6,.5,.2],[.95,1.2,.18]],browT:[[0,-.2],[.6,.4,.2]],wide:[[0,0],[.95,.5,.14],[1.5,.1,.3]],tilt:[[0,.03],[.95,-.04,.35]],gesto:.12},
 mirar_movil:{dur:2.2,clave:1.2,z:1.5,x:460,objeto:1,// usa el móvil (se ve el dorso), desliza y en «evento» levanta la vista
  R:[[0,V(352,-1318)],[.3,V(350,-1330),.3],[.7,V(353,-1318),.3],[1.24,V(372,-1290),.4]],L:[[0,LD]],HR:[[0,'grip']],HL:[[0,'relax']],aR:[[0,-1.25]],fR:[[0,-1]],bR:[[0,.7]],
  yaw:[[0,.26],[1.2,-.04,.3]],pit:[[0,.2],[1.2,-.02,.3]],lx:[[0,.7],[1.12,0,.1]],ly:[[0,1.1],[1.12,0,.1]],brow:[[0,0],[1.2,1.1,.18]],browT:[[0,-.2],[1.2,.5,.2]],wide:[[0,0],[1.2,.5,.14],[1.8,.1,.3]],tilt:[[0,.04],[1.2,-.04,.35]],gesto:.05},
 pensar:{dur:1.7,clave:.9,z:1.7,x:500,// mano en la barbilla, mira arriba y cae en la cuenta en «evento»
  R:[[0,V(206,-1290)],[.02,V(116,-1462),.42,.12]],L:[[0,V(-60,-1130)],[.02,V(56,-1168),.4]],HR:[[0,'relax'],[.1,'point',.25]],HL:[[0,'relax']],aR:[[0,-1.9],[.05,-2.0,.35]],fR:[[0,-1]],aL:[[0,-.1]],bR:[[0,.75]],bL:[[0,.9]],manoDelante:1,
  yaw:[[0,-.06],[.2,.2,.4],[.92,0,.3]],pit:[[0,0],[.2,-.12,.4],[.92,.02,.3]],lx:[[0,0],[.16,.8,.12],[.88,0,.1]],ly:[[0,0],[.16,-1,.12],[.88,0,.1]],brow:[[0,.3],[.92,1.3,.16]],browT:[[0,.5],[.92,0,.2]],browA:[[0,.8],[.92,0,.2]],wide:[[0,0],[.92,.5,.14]],tilt:[[0,.09],[.92,.02,.3]],gesto:0},
 encogerse:{dur:1.5,clave:.35,z:1.2,x:470,// «¿y yo qué sé?», «da igual»
  R:[[0,V(286,-1130)],[.02,V(440,-1262),.34,.1],[1.05,V(400,-1190),.45]],L:[[0,V(-286,-1130)],[.02,V(-440,-1262),.34,-.1],[1.05,V(-400,-1190),.45]],HR:[[0,'soft'],[.05,'open',.25]],HL:[[0,'soft'],[.05,'open',.25]],aR:[[0,-.35]],aL:[[0,3.49]],fR:[[0,1]],fL:[[0,1]],bR:[[0,.8]],bL:[[0,.8]],
  yaw:[[0,0],[.1,-.12,.35]],lx:[[0,0],[.3,.7,.1],[.8,0,.1]],brow:[[0,.2],[.08,1.3,.25],[1.1,.6,.3]],browT:[[0,0],[.08,.9,.25]],tilt:[[0,0],[.05,.14,.35],[1.1,.05,.4]],hombros:[[0,0],[.05,1,.3],[1.05,.2,.4]],gesto:.25},
 negar:{dur:1.4,clave:.3,z:1.7,x:470,// índice que dice que no, mirando a cámara
  R:[[0,V(268,-1330)],[.02,V(330,-1520),.3,.08]],L:[[0,LD]],HR:[[0,'soft'],[.02,'point',.2]],HL:[[0,'relax']],aR:[[0,-1.57],[.2,-1.32,.12],[.38,-1.82,.16],[.6,-1.32,.18],[.84,-1.75,.18],[1.08,-1.52,.2]],fR:[[0,1]],bR:[[0,.8]],
  yaw:[[0,0],[.2,.13,.16],[.42,-.13,.2],[.68,.1,.2],[.94,0,.22]],pit:[[0,.04]],brow:[[0,-.1]],browT:[[0,-.5]],tilt:[[0,-.03]],gesto:0},
 pagar:{dur:1.7,clave:.8,z:1.12,x:430,mesa:true,objeto:'tarjeta',// acerca la tarjeta (o el móvil) al datáfono; en «evento», pagado
  R:[[0,V(230,-1130)],[.3,V(446,-1044),.46,-.06],[1.15,V(400,-1130),.45]],L:[[0,V(-226,-900)]],HR:[[0,'grip']],HL:[[0,'relax']],aR:[[0,-.9],[.3,-.35,.4]],fR:[[0,-1]],bR:[[0,.8],[.3,.4,.4]],bL:[[0,.7]],
  yaw:[[0,.1],[.2,.28,.35],[1.1,0,.35]],pit:[[0,.12],[.2,.16,.3],[1.1,0,.3]],lx:[[0,.7],[1.05,0,.1]],ly:[[0,1],[1.05,0,.1]],brow:[[0,.1],[.86,.9,.16]],tilt:[[0,-.02],[1.1,.05,.3]],gesto:.1,
  detras(t,p){c.save();c.translate(772,JB);fillP(c,rr(-86,-14,172,16,6),'#15181b');const b=rr(-66,-208,132,200,18);OL(c,b,'#05070a',5);fillP(c,b,'#2b3138');const ok=t>.86;fillP(c,rr(-52,-194,104,78,8),ok?'#cfe6c4':'#d6e6ee');if(ok){const k=clamp((t-.86)/.18);line(c,`M-24,-154 L${mix(-24,-6,clamp(k*2))},${mix(-154,-136,clamp(k*2))}`+(k>.5?` L${mix(-6,28,k*2-1)},${mix(-136,-176,k*2-1)}`:''),'#3f7a3a',11)}else T(p.cifra||'',0,-154,30,'#0A0A0A');for(let i=0;i<9;i++)fillP(c,rr(-48+i%3*34,-102+(i/3|0)*30,28,22,5),i===8?C.gold:'#4b555e');c.restore()}},
 balanza:{dur:2.0,clave:1.0,z:1.14,x:540,// una opción en cada mano; en «evento» pesa la segunda. a:['Alquiler','714 €'], b:[…]
  R:[[0,RD],[.86,V(424,-1290),.42,.1]],L:[[0,V(-300,-1120)],[.02,V(-424,-1300),.36,-.06],[.92,V(-418,-1180),.4]],HR:[[0,'relax'],[.95,'open',.25]],HL:[[0,'soft'],[.02,'open',.25]],aR:[[0,1.45],[.88,-.1,.36]],aL:[[0,3.24]],fR:[[0,-1],[.98,1,.16]],fL:[[0,1]],bR:[[0,.8]],bL:[[0,.8]],
  yaw:[[0,-.1],[.05,-.24,.3],[.92,.24,.35],[1.6,0,.3]],lx:[[0,-.8],[.6,0,.1],[.88,.8,.1],[1.5,0,.1]],ly:[[0,.4],[.6,0,.1],[.88,.4,.1],[1.5,0,.1]],brow:[[0,.3],[.95,1,.2]],browA:[[0,0],[.95,.8,.2]],tilt:[[0,-.05],[.92,.06,.35]],gesto:.1,
  delante(t,p){[[p.va,-424,.06],[p.vb,424,1.14]].forEach(([v,x,e],i)=>{if(!v)return;const s=pop(t,e,.3),w=i?mix(-1290,-1290,1):t>.92?mix(-1300,-1180,mj((t-.92)/.4)):-1300;at(SX+x*SS+(i?70:-70),SY+w*SS-108,s,()=>{c.save();c.shadowColor='rgba(0,0,0,.22)';c.shadowBlur=20;fillP(c,rr(-118,-62,236,124,22),'#0A0A0A');c.restore();T(v[0],0,-28,fit(v[0],27,206),'#F5F5F2');T(v[1],0,22,fit(v[1],52,206),C.gold)})})}},
 portatil:{dur:1.8,clave:1.0,z:1.3,x:440,mesa:true,// teclea y en «evento» levanta la vista con lo que ha encontrado
  R:[[0,V(120,-884)]],L:[[0,V(-120,-884)]],HR:[[0,'relax']],HL:[[0,'relax']],aR:[[0,2.4]],aL:[[0,.74]],bR:[[0,.9]],bL:[[0,.9]],teclea:1,
  yaw:[[0,.03],[.98,0,.3]],pit:[[0,.2],[.98,-.03,.28]],lx:[[0,-.3],[.3,.3,.15],[.62,-.2,.15],[.9,0,.1]],ly:[[0,1.1],[.9,0,.1]],brow:[[0,0],[1.0,1.3,.16]],browT:[[0,-.4],[1.0,.2,.2]],wide:[[0,0],[1.0,.6,.14],[1.5,.1,.3]],tilt:[[0,.02],[1.0,-.05,.3]],gesto:0,
  delante(t,p){c.save();c.translate(392,JB);const b=rr(-172,-222,344,214,16);OL(c,b,'#5e666c',4);fillP(c,b,'#c3c9cc');fillP(c,new Path2D('M60,-222 L130,-222 L20,-8 L-50,-8 Z'),'rgba(255,255,255,.28)');coin(0,-116,27);fillP(c,rr(-196,-12,392,14,7),'#9aa2a7');c.restore()}},
 ppt:{dur:1.7,clave:.95,z:1.5,x:470,// piedra, papel o tijera: tres golpes de puño y saca (jugada: piedra|papel|tijera) en «evento»
  R:[[0,V(334,-1420)],[.04,V(336,-1360),.14],[.22,V(334,-1462),.14],[.38,V(336,-1360),.14],[.54,V(334,-1462),.14],[.7,V(336,-1370),.12],[.86,V(346,-1500),.18]],L:[[0,LD]],HR:[[0,'fist'],[.9,'JUGADA',.12]],HL:[[0,'relax']],aR:[[0,-1.4],[.86,-1.57,.18]],fR:[[0,1]],bR:[[0,.8]],
  yaw:[[0,.1],[1.05,0,.3]],pit:[[0,.08],[1.05,-.02,.3]],lx:[[0,.7],[1.1,0,.1]],ly:[[0,.7],[1.1,0,.1]],brow:[[0,.1],[.95,1.4,.16]],browT:[[0,-.5],[.95,.1,.2]],wide:[[0,0],[.95,.6,.14],[1.4,.1,.3]],tilt:[[0,-.03],[1.0,.06,.3]],gesto:0},
 saludar:{dur:1.5,clave:.35,z:1.3,x:470,// hola / adiós
  R:[[0,V(270,-1250)],[.02,V(400,-1590),.38,.12]],L:[[0,LD]],HR:[[0,'relax'],[.03,'open',.25]],HL:[[0,'relax']],aR:[[0,-1.57],[.34,-1.2,.16],[.54,-1.75,.2],[.78,-1.2,.2],[1.02,-1.7,.2],[1.26,-1.45,.2]],fR:[[0,1]],bR:[[0,.9]],
  yaw:[[0,.06],[.1,0,.3]],brow:[[0,.4],[.1,1,.2]],sm:[[0,.6],[.2,1,.2]],tilt:[[0,0],[.1,.08,.35]],gesto:0},
 senalar_abajo:{dur:1.5,clave:.35,z:1.4,x:470,// «comenta…», «aquí abajo»
  R:[[0,V(300,-1330)],[.02,V(352,-1130),.32,.1],[.55,V(352,-1166),.16],[.75,V(352,-1124),.16],[.98,V(352,-1160),.16],[1.18,V(352,-1130),.18]],L:[[0,LD]],HR:[[0,'soft'],[.02,'point',.2]],HL:[[0,'relax']],aR:[[0,1.0],[.02,1.5,.3]],fR:[[0,-1]],bR:[[0,.95]],
  yaw:[[0,0]],pit:[[0,0],[.1,.05,.25]],lx:[[0,0],[.2,.4,.1],[.6,0,.1]],ly:[[0,0],[.2,1,.1],[.6,0,.1]],brow:[[0,.4],[.1,1,.2]],browA:[[0,0],[.1,.6,.2]],tilt:[[0,0],[.1,.07,.35]],gesto:0}
};
