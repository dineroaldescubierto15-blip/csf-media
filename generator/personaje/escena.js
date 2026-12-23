/* Escena del personaje CSF: habitación, calle, objetos y acciones. Generalizada a partir de la prueba v8 (23-12-2026).
   Dos relojes: t = tiempo real del Reel (voz, boca, parpadeo, subtítulos, tarjetas) y T = tiempo de la coreografía de cada acción.
   El plan (window.PLAN) lo escribe render.py a partir del spec. Ver docs/personaje.md. */
const W=1080,H=1920,S0=.427,GY=1600,PLAN=window.PLAN,DUR=PLAN.dur;
const EV=buildVis(PLAN.palabras),ENV=PLAN.env;
let RT=0,WP=0;// reloj real y fase del paso del fotograma actual
let c=document.getElementById('c').getContext('2d');
const rr=(x,y,w,h,r)=>{const p=new Path2D();p.roundRect(x,y,w,h,r);return p};
const T=(s,x,y,sz,col,al='center')=>{c.font=`700 ${sz}px I`;c.textAlign=al;c.textBaseline='middle';c.fillStyle=col;c.fillText(s,x,y)};
const glow=(col,b,f)=>{c.save();c.shadowColor=col;c.shadowBlur=b;f();c.restore()};
const pop=(t,a,d=.32)=>t<a?0:ease.back(clamp((t-a)/d));
const at=(x,y,s,f,r=0)=>{if(s<=0)return;c.save();c.translate(x,y);c.rotate(r);c.scale(s,s);f();c.restore()};
/* objectes */
function coin(x,y,r,sq=1,rot=0){c.save();c.translate(x,y);c.rotate(rot);c.scale(Math.max(.12,sq),1);const p=new Path2D();p.arc(0,0,r,0,TAU);OL(c,p,'#8a5c10',r*.08);fillP(c,p,C.gold);c.strokeStyle=C.goldD;c.lineWidth=r*.1;c.beginPath();c.arc(0,0,r*.76,0,TAU);c.stroke();c.fillStyle='#ffe9a8';c.beginPath();c.ellipse(-r*.35,-r*.38,r*.22,r*.12,-.7,0,TAU);c.fill();c.font=`700 ${r*1.05}px I`;c.textAlign='center';c.textBaseline='middle';c.fillStyle='#9a6a12';c.fillText('€',0,r*.06);c.restore()}
function wallet(cx,p){cx.save();cx.translate(p.x+18,p.y-26);cx.rotate(-.12);const a=rr(-112,-70,224,150,20);OL(cx,a,'#2d180c',6);fillP(cx,a,'#7a4a26');fillP(cx,rr(-112,-70,224,34,16),'#5b3419');cx.setLineDash([12,9]);line(cx,'M-96,64 L96,64 M-98,-22 L98,-22','#c08a55',4);cx.setLineDash([]);const f=rr(56,-12,72,46,18);OL(cx,f,'#2d180c',5);fillP(cx,f,'#8f5a30');cx.fillStyle=C.gold;cx.beginPath();cx.arc(84,11,10,0,TAU);cx.fill();cx.restore()}
function bill(cx,p,r){cx.save();cx.translate(p.x,p.y-60);cx.rotate(r);const b=rr(-30,-46,60,60,6);OL(cx,b,'#5c6b3a',4);fillP(cx,b,'#c9dba4');cx.restore()}
function brief(cx,p,sw,k=1){cx.save();cx.translate(p.x,p.y-6);cx.rotate(sw);cx.scale(k,k);line(cx,'M-38,34 C-38,-8 38,-8 38,34','#0d0d0d',15);const b=rr(-140,32,280,190,24);OL(cx,b,'#050505',5);fillP(cx,b,'#22211f');fillP(cx,rr(-140,32,280,76,24),'#34322e');fillP(cx,rr(-22,92,44,34,8),C.gold);cx.restore()}
function sheet(cx,p,r,k,nc=9){cx.save();cx.translate(p.x,p.y);cx.rotate(r);cx.scale(k,k);const b=rr(-150,-400,300,400,16);cx.shadowColor='rgba(0,0,0,.18)';cx.shadowBlur=20;OL(cx,b,'#2a2f36',4);cx.shadowBlur=0;fillP(cx,b,'#fff');fillP(cx,rr(-124,-374,180,30,8),'#0A0A0A');fillP(cx,rr(-124,-332,120,22,6),C.gold);for(let i=0;i<5;i++)for(let j=0;j<5;j++)fillP(cx,rr(-124+j*51,-292+i*51,43,43,8),(i*5+j)<nc?C.gold:'#e4e4df');cx.restore()}
function building(x,w,h,col,o={}){const y=GY-14-h;fillP(c,rr(x,y,w,h+8,[10,10,0,0]),col);const cols=o.c||4,m=26,cw=(w-m*(cols+1))/cols,rows=Math.floor((h-(o.b||60))/84);for(let i=0;i<rows;i++)for(let j=0;j<cols;j++)fillP(c,rr(x+m+j*(cw+m),y+34+i*84,cw,50,6),((i*7+j*5+(o.k||0))%5===0)?'#f0cf6b':(o.w||'#dadad4'))}
let ROTULO='OFICINA';function office(x){const w=520,h=800,y=GY-10-h;fillP(c,rr(x,y,w,h,[16,16,0,0]),'#1b1b1a');for(let i=0;i<4;i++)for(let j=0;j<5;j++)fillP(c,rr(x+34+j*94,y+150+i*78,76,52,6),(i*3+j*4)%7<2?C.gold:'#3a3a37');
 fillP(c,rr(x+70,y+36,w-140,80,16),C.gold);{let f=50;c.font=`700 ${f}px I`;while(c.measureText(ROTULO).width>w-170&&f>20)c.font=`700 ${--f}px I`;T(ROTULO,x+w/2,y+78,f,'#0A0A0A')};const dy=GY-10-262;fillP(c,rr(x+60,dy-30,w-120,30,6),'#f5f5f2');fillP(c,rr(x+96,dy,w-192,262,[8,8,0,0]),'#cfe0e6');fillP(c,new Path2D(`M${x+120},${dy+262} L${x+220},${dy} L${x+264},${dy} L${x+164},${dy+262} Z`),'rgba(255,255,255,.4)');line(c,`M${x+w/2},${dy} L${x+w/2},${dy+262}`,'#1b1b1a',9);line(c,`M${x+w/2-22},${dy+110} L${x+w/2-22},${dy+170} M${x+w/2+22},${dy+110} L${x+w/2+22},${dy+170}`,'#1b1b1a',8)}
function tree(x,s=1){c.save();c.translate(x,GY-10);c.scale(s,s);fillP(c,rr(-10,-150,20,150,6),'#8a7a66');for(const[a,b,r]of[[-38,-190,62],[42,-196,58],[0,-262,72]]){c.fillStyle='#a9b8a0';c.beginPath();c.arc(a,b,r,0,TAU);c.fill()}c.fillStyle='#bccab3';c.beginPath();c.arc(-14,-280,44,0,TAU);c.fill();c.restore()}
function lamp(x){line(c,`M${x},${GY-10} L${x},${GY-430} C${x},${GY-474} ${x+66},${GY-474} ${x+70},${GY-446}`,'#4a4a46',10);c.fillStyle=C.gold;c.beginPath();c.arc(x+70,GY-432,18,0,TAU);c.fill()}

