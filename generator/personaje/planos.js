/* Planos SIN personaje (25-12-2026, Pol: «no facis tots els reels amb les mateixes animacions… si hi ha moments que no surt, cap problema»).
   El objeto del que habla la voz llena la pantalla. Cada plano:  nombre:{dur:…,clave:…,solo:1,pinta(t,p,e,u)}  (dur y clave en la misma línea: los lee render.py)
   t = s desde que empieza el plano · e = t − evento (0 = cae la palabra clave) · u = avance 0-1. p.datos = lo que pida el plano. Zona útil: y 760-1560, x 60-960.
   Pared clara entre y 600 y 760 (subtítulos oscuros). Todo se mueve algo desde el primer fotograma. Catálogo: docs/personaje.md §2b. */
const fons=(a,b)=>{const g=c.createLinearGradient(0,0,0,H);g.addColorStop(0,a);g.addColorStop(1,b);c.fillStyle=g;c.fillRect(0,0,W,H)};
const ombra=(x,y,rx,ry,a=.16)=>{c.save();c.fillStyle=`rgba(40,34,20,${a})`;c.beginPath();c.ellipse(x,y,rx,ry,0,0,TAU);c.fill();c.restore()};
const COLB=v=>v<=20?'#d2553f':v<=45?'#e59a2f':'#5fa463';
// móvil grande de frente con la batería dentro. v = 0-100; txt = línea de abajo
function movilGran(v,o={}){const w=o.w||470,h=w*1.72,b=rr(-w/2,-h/2,w,h,w*.14);c.save();c.shadowColor='rgba(0,0,0,.25)';c.shadowBlur=50;c.shadowOffsetY=26;OL(c,b,'#05070a',8);fillP(c,b,'#1c2126');c.restore();
 const off=v<=0,s=rr(-w/2+18,-h/2+18,w-36,h-36,w*.11);fillP(c,s,off?'#0b0d0f':'#f7f7f4');fillP(c,rr(-52,-h/2+34,104,24,12),'#1c2126');if(o.dormido){return}if(!off)T(o.hora||'23:48',0,-h/2+118,w*.12,'#0A0A0A');
 const bw=w*.62,bh=w*.3,by=-h*.06,cl=off?'#5a5f64':'#0A0A0A';const B=rr(-bw/2,by-bh/2,bw,bh,24);c.save();c.strokeStyle=cl;c.lineWidth=11;c.stroke(B);fillP(c,rr(bw/2+9,by-bh*.2,16,bh*.4,6),cl);const q=clamp(v/100)*(bw-34);if(q>4)fillP(c,rr(-bw/2+17,by-bh/2+17,q,bh-34,12),COLB(v));if(off)line(c,`M-${bw*.2},${by-bh*.55} L${bw*.2},${by+bh*.55}`,'#d2553f',12);c.restore();
 T(off?'0 %':Math.round(v)+' %',0,by+bh*1.12,w*.25,off?'#8d9499':'#0A0A0A')}
