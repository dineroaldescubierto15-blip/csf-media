/* Formato horizontal para YouTube (29-12-2026, docs/youtube.md §«Vídeo largo»). Reutiliza el escenario vertical: a la derecha, la escena (recorte cuadrado); a la izquierda, un panel con el capítulo,
   la tarjeta de datos y el índice, que enseña cuánto falta. spec: "personaje": {"llarg": {"capitols": [["Título", índice de escena], …]}} → PLAN.llarg = {capitols:[[título, segundo], …]} */
(()=>{const LL=document.createElement('canvas');LL.width=1920;LL.height=1080;LL.id='l';document.body.appendChild(LL);const K=LL.getContext('2d'),CV=document.getElementById('c');K.imageSmoothingQuality='high';
const VERT={cards,subs};window.rotulos=()=>{};
const kt=(s,x,y,z,col,al='left',max=9999)=>{K.textAlign=al;K.textBaseline='middle';K.font=`700 ${z}px I`;while(K.measureText(s).width>max&&z>16)K.font=`700 ${--z}px I`;K.fillStyle=col;K.fillText(s,x,y);return K.measureText(s).width};
const kr=(x,y,w,h,r,col)=>{K.beginPath();K.roundRect(x,y,w,h,r);K.fillStyle=col;K.fill()};
function parte(s,z,max){K.font=`700 ${z}px I`;const o=[''];for(const w of s.split(' ')){const p=(o[o.length-1]+' '+w).trim();if(K.measureText(p).width>max&&o[o.length-1])o.push(w);else o[o.length-1]=p}return o}
window.drawLL=function(t){
 draw(t);K.drawImage(CV,0,725,1080,1080,840,0,1080,1080);
 K.fillStyle='#0A0A0A';K.fillRect(0,0,840,1080);
 const Q=PLAN.llarg.capitols;let i=0;while(i+1<Q.length&&t>=Q[i+1][1])i++;const a=Q[i][1],b=i+1<Q.length?Q[i+1][1]:PLAN.dur,e=t-a,p=Math.min(1,Math.max(0,e/.45)),q=1-(1-p)**3;
 kt('CAPITAL SIN FILTROS',60,70,24,'#8d8d88');
 K.save();K.globalAlpha=q;K.translate((1-q)*-40,0);const L=parte(Q[i][0],58,720);L.slice(0,2).forEach((l,j)=>kt(l,60,150+j*68,58,'#F5F5F2'));K.restore();
 c.save();c.setTransform(1,0,0,1,0,0);c.fillStyle='#0A0A0A';c.fillRect(0,150,1080,520);VERT.cards(t);c.restore();K.drawImage(CV,80,212,920,380,40,300,760,314);K.fillStyle='#0A0A0A';K.fillRect(60,322,72,24);
 // índice: todas las partes a la vista desde el principio
 const n=Q.length,y0=n>9?672:690,h=Math.min(62,(n>9?350:330)/n);Q.forEach(([s],j)=>{const y=y0+j*h,on=j===i,ya=j<i;if(on)kr(40,y-h/2+3,760,h-6,16,'#232321');K.beginPath();K.arc(82,y,n>9?13:15,0,7);K.fillStyle=on?'#F4C542':ya?'#6d5a22':'#2b2b29';K.fill();kt(ya?'✓':String(j+1),82,y+1,18,on||ya?'#0A0A0A':'#8d8d88','center');kt(s,118,y+1,n>9?24:28,on?'#F5F5F2':ya?'#8d8d88':'#6a6a66','left',650)});
 // barra de progreso del vídeo por capítulos
 Q.forEach(([,s],j)=>{const z=j+1<n?Q[j+1][1]:PLAN.dur,x=1920*s/PLAN.dur,w=1920*(z-s)/PLAN.dur-4;K.fillStyle='rgba(10,10,10,.55)';K.fillRect(x,1070,w,10);K.fillStyle='#F4C542';K.fillRect(x,1070,w*Math.min(1,Math.max(0,(t-s)/(z-s))),10)});
 // subtítulo de una línea sobre la escena
 let S=null;for(let j=0;j<SUB.length;j++){const u=SUB[j][0][0],v=j+1<SUB.length?SUB[j+1][0][0]:1e9;if(t>=u-.02&&t<v)S=SUB[j]}
 if(S&&t<PLAN.finvoz+.5){const s=S.map(w=>w[1]).join(' ');K.font='700 44px I';const w=Math.min(1000,K.measureText(s).width+56);kr(1380-w/2,986,w,72,22,'rgba(10,10,10,.84)');kt(s,1380,1023,44,'#F5F5F2','center',960)}
 if(t>PLAN.finvoz-4)kt('Contenido informativo, no es asesoramiento financiero.',60,1036,22,'#8d8d88');
 return LL.toDataURL('image/jpeg',.94).split(',')[1]}})();