function card(y,inn,sc=1){at(540,y+190,sc,()=>{c.save();c.translate(-540,-190);c.save();c.shadowColor='rgba(0,0,0,.22)';c.shadowBlur=40;c.shadowOffsetY=16;fillP(c,rr(80,0,920,380,40),'#0A0A0A');c.restore();for(let i=0;i<3;i++){c.fillStyle=i?'#4b4b48':C.gold;c.beginPath();c.arc(126+i*24,40,7,0,TAU);c.fill()}inn();c.restore()})}
function big(txt,y,sz,s=1){at(540,y,s,()=>glow('rgba(244,197,66,.55)',34,()=>T(txt,0,0,sz,C.gold)))}
/* pot de monedes */
const JX=700,JB=1432,JH=232,JW=226;const DROPS=[[12.55,0]];for(let i=0;i<16;i++)DROPS.push([14.78+i*.07,i%5-2]);
const PILE=[];{const perRow=5;for(let i=0;i<34;i++){const r=Math.floor(i/perRow);PILE.push([-76+(i%perRow)*38+(r%2)*10-3,-24-r*25,((i*37)%7-3)*.12])}}
let LM=null;function lieMap(){if(LM)return LM;// cada moneda rellisca al lloc lliure més proper, sense creuar-se
 const L=LYING.slice(0,34).map((p,r)=>({x:p[0],y:p[1],r})),m=PILE.slice(0,34).map((_,i)=>L[i]);const d=(i,q)=>(PILE[i][0]-q.x)**2+(PILE[i][1]-q.y)**2;for(let k=0,ch=1;k<60&&ch;k++){ch=0;for(let i=0;i<34;i++)for(let j=i+1;j<34;j++)if(d(i,m[j])+d(j,m[i])<d(i,m[i])+d(j,m[j])-1e-6){[m[i],m[j]]=[m[j],m[i]];ch=1}}return LM=m}
function jarAt(x,y,rot,n,front){c.save();c.translate(x,y);c.rotate(rot);c.translate(0,JH/2);
 const g=new Path2D(`M${-JW/2+18},${-JH} L${JW/2-18},${-JH} C${JW/2+4},${-JH+18} ${JW/2+8},${-JH+40} ${JW/2+8},${-JH+66} L${JW/2+8},-30 C${JW/2+8},-8 ${JW/2-8},0 ${JW/2-26},0 L${-JW/2+26},0 C${-JW/2+8},0 ${-JW/2-8},-8 ${-JW/2-8},-30 L${-JW/2-8},${-JH+66} C${-JW/2-8},${-JH+40} ${-JW/2-4},${-JH+18} ${-JW/2+18},${-JH} Z`);
 fillP(c,g,'rgba(255,255,255,.6)');c.save();c.clip(g);const kk=mj((rot-.2)/1.35),mp=lieMap();for(let i=0;i<34;i++)if(n>=34||mp[i].r<n)coin(mix(PILE[i][0],mp[i].x,kk),mix(PILE[i][1],mp[i].y,kk),25,.96,PILE[i][2]);c.restore();
 c.strokeStyle='#6f8791';c.lineWidth=7;c.stroke(g);const lid=rr(-JW/2+8,-JH-8,JW-16,18,9);OL(c,lid,'#6f8791',3);fillP(c,lid,'rgba(235,243,246,.9)');line(c,`M${-JW/2+16},${-JH+80} L${-JW/2+16},-60`,'rgba(255,255,255,.95)',11);
 const lab=rr(-72,-134,144,66,12);fillP(c,lab,'#0A0A0A');T('AHORRO',0,-100,28,C.gold);c.restore()}
function jar(t,dy,n0=6){c.save();c.translate(JX,JB+dy);const last=DROPS.filter(d=>t>d[0]+.27).pop(),w=last?Math.exp(-(t-last[0]-.27)*9)*Math.sin((t-last[0]-.27)*40)*.022:0;c.rotate(w);
 const g=new Path2D(`M${-JW/2+18},${-JH} L${JW/2-18},${-JH} C${JW/2+4},${-JH+18} ${JW/2+8},${-JH+40} ${JW/2+8},${-JH+66} L${JW/2+8},-30 C${JW/2+8},-8 ${JW/2-8},0 ${JW/2-26},0 L${-JW/2+26},0 C${-JW/2+8},0 ${-JW/2-8},-8 ${-JW/2-8},-30 L${-JW/2-8},${-JH+66} C${-JW/2-8},${-JH+40} ${-JW/2-4},${-JH+18} ${-JW/2+18},${-JH} Z`);
 fillP(c,g,'rgba(255,255,255,.55)');const n=n0+(PLS[PI].si===9||PLS[PI].si===11?DROPS.filter(d=>d[0]>SH[PLS[PI].si][0]&&t>d[0]+.27).length:0);c.save();c.clip(g);for(let i=0;i<Math.min(n,PILE.length);i++)coin(PILE[i][0],PILE[i][1],25,.96,PILE[i][2]);
 DROPS.forEach(([a,k],i)=>{const q=(t-a)/.27;if(q>0&&q<1)coin(k*13,mix(-JH-36,-60,q*q),25,Math.abs(Math.cos(q*7+i)),0)});c.restore();
 c.strokeStyle='#6f8791';c.lineWidth=7;c.stroke(g);const lid=rr(-JW/2+8,-JH-8,JW-16,18,9);OL(c,lid,'#6f8791',3);fillP(c,lid,'rgba(235,243,246,.9)');line(c,`M${-JW/2+16},${-JH+80} L${-JW/2+16},-60`,'rgba(255,255,255,.95)',11);
 const lab=rr(-72,-134,144,66,12);fillP(c,lab,'#0A0A0A');T('AHORRO',0,-100,28,C.gold);c.restore();
 // monedes en caiguda per sobre del pot
 DROPS.forEach(([a,k],i)=>{const q=(t-a)/.27;if(q>-0.01&&q<.32)coin(JX+k*13,JB+dy+mix(-JH-36,-60,q*q),25,Math.abs(Math.cos(q*7+i)))})}
function table(dy){if(MESA&&MESA.foto){c.drawImage(FOTOS[MESA.foto],-400,dy-400+(MESA.dy||0),1800,2500);return}const[M1,M2]=MESA||ENT0;const y=JB+dy;c.save();c.shadowColor='rgba(0,0,0,.15)';c.shadowBlur=30;c.shadowOffsetY=10;fillP(c,rr(110,y-6,860,40,14),M1);c.restore();fillP(c,rr(110,y+18,860,18,[0,0,14,14]),M2);fillP(c,rr(168,y+34,44,700,[0,0,8,8]),M2);fillP(c,rr(868,y+34,44,700,[0,0,8,8]),M2)}
/* subtítulos palabra a palabra */
const SUB=PLAN.subs;
function subs(t){let L=null;for(let i=0;i<SUB.length;i++){const a=SUB[i][0][0],b=i+1<SUB.length?SUB[i+1][0][0]:1e9;if(t>=a-.02&&t<b)L=SUB[i]}if(!L&&t<0)L=SUB[0];if(!L)return;let fs=62;const g=20,ms=()=>{c.font=`700 ${fs}px I`;return L.map(w=>c.measureText(w[1]).width)};let ws=ms(),tot=ws.reduce((a,b)=>a+b,0)+g*(L.length-1);while(tot>940&&fs>34){fs-=2;ws=ms();tot=ws.reduce((a,b)=>a+b,0)+g*(L.length-1)}
 let x=540-tot/2;const cur=L.filter(w=>t>=w[0]).length-1;L.forEach((w,i)=>{if(i===cur){fillP(c,rr(x-15,646,ws[i]+30,82,18),'#0A0A0A');T(w[1],x,689,fs,C.gold,'left')}else T(w[1],x,689,fs,i<cur?'#0A0A0A':'#8b8b86','left');x+=ws[i]+g})}

/* ---- moviment del personatge (v2) ---- */

/* ---- v4: llenguatge de moviment ----
   corba única (mínim impuls), unitat 0,4 s, transició única = tall net + empenta lenta de càmera, un sol moment fort (0 s) */
