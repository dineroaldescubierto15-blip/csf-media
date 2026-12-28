/* Entornos del personaje: interiores (ENTORNOS), calles (CALLES), destinos y cosas que lleva. Catálogo y cómo crear uno: docs/personaje.md §3.
   Coordenadas de escenario (1080×1920): el chico está en x≈392; la mesa a y=1432; el suelo empieza a y=1640; la tarjeta tapa y 212-592 y los
   subtítulos y 646-728 → lo que identifica el sitio va entre y 750 y 1430, a la derecha (x 580-1060) y un poco a la izquierda (x 0-190).
   Pared clara siempre (los subtítulos son oscuros). */
/* Interiores: fondo y mesa renderizados en Blender (generator/escenas3d/entornos/interiores.py), aprobados por Pol el 23-12-2026. foto = 1800×2500 con origen en (-400,-400).
   letrero = texto por defecto de la placa (se cambia con "letrero" en el spec). textos = [x,y,tamaño,ancho máximo,ángulo,texto fijo|null = letrero]. */
const ENTORNOS={
 habitacion:{foto:1},
 cocina:{foto:1},
 oficina:{foto:1},
 banco:{foto:1,letrero:'BANCO',textos:[[815,812,56,330,0,null],[157,828,36,110,0,'A 47']]},
 supermercado:{foto:1},
 cafeteria:{foto:1,letrero:'CAFÉ',textos:[[762,819,44,240,0,null]]},
 salon_navidad:{foto:1},
 aeropuerto:{foto:1},
 restaurante:{foto:1},
 salon:{foto:1},
 gimnasio:{foto:1},
 biblioteca:{foto:1},
 tienda_ropa:{foto:1,letrero:'REBAJAS',textos:[[830,812,54,380,0,null]]},
 lavanderia:{foto:1},
 piso_vacio:{foto:1,letrero:'SE ALQUILA',textos:[[806,864,46,300,.04,null]]}
};
for(const[n,E]of Object.entries(ENTORNOS)){E.foto=`fondos/${n}.jpg`;E.mesa={foto:`fondos/${n}_mesa.webp`}}
const FOTOS={},cargaFotos=()=>{const u=new Set([PLAN.entorno,...PLAN.planos.map(p=>p.entorno)]),l=[];for(const n of u){const E=ENTORNOS[n];if(E&&E.foto)l.push(E.foto,E.mesa.foto)}return Promise.all(l.map(async f=>{const i=new Image();i.src=f;await i.decode();if((PLAN.look||{}).fons){const k=document.createElement('canvas');k.width=i.width;k.height=i.height;const x=k.getContext('2d');x.filter=PLAN.look.fons;x.drawImage(i,0,0);FOTOS[f]=k}else FOTOS[f]=i}))};
/* ---- calles: capas con paralaje. lejos/medio/cerca dibujan en unidades de calle; suelo y=GY ---- */
const tienda=(x,w,h,col,txt,k=0)=>{const y=GY-10-h;fillP(c,rr(x,y,w,h,[10,10,0,0]),col);fillP(c,rr(x+20,y+24,w-40,62,8),'#0A0A0A');let f=38;c.font=`700 ${f}px I`;while(c.measureText(txt).width>w-70&&f>16)c.font=`700 ${--f}px I`;T(txt,x+w/2,y+57,f,C.gold);const n=6,q=(w-20)/n;for(let i=0;i<n;i++)fillP(c,rr(x+10+i*q,y+100,q,58,[0,0,q/2,q/2]),(i+k)%2?'#f5f5f2':'#c9705a');fillP(c,rr(x+26,y+176,w*.52,h-240,6),'#d6e6ee');fillP(c,new Path2D(`M${x+50},${GY-74} L${x+110},${y+176} L${x+150},${y+176} L${x+90},${GY-74} Z`),'rgba(255,255,255,.45)');fillP(c,rr(x+w*.64,y+176,w*.28,h-176,[8,8,0,0]),'#4a4a46');fillP(c,rr(x+w*.67,y+196,w*.22,h-250,5),'#cfe0e6')};
const casa=x=>{const y=GY-10;fillP(c,rr(x+40,y-430,440,430,6),'#efe6d3');const p=new Path2D(`M${x},${y-420} L${x+260},${y-640} L${x+520},${y-420} Z`);fillP(c,p,'#b5674c');fillP(c,rr(x+206,y-220,108,220,[8,8,0,0]),'#35506f');c.fillStyle=C.gold;c.beginPath();c.arc(x+294,y-108,7,0,TAU);c.fill();for(const a of[80,344]){fillP(c,rr(x+a,y-350,96,100,5),'#fbfaf6');fillP(c,rr(x+a+8,y-342,80,84,3),'#d6e6ee');line(c,`M${x+a+48},${y-342} L${x+a+48},${y-258}`,'#fbfaf6',7)}fillP(c,rr(x+140,y-404,240,40,8),'#0A0A0A');T(ROTULO,x+260,y-383,ROTULO.length>12?20:26,C.gold)};
const CALLES={
 ciudad:{},// la de siempre (escena.js)
 comercial:{suelo:'#d9d4ca',lejos(){[[-420,300,520],[-100,260,600],[180,280,480],[480,300,640],[800,260,520],[1080,300,600],[1400,260,520]].forEach((b,i)=>building(b[0],b[1],b[2],'#dad6cc',{c:3,k:i,w:'#e6e2d9'}))},medio(){['PANADERÍA','MODA','FRUTERÍA','LIBROS','ZAPATOS','REGALOS'].forEach((t,i)=>tienda(-420+i*372,344,400,['#cfc3ad','#b9c4bd','#d4c6b4','#c3bfb6','#c8b9a6','#bcc5c9'][i],t,i))},cerca(){lamp(-900);lamp(-420)}},
 playa:{suelo:'#ecd9ae',lejos(){fillP(c,rr(-900,GY-330,3900,330),'#a9d3dd');fillP(c,rr(-900,GY-150,3900,150),'#c3e3e6');for(let i=0;i<9;i++)line(c,`M${-600+i*310},${GY-240+(i%3)*50} q40,-14 80,0 q40,14 80,0`,'#e8f5f5',7);const v=x=>{fillP(c,new Path2D(`M${x},${GY-520} L${x+110},${GY-340} L${x},${GY-340} Z`),'#fbfaf6');fillP(c,new Path2D(`M${x-60},${GY-326} L${x+130},${GY-326} L${x+96},${GY-290} L${x-30},${GY-290} Z`),'#c9604a')};v(60);v(1300)},medio(){const s=(x,a,b)=>{line(c,`M${x},${GY} L${x+16},${GY-330}`,'#a87c4b',13);for(let i=0;i<6;i++){const t=q=>Math.PI*(1+q/6);const p=new Path2D();p.moveTo(x+16,GY-330);p.arc(x+16,GY-300,190,t(i),t(i+1));p.closePath();fillP(c,p,i%2?a:b)}fillP(c,rr(x-190,GY-56,170,16,8),a);line(c,`M${x-170},${GY-46} L${x-170},${GY-4} M${x-44},${GY-46} L${x-44},${GY-4} M${x-24},${GY-52} L${x+14},${GY-116}`,'#a87c4b',9)};s(-200,'#c9604a','#fbfaf6');s(520,'#5f87a5','#fbfaf6');s(1240,'#F4C542','#fbfaf6')},cerca(){}},
 parque:{suelo:'#e0d6c0',lejos(){c.fillStyle='#d3dccb';for(const[a,r]of[[-300,420],[260,520],[900,460],[1500,520]]){c.beginPath();c.ellipse(a,GY,r,r*.62,0,Math.PI,TAU);c.fill()}},medio(){fillP(c,rr(-900,GY-66,3600,70),'#c5d2ba');for(let i=0;i<9;i++)tree(-480+i*270,1.05+(i*7%5)*.09)},cerca(){for(const a of[-1000,-520]){line(c,`M${a+20},${GY-10} L${a+20},${GY-86} M${a+220},${GY-10} L${a+220},${GY-86}`,'#4a4a46',11);for(const y of[96,136,168])fillP(c,rr(a,GY-y,240,20,6),'#a87c4b')}lamp(-300)}}
};
const DESTINOS={edificio:x=>office(x),tienda:x=>tienda(x,520,620,'#d9cdb8',ROTULO,1),casa};
/* bolsa de la compra (alternativa al maletín) */
function bolsa(cx,p,sw){cx.save();cx.translate(p.x,p.y-4);cx.rotate(sw);line(cx,'M-44,76 C-44,-6 44,-6 44,76','#8a6a3f',9);const b=new Path2D('M-88,64 L88,64 L100,290 L-100,290 Z');for(const[a,h,q]of[[-46,64,'#8fab86'],[6,50,'#c9705a'],[48,74,'#d8b06a']])fillP(cx,rr(a-20,64-h*.6,40,h,14),q);OL(cx,b,'#6d5230',5);fillP(cx,b,'#d9b887');fillP(cx,new Path2D('M40,64 L88,64 L100,290 L62,290 Z'),'#c6a472');fillP(cx,rr(-46,140,92,44,8),C.gold);cx.restore()}
/* ---- objetos que se enseñan con la mano. Unidades del cuerpo; (0,0) = centro de la palma; cara 1 = la ve el espectador, 0 = dorso ---- */
const lineas=(cx,x,y,w,n,st,col)=>{for(let i=0;i<n;i++)fillP(cx,rr(x,y+i*st,w*(i%3===2?.6:1),9,4),col)};
const OBJETOS={
 movil(cx,o,cara){const b=rr(-98,-300,196,384,30);OL(cx,b,'#05070a',5);fillP(cx,b,'#1c2126');if(!cara){fillP(cx,rr(-78,-280,62,80,16),'#2d343b');for(const[a,y]of[[-60,-258],[-34,-222]]){cx.fillStyle='#0d1013';cx.beginPath();cx.arc(a,y,13,0,TAU);cx.fill()}return}
  fillP(cx,rr(-87,-288,174,360,20),o.fondo||'#f5f5f2');fillP(cx,rr(-28,-280,56,12,6),'#1c2126');const p=(o.titulo||'').split('|');p.forEach((s,i)=>txt(cx,s,0,-222+i*30,26,'#4b4b48',156));fillP(cx,rr(-78,-150,156,86,14),'#0A0A0A');txt(cx,o.cifra||'',0,-106,46,C.gold,140);lineas(cx,-70,-36,140,3,24,'#d5d5cf')},
 papel(cx,o,cara){const b=rr(-140,-330,280,390,8);OL(cx,b,'#5a5f66',4);fillP(cx,b,cara?'#fff':'#f1f0ea');if(!cara){lineas(cx,-104,-290,208,9,34,'#e3e2db');return}fillP(cx,rr(-116,-306,232,48,8),'#0A0A0A');txt(cx,o.titulo||'FACTURA',0,-281,28,'#F5F5F2',210);lineas(cx,-112,-232,224,3,24,'#d5d5cf');fillP(cx,rr(-116,-150,232,84,10),'#fbeec2');txt(cx,o.cifra||'',0,-107,54,'#0A0A0A',210);lineas(cx,-112,-44,150,2,24,'#d5d5cf')},
 tarjeta(cx,o,cara){cx.save();cx.translate(0,-110);const b=rr(-124,-78,248,156,16);OL(cx,b,'#05070a',4.5);fillP(cx,b,cara?'#1c2126':'#2b3138');if(cara){fillP(cx,rr(-100,-34,44,34,6),C.gold);txt(cx,o.titulo||'TARJETA',-100,-56,20,'#F5F5F2',150,'left');txt(cx,o.cifra||'•••• 2027',-100,44,27,'#F5F5F2',190,'left')}else fillP(cx,rr(-124,-52,248,34,0),'#0d1013');cx.restore()},
 llaves(cx,o,cara,t){cx.save();cx.translate(0,-38);cx.strokeStyle='#8d9499';cx.lineWidth=9;cx.beginPath();cx.arc(0,14,30,0,TAU);cx.stroke();for(const[r,q]of[[.34,'#c98f1a'],[-.2,'#8d9499']]){cx.save();cx.translate(0,40);cx.rotate(r+Math.sin(t*5+r*4)*.07);const k=new Path2D('M-7,40 L7,40 L7,140 L25,140 L25,154 L7,154 L7,118 L21,118 L21,130 L7,130 L7,168 L-7,168 Z');OL(cx,k,'#4a4a46',3);cx.fillStyle=q;cx.beginPath();cx.arc(0,24,26,0,TAU);cx.fill();fillP(cx,k,q);cx.fillStyle='#fbfaf6';cx.beginPath();cx.arc(0,12,8,0,TAU);cx.fill();cx.restore()}cx.restore()},
 regalo(cx,o,cara){cx.save();cx.translate(0,-104);const b=rr(-104,-84,208,176,12);OL(cx,b,'#7a2f24',5);fillP(cx,b,'#c9604a');fillP(cx,rr(-114,-100,228,46,10),'#b5503c');fillP(cx,rr(-20,-100,40,192,0),C.gold);for(const k of[-1,1]){const p=new Path2D(`M0,-100 C${k*20},-160 ${k*96},-168 ${k*84},-118 C${k*76},-94 ${k*30},-96 0,-100 Z`);OL(cx,p,'#8a5c10',4);fillP(cx,p,C.gold)}if(o.titulo){fillP(cx,rr(-88,-22,176,64,10),'#fbfaf6');txt(cx,o.titulo,0,12,30,'#0A0A0A',160)}cx.restore()},
 billete(cx,o,cara){cx.save();cx.translate(0,-96);const b=rr(-150,-76,300,152,8);OL(cx,b,'#4d5f45',4.5);fillP(cx,b,'#c5d6b5');cx.strokeStyle='#8fa57d';cx.lineWidth=5;cx.strokeRect(-134,-60,268,120);cx.fillStyle='#a9bf97';cx.beginPath();cx.ellipse(0,0,56,46,0,0,TAU);cx.fill();txt(cx,o.cifra||'50 €',0,2,46,'#38492f',150);cx.restore()}
};
const txt=(cx,s,x,y,sz,col,max,al='center')=>{cx.font=`700 ${sz}px I`;while(cx.measureText(s).width>max&&sz>9)cx.font=`700 ${--sz}px I`;cx.textAlign=al;cx.textBaseline='middle';cx.fillStyle=col;cx.fillText(s,x,y)};