// ficha de dinero que entra con su palabra
const ficha=(x,y,s,txt,sz=92)=>at(x,y,s,()=>{const z=fit(txt,sz,360),w=c.measureText(txt).width+84;c.save();c.shadowColor='rgba(0,0,0,.25)';c.shadowBlur=26;c.shadowOffsetY=10;fillP(c,rr(-w/2,-z*.86,w,z*1.72,34),'#0A0A0A');c.restore();T(txt,0,4,z,C.gold)});
const PLANOS={
 // batería que baja o sube hasta su valor en «evento» y enseña lo que se guarda. datos: {de:100, a:50, euros:'5 €', hora:'23:48', fondo:0-3, x: posición (400 si hay euros, 540 si no), lento:1 (cambia poco a poco desde el principio)}
 bateria:{dur:1.8,clave:.5,solo:1,pinta(t,p,e,u){const D=p.datos||{},F=[['#f1efe6','#e3d9bd'],['#eaf0ea','#c8dccb'],['#f4ece6','#e6c9b8'],['#e9edf1','#c4d0db']][D.fondo||0];fons(...F);const v=mix(D.de??100,D.a??50,D.lento?mj(t/Math.max(.6,t-e)):mj((e+.5)/.5)),b=e>0?1+.035*Math.exp(-e*6)*Math.cos(e*22):1;const px=D.x||(D.euros?400:540);ombra(px+10,1612,220,26);
  at(px,1190+Math.sin(RT*1.6)*7,(1+.05*u)*b,()=>movilGran(v,D),-.05+Math.sin(RT*.9)*.012);if(D.euros)ficha(795,1150-Math.sin(RT*1.6)*6,pop(e,.02,.34),D.euros,120)}},
 // mesilla de noche: lámpara, despertador y el móvil cargando; «evento» = se ilumina la pantalla con la batería. datos: {a:50, hora:'23:48'}
 mesilla:{dur:2.2,clave:.7,solo:1,pinta(t,p,e,u){const D=p.datos||{};fons('#efe9dc','#e4d6bb');c.save();const z=1.02+.07*u;c.translate(540,1250);c.scale(z,z);c.translate(-540,-1250);
  // ventana con luna
  const V0=rr(90,800,330,400,14);fillP(c,V0,'#2c3a52');c.save();c.clip(V0);for(let i=0;i<14;i++){c.fillStyle=`rgba(255,255,255,${.35+.35*Math.sin(RT*2+i*1.7)})`;c.beginPath();c.arc(110+(i*83)%300,820+(i*131)%300,3.4,0,TAU);c.fill()}c.fillStyle='#f6e7b4';c.beginPath();c.arc(312,905,46,0,TAU);c.fill();c.fillStyle='#2c3a52';c.beginPath();c.arc(334,890,42,0,TAU);c.fill();for(const[a,w,h]of[[90,110,130],[196,90,190],[282,140,110]]){fillP(c,rr(a,1200-h,w,h,0),'#1d283b');for(let i=0;i<4;i++)if((i+a)%3)fillP(c,rr(a+18+(i%2)*38,1200-h+22+(i/2|0)*40,18,18,2),'#e8c661')}c.restore();c.strokeStyle='#fbfaf6';c.lineWidth=18;c.stroke(V0);line(c,'M255,800 L255,1200','#fbfaf6',12);
  // halo y lámpara
  const g=c.createRadialGradient(840,1010,20,840,1010,430);g.addColorStop(0,'rgba(255,226,140,.75)');g.addColorStop(1,'rgba(255,226,140,0)');c.fillStyle=g;c.fillRect(380,600,700,840);line(c,'M840,1110 L840,1340','#8a6a3f',18);fillP(c,rr(770,1330,140,24,12),'#8a6a3f');const L=new Path2D('M770,930 L910,930 L960,1110 L720,1110 Z');OL(c,L,'#c98f1a',5);fillP(c,L,'#ffe39a');
  // mesilla
  fillP(c,rr(-60,1352,1200,60,10),'#b98a57');fillP(c,rr(-60,1400,1200,620,0),'#a37443');fillP(c,rr(80,1452,920,190,14),'#b98a57');fillP(c,rr(500,1532,80,22,11),'#5d4024');
  // despertador
  at(210,1290,1,()=>{const b=rr(-100,-62,200,124,22);OL(c,b,'#101316',5);fillP(c,b,'#23282d');T(D.hora||'23:48',0,3,58,(RT*2|0)%2?'#f4c542':'#e3b63a')});
  const on=pop(e,-.05,.3);line(c,`M560,1352 C600,1300 700,1420 1120,1330`,'#fbfaf6',11);at(510,1122,.78+.05*on,()=>movilGran(e<-.05?0:mix(0,D.a??50,mj((e+.05)/.45)),{...D,w:360,dormido:e<-.05}));c.restore()}},
 // una columna de monedas por noche, en su altura real. datos: {col:[['L',30],…]}; empiezan al entrar y acaban en «evento»
 columnas:{dur:2.4,clave:1.5,solo:1,pinta(t,p,e,u){const K=(p.datos||{}).col||[],n=K.length;fons('#f1efe6','#ddd6c2');fillP(c,rr(-20,1480,1120,460,0),'#c9b48c');fillP(c,rr(-20,1480,1120,16,0),'#b39b6e');const x0=112,st=840/n,dt=1.5/n,ini=e+1.5;K.forEach(([l,v],i)=>{const m=Math.floor(v/10),a=ini-i*dt,x=x0+st*(i+.5)-10;for(let k=0;k<m;k++){const q=clamp((a-k*.03)/.2);if(q<=0)continue;const y=1462-k*46;at(x,mix(y-260,y,q*q),1,()=>{const b=new Path2D();b.ellipse(0,0,50,19,0,0,TAU);const s=rr(-50,0,100,28,0);fillP(c,s,'#c98f1a');const d=new Path2D();d.ellipse(0,28,50,19,0,0,TAU);fillP(c,d,'#c98f1a');OL(c,b,'#8a5c10',4);fillP(c,b,C.gold);T('€',0,1,24,'#9a6a12')})}
   at(x,1560,mix(.7,1,clamp(a/.2)),()=>{const on=a>.1;fillP(c,rr(-52,-42,104,84,16),on?'#0A0A0A':'#a8946c');T(l,0,-14,26,on?'#F5F5F2':'#e6dcc4');T(v+' %',0,18,28,on?C.gold:'#e6dcc4')});if(a>.25+m*.03)T(m+' €',x,1420-Math.max(0,m-1)*46,40,'#0A0A0A')})}},
 // el bote en la playa: el ahorro ya es el viaje. «evento» = sale el cartel. datos: {cartel:'1.060 €', bote:'PLAYA'}
 bote_playa:{dur:2.2,clave:.6,solo:1,pinta(t,p,e,u){const D=p.datos||{};fons('#eaf4f5','#bfe0e6');c.save();const z=1+.06*u;c.translate(540,1300);c.scale(z,z);c.translate(-540,-1300);c.fillStyle='#fff3c4';c.beginPath();c.arc(170,880,74,0,TAU);c.fill();c.fillStyle='#ffe08a';c.beginPath();c.arc(170,880,56,0,TAU);c.fill();
  fillP(c,rr(-100,1040,1300,300,0),'#6fb7c6');for(let k=0;k<3;k++){const y=1090+k*66,o=Math.sin(RT*1.4+k)*26;let s=`M-160,${y}`;for(let i=0;i<9;i++)s+=` q40,${-16+k*2} 80,0 t80,0`;c.save();c.translate(o,0);line(c,s,k===2?'#eaf6f7':'#94cdd8',9);c.restore()}
  at(300+u*70,1050+Math.sin(RT*1.7)*6,1,()=>{fillP(c,new Path2D('M0,-190 L110,-20 L0,-20 Z'),'#fbfaf6');fillP(c,new Path2D('M-14,-150 L-14,-20 L-84,-20 Z'),'#f0c9bd');line(c,'M-4,-196 L-4,0','#6d5230',8);fillP(c,new Path2D('M-110,0 L130,0 L92,40 L-74,40 Z'),'#c9604a')},Math.sin(RT*1.3)*.03);
  const w=6*Math.sin(RT*1.4);fillP(c,new Path2D(`M-100,${1300+w} C200,${1260-w} 420,${1340+w} 700,${1296-w} S1100,${1310+w} 1200,${1290} L1200,2000 L-100,2000 Z`),'#ecd9ae');
  // sombrilla
  c.save();c.translate(800,1560);c.rotate(.1+Math.sin(RT*1.1)*.008);line(c,'M0,0 L0,-600','#a87c4b',18);for(let i=0;i<6;i++){const a=Math.PI*(1+i/6),b=Math.PI*(1+(i+1)/6),q=new Path2D();q.moveTo(0,-590);q.arc(0,-560,250,a,b);q.closePath();fillP(c,q,i%2?'#fbfaf6':'#c9604a')}c.restore();
  ombra(430,1572,210,24);const T0=new Path2D('M120,1560 L720,1560 L790,1640 L60,1640 Z');fillP(c,T0,'#f4c542');fillP(c,new Path2D('M210,1560 L280,1560 L240,1640 L160,1640 Z'),'#fbfaf6');fillP(c,new Path2D('M520,1560 L590,1560 L640,1640 L560,1640 Z'),'#fbfaf6');
  at(430,1392,1.55,()=>{const o=PLAN.bote;PLAN.bote=D.bote||'PLAYA';jarAt(0,0,.012*Math.sin(RT*2),34);PLAN.bote=o});c.restore();if(D.cartel)ficha(430,1120,pop(e,0,.34),D.cartel,110)}},
 // el móvil se apaga: la noche que no toca nada. «evento» = se apaga
 apagado:{dur:1.6,clave:.6,solo:1,pinta(t,p,e,u){const D=p.datos||{};fons('#eceae4','#cfccc4');const off=e>=0,s=off?Math.exp(-e*7)*Math.sin(e*46)*14:0;ombra(410,1612,220,26);at(400+s,1190,1+.04*u,()=>movilGran(off?0:4*(1-.5*u),{hora:D.hora}),.04);ficha(795,1150,pop(e,.28,.32),D.euros||'0 €',120)}}
};