const mj=p=>{p=clamp(p);return p*p*p*(10-15*p+6*p*p)};
function path(t,ks){let p=ks[0][1];for(let i=1;i<ks.length;i++){const[a,q,d=.45,arc=.14,ant=.035]=ks[i];if(t<a)break;if(d<.02){p=q;if(i+1<ks.length&&t>=ks[i+1][0])continue;return p}const u=(t-a)/d,dx=q.x-p.x,dy=q.y-p.y;let f=mj(u)-ant*Math.sin(Math.PI*clamp(u/.3))*(u<.3?1:0);if(u>1)f+=.035*Math.exp(-5.5*(u-1)*d*2)*Math.sin((u-1)*d*13);const b=arc*Math.sin(Math.PI*mj(u));const n=V(p.x+dx*f-dy*b,p.y+dy*f+dx*b);if(i+1<ks.length&&t>=ks[i+1][0]){p=q;continue}return n}return p}
function trk(t,ks){let v=ks[0][1];for(let i=1;i<ks.length;i++){const[a,q,d=.35]=ks[i];if(t<a)break;v=mix(v,q,mj((t-a)/d))}return v}
const nz=(t,s)=>Math.sin(t*1.13+s)*.5+Math.sin(t*2.07+s*2.3)*.3+Math.sin(t*3.31+s*.7)*.2;

const SX=392,SS=.555,SY=748-HEADTOP*SS,loc=(x,y)=>V((x-SX)/SS,(y-SY)/SS);
// [inici, zoom, x de la persona a pantalla o focus, tipus]
const SH=[[0,1.0,392,'cuina'],[1.2,1.95,520,'cuina'],[2.08,1.12,470,'cuina'],[3.36,1,0,'carrer'],[5.62,1.1,430,'oficina'],[7.28,3.1,0,'full'],[8.28,1.0,392,'cuina'],[9.9,1.55,480,'cuina'],[11.2,1.18,440,'cuina'],[12.28,2.45,0,'detall'],[13.15,1.4,450,'cuina'],[14.5,2.42,0,'detall'],[15.95,1.9,540,'sala'],[17.0,.8,540,'sala'],[18.68,1.12,440,'pot'],[20.35,1.6,470,'pot'],[99]];
const ACC=['abocar_pot','sorpresa_pot','abrir_brazos','caminar','sacar_hoja','detalle_hoja','senalar_tarjeta','dedo_arriba','sacar_moneda','soltar_moneda','cartera','soltar_monedas','cara','celebrar','abrazar_pot','final_pot'];
// las acciones de acciones.js ocupan tramos propios a partir de t=100
SH.pop();Object.entries(ACCIONES).forEach(([n,d],i)=>{ACC.push(n);SH.push([100+i*20,d.z||1.3,d.x||470,'libre',d])});SH.push([100+Object.keys(ACCIONES).length*20]);
const shotAt=t=>{let i=0;while(t>=SH[i+1][0])i++;return i};
BL=PLAN.parpadeos;
const CYC=1.1,W0=.45,phU=u=>.02+(u+W0)/CYC,phAt=()=>WP;const scrollU=u=>(advance(phU(u))-advance(.02))*S0;
const TK=t=>10.1+4.6-Math.abs((((t*.82)%9.2)+9.2)%9.2-4.6),SL=V(-222,-1457),SR=V(222,-1457),RL=V(-246,-962),RR=V(246,-962),cut=.001;
const RK=[[0,V(196,-1030)],[1.2,V(190,-1036),cut],[2.08,V(300,-1180),cut],[2.1,V(432,-1255),.4,.1],[3.36,RR,cut],[5.62,V(120,-1010),cut],[5.78,V(372,-1330),.72,.1],[8.28,RR,cut],[9.9,V(262,-1420),cut],[9.92,V(318,-1560),.36,.08],[11.2,V(236,-1130),cut],[11.22,V(100,-1300),.3,.1],[11.52,V(88,-1248),.18,0,0],[11.72,V(527,-1400),.66,0],[12.86,V(112,-1312),.4,0],[13.86,V(88,-1248),.2,0,0],[14.12,V(527,-1400),.56,0],[15.95,RR,cut],[17.0,V(268,-1000),cut],[17.02,V(350,-1900),.3,.2],[17.94,V(405,-1275),.62,-.1],[18.68,V(268,-1110),cut]];
const LK=[[0,V(-186,-1268)],[1.2,V(-186,-1262),cut],[2.08,V(-300,-1180),cut],[2.1,V(-426,-1255),.4,-.1],[3.36,RL,cut],[5.62,V(-150,-1262),cut],[6.5,V(-236,-1080),.6,-.08],[8.28,V(-300,-1480),cut],[8.3,V(-340,-1730),.42,-.12],[9.9,RL,cut],[11.2,V(-157,-1136),cut],[15.95,RL,cut],[17.0,V(-268,-1000),cut],[17.02,V(-350,-1900),.3,-.2],[17.98,V(-405,-1265),.62,.1],[18.68,V(-122,-1128),cut]];
const HR=[[0,'hold'],[2.08,'soft',cut],[2.14,'open',.3],[3.36,'relax',cut],[5.62,'hold',cut],[8.28,'relax',cut],[9.9,'soft',cut],[9.98,'point',.22],[11.2,'relax',cut],[11.24,'soft',.2],[11.56,'pinch',.2],[12.55,'soft',.16],[12.9,'relax',.3],[13.7,'soft',.25],[14.0,'pinch',.2],[15.95,'relax',cut],[17.0,'fist',cut],[17.9,'soft',.3],[18.15,'open',.3],[18.68,'hold',cut]];
const HL=[[0,'hold'],[2.08,'soft',cut],[2.14,'open',.3],[3.36,'grip',cut],[8.28,'soft',cut],[8.34,'point',.25],[9.9,'relax',cut],[11.2,'hold',cut],[15.95,'relax',cut],[17.0,'fist',cut],[17.95,'soft',.3],[18.2,'open',.3],[18.68,'hold',cut]];
/* habitació fixa de la sèrie, en coordenades d'escenari */
const ROOMS={},BG={};let MESA=null;const entOf=p=>p.entorno||PLAN.entorno||'habitacion',ENT0=['#c69a66','#a87c4b'];
function room(n,letrero){const id=n+'|'+(letrero||'');if(ROOMS[id])return ROOMS[id];const k=mk(3600,5000),x=k.getContext('2d');x.scale(2,2);x.translate(400,400);const f=(p,q)=>fillP(x,p,q),R=(a,b,w,h,r=0)=>rr(a,b,w,h,r);ROOMS[id]=k;
 if(ENTORNOS[n]){const E=ENTORNOS[n];if(E.foto){x.drawImage(FOTOS[E.foto],-400,-400,1800,2500);return k}E.dibuja(f,R,x,(d,q,w)=>line(x,d,q,w),(s,a,b,z,q)=>txt(x,s,a,b,z,q,900),{letrero:letrero||E.letrero||''});return k}
 f(R(-400,-1300,1800,3400),'#e6e4dc');f(R(-400,1640,1800,30),'#f1efe8');f(R(-400,1668,1800,500),'#cdb492');for(let i=0;i<9;i++)f(R(-400,1700+i*46,1800,3),'#bfa580');
 // finestra
 f(R(612,770,392,440,10),'#fbfaf6');f(R(630,788,356,404,4),'#d6e6ee');x.save();x.beginPath();x.rect(630,788,356,404);x.clip();x.fillStyle='#f7ecc9';x.beginPath();x.arc(900,860,44,0,TAU);x.fill();[[630,70,230],[706,60,300],[770,84,190],[860,60,270],[926,70,210]].forEach(([a,w,h],i)=>{f(R(a,1192-h,w,h),i%2?'#b9c8cf':'#c6d3d9');for(let m=0;m<h/36-1;m++)for(let n=0;n<3;n++)f(R(a+10+n*(w-14)/3,1206-h+m*36,10,16),'#dfe8ec')});x.restore();f(R(802,788,12,404),'#fbfaf6');f(R(630,980,356,10),'#fbfaf6');f(R(596,1206,424,20,6),'#fbfaf6');
 f(new Path2D('M596,752 L668,752 C662,900 650,1060 628,1240 L586,1240 Z'),'#d9cfbb');f(new Path2D('M1020,752 L950,752 C956,900 968,1060 990,1240 L1032,1240 Z'),'#d9cfbb');f(R(570,742,480,14,7),'#8c7a5e');
 // prestatge
 f(R(-60,1010,300,18,4),'#b58d5c');f(R(-60,1024,300,6),'#94713f');[[-40,96,30,'#35506f'],[-8,112,26,'#C9a03a'],[20,88,34,'#7d5a4a'],[56,104,24,'#8aa08a']].forEach(([a,h,w,q])=>f(R(a,1010-h,w,h,3),q));f(R(120,966,74,44,6),'#f7f5ee');[[-26,-60,.4],[0,-78,0],[26,-60,-.4],[-14,-40,.9],[16,-40,-.9]].forEach(([a,b,q])=>{x.save();x.translate(157+a,966+b*.6);x.rotate(-q);x.fillStyle='#7f9c78';x.beginPath();x.ellipse(0,0,13,36,0,0,TAU);x.fill();x.restore()});
 // quadre amb gràfic
 f(R(20,790,170,130,6),'#2b2a27');f(R(30,800,150,110,3),'#fbfaf6');x.strokeStyle=C.gold;x.lineWidth=7;x.lineJoin='round';x.stroke(new Path2D('M46,886 L80,860 L108,870 L160,820'));
 return k}
const LYING=[];for(let a=0;a<8;a++)for(let b=0;b<6;b++)LYING.push([88-b*34-(a%2)*8,-196+a*25]);LYING.sort((p,q)=>(q[0]*.86-q[1]*.5)-(p[0]*.86-p[1]*.5));const HEAP=[];for(let r=0;r<6;r++)for(let i=0;i<12-r*2;i++)HEAP.push([(i-(11-r*2)/2)*31+((r*7+i*3)%5-2)*2,-22-r*21,((i*31+r*17)%7-3)*.13]);
HEAP.sort((a,b)=>(-a[1]*1.5+Math.abs(a[0]))-(-b[1]*1.5+Math.abs(b[0])));
function heap(n){HEAP.slice(0,Math.min(n,HEAP.length)).sort((a,b)=>b[1]-a[1]||a[0]-b[0]).forEach(h=>coin(720+h[0],JB+h[1],25,.96,h[2]))}
const FALL=.42,SP0=-.78,STR=[];for(let i=0;i<48;i++)STR.push(SP0+i*.056);const landed=t=>STR.filter(a=>t>=a+FALL).length;
function stream(t,o){STR.forEach((a,i)=>{const u=(t-a)/FALL;if(u<0||u>1)return;const h=HEAP[Math.min(HEAP.length-1,i)],x1=720+h[0]*.8,y1=JB+h[1];coin(mix(o.x,x1,u),mix(o.y,y1,u*u*.82+u*.18),25,Math.abs(Math.cos(u*6+i)),u*2)})}
/* tarjeta superior: la información que acompaña a la voz */
const fit=(txt,sz,max)=>{c.font=`700 ${sz}px I`;while(c.measureText(txt).width>max&&sz>18)c.font=`700 ${--sz}px I`;return sz};
const TARJ={
 // {tipo:'cifra', titulo, cifra, sub, en}
 cifra(k,t,u){const p=pop(t,(k.en??k.t)-.02,.34),y=k.sub?186:206;T(k.titulo||'',540,k.sub?74:84,fit(k.titulo||'',36,800),'#F5F5F2');const z=fit(k.cifra,k.sub?150:170,840),b=1+.05*Math.exp(-((t-(k.en??k.t)-.45)**2)*30);big(k.cifra,y,z,(k.en!=null&&k.en>k.t+.05?p:u<0?1:mix(.94,1,mj((u+.02)/.2)))*b);if(k.sub)at(540,312,pop(t,(k.subEn??(k.en??k.t)+.5)),()=>{const f=fit(k.sub,38,760);const w=c.measureText(k.sub).width+56;fillP(c,rr(-w/2,-34,w,68,18),C.gold);T(k.sub,0,2,f,'#0A0A0A')})},
 // {tipo:'dias', titulo, dias:'LMXJV', en}
 dias(k,t,u){T(k.titulo||'',540,92,fit(k.titulo||'',40,800),'#F5F5F2');const D=(k.dias||'LMXJV').split(''),st=Math.min(150,840/D.length),z=st*.83;D.forEach((l,i)=>{const e=(k.en??k.t+.3)+i*.16,on=t>e;at(540+(i-(D.length-1)/2)*st,226,on?1+.14*Math.exp(-(t-e)*7):1,()=>{fillP(c,rr(-z/2,-z/2,z,z,z*.19),on?C.gold:'#2b2b29');T(l,0,3,z*.48,on?'#0A0A0A':'#77776f')})})},
 // {tipo:'regalo', titulo:'PLANTILLA GRATIS', palabra:'LUNES'}
 regalo(k,t,u){at(540,150,mix(.9,1,pop(t,k.en??k.t+.1)),()=>T(k.titulo||'PLANTILLA GRATIS',0,0,fit(k.titulo||'PLANTILLA GRATIS',76,820),C.gold));at(540,266,pop(t,k.palabraEn??(k.en??k.t)+.5),()=>{const s=`Comenta «${k.palabra}»`,f=fit(s,42,760),w=c.measureText(s).width+80;fillP(c,rr(-w/2,-42,w,84,42),'#F5F5F2');T(s,0,3,f,'#0A0A0A')})},
 // {tipo:'calendario', anio, mes, marcar:'laborables'|'todos'|[días], resaltar:[[día, segundo], …]}
 calendario(k,t,u){const N=new Date(k.anio,k.mes,0).getDate(),f0=(new Date(k.anio,k.mes-1,1).getDay()+6)%7,rows=Math.ceil((N+f0)/7),x0=150,cw=112,ch=rows>5?42:52,y0=104,M=['ENERO','FEBRERO','MARZO','ABRIL','MAYO','JUNIO','JULIO','AGOSTO','SEPTIEMBRE','OCTUBRE','NOVIEMBRE','DICIEMBRE'];'LMXJVSD'.split('').forEach((l,i)=>T(l,x0+i*cw+52,84,26,i<5?'#F5F5F2':'#5c5c58'));T(M[k.mes-1]+' '+k.anio,952,40,26,'#8d8d88','right');
  let act=null;(k.resaltar||[]).forEach(r=>{if(t>=r[1]-.05)act=r[0]});for(let pass=0;pass<2;pass++)for(let d=1;d<=N;d++){const w=(d-1+f0)%7,r=Math.floor((d-1+f0)/7),hi=d===act;if((pass===1)!==hi)continue;const sel=k.marcar==='todos'||(k.marcar==='laborables'&&w<5)||(Array.isArray(k.marcar)&&k.marcar.includes(d)),on=sel&&t>(k.en??k.t+.4)+w*.13+r*.03,s=hi?1.22+.05*Math.sin(t*9):1;
   at(x0+w*cw+52,y0+r*(ch+3)+26,s,()=>{const hh=ch-6;if(hi)glow('rgba(244,197,66,.9)',26,()=>fillP(c,rr(-48,-hh/2,96,hh,10),C.gold));else fillP(c,rr(-48,-hh/2,96,hh,10),on?(act?'#6d5a22':C.gold):'#232321');T(String(d),0,2,25,hi||on?'#0A0A0A':'#6a6a66')})}},
 // {tipo:'lista', titulo, lineas:[['Texto','12 €',segundo], …]}
 lista(k,t,u){T(k.titulo||'',540,72,fit(k.titulo||'',34,800),'#F5F5F2');const L=k.lineas,st=Math.min(74,250/L.length);L.forEach(([a,b,e],i)=>{const q=mj((t-(e??k.t-.3+i*.45))/.3),y=136+i*st;if(q<=0)return;c.save();c.globalAlpha=q;c.translate((1-q)*-30,0);T(a,150,y,fit(a,Math.min(38,st*.55),b?480:780),'#F5F5F2','left');if(b)T(b,930,y,Math.min(46,st*.66),C.gold,'right');c.restore()})},
 // {tipo:'compara', titulo, a:['Alquiler','714 €'], b:['Hipoteca','903 €'], bEn}
 compara(k,t,u){T(k.titulo||'',540,72,fit(k.titulo||'',34,800),'#F5F5F2');[[k.a,318,k.en??k.t+.1],[k.b,762,k.bEn??(k.en??k.t)+.8]].forEach(([v,x,e],i)=>at(x,220,pop(t,e),()=>{fillP(c,rr(-196,-100,392,220,26),i?'#2b2b29':'#1d1d1b');T(v[0],0,-46,fit(v[0],34,370),'#d9d9d4');T(v[1],0,42,fit(v[1],84,370),C.gold)}))}
};
Object.assign(TARJ,TARJETAS);// las de tarjetas.js
const CARDS=PLAN.tarjetas;
function cards(t){let i=0;while(i+1<CARDS.length&&t>=CARDS[i+1].t)i++;const k=CARDS[i],u=t-k.t,b=1-.03*(i&&u>=0?Math.exp(-u*9):0),one=(K,tt)=>TARJ[K.tipo](K,tt,tt-K.t);
 card(212,()=>{if(LOOP&&t>DUR-1.1){const q=mj((t-DUR+1.05)/.6);c.save();if(q<.5){c.globalAlpha=1-q*2;one(k,t)}else{c.globalAlpha=q*2-1;one({...CARDS[0],en:-9,subEn:CARDS[0].sub&&CARDS[0].subEn>0?CARDS[0].subEn:undefined},t-DUR)}c.restore()}else one(k,t)},b)}
const hold=(t,a,b,x)=>clamp((t-a)/.12)*clamp((b-t)/.12)*x;
// expresiones que se pueden pedir en cada plano
const EXPR={sorpresa:{brow:1.6,wide:.95,browT:.2,browA:0,a:0},duda:{brow:.35,browT:.7,browA:1,wide:0,a:.5},complice:{brow:.2,browT:-.5,browA:.9,wide:0,a:.9},alegria:{brow:.9,browT:0,browA:0,wide:.25,a:.2},serio:{brow:-.1,browT:-.5,browA:0,wide:0,a:0},preocupado:{brow:.6,browT:1,browA:0,wide:.25,a:0},neutra:{brow:.1,browT:0,browA:0,wide:0,a:0}};
const TALKG={2:.35,4:.15,6:0,7:.15,12:.0};// cuánto gesticula con la captura de movimiento al alargar la acción
const speak=t=>{let v=0;for(let k=-8;k<=8;k++)v=Math.max(v,ENV[Math.round((t+k*.03)*60)]||0);return v},quiet=t=>1-mj((speak(t)-.1)/.12);
function pose(t,si){const[ts,z0,fx,kind,AD]=SH[si],te=SH[si+1][0],u=t-ts,walkS=kind==='carrer',ws=walkS?1:0;
 const kt=(n,d,ks)=>AD?trk(t-ts,AD[n]||[[0,d]]):trk(t,ks);const ph=phAt(t),w=walk(ph),still=1-ws,tk=TK(RT),cl=v=>clamp(v,ts,te-.001);
 const turn=walkS?.8+.07*Math.cos(ph*TAU):trk(t,[[0,.1],[2.08,0,cut],[5.62,.12,cut],[8.28,0,cut],[11.75,.2,.5],[12.9,.05,.4],[14.3,.2,.5],[15.95,0,cut]]);
 const gest=AD?(AD.gesto??.3):trk(t,[[0,0],[2.2,.55,.3],[3.36,0,cut],[8.6,.4,.4],[9.9,.25,cut],[11.2,0,cut],[18.3,.45,.3],[18.68,0,cut]])+(TALKG[si]||0)*mj((RT-PLS[PI].a-1)/.6);
 const G=(k,q)=>{const g=talkAt(tk,k),n=talkAt(10.1,k);return V((g[2]-n[2]*.35)*q*430,-Math.max(0,.93-g[3])*q*430)};
 const Rf=v=>AD?path(cl(v)-ts,AD.R):path(cl(v),RK),Lf=v=>AD?path(cl(v)-ts,AD.L):path(cl(v),LK),lagW=(f,S,v)=>{const a=f(v),b=f(v-.07),d=Math.hypot(a.x-S.x,a.y-S.y)||1;return clamp(-((a.x-S.x)*(a.y-b.y)-(a.y-S.y)*(a.x-b.x))/.07/d*.00019,-.55,.55)};
 let R=Rf(t),L=Lf(t);const free=AD?.8:trk(t,[[0,0],[2.08,1,cut],[5.62,.3,cut],[8.28,1,cut],[11.2,.4,cut],[15.95,1,cut],[18.68,0,cut]]),g1=G('R',gest),g2=G('L',gest*(kind==='cuina'&&t>8&&t<11?0:1));
 R=V(R.x+g1.x+nz(RT*1.3,1)*7*free,R.y+g1.y+nz(RT*1.5,4)*9*free);L=V(L.x+g2.x+nz(RT*1.2,7)*7*free,L.y+g2.y+nz(RT*1.4,9)*9*free);
 if(AD&&AD.teclea&&t-ts<.98){R.y+=Math.sin(RT*31)*7;L.y+=Math.sin(RT*27+1)*7}if(t>14.78&&t<15.95)R.y+=Math.sin(t*24)*9*Math.min(1,(t-14.78)*6,(15.95-t)*6);
 const tapR=(on,d)=>{if(!on)return 0;const q=RT-PLS[PI].a-d;return q>0?Math.max(0,Math.sin(q*8.5))*Math.min(1,q*4)*clamp(mouthAt(EV,RT).h/6,.25,1):0};L.y-=tapR(si===6,.47)*24;R.y-=tapR(si===7,.4)*26;
 const m={...mouthAt(EV,RT)},talk=clamp(m.h/30),accent=Math.pow(talk,1.5);
 // pot a les mans: pes, sacsejada i bolcada
 const heldA=t<2.08,heldB=kind==='pot',shake=heldA?Math.sin(RT*21)*5*clamp((1.9-RT)*3):0;
 const jr=heldA?trk(t,[[0,1.86],[.1,2.12,.5],[1.5,2.3,.5]])+Math.sin(RT*21)*.03:trk(t,[[0,.02]])+nz(RT,3)*.015,jc=heldA?V(462,1176+shake):V(470,1202-mj((t-18.68)/.5)*14+Math.sin(RT*2)*3-0);
 if(heldA){R.y+=shake/SS;L.y+=shake/SS}if(heldB){const d=(jc.y-1202)/SS;R.y+=d;L.y+=d}
 const cr=t>=17&&t<18.5?(t<17.1?58*(1-mj((t-16.98)/.1)):t>17.62?50*mj((t-17.62)/.12)*(1-mj((t-17.76)/.42)):0):0,ju=t>17.08&&t<17.64?((t-17.08)/.56):0,jump=4*110*ju*(1-ju),jv=ju?(1-2*ju):0;
 const reach=(R.x-300)/400*clamp((R.x-300)/80);
 const yaw=kt('yaw',0,[[0,.24],[1.2,.2,cut],[1.42,-.02,.26],[2.08,0,cut],[2.62,.14,.4],[3.36,.4,cut],[5.62,-.04,cut],[5.95,.3,.34],[6.75,0,.34],[8.28,-.24,cut],[9.05,0,.34],[9.9,.0,cut],[10.5,.1,.4],[11.2,-.1,cut],[11.3,-.26,.24],[11.7,.36,.4],[12.75,.3,cut],[13.2,.02,.4],[13.72,-.26,.3],[14.26,.38,.36],[15.95,-.1,cut],[16.35,.02,.4],[18.68,.12,cut],[19.3,0,.4],[20.35,.06,cut],[20.95,-.06,.5]]);
 const pit=kt('pit',0,[[0,.2],[1.2,.2,cut],[1.4,-.05,.26],[2.08,0,cut],[3.36,0,cut],[5.62,.22,cut],[5.95,0,.4],[8.28,-.1,cut],[9.05,0,.34],[11.2,.1,cut],[11.3,.24,.24],[11.7,.12,.4],[13.2,0,.4],[13.72,.24,.3],[14.26,.12,.36],[15.95,.05,cut],[16.6,-.06,.4],[17,.1,cut],[17.05,-.14,.2],[17.8,.04,.3],[18.68,.18,cut],[19.3,0,.4]]);
 const lx=kt('lx',0,[[0,.8],[1.36,0,.1],[2.08,0,cut],[2.58,.7,.1],[3.0,0,.12],[3.36,.35,cut],[5.62,0,cut],[5.86,.8,.1],[6.66,0,.12],[8.28,-.8,cut],[8.94,0,.12],[9.9,0,cut],[11.2,-.7,cut],[11.58,.9,.1],[13.1,0,.12],[13.62,-.7,.1],[14.14,.9,.1],[15.95,-.5,cut],[16.26,0,.12],[18.68,.5,cut],[19.2,0,.12]]);
 const ly=kt('ly',0,[[0,1.1],[1.36,0,.1],[2.58,.8,.1],[3.0,0,.12],[5.62,1.2,cut],[5.86,.2,.1],[6.66,0,.12],[8.28,-.9,cut],[8.94,0,.12],[11.2,1.1,cut],[11.58,.7,.1],[13.1,0,.12],[13.62,1.2,.1],[14.14,.7,.1],[15.95,.2,cut],[16.26,0,.12],[17.02,-.9,.1],[17.5,0,.12],[18.68,1.1,cut],[19.2,0,.12]]);
 const sm=quiet(RT)*clamp(kt('sm',0,[[0,0],[13.0,0],[15.96,1,cut],[16.36,0,.12],[18.34,1,.12],[18.68,1,cut],[18.72,0,.1],[20.6,1,.2]]));
 m.a=kt('a',0,[[0,0],[2.12,.5,.2],[3.3,0,cut],[7.0,0],[9.95,.8,.3],[11.15,0,cut],[12.95,1,.25],[13.6,.2,.3],[15.9,0,cut],[19.9,.5,.3]]);
 const brow=kt('brow',.2,[[0,.2],[1.38,1.75,.16],[1.95,1.2,.2],[2.08,.9,cut],[3.36,.1,cut],[5.62,0,cut],[6.44,1.1,.16],[7.1,.3,.4],[8.28,.6,cut],[9.9,.2,cut],[11.2,.1,cut],[12.4,.8,.16],[13.2,.3,.4],[15.95,.5,cut],[16.7,1.5,.3],[17.6,1,.3],[18.68,.2,cut],[19.72,1.4,.16],[20.6,.5,.4]])+accent*.22;
 const browT=kt('browT',0,[[0,-.4],[1.36,.2,.2],[2.12,.9,.25],[3.36,0,cut],[9.9,-.7,cut],[11.2,-.3,cut],[13.0,0,.3],[13.75,-.4,.2],[14.6,0,.3]]),browA=kt('browA',0,[[0,0],[8.9,1,.25],[9.9,.9,cut],[11.2,0,cut],[12.95,.7,.25],[13.6,0,.3],[21.0,.4,.3]]);
 const wide=kt('wide',0,[[0,0],[1.38,1,.12],[2.08,0,cut],[6.44,.4,.14],[7,0,.3],[16.7,.9,.25],[17.7,.2,.3],[18.68,0,cut],[19.72,.7,.14],[20.35,.2,cut]]);
 const X=PLS[PI].expr?EXPR[PLS[PI].expr]:null,xw=X?mj((RT-PLS[PI].a-(PLS[PI].exprEn||0))/.22):0,xm=(v,k)=>X&&k in X?mix(v,X[k],xw):v;m.a=xm(m.a,'a');
 const mo=k=>talkAt(tk,k),mw=still*.75,mf=(f,x)=>({x:mix(x,f.x,ws),y:f.y*ws,r:f.r*ws,b:(f.b||0)*ws});
 // pes: el maluc es desplaça a una cama i l'altra afluixa
 const hxAt=v=>still*(nz(v*.8,2)*13+Math.sin(v*1.05+.6)*17+talkAt(TK(v),'hx')*60),shX=hxAt(RT),vel=(hxAt(RT)-hxAt(RT-.12))/.12;
 const P={x:SX,y:SY,s:SS,turn,hx:shX+reach*14*still,cloth:clamp(-vel*.16,-14,14)+(walkS?Math.sin(ph*2*TAU)*7:0)-reach*8,lift:(AD&&AD.hombros?-trk(t-ts,AD.hombros)*10:0)-jv*16*(ju?1:0)+(t>17.64&&t<17.95?Math.sin((t-17.64)*20)*7*Math.exp(-(t-17.64)*7):0),
  lean:mix(nz(RT*.7,5)*.01+mo('lean')*.3+reach*.09+(heldA?-.05:0)-shX*.0004,w.lean,ws),roll:mix(nz(RT*.9,3)*.012+mo('sh')*.28+shX*.0007+(clamp((-1250-L.y)/500)-clamp((-1250-R.y)/500))*.05,Math.sin(ph*TAU)*.045,ws),
  hip:mix(cr+Math.abs(shX)*.12,w.hip,ws),jump,air:jump/150,breath:Math.sin(RT*1.9)*3,shrug:AD&&AD.hombros?trk(t-ts,AD.hombros):0,
  yaw:clamp(yaw+mo('yaw')*mw*.22+nz(RT,8)*.02,-.44,.44),pitch:clamp(pit+mo('pitch')*mw*.14+accent*.05+Math.sin(ph*2*TAU+.8)*.03*ws,-.28,.28),
  tilt:mo('roll')*mw*.2+nz(RT*.9,11)*.018+kt('tilt',0,[[0,-.03],[2.08,-.04,cut],[2.2,.1,.35],[3.36,0,cut],[6.5,-.05,.4],[8.28,0,cut],[9.9,-.03,cut],[10.2,.07,.4],[11.2,0,cut],[12.95,.07,.3],[13.6,-.02,.3],[15.95,.04,cut],[17,0,cut],[18.68,.03,cut],[20.4,-.06,.4]])+Math.sin(ph*TAU+.6)*.018*ws,
  lx,ly,smile:sm,squint:sm*.4+kt('squint',.1,[[0,.2],[1.3,0,.1],[9.9,.45,cut],[11.2,.2,cut],[12.95,.5,.2],[13.7,.1,.3],[15.95,.1,cut]]),brow:xm(brow,'brow')+(X&&'brow'in X?accent*.2*xw:0),browT:xm(browT,'browT'),browA:xm(browA,'browA'),wide:xm(wide,'wide'),wink:si===15&&PLAN.guino!=null?hold(RT,PLAN.guino,PLAN.guino+.4,1):0,
  blink:blinkAt(RT),mouth:m,jaw:m.h*.26*(1-sm),footL:mf(w.near,-92),footR:mf(w.far,92)};
 if(shX>14&&!ws)P.footL.r=-.0;
 const a1=[mix(Math.PI/2,w.armN[0],.55),mix(Math.PI/2,w.armN[1],.5)];
 P.armR={t:R,m:w.armF,mw:ws,hand:AD?handAt(t-ts,AD.HR):handAt(t,HR),wrist:lagW(Rf,SR,t)*still};P.armL={t:L,m:a1,mw:ws,hand:AD?handAt(t-ts,AD.HL):handAt(t,HL),wrist:lagW(Lf,SL,t)*still};
 const A=(o,ha,hw,fl)=>{o.ha=ha;o.hw=hw;if(fl!=null)o.fl=fl};
 const hang=t>11.2&&t<15.95?1:0;if(hang)A(P.armR,trk(t,[[0,2.8],[11.76,.32,.6],[12.86,2.8,.4],[14.16,.32,.5]]),mj((t-11.2)/.3),-1);
 if(t>2.2&&t<3.36){A(P.armR,-.15,.6,1);A(P.armL,Math.PI+.15,.6,1)}
 const ex=mj((t-18.05)/.35);if(ex>0&&t<18.68){A(P.armR,.12,ex*.8,ex>.3?1:null);A(P.armL,Math.PI-.12,ex*.8,ex>.3?1:null)}
 if(t>8.28&&t<9.9)A(P.armL,-1.45,.8,1);if(t>9.9&&t<11.2)A(P.armR,-1.68,.85,1);
 if(t>11.2&&t<15.95)A(P.armL,-.08,1,-1);
 const bend=(f,S,k)=>{let n=0,q=0;for(let i=-6;i<=6;i++){const v=cl(t+i*.035),g=Math.exp(-i*i/14);n+=bendPref(S,f(v),k,ws)*g;q+=g}return n/q};
 P.armR.b=bend(Rf,SR,1)*kt('bR',.6,[[0,.75],[2.08,.8,cut],[3.36,1,cut],[5.62,.6,cut],[8.28,.5,cut],[9.9,.75,cut],[11.2,.85,cut],[11.72,.1,.4],[12.86,.85,.4],[14.12,.1,.4],[15.95,.5,cut],[17,.9,cut],[18.68,.8,cut]]);
 P.armL.b=bend(Lf,SL,-1)*kt('bL',.6,[[0,.9],[2.08,.8,cut],[3.36,1,cut],[5.62,.8,cut],[6.5,.5,.5],[8.28,1,cut],[9.9,.5,cut],[11.2,.8,cut],[15.95,.5,cut],[17,.9,cut],[18.68,.8,cut]]);

 if(AD)for(const[o,k]of[[P.armR,'R'],[P.armL,'L']])if(AD['a'+k])A(o,trk(t-ts,AD['a'+k]),1,AD['f'+k]?trk(t-ts,AD['f'+k]):null);
 if(si===0||(si===1&&heldA)){A(P.armR,3.75,1,-1);A(P.armL,.15,1,-1)}
 if(heldB){A(P.armR,3.35,1,-1);A(P.armL,.1+jr*.4,1,-1)}
 return{P,jr,jc:{x:jc.x,y:jc.y}}}
const lerpO=(a,b,w)=>typeof a==='number'&&typeof b==='number'?mix(a,b,w):Array.isArray(a)&&Array.isArray(b)?a.map((v,i)=>lerpO(v,b[i],w)):a&&b&&typeof a==='object'&&typeof b==='object'&&!(a instanceof Function)?Object.fromEntries([...new Set([...Object.keys(a),...Object.keys(b)])].map(k=>[k,k in a?(k in b?lerpO(a[k],b[k],w):a[k]):b[k]])):w<.5?a:b;
/* plan: cada plano del spec apunta a una acción; el instante clave (evento) cae donde lo pide la voz */
const ANCLA={8:11.72,9:12.55,11:14.78,13:17.08,4:6.35,1:1.38};
let PI=0,LAY=null;const PLS=PLAN.planos.map((p,i,A)=>({...p,a:p.t,b:i+1<A.length?A[i+1].t:DUR,si:ACC.indexOf(p.accion)}));
{let pot=PLAN.pot;PLS.forEach((p,i)=>{p.pot=pot;p.pila=p.pila??(p.si===2&&i>0&&PLS[i-1].si<2);if(p.si===9)pot+=1;if(p.si===11)pot+=16;const te=SH[p.si+1][0],ts=SH[p.si][0],an=SH[p.si][4]?ts+SH[p.si][4].clave:ANCLA[p.si];p.off=0;if(p.evento!=null&&an!=null)p.off=(an-ts)-(p.evento-p.a);// >0: empieza la acción avanzada; <0: espera
 p.tt=t=>clamp(ts+Math.max(0,t-p.a+p.off),ts,te-.002)})}
const planAt=t=>{let i=0;while(i+1<PLS.length&&t>=PLS[i+1].a)i++;return i};
const camOf=(t,p)=>{const[,z1,fx,kind]=SH[p.si],z0=p.z||z1,uu=(t-p.a)/Math.min(p.b-p.a,3),z=z0*(1+.035*uu);if(kind==='detall')return{z,tx:512-700*z,ty:1300-1235*z};if(kind==='full')return{z,tx:540-650*z,ty:1290-1012*z};return{z,tx:(p.x||fx)-SX*z,ty:(z<.95?790:756)-748*z}};
const LOOP=PLAN.bucle&&PLS[PLS.length-1].si===15&&PLS[0].si===0,LA=DUR-1.68;// inicio del retorno: la última postura se convierte en la primera
function draw(t){
 PI=planAt(t);RT=t;const pl=PLS[PI],si=pl.si,kind=SH[si][3],z0=pl.z||SH[si][1],u=t-pl.a,uu=u/Math.min(pl.b-pl.a,3),tp=t-DUR,wb=LOOP?mj((t-LA)/1.0):0,wc=LOOP?mj((t-LA+.12)/1.6):0,TT=pl.tt(t);WP=phU(u);ROTULO=pl.rotulo||PLAN.rotulo||'OFICINA';
 c.setTransform(1,0,0,1,0,0);c.fillStyle=kind==='carrer'||kind==='oficina'||kind==='full'?'#E7E7E3':'#e6e4dc';c.fillRect(0,0,W,H);c.imageSmoothingQuality='high';
 const walkS=kind==='carrer',ws=walkS?1:0;
 let{z,tx,ty}=camOf(t,pl);if(wc>0){const B=camOf(tp,PLS[0]);z=mix(z,B.z,wc);tx=mix(tx,B.tx,wc);ty=mix(ty,B.ty,wc)}
 // ---- decorat
 const CA=CALLES[(kind==='carrer'?pl:PLS.slice(0,PI).reverse().find(p=>p.si===3)||pl).calle||PLAN.calle||'ciudad']||{};const wk=walkS?pl:PLS.slice(0,PI).reverse().find(p=>p.si===3),sx=walkS?scrollU(u):wk?scrollU(wk.b-wk.a):2000,total=(wk?scrollU(wk.b-wk.a):2000)+120;
 if(walkS||kind==='oficina'||kind==='full'){const zz=walkS?1:z*SS/S0,px=walkS?400:tx+SX*z,py=walkS?GY:ty+SY*z;const old=c,cached=kind==='full';if(cached&&!BG[PI]){BG[PI]=mk(W,H)}const doIt=!cached||!BG[PI].ok;if(cached&&doIt)c=BG[PI].getContext('2d');if(doIt){
  c.save();c.translate(px,py);c.scale(zz,zz);c.translate(-400,-GY);fillP(c,rr(-900,GY-12,W+1800,900,0),CA.suelo||'#dcdcd6');
  c.save();c.translate(-sx*.28,0);if(CA.lejos)CA.lejos();else[[-420,240,560,3],[-60,230,520,3],[190,190,660,3],[400,250,430,4],[670,200,600,3],[890,260,480,4],[1170,220,640,3],[1400,240,520,3]].forEach((b,i)=>building(b[0],b[1],b[2],'#d3d3cd',{c:b[3],k:i,w:'#dedfda'}));c.restore();
  c.save();c.translate(-sx*.62,0);if(CA.medio)CA.medio();else[[-420,280,340,4],[-120,280,380,4],[210,220,300,3],[700,250,330,3],[1010,240,360,3],[1400,260,420,3]].forEach((b,i)=>building(b[0],b[1],b[2],'#c3c3bc',{c:b[3],k:i+2,w:'#d5d5cf'}));c.restore();
  c.save();c.translate(total-sx,0);if(CA.cerca)CA.cerca();else{tree(-1200,1);tree(-880,1.1);tree(-330,.95)}(DESTINOS[(wk||pl).destino||PLAN.destino]||office)(470);c.restore();
  c.save();c.translate(-sx,0);for(let i=-3;i<16;i++)fillP(c,rr(i*200-60,GY+92,110,14,7),'#cbcbc4');c.restore();c.restore()}if(cached){if(!BG[PI].ok){c=old;const b=mk(W,H),q=b.getContext('2d');q.filter='blur(9px)';q.drawImage(BG[PI],0,0);q.filter='none';q.fillStyle='rgba(231,231,227,.74)';q.fillRect(0,0,W,H);b.ok=1;BG[PI]=b}c=old;c.save();c.translate(540,1290);c.scale(1+.035*uu,1+.035*uu);c.translate(-540,-1290);c.drawImage(BG[PI],0,0);c.restore()}}
 else{const ROOM=room(entOf(pl),pl.letrero);const p=.93,bz=mix(1,z,p),bx=tx+SX*(z-bz),by=ty+900*(z-bz);let im=ROOM;if(z0>1.3){if(!BG[PI]){const b=mk(1800,2500),q=b.getContext('2d');q.filter=`blur(${Math.min(9,3+z0*2.6)/z0}px)`;q.drawImage(ROOM,0,0,1800,2500);BG[PI]=b}im=BG[PI]}c.drawImage(im,bx-400*bz,by-400*bz,1800*bz,2500*bz);if(wc>0){c.globalAlpha=wc;c.drawImage(room(entOf(PLS[0]),PLS[0].letrero),bx-400*bz,by-400*bz,1800*bz,2500*bz);c.globalAlpha=1}}
 // ---- cos
 let Q=pose(TT,si);if(wb>0){const pi=PI;PI=0;RT=tp;const B=pose(tp,0);PI=pi;RT=t;Q=lerpO(Q,B,wb)}const{P,jr,jc}=Q,heldA=si<2,heldB=kind==='pot',hang=si>=8&&si<=11?1:0,ph=WP;
 LAY=null;MESA=(ENTORNOS[entOf(LOOP&&wb>.5?PLS[0]:pl)]||{}).mesa;const AD=SH[si][4],TA=TT-SH[si][0];
 // objectes
 if(heldA||heldB){const n=heldA?34-(t-SP0)*17:34-(LOOP?Math.max(0,tp-SP0)*17:0);P.over=(cx,rl,rr_)=>{cx.save();cx.scale(1/SS,1/SS);cx.translate(-SX,-SY);jarAt(jc.x,jc.y,jr,Math.max(0,Math.round(n)));cx.restore();rl()};P.order=['R','L'];LAY={jc,jr}}
 const lleva=pl.lleva||PLAN.lleva||'maletin';if(walkS&&lleva==='bolsa')P.armL.behind=(cx,p)=>bolsa(cx,p,Math.sin(ph*TAU+.8)*.08);else if(walkS&&lleva==='nada')P.armL.hand=HAND.relax;else if(walkS)P.armL.behind=(cx,p)=>brief(cx,p,Math.sin(ph*TAU+.8)*.1);
 if(kind==='oficina'||kind==='full'){const A=(o,ha,hw,fl)=>{o.ha=ha;o.hw=hw;if(fl!=null)o.fl=fl};let hp,lp;P.armR.behind=(cx,p)=>hp=p;P.armL.behind=(cx,p)=>lp=p;A(P.armL,1.5,1,-1);A(P.armR,trk(TT,[[0,-1.5],[5.9,-1.25,.6]]),.9,1);P.over=(cx,rl,rr_)=>{const tb=rr_('tb');sheet(cx,V(tb.x+88,tb.y+3),.05+Math.sin(t*3)*.015+(1-mj((TT-5.78)/.8))*-.12,.86,kind==='full'?Math.min(15,2+Math.floor(Math.max(0,u-.02)/.075)):2);rr_('thumb');brief(cx,lp,Math.sin(t*3)*.03*Math.exp(-u),1.25);rl()}}
 if(hang){P.order=['R','L'];P.armL.mid=(cx,p)=>wallet(cx,V(p.x+26,p.y+6))}
 if(AD&&AD.manoDelante)P.over=(cx,rl,rr_)=>rr_();// la mano pasa por delante del cuello del polo
 if(AD&&AD.objeto){const o={...(typeof pl.objeto==='string'?{tipo:pl.objeto}:pl.objeto||{})},n=OBJETOS[o.tipo]?o.tipo:typeof AD.objeto==='string'?AD.objeto:'movil',giro=AD.fR.length>1?mj((TA-AD.fR[1][0]+.03)/.26):0;const pen=n==='llaves';if(pen){P.armR.hand=HAND.pinch;P.armR.fl=-1}// las llaves cuelgan de la punta de los dedos
  P.armR[pen?'front':'mid']=(cx,p,an,g)=>{cx.save();pen?cx.translate(g.x,g.y+46):cx.translate(p.x,p.y);cx.rotate((an+Math.PI/2)*(n==='llaves'?0:.55));cx.scale(pen?1:Math.max(.06,Math.abs(1-2*giro)),1);OBJETOS[n](cx,o,giro>.5?1:0,t);cx.restore()}}
 const coins=(a,b,Q)=>{if(TT>a&&TT<b)P.armR.front=(cx,p,an,g)=>{const k=mj((TT-a)/.24);for(const[i,j,q]of Q){cx.save();cx.translate(g.x+i+10*(1-k),g.y+j+112*(1-k));cx.scale(1/SS,1/SS);coin(0,0,25,q);cx.restore()}}};
 coins(11.62,12.55,[[0,0,1]]);coins(14.04,15.83,TT<14.78?[[16,-16,1],[-14,-8,1],[2,8,1]]:[[2,0,1]]);
 const stage=f=>{c.save();c.translate(tx,ty);c.scale(z,z);f();c.restore()};
 if(walkS){P.x=400;P.y=GY;P.s=S0;drawNoi(c,P)}
 else stage(()=>{
  const casaE=['habitacion','cocina'].includes(entOf(pl)),sinPot=!casaE&&[2,6,7,12,13].includes(si);// fuera de casa, los gestos van sin la mesa del bote
  if(kind==='sala'&&!sinPot){c.save();c.beginPath();c.rect(-2000,0,6000,1812);c.clip();c.translate(560,1800);c.scale(.78,.78);c.translate(-350,-(JB+350));table(0);jar(16.4,0,24);c.restore()}
  if(AD&&AD.detras)AD.detras(TA,pl);drawNoi(c,P);if(AD){if(AD.mesa)table(0);if(AD.delante)AD.delante(TA,pl)}
  if((kind==='cuina'&&!sinPot)||kind==='detall'){table(0);if(si<2){heap(landed(t));stream(t,V(jc.x+Math.sin(jr)*132,jc.y-Math.cos(jr)*132))}else if(pl.pila){heap(42)}else jar(TT,0,pl.pot)}
  if(kind==='pot'){table(0);if(LOOP&&tp>SP0){heap(landed(tp));stream(tp,V(jc.x+Math.sin(jr)*132,jc.y-Math.cos(jr)*132))}}});
 // etiquetes
 const tag=(a,b,s)=>{const q=pop(t,a)*(1-clamp((t-b)/.15));at(850,850-(t-a)*10,q,()=>{c.save();c.shadowColor='rgba(0,0,0,.25)';c.shadowBlur=22;fillP(c,rr(-130,-54,260,108,28),'#0A0A0A');c.restore();T(s,0,3,64,C.gold)})};if(pl.etiqueta)tag((pl.evento!=null?pl.evento:pl.a)+.08,pl.b-.06,pl.etiqueta);
 // pluja de monedes, només als costats
 const burst=(a,n,sd)=>{for(let i=0;i<n;i++){const v=t-a-((i*37+sd)%n)/n*.9;if(v<0||v>1.5)continue;const f=((i*61+sd)%100)/100,x=i%2?30+f*190:860+f*190;coin(x+Math.sin(v*3+i)*8,600+260*v+820*v*v,26+(i%3)*5,Math.abs(Math.cos(v*7+i)),v*2+i)}};if(si===13)burst(pl.a+Math.max(0,.12-pl.off),22,5);
 cards(t);if(!LOOP||t<PLAN.finvoz+.7)subs(t);else if(t>DUR-.4){c.save();c.globalAlpha=mj((t-DUR+.38)/.34);subs(-.01);c.restore()}
 if(PLAN.aviso&&t>PLAN.finvoz-2.6&&(!LOOP||t<DUR-.9)){c.save();c.globalAlpha=mj((t-PLAN.finvoz+2.6)/.3)*(LOOP?1-mj((t-DUR+1.3)/.35):1);const q=rr(170,1588,740,46,14);fillP(c,q,'rgba(10,10,10,.82)');T('Contenido informativo, no es asesoramiento financiero.',540,1612,25,'#F5F5F2');c.restore()}}
