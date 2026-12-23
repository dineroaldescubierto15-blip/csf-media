/* Motor del personaje CSF: cabeza (píxeles de la ilustración original), cuerpo, manos, ropa, marcha y boca. v8, 23-12-2026. Ver docs/personaje.md */
let ARMLOG=null;
// Personatge CSF vectorial i articulat. Unitats = píxels de la il·lustració original (cap: 512 = eix, coll a y=625).
const C={skin:'#f2bc98',skinS:'#dd9d7e',skinD:'#d18c6e',skinL:'#6f3324',hair:'#5e4132',hairD:'#432a20',hairL:'#86603f',hairO:'#22140f',
 brow:'#4a3426',gl:'#22384f',glO:'#101b29',shirt:'#f2f5f8',shirtS:'#cbd6e1',shirtL:'#56677a',pant:'#35506f',pantS:'#263c57',pantL:'#152335',shoe:'#fbfbf8',shoeS:'#d3d6d6',shoeL:'#2a2f36',gold:'#F4C542',goldD:'#c98f1a'};
const TAU=Math.PI*2,rad=d=>d*Math.PI/180,clamp=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),mix=(a,b,t)=>a+(b-a)*t;
const V=(x,y)=>({x,y});
const ease={io:t=>t<.5?4*t*t*t:1-Math.pow(-2*t+2,3)/2,out:t=>1-Math.pow(1-t,3),in:t=>t*t*t,lin:t=>t,
 back:t=>{const c=1.9;return 1+(c+1)*Math.pow(t-1,3)+c*Math.pow(t-1,2)},sin:t=>.5-.5*Math.cos(Math.PI*t)};
// pista de fotogrames clau: [[t,valor,ease],…]; valor número o {x,y}
function K(t,ks){if(t<=ks[0][0])return ks[0][1];for(let i=1;i<ks.length;i++)if(t<=ks[i][0]){const a=ks[i-1],b=ks[i],p=(ease[b[2]||'io'])((t-a[0])/(b[0]-a[0]));
 return typeof a[1]==='object'?V(mix(a[1].x,b[1].x,p),mix(a[1].y,b[1].y,p)):mix(a[1],b[1],p)}return ks[ks.length-1][1]}

/* ---- extremitats ---- */
function ik(A,T,l1,l2,bend){let dx=T.x-A.x,dy=T.y-A.y,d=Math.hypot(dx,dy);const m=(l1+l2)*.999;if(d>m){dx*=m/d;dy*=m/d;d=m}d=Math.max(d,Math.abs(l1-l2)+1);
 const a=Math.atan2(dy,dx),c=Math.acos(clamp((l1*l1+d*d-l2*l2)/(2*l1*d),-1,1));const j=V(A.x+l1*Math.cos(a+bend*c),A.y+l1*Math.sin(a+bend*c));return{j,e:V(A.x+dx,A.y+dy)}}
// colze amb gir en profunditat: b de -1 a 1; a prop de 0 el braç es veu escurçat, com si el colze vingués cap a nosaltres
function ikb(S,T,b){const q=ik(S,T,ARM1,ARM2,1),dx=q.e.x-S.x,dy=q.e.y-S.y,d=Math.hypot(dx,dy)||1,u=((q.j.x-S.x)*dx+(q.j.y-S.y)*dy)/d,h=Math.abs((q.j.x-S.x)*dy-(q.j.y-S.y)*dx)/d;return{j:V(S.x+dx/d*u-dy/d*h*b,S.y+dy/d*u+dx/d*h*b),e:q.e}}
function bendPref(S,T,k,ws){const g=b=>{const j=ikb(S,T,b).j;return ws>.5?-j.x:j.y+k*j.x*.6};return g(1)>g(-1)?1:-1}
function spine(A,B,D,r=.36,n=26){const p1=V(mix(B.x,A.x,r),mix(B.y,A.y,r)),p2=V(mix(B.x,D.x,r),mix(B.y,D.y,r)),o=[];
 for(let i=0;i<=n;i++){const t=i/n;if(t<.36){const q=t/.36;o.push(V(mix(A.x,p1.x,q),mix(A.y,p1.y,q)))}else if(t>.64){const q=(t-.64)/.36;o.push(V(mix(p2.x,D.x,q),mix(p2.y,D.y,q)))}
  else{const q=(t-.36)/.28,u=1-q;o.push(V(u*u*p1.x+2*u*q*B.x+q*q*p2.x,u*u*p1.y+2*u*q*B.y+q*q*p2.y))}}return o}
function ribbon(pts,wf,t0=0,t1=1,o0=-1,o1=1){const L=[],R=[],n=pts.length-1;for(let i=0;i<=n;i++){const t=i/n;if(t<t0-1e-6||t>t1+1e-6)continue;const a=pts[Math.max(0,i-1)],b=pts[Math.min(n,i+1)];
  const d=Math.hypot(b.x-a.x,b.y-a.y)||1,nx=-(b.y-a.y)/d,ny=(b.x-a.x)/d,w=wf(t)/2;L.push(V(pts[i].x+nx*w*o0,pts[i].y+ny*w*o0));R.push(V(pts[i].x+nx*w*o1,pts[i].y+ny*w*o1))}
 const p=new Path2D();L.concat(R.reverse()).forEach((q,i)=>i?p.lineTo(q.x,q.y):p.moveTo(q.x,q.y));p.closePath();return p}
const wfun=(...k)=>t=>{for(let i=1;i<k.length;i++)if(t<=k[i][0])return mix(k[i-1][1],k[i][1],(t-k[i-1][0])/(k[i][0]-k[i-1][0]));return k[k.length-1][1]};
function OL(c,p,col,w=8){c.strokeStyle=col;c.lineWidth=w*2;c.lineJoin='round';c.lineCap='round';c.stroke(p)}
function fillP(c,p,col){c.fillStyle=col;c.fill(p)}
function line(c,d,col,w=5){c.strokeStyle=col;c.lineWidth=w;c.lineCap='round';c.lineJoin='round';c.stroke(new Path2D(d))}
const cap=(x1,y1,x2,y2,w)=>{const a=Math.atan2(y2-y1,x2-x1),p=new Path2D(),r=w/2;p.arc(x1,y1,r,a+Math.PI/2,a+Math.PI*1.5);p.arc(x2,y2,r,a-Math.PI/2,a+Math.PI/2);p.closePath();return p};


Object.assign(C,{skin:'#f2bd98',skinS:'#dd9f80',skinD:'#cf8b6d',skinL:'#6b3426',shirt:'#eff3f6',shirtS:'#c4cfda',shirtL:'#5a6476',pant:'#3a5676',pantS:'#2b435e',pantH:'#4b698b',pantL:'#1b2b3e'});
/* ---- mans amb dits articulats: canell a (0,0), dits cap a +x, polze cap a -y ----  c: flexió de cada dit (0 estirat, 1 tancat) */
const HAND={hold:{c:[.1,.08,.12,.2],sp:.42,th:.45,bd:.16,cr:0,ix:0,sd:.05},relax:{c:[.22,.28,.33,.38],sp:.12,th:.12,bd:.25,cr:0,ix:0,sd:1},open:{c:[0,0,0,.04],sp:.8,th:.85,bd:0,cr:0,ix:0,sd:0},soft:{c:[.04,.08,.15,.24],sp:.5,th:.5,bd:.12,cr:0,ix:0,sd:.25},point:{c:[0,.95,1,1],sp:0,th:0,bd:0,cr:1,ix:0,sd:0},fist:{c:[.98,1,1,1],sp:.2,th:0,bd:0,cr:1,ix:0,sd:0},grip:{c:[.5,.52,.56,.62],sp:0,th:.02,bd:.12,cr:.3,ix:0,sd:.25},tijera:{c:[0,0,1,1],sp:.75,th:0,bd:0,cr:1,ix:0,sd:0},pinch:{c:[.1,.1,.18,.26],sp:.55,th:.7,bd:.1,cr:0,ix:1,sd:0}};
const mixHand=(a,b,t)=>{const o={c:a.c.map((v,i)=>mix(v,b.c[i],t))};for(const k of['sp','th','bd','cr','ix','sd'])o[k]=mix(a[k],b[k],t);return o};
function handAt(t,ks){let h=HAND[ks[0][1]];for(let i=1;i<ks.length;i++){const[a,k,d=.2]=ks[i];if(t>=a)h=mixHand(h,HAND[k],ease.io(clamp((t-a)/d)))}return h}
/* ma amb dues cares: palmell (view>0) o dors (view<0). Dits cap a +x, polze cap a -y. mid: objecte entre el polze i la mà */
const FB=[[66,-25,75,24],[71,-8,85,25],[70,9,80,24],[62,25,62,21]],FA=[-.16,-.04,.09,.24],SEP='#7d4231';
function tube(pts,w0,w1){const n=pts.length-1,p=ribbon(pts,t=>mix(w0,w1,t)),a=pts[n],q=new Path2D();q.addPath(p);q.moveTo(a.x+w1/2,a.y);q.arc(a.x,a.y,w1/2,0,TAU);return q}
// dit amb falanges: s'aprima cap a la punta i s'eixampla una mica a cada artell
function shape(pts,w,tip){const n=pts.length-1,f=wfun([0,w],[.3,w*.95],[.46,w*1.0],[.62,w*.92],[.76,w*.93],[1,w*tip]),a=pts[n],q=new Path2D();q.addPath(ribbon(pts,f));q.moveTo(a.x+w*tip/2,a.y);q.arc(a.x,a.y,w*tip/2,0,TAU);return q}
function finger(i,h){const[x,y,L,w]=FB[i],c=h.c[i],k=clamp(c/.9),X=i?0:h.ix,a=FA[i]*h.sp*1.2,l=L*mix(1,.27,ease.sin(k)),be=(h.bd||0)*(1-i*.12)+c*.2,a1=mix(a,-.8,X),a2=mix(a+be,-1.75,X),l1=mix(l*.5,46,X),l2=mix(l*.5,38,X),m=V(x+Math.cos(a1)*l1,y+Math.sin(a1)*l1),e=V(m.x+Math.cos(a2)*l2,m.y+Math.sin(a2)*l2);return{p:shape(spine(V(x-16,y),m,e,.5,24),w,mix(.76,.94,k)),m,e,a:a2,w,c,x,y,k}}
function drawHand(c,h,lw,view=1,mid){const F=[0,1,2,3].map(i=>finger(i,h)),palm=new Path2D('M-13,-17 C0,-22 18,-36 44,-38 C62,-39 74,-30 77,-10 C80,12 76,30 60,36 C38,40 8,27 -13,17 Z'),wr=new Path2D();wr.ellipse(4,0,27,25,0,0,TAU);
 const th=h.th,X=h.ix,R=h.cr,ta=mix(mix(mix(-.2,-.95,th),-.3,R),-1.02,X),tb=V(12,-17),l1=mix(46,40,R),tm=V(tb.x+Math.cos(ta)*l1,tb.y+Math.sin(ta)*l1),t2=mix(mix(ta+.34,.62,R),-1.25,X),l2=mix(mix(38,34,R),40,X),te=V(tm.x+Math.cos(t2)*l2,tm.y+Math.sin(t2)*l2);
 const tp=(()=>{const P=spine(tb,tm,te,.5,24),f=wfun([0,12],[.2,30],[.5,28],[.68,27],[1,20]),q=new Path2D();q.addPath(ribbon(P,f));q.moveTo(te.x+10,te.y);q.arc(te.x,te.y,10,0,TAU);return q})();
 const shadeIn=(p,dx,dy)=>{c.save();c.clip(p);c.translate(dx,dy);fillP(c,p,C.skinS);c.restore()};
 const nail=(x,y,a,rx,ry)=>{c.save();c.translate(x,y);c.rotate(a);c.fillStyle='#f6d3ba';c.strokeStyle='#d79a7c';c.lineWidth=1.3;c.beginPath();c.ellipse(0,0,rx,ry,0,0,TAU);c.fill();c.stroke();c.restore()};
 const thumb=()=>{OL(c,tp,C.skinL,lw);fillP(c,tp,C.skin);shadeIn(tp,-1,14);if(view>0){c.fillStyle=C.skin;c.beginPath();c.ellipse(tb.x+7,tb.y+9,22,16,ta,0,TAU);c.fill();const n=V((tm.x+te.x)/2,(tm.y+te.y)/2);if(R<.5)line(c,`M${tm.x-Math.sin(ta)*-7},${tm.y-8} Q${tm.x+3},${tm.y} ${tm.x+Math.sin(ta)*-1},${tm.y+6}`,C.skinS,2)}else nail(te.x+Math.cos(t2)*2-Math.sin(t2)*-2,te.y-3,t2,7,5)};
 if(h.only){thumb();return tb}
 if(view<0){thumb();mid&&mid(c)}
 for(const p of[wr,palm,...F.map(f=>f.p)])OL(c,p,C.skinL,lw);fillP(c,wr,C.skin);fillP(c,palm,C.skin);
 // dits: del petit a l'índex, cadascun amb la seva vora i una ombra fina
 for(const i of[3,2,1,0]){const f=F[i];c.strokeStyle=SEP;c.lineWidth=lw*1.5;c.lineJoin='round';c.stroke(f.p);fillP(c,f.p,C.skin);shadeIn(f.p,-f.w*.04,f.w*.72)}
 c.save();c.clip(palm);const g=c.createLinearGradient(52,0,72,0);g.addColorStop(0,C.skin);g.addColorStop(1,'rgba(242,189,152,0)');c.fillStyle=g;c.fillRect(-30,-44,102,90);fillP(c,new Path2D('M0,27 C22,22 46,30 76,25 L78,50 L0,50 Z'),C.skinS);c.restore();
 if(view>0){for(const i of[3,2,1,0]){const f=F[i],k=clamp((f.c-.5)/.4);if(k>0){// dit plegat: una sola peça, de l'artell fins a la punta clavada al palmell
    const x1=f.e.x,q=cap(x1,f.e.y,mix(x1-6,34+i*2,k),f.y*.96+1,f.w*.96);c.strokeStyle=SEP;c.lineWidth=lw*1.5;c.stroke(q);fillP(c,q,C.skin);shadeIn(q,0,f.w*.7);if(k>.8){const xm=x1-20;line(c,`M${xm},${f.y-6} Q${xm-3},${f.y} ${xm},${f.y+6}`,C.skinS,2)}}}
  if(h.c[1]<.4){line(c,'M34,-19 C25,-8 23,8 29,24',C.skinS,3);line(c,'M50,25 C52,12 59,4 69,-2',C.skinS,2.6);line(c,'M46,12 C50,2 58,-8 68,-13',C.skinS,2.2)}
  F.forEach(f=>{if(f.c<.4){const nx=Math.cos(f.a),ny=Math.sin(f.a);line(c,`M${f.m.x+ny*6},${f.m.y-nx*6} Q${f.m.x-nx*2},${f.m.y-ny*2} ${f.m.x-ny*6},${f.m.y+nx*6}`,C.skinS,2)}});
  mid&&mid(c);thumb()}
 else F.forEach((f,i)=>{line(c,`M${f.x-10},${f.y-5} Q${f.x-6},${f.y-1} ${f.x-9},${f.y+4}`,C.skinS,2.2);const nx=Math.cos(f.a),ny=Math.sin(f.a);if(f.c<.42){line(c,`M${f.m.x+ny*5},${f.m.y-nx*5} Q${f.m.x+nx*2},${f.m.y+ny*2} ${f.m.x-ny*5},${f.m.y+nx*5}`,C.skinS,1.8);nail(f.e.x+nx*1.5+ny*1,f.e.y+ny*1.5-nx*1,f.a,6.6,f.w*.23)}});
 return V((te.x+F[0].e.x)/2+1,(te.y+F[0].e.y)/2-9)}
const HS=1.27;
// ombra de l'avantbraç: una sola taca que s'aprima fins a zero al canell
function armSh(c,pts,w,sd,t0){const n=pts.length-1,A=[],B=[];for(let i=1;i<n;i++){const t=i/n;if(t<t0)continue;const a=pts[i-1],b=pts[i+1],d=Math.hypot(b.x-a.x,b.y-a.y)||1,q=w(t)/2,s=sd?1:-1,nx=-(b.y-a.y)/d*q*s,ny=(b.x-a.x)/d*q*s,k=mix(.42,1,ease.sin(clamp((t-.55)/.42)));A.push(V(pts[i].x+nx*1.05,pts[i].y+ny*1.05));B.push(V(pts[i].x+nx*k,pts[i].y+ny*k))}const p=new Path2D();A.concat(B.reverse()).forEach((q,i)=>i?p.lineTo(q.x,q.y):p.moveTo(q.x,q.y));p.closePath();fillP(c,p,C.skinS)}
function drawArm(c,S,j,e,o){const pts=spine(S,j,e,.25,50),sdh=(o.hand||HAND.relax).sd,w0={v:62},w=t=>wfun([0,112],[.2,102],[.42,92],[.52,90],[.66,88],[.86,mix(w0.v,70,.75)],[1,w0.v])(t);const fa=Math.atan2(e.y-j.y,e.x-j.x),nrm=x=>Math.atan2(Math.sin(x),Math.cos(x)),ang=fa+clamp((o.wrist||0)+(o.ha==null?0:(o.hw??1)*nrm(o.ha-fa)),-.85,.85),HC=V(e.x+Math.cos(ang)*70*HS*.8,e.y+Math.sin(ang)*70*HS*.8);
 if(o.behind)o.behind(c,HC,ang);
 const sd2=sdh;const am=o.shade>0?ang:Math.PI-ang,ad=nrm(am)*180/Math.PI;let q=clamp((o.fl==null?(60-ad)/38:o.fl),-1,1);if(o.far)q=mix(q,1,o.far);const vw=q<0?-1:1,fl=vw*o.shade*Math.max(.45,Math.abs(q));w0.v=64*clamp(Math.abs(fl)*(1-.22*sd2),.62,1);const RW=w0.v/2,tubeF=(t0,t1)=>{c.fillStyle=C.skin;c.beginPath();pts.forEach((p,i)=>{const t=i/(pts.length-1);if(t<t0||t>t1)return;const q=w(t)/2;c.moveTo(p.x+q,p.y);c.arc(p.x,p.y,q,0,TAU)});c.fill()};
 const arm=ribbon(pts,w,.18,1);arm.moveTo(e.x+RW,e.y);arm.arc(e.x,e.y,RW,0,TAU);OL(c,arm,C.skinL,4.4);
 c.save();c.translate(e.x,e.y);c.rotate(ang);c.scale(HS,HS*fl*(1-.22*sd2));const gp=drawHand(c,o.hand||HAND.relax,3.4,vw,o.mid&&(cc=>{cc.restore();o.mid(cc,HC,ang);cc.save();cc.translate(e.x,e.y);cc.rotate(ang);cc.scale(HS,HS*fl*(1-.22*sd2))}));const GP=V(e.x+(gp.x*Math.cos(ang)-gp.y*fl*Math.sin(ang))*HS,e.y+(gp.x*Math.sin(ang)+gp.y*fl*Math.cos(ang))*HS);c.restore();
 tubeF(.2,1);const sd=o.shade>0;
 c.save();c.clip(ribbon(pts,w,0,.985));armSh(c,pts,w,sd,.4);fillP(c,ribbon(pts,w,.3,.4),C.skinD);c.restore();
 // màniga
 const T1=.34,sw=wfun([0,124],[.12,128],[.36,128]),sb=ribbon(pts,sw,0,T1),top=new Path2D();top.arc(S.x,S.y+3,57,0,TAU);
 // costat exterior de la cinta (el que surt de l'espatlla) i costat de l'aixella
 const n=pts.length-1,side1=(i,t,q)=>{const a=pts[i-1],b=pts[i+1],d=Math.hypot(b.x-a.x,b.y-a.y)||1,w=sw(t)/2*q;return{p:V(pts[i].x-(b.y-a.y)/d*w,pts[i].y+(b.x-a.x)/d*w),d:V((b.x-a.x)/d,(b.y-a.y)/d)}},side=(t,q)=>{const f=clamp(t*n,1,n-2),i=Math.floor(f+1e-6),u=f-i,A=side1(i,t,q),B=side1(i+1,t,q);return{p:V(mix(A.p.x,B.p.x,u),mix(A.p.y,B.p.y,u)),d:A.d}},out=o.shade>0?-1:1;
 const E2=side(.17,out),SP=o.sp||null,fair=new Path2D();
 if(SP){const p0=SP.p,d0=SP.d,p2=E2.p,d2=V(-E2.d.x,-E2.d.y),den=d0.x*d2.y-d0.y*d2.x;let cxp=V((p0.x+p2.x)/2,(p0.y+p2.y)/2);if(Math.abs(den)>.12){const u=((p2.x-p0.x)*d2.y-(p2.y-p0.y)*d2.x)/den,v=((p2.x-p0.x)*d0.y-(p2.y-p0.y)*d0.x)/den,L=Math.hypot(p2.x-p0.x,p2.y-p0.y);if(u>0&&v>0&&u<L*1.6&&v<L*1.6)cxp=V(p0.x+d0.x*u,p0.y+d0.y*u)}
  fair.moveTo(p0.x,p0.y);fair.quadraticCurveTo(cxp.x,cxp.y,p2.x,p2.y);{const m=pts[Math.round(.17*n)];fair.lineTo(m.x,m.y);fair.lineTo(S.x,S.y);fair.lineTo(p0.x-(S.x-p0.x)*.2,p0.y+70)};fair.closePath()}
 // braç penjant: de la punta de l'espatlla a la màniga amb una sola corba, sense osca
 const pont=new Path2D();if(SP&&SP.c){const a=SP.c,u=SP.u,p2=E2.p,d2=V(-E2.d.x,-E2.d.y),den=u.x*d2.y-u.y*d2.x;if(Math.abs(den)>.02&&p2.y>a.y){const m=((p2.x-a.x)*d2.y-(p2.y-a.y)*d2.x)/den,v=((p2.x-a.x)*u.y-(p2.y-a.y)*u.x)/den,L=Math.hypot(p2.x-a.x,p2.y-a.y);if(m>0&&v>0&&m<L*1.4&&v<L*1.4){pont.moveTo(a.x,a.y);pont.quadraticCurveTo(a.x+u.x*m,a.y+u.y*m,p2.x,p2.y);const q=pts[Math.round(.17*n)];pont.lineTo(q.x,q.y);pont.lineTo(S.x,S.y);pont.closePath()}}}
 const half=ribbon(pts,sw,0,.2,Math.min(0,-out),Math.max(0,-out)),shapes=SP?[ribbon(pts,sw,.16,T1),half,fair,pont]:[sb,top];
 c.save();if(o.torso&&!o.noblend){const nt=new Path2D();nt.rect(-4000,-6000,8000,9000);nt.addPath(o.torso);c.clip(nt,'evenodd')}shapes.forEach(q=>OL(c,q,C.shirtL,4.4));c.restore();
 {const P1=new Path2D();let f=1;for(let q=.1;q<=T1+.001;q+=.012){const p=side(q,-out).p;f?P1.moveTo(p.x,p.y):P1.lineTo(p.x,p.y);f=0}const h=side(T1,out).p;P1.lineTo(h.x,h.y);c.strokeStyle=C.shirtL;c.lineWidth=8.8;c.lineJoin='round';c.lineCap='round';c.stroke(P1)}
 shapes.forEach(q=>{fillP(c,q,C.shirt);c.strokeStyle=C.shirt;c.lineWidth=1.2;c.stroke(q)});{// farciment de l'espatlla: mai surt de la silueta (tors, unió o màniga); si no, taparia la vora
  const omple=()=>{c.fillStyle=C.shirt;c.beginPath();for(let i=0;i<=Math.round(.15*n);i++){c.moveTo(pts[i].x+34,pts[i].y);c.arc(pts[i].x,pts[i].y,34,0,TAU)}c.fill();if(SP){c.lineWidth=9;c.beginPath();c.moveTo(S.x,S.y);c.lineTo(mix(S.x,E2.p.x,.6),mix(S.y,E2.p.y,.6));c.stroke()}};if(SP&&o.torso)for(const q of[o.torso,fair,shapes[0]]){c.save();c.clip(q);omple();c.restore()}else omple()}
 // ombra de sota la màniga, que neix fina a l'aixella
 {const P1=new Path2D(),A=[],B=[];for(let q=.12;q<=T1+.001;q+=.02){const w=clamp((q-.12)/.16);A.push(side(q,-out).p);B.push(side(q,-out*(1-.62*ease.sin(w))).p)}A.concat(B.reverse()).forEach((q,i)=>i?P1.lineTo(q.x,q.y):P1.moveTo(q.x,q.y));P1.closePath();c.save();c.clip(sb);fillP(c,P1,C.shirtS);c.restore()}
 // vora interior i vora de la màniga, una sola línia contínua
 {c.strokeStyle=C.shirtL;const e1=side(T1-.035,-out).p,e2=side(T1-.035,out).p;c.lineWidth=2.2;c.beginPath();c.moveTo(e1.x,e1.y);c.lineTo(e2.x,e2.y);c.globalAlpha=.55;c.stroke();c.globalAlpha=1}
 if(typeof ARMLOG!=='undefined'&&ARMLOG)ARMLOG.push({k:o.shade,S,j,e,HC,pts:pts.map((p,i)=>[p.x,p.y,i/(pts.length-1),(i/(pts.length-1)<=T1?sw(i/(pts.length-1)):w(i/(pts.length-1)))/2])});
 if(o.front)o.front(c,HC,ang,GP);
 // torna a pintar l'avantbraç i la mà per davant d'un objecte (o només el polze)
 return mode=>{const h=o.hand||HAND.relax;if(mode==='tb'){const kx=HS,ky=HS*fl*(1-.22*sd2),x=27*kx,y=-13*ky;return V(e.x+x*Math.cos(ang)-y*Math.sin(ang),e.y+x*Math.sin(ang)+y*Math.cos(ang))}c.save();if(mode!=='thumb'){const ex=new Path2D();ex.rect(-4000,-6000,8000,9000);ex.addPath(ribbon(pts,t=>sw(t)+5,.05,T1+.0201));c.clip(ex,'evenodd')}if(mode!=='thumb'){const a2=ribbon(pts,w,.3,1);a2.moveTo(e.x+RW,e.y);a2.arc(e.x,e.y,RW,0,TAU);OL(c,a2,C.skinL,4.4)}c.save();c.translate(e.x,e.y);c.rotate(ang);c.scale(HS,HS*fl*(1-.22*sd2));drawHand(c,mode==='thumb'?{...h,only:1}:h,3.4,vw);c.restore();if(mode==='thumb'){c.restore();return}
  tubeF(.3,1);c.save();c.clip(ribbon(pts,w,.3,.985));armSh(c,pts,w,sd,.4);fillP(c,ribbon(pts,w,.3,.4),C.skinD);c.restore();c.restore()}}
function edge(pts,wf,t){const n=pts.length-1,i=Math.round(t*n),a=pts[i-1],b=pts[i+1],d=Math.hypot(b.x-a.x,b.y-a.y),nx=-(b.y-a.y)/d,ny=(b.x-a.x)/d,w=wf(i/n)/2,p=new Path2D();p.moveTo(pts[i].x+nx*w,pts[i].y+ny*w);p.lineTo(pts[i].x-nx*w,pts[i].y-ny*w);return p}
// camal: s'acaba al turmell. Es veu el mitjó i la bamba sencera; mai se superposen
function drawLeg(c,H,k,a,foot,side,dark,toe=0){const full=spine(H,k,a,.22,60),HEM=.925,pts=full.slice(0,Math.round(60*HEM)+1),w=wfun([0,196],[.25,172],[.46,138],[.56,130],[.78,116],[1,104]);
 // mitjó
 {const sp=full.slice(Math.round(60*.86)),sk=ribbon(sp,()=>74);OL(c,sk,C.shoeL,3.4);fillP(c,sk,dark?'#c3c9cd':'#e4e7e8');fillP(c,ribbon(sp,()=>74,0,1,side>0?-1:.35,side>0?-.35:1),dark?'#aeb6bb':'#cdd3d6')}
 c.save();c.translate(a.x,a.y);c.rotate(foot);c.scale(side*1.22,1.22);
 const B=(x,y)=>{const t=clamp((x-46)/34);if(!toe||t<=0)return[x,y];const an=-toe*ease.sin(t),cx=54,cy=44,dx=x-cx,dy=y-cy;return[cx+dx*Math.cos(an)-dy*Math.sin(an),cy+dx*Math.sin(an)+dy*Math.cos(an)]};
 const P=(...K)=>{const p=new Path2D();let q=K[0];p.moveTo(...B(...q));for(let i=1;i<K.length;i++){const v=K[i],N=10;for(let n=1;n<=N;n++){const t=n/N,u=1-t;p.lineTo(...B(...(v.length===2?[mix(q[0],v[0],t),mix(q[1],v[1],t)]:[u*u*u*q[0]+3*u*u*t*v[0]+3*u*t*t*v[2]+t*t*t*v[4],u*u*u*q[1]+3*u*u*t*v[1]+3*u*t*t*v[3]+t*t*t*v[5]])))}q=v.length===2?v:[v[4],v[5]]}return p};
 const sh=P([-40,-34],[-48,-28,-46,-14,-47,4],[-52,22,-50,34,-46,40],[70,40],[112,40],[121,20,103,5,70,-3],[50,-9,42,-22,37,-37],[34,-43,28,-42,24,-38],[4,-29,-20,-28,-40,-34]),so=P([-51,33],[-20,39,70,37,116,34],[122,46,120,57,110,60],[60,60],[-42,60],[-54,58,-56,46,-51,33]);sh.closePath();so.closePath();
 OL(c,sh,C.shoeL,3.6);OL(c,so,C.shoeL,3.6);fillP(c,sh,dark?'#d6dadb':C.shoe);c.save();c.clip(sh);{const g=P([-60,20],[0,30,60,26,130,18],[130,52],[-60,52]);g.closePath();fillP(c,g,dark?'#bfc5c8':'#dfe3e4');const h=P([-60,-40],[-34,-40],[-28,0,-30,20,-36,44],[-60,44]);h.closePath();fillP(c,h,dark?'#c4cacd':'#e9ecec')}c.restore();fillP(c,so,dark?'#e6e8e8':'#fff');
 const ln=(p,q)=>{c.strokeStyle=C.shoeL;c.lineWidth=q;c.lineCap='round';c.lineJoin='round';c.stroke(p)};
 ln(P([42,-20],[27,-9]),3.2);ln(P([51,-10],[37,2]),3.2);ln(P([63,-4],[50,9]),3.2);ln(P([-34,-14],[-18,2,-4,14,14,20]),2.4);ln(P([-49,37],[-10,42,70,40,116,37]),2.8);c.restore();
 const leg=ribbon(pts,w);OL(c,leg,C.pantL,4.4);fillP(c,leg,dark?C.pantS:C.pant);c.beginPath();pts.forEach((p,i)=>{const t=i/(pts.length-1);if(t<.1||t>.9)return;const q=w(t)/2;c.moveTo(p.x+q,p.y);c.arc(p.x,p.y,q,0,TAU)});c.fillStyle=dark?C.pantS:C.pant;c.fill();c.save();c.clip(leg);if(!dark){fillP(c,ribbon(pts,w,0,1,-1,-.5),C.pantS);fillP(c,ribbon(pts,w,0,1,.5,.78),C.pantH)}
 const q=pts[Math.round(pts.length*.5)],ka=Math.abs(Math.atan2(k.y-H.y,k.x-H.x)-Math.atan2(a.y-k.y,a.x-k.x));if(ka>.5){for(const s of[-1,1])line(c,`M${q.x-side*50},${q.y+s*14} C${q.x-side*20},${q.y+s*6} ${q.x},${q.y+s*10} ${q.x+side*14},${q.y+s*24}`,C.pantL,3)}
 c.restore();
 // vora del camal amb costura
 {const n=pts.length-1,z=t=>{const f=t*n,i=clamp(Math.floor(f),1,n-1),A=pts[i-1],B2=pts[i+1],d=Math.hypot(B2.x-A.x,B2.y-A.y),nx=-(B2.y-A.y)/d,ny=(B2.x-A.x)/d,q=w(t)/2;return[V(pts[i].x+nx*q,pts[i].y+ny*q),V(pts[i].x-nx*q,pts[i].y-ny*q)]},[p,q]=z(.965);c.strokeStyle=dark?C.pantL:'#22364d';c.lineWidth=2.6;c.beginPath();c.moveTo(p.x,p.y);c.lineTo(q.x,q.y);c.stroke()}}

/* ---- cap: la cara ORIGINAL píxel a píxel, girada com un volum ---- */
const HX0=340,HY0=180,HW=350,HH=480,CX=512;let PIX=null,IRIS=null,SMILE=null;const BRP=new Path2D('M411.5,393.5 C412,389 416,384.5 420,381.5 C425,377 430,374.6 436,374.4 C446,374 460,375 472,377 C480,378.4 484,381 485.5,385.5 C486.8,388.8 486.8,390.6 486,391.8 C483,392.4 478,391.6 472,390.6 C462,389 450,387 438,386.4 C430,386.6 424,388.4 418,391.6 C415.4,393 413,394.4 411.5,393.5 Z');
async function loadHead(){const im=async u=>{const i=new Image();i.src=u;await i.decode();return i};const b=await im(PL.base),i=await im(PL.iris),s=await im(PL.smile);IRIS=i;SMILE=s;PIX=b}
const mk=(w,h)=>{const k=document.createElement('canvas');k.width=w;k.height=h;return k};
const FC=mk(HW*2,HH*2),FX=FC.getContext('2d',{willReadFrequently:true}),OC=mk(HW*2,HH*2),OX=OC.getContext('2d');
const DEP=new Float32Array(HW*HH);for(let y=0;y<HH;y++)for(let x=0;x<HW;x++){const X=x+HX0-CX,Y=y+HY0,R=160,D=Y<470?58:mix(58,52,clamp((Y-470)/140));let z=D*(1-(X/R)**2);const G=(cx,cy,sx,sy,a)=>a*Math.exp(-(((X-cx)**2)/(2*sx*sx)+((Y-cy)**2)/(2*sy*sy)));
 z+=G(0,474,20,30,32)+G(0,430,18,30,8)+G(0,588,40,26,10);DEP[y*HW+x]=z}
function dep(x,y){x=clamp(x,0,HW-1.01);y=clamp(y,0,HH-1.01);const i=x|0,j=y|0,u=x-i,v=y-j,k=j*HW+i;return(DEP[k]*(1-u)+DEP[k+1]*u)*(1-v)+(DEP[k+HW]*(1-u)+DEP[k+HW+1]*u)*v}
const LID='#efb892',LASH='#2a1a14',ML='#6b3426';
function mouthDraw(c,m){const cx=512,cy=526,w=m.w,h=m.h,s=m.s,r=m.r,cu=s*6,as=m.a||0,yl=cy-cu*.8,yr=yl-as*8,xr=cx+w+as*5,xl=cx-w,o=clamp(h/4),up=h*mix(.26,.44,r),dn=h*mix(.74,.56,r),k=mix(.6,.88,r),mu=cy+cu*.35-up,md=cy+cu*.35+dn;c.lineCap='round';c.lineJoin='round';
 const T=(d,l)=>`M${xl-l},${yl} C${cx-w*k},${mix(yl,mu,.82)-d} ${cx-w*.4},${mu-d-(r<.6?1.2:0)} ${cx-w*.13},${mu-d} Q${cx},${mu-d+(1-r)*1.6} ${cx+w*.13},${mu-d} C${cx+w*.4},${mu-d-(r<.6?1.2:0)} ${cx+w*k},${mix(yr,mu,.82)-d} ${xr+l},${yr}`,D=(d,l)=>` C${cx+w*mix(.86,1.02,r)},${mix(yr,md,.64)+d} ${cx+w*.5},${md+d} ${cx},${md+d} C${cx-w*.5},${md+d} ${cx-w*mix(.86,1.02,r)},${mix(yl,md,.64)+d} ${xl-l},${yl} Z`;
 // llavis: molt suaus, del to de la pell
 const lt=mix(1.5,3.6,o),lb=mix(3.4,6.2,o),lip=new Path2D(T(lt,1.5)+D(lb,1.5));fillP(c,lip,'rgba(214,137,112,.62)');
 {c.save();c.clip(lip);c.fillStyle='rgba(255,226,206,.4)';c.beginPath();c.ellipse(cx,md+lb*.62,w*.42,1.7,0,0,TAU);c.fill();c.restore()}
 const p=new Path2D(T(0,0)+D(0,0));
 if(h>.5){fillP(c,p,'#6a2624');c.save();c.clip(p);const g=c.createLinearGradient(0,mu,0,md+1);g.addColorStop(0,'#4c1618');g.addColorStop(.65,'#702a29');g.addColorStop(1,'#84393a');c.fillStyle=g;c.fill(p);const tg=clamp((h-5)/8);if(tg>0){c.fillStyle=`rgba(214,114,106,${tg})`;c.beginPath();c.ellipse(cx,md+h*.16+(m.t?-h*.22:0),w*.6,h*.42,0,0,TAU);c.fill();c.fillStyle=`rgba(232,144,134,${tg*.7})`;c.beginPath();c.ellipse(cx,md+h*.13+(m.t?-h*.22:0),w*.3,h*.25,0,0,TAU);c.fill()}c.restore();c.strokeStyle='#8f4a3b';c.lineWidth=1.8;c.stroke(new Path2D(`M${xl},${yl}`+D(0,0).replace(/^ C/,' M'+xr+','+yr+' C').replace(' Z','')))}
 line(c,T(0,0),ML,mix(3.8,3,o));
 const a=.8*(1-r);if(a>.05){c.globalAlpha=a;line(c,`M${xl-6},${yl-6} Q${xl-10},${yl} ${xl-5},${yl+6} M${xr+6},${yr-6} Q${xr+10},${yr} ${xr+5},${yr+6}`,'#d99a7b',2.4);c.globalAlpha=1}
 const ly=Math.max(554,md+17);line(c,`M${cx-16},${ly} Q${cx},${ly+4.5} ${cx+16},${ly}`,'#d3957a',3.2)}
function drawHead(c,o){const yaw=clamp(o.yaw||0,-.44,.44),pit=clamp(o.pitch||0,-.3,.3),ST=1+.035*Math.min(1,Math.abs(yaw)/.4),bl=o.blink||0,sm=o.smile||0,m=o.mouth;
 FX.setTransform(1,0,0,1,0,0);FX.clearRect(0,0,HW*2,HH*2);FX.setTransform(2,0,0,2,-HX0*2,-HY0*2);FX.imageSmoothingQuality='high';FX.drawImage(PIX,HX0,HY0);
 // iris (mirada)
 const gx=(o.lx||0)*7.5,gy=(o.ly||0)*4;[[453.5,1],[567.5,1]].forEach(([ex],i)=>{const s=i?1:1;const E=new Path2D(`M${ex-27},423 L${ex-21},414.5 L${ex-13},410.5 L${ex},409 L${ex+12},410.5 L${ex+21},415 L${ex+27},423.5 L${ex+18},428.8 L${ex+4},430.8 L${ex-10},430.3 L${ex-20},427.8 Z`);FX.save();FX.clip(E);FX.drawImage(IRIS,i*32,0,32,32,ex-16+gx,417.5-16+gy,32,32);FX.fillStyle='rgba(60,40,34,.16)';FX.fillRect(ex-30,404,60,9);FX.restore();
  // parpelles
  const q=clamp((o.wink&&i?Math.max(bl,o.wink):bl)+(o.squint||0)*.3);if(q>.02){const yl=mix(407,430,q);FX.fillStyle=LID;FX.beginPath();FX.moveTo(ex-29,421);FX.bezierCurveTo(ex-20,400,ex+20,400,ex+29,421.5);FX.bezierCurveTo(ex+20,mix(404,434,q),ex-20,mix(404,434,q),ex-29,421);FX.fill();line(FX,`M${ex-28},${mix(421,423,q)} C${ex-19},${mix(403,434,q)} ${ex+19},${mix(403,434,q)} ${ex+28},${mix(422,424,q)}`,LASH,4.4);if(q>.6){line(FX,`M${ex-20},409 C${ex-10},404 ${ex+10},404 ${ex+20},409`,'#dca284',2.4)}}});
 // celles: capa pròpia, pugen, baixen i s'inclinen
 {const b=(o.brow||0)*7,bT=(o.browT||0)*.16,bA=(o.browA||0)*8;for(const k of[-1,1]){const cx=512+k*62,dy=clamp(b+(k>0?bA:-bA*.35),-2.5,17);FX.save();FX.translate(cx,382-dy);FX.rotate(k*bT);FX.scale(1,1+Math.max(0,dy)*.008);FX.translate(-cx,-382);if(k>0){FX.translate(1024,0);FX.scale(-1,1)}FX.lineJoin='round';FX.lineWidth=1.7;FX.strokeStyle='#2f1a0e';FX.fillStyle='#4e382d';FX.fill(BRP);FX.stroke(BRP);line(FX,'M484.5,379.5 Q488,384 488.6,391','rgba(110,66,44,.75)',1.3);FX.restore()}}
 // boca
 if(sm<.45)mouthDraw(FX,sm>0?{...m,w:m.w+sm*20,s:mix(m.s,1.4,sm*2)}:m);else{const k=mix(.86,1,(sm-.45)/.55);FX.save();FX.translate(512,522);FX.scale(k,mix(.6,1,(sm-.45)/.55));FX.translate(-512,-522);FX.drawImage(SMILE,HX0,HY0);FX.restore()}
 const S=FX.getImageData(0,0,HW*2,HH*2),D=OX.createImageData(HW*2,HH*2),sd=S.data,dd=D.data,W2=HW*2,cy=Math.cos(yaw),sy=Math.sin(yaw),sp=Math.sin(pit),EXT=20*Math.min(1,Math.abs(yaw)/.42),brow=(o.brow||0)*7,bT=(o.browT||0)*6,bA=(o.browA||0)*8,wd=(o.wide||0)*.2,brw=brow||bT||bA,jw=(o.jaw||0),ZN=30;
 for(let v=0;v<HH*2;v++){const Yp=v/2;for(let u=0;u<W2;u++){const Xp=(u/2+HX0-CX)/ST;let x=Xp,y=Yp,z=0;
   if(yaw||pit){for(let k=0;k<9;k++){z=dep(x+CX-HX0,y);{const hs=yaw?clamp((235-y)/50)*EXT:0,ax=-Math.sign(yaw)*x;x=(Xp+Math.sign(yaw)*hs*(ax>40?ease.sin(clamp((ax-40)/110)):0)-(z-ZN)*sy)/cy}y=Yp+(z-ZN)*sp*.9}}
   const ya=y+HY0;// celles: desplaçament local
   if(wd){const X=x<0?-57:57,d=((x-X)/36)**2+((ya-419)/25)**2;if(d<1){const k=1-wd*(1-d)*(1-d);x=X+(x-X)*k;y=(419+(ya-419)*k)-HY0}}
   // mandíbula: baixa en obrir la boca
   if(jw&&ya>540){const g=clamp((ya-540)/60);y-=jw*g*clamp(1.4-Math.abs(x)/105)}
   const sx_=(x+CX-HX0)*2,sy_=y*2;const i=Math.floor(sx_),j=Math.floor(sy_);if(i<0||j<0||i>=W2-1||j>=HH*2-1)continue;const a=sx_-i,b=sy_-j,p=(j*W2+i)*4,q=p+W2*4,w0=(1-a)*(1-b),w1=a*(1-b),w2=(1-a)*b,w3=a*b;
   const A0=sd[p+3]*w0,A1=sd[p+7]*w1,A2=sd[q+3]*w2,A3=sd[q+7]*w3,A=A0+A1+A2+A3;if(A<1)continue;const r=(v*W2+u)*4;dd[r]=(sd[p]*A0+sd[p+4]*A1+sd[q]*A2+sd[q+4]*A3)/A;dd[r+1]=(sd[p+1]*A0+sd[p+5]*A1+sd[q+1]*A2+sd[q+5]*A3)/A;dd[r+2]=(sd[p+2]*A0+sd[p+6]*A1+sd[q+2]*A2+sd[q+6]*A3)/A;dd[r+3]=A}}
 OX.putImageData(D,0,0);
 c.imageSmoothingQuality='high';c.drawImage(OC,HX0,HY0,HW,HH)}

/* ---- personatge sencer ---- */
const HIPY=-963,NECK=-1588,LEG=446,ARM1=262,ARM2=236,HEADTOP=-2002,SHX=222,SHY=126,OLDS=V(136,-1268),AK=(ARM1+ARM2)/426;
function drawNoi(c,P){const s=P.s,tr=P.turn||0,at=Math.abs(tr),dir=tr<0?-1:1;c.save();c.translate(P.x,P.y);
 c.fillStyle='rgba(20,20,18,.13)';c.beginPath();{const fa=(P.footL||{x:-88}).x,fb=(P.footR||{x:88}).x,mdl=at>.35?(fa+fb)/2+30*dir:0;c.ellipse(mix(0,mdl,clamp(at*1.4))*s,6,(mix(262,150,at)+at*Math.abs(fa-fb)*.42)*s*(P.air?1-P.air*.4:1),25*s,0,0,TAU)};c.fill();c.translate(0,-(P.jump||0)*s);c.scale(s,s);
 const hy=HIPY+(P.hip||0),hx=P.hx||0,lean=P.lean||0,TL=HIPY-NECK,nk=V(hx+Math.sin(lean)*TL,hy-Math.cos(lean)*TL);
 const hw=mix(78,22,at),sw=mix(SHX,112,at),roll=P.roll||0,sa=lean+roll;
 const leg=(f,sx,dark,k)=>{const A=V(hx+sx,hy),B=V(f.x,f.y-73),z=ik(A,B,LEG,LEG,k<0?1:-1),y=ik(A,B,LEG,LEG,-dir),mx=(A.x+z.e.x)/2,my=(A.y+z.e.y)/2,w=ease.sin(clamp((at-.1)/.6)),q={e:z.e,j:V(mix(mix(mx,z.j.x,.38),y.j.x,w),mix(mix(my,z.j.y,.38),y.j.y,w))},sd=at>.35?dir:k;
  const dk=dark?clamp((at-.35)/.4):0;if(dk<1)drawLeg(c,A,q.j,q.e,(f.r||0)*dir,sd,false,f.b||0);if(dk>0){c.save();c.globalAlpha=dk;drawLeg(c,A,q.j,q.e,(f.r||0)*dir,sd,true,f.b||0);c.restore()}};
 const sh=k=>{const o=P[k<0?'armL':'armR']||{};const b=V(nk.x+Math.cos(sa)*sw*k-Math.sin(lean)*SHY,nk.y+Math.cos(lean)*SHY+Math.sin(sa)*sw*k);if(o.t){const d=clamp((b.y+60-o.t.y)/520)*clamp(1-at*2);b.y-=d*30+(P.shrug||0)*26;b.x-=k*d*18}return b};
 const arm=(o,k)=>{if(!o)return;const S=sh(k);if(!o.noblend){const ww=mix(1,.66,at),lx=k*128*ww,ly=26.4+k*28*roll,cl_=Math.cos(lean),sl_=Math.sin(lean),dx=k*.927*ww,dy=.376,dl=Math.hypot(dx,dy);o={...o,sp:{p:V(nk.x+lx*cl_-ly*sl_,nk.y+lx*sl_+ly*cl_),d:V((dx*cl_-dy*sl_)/dl,(dx*sl_+dy*cl_)/dl),...(at<.2?(()=>{const X=k*230,Y=88+k*150*roll,ux=k*.46,uy=.888;return{c:V(nk.x+X*cl_-Y*sl_,nk.y+X*sl_+Y*cl_),u:V(ux*cl_-uy*sl_,ux*sl_+uy*cl_)}})():{})}}}let j,e;
  if(o.t&&o.m){const w=o.mw,aj=V(S.x+Math.cos(o.m[0])*ARM1,S.y+Math.sin(o.m[0])*ARM1),ae=V(aj.x+Math.cos(o.m[1])*ARM2,aj.y+Math.sin(o.m[1])*ARM2),T=V(mix(o.t.x,ae.x,w),mix(o.t.y,ae.y,w));if(o.b!=null){const q=ikb(S,T,o.b);RED[k]=drawArm(c,S,q.j,q.e,{shade:k,torso:TOR,...o});return}let q=ik(S,T,ARM1,ARM2,1);const q2=ik(S,T,ARM1,ARM2,-1),sc=u=>w*Math.hypot(u.j.x-aj.x,u.j.y-aj.y)-(1-w)*(u.j.y+k*u.j.x*.6);if(sc(q2)<sc(q))q=q2;j=q.j;e=q.e}
  else if(o.d){j=V(S.x+o.d[0],S.y+o.d[1]);e=V(S.x+o.d[2],S.y+o.d[3])}
  else if(o.t){let q=ik(S,o.t,ARM1,ARM2,1);const q2=ik(S,o.t,ARM1,ARM2,-1);if(o.bend?o.bend<0:q2.j.y+k*q2.j.x*.6>q.j.y+k*q.j.x*.6)q=q2;j=q.j;e=q.e}
  else{j=V(S.x+Math.cos(o.a[0])*ARM1,S.y+Math.sin(o.a[0])*ARM1);e=V(j.x+Math.cos(o.a[1])*ARM2,j.y+Math.sin(o.a[1])*ARM2)}drawArm(c,S,j,e,{shade:k,torso:TOR,...o})};
 let TOR=null;const RED={};const far=dir>0?'R':'L',near=far==='R'?'L':'R',kk={L:-1,R:1};
 if(at>.35)arm({...P['arm'+far],noblend:true,far:clamp((at-.2)/.5)},kk[far]);
 if(at>.35){leg(P['foot'+far],kk[far]*hw,true,kk[far]);leg(P['foot'+near],kk[near]*hw,false,kk[near])}else{leg(P.footL||{x:-88,y:0},-hw,false,-1);leg(P.footR||{x:88,y:0},hw,false,1)}
 c.save();c.translate(nk.x,nk.y);c.rotate(lean);const w=mix(1,.66,at),len=TL,px=tr*24,r2=roll*150;
 // coll (cos)
 const cz=mix(1,.86,at),nx=q=>px+q*cz,neck=new Path2D(`M${nx(-66)},-135 L${nx(-79)},-66 C${nx(-80)},-20 ${nx(-88)},10 ${nx(-94)},40 L${nx(94)},40 C${nx(88)},10 ${nx(80)},-20 ${nx(79)},-66 L${nx(66)},-135 Z`);OL(c,neck,C.skinL,4.4);fillP(c,neck,C.skin);c.save();c.clip(neck);fillP(c,new Path2D(`M${nx(-90)},-46 C${nx(-54)},34 ${nx(54)},34 ${nx(90)},-46 L${nx(90)},-150 L${nx(-90)},-150 Z`),C.skinD);c.restore();
 const by=P.breath||0,clo=P.cloth||0,ch=P.lift||0,t=new Path2D(`M${-96*w},14 C${-170*w},${44-r2*.4} ${-214*w},${54-r2} ${-240*w},${92-r2} C${-246*w},180 ${-206*w-by},300 ${-190*w},${len-110} C${-184*w+clo*.6},${len-60+ch*.5} ${-188*w+clo*.9},${len-10+ch} ${-194*w+clo},${len+42+ch} C${-70*w+clo*1.1},${len+60+ch*.8} ${70*w+clo*1.1},${len+60+ch*.8} ${194*w+clo},${len+42+ch} C${188*w+clo*.9},${len-10+ch} ${184*w+clo*.6},${len-60+ch*.5} ${190*w},${len-110} C${206*w+by},300 ${246*w},180 ${240*w},${92+r2} C${214*w},${54+r2} ${170*w},${44+r2*.4} ${96*w},14 C60,110 -60,110 ${-96*w},14 Z`);
 TOR=new Path2D();TOR.addPath(t,new DOMMatrix().translate(nk.x,nk.y).rotate(lean*180/Math.PI));OL(c,t,C.shirtL,4.4);fillP(c,t,C.shirt);c.save();c.clip(t);const g=c.createLinearGradient(-200*w,0,230*w,0);g.addColorStop(0,'rgba(255,255,255,0)');g.addColorStop(.3,'rgba(255,255,255,0)');c.fillStyle=g;c.fillRect(-300,0,600,len+80);
 fillP(c,new Path2D(`M${262*w},176 C${208*w},300 ${122*w},380 ${140*w},${len+80} L${300*w},${len+80} L${300*w},176 Z`),C.shirtS);
 fillP(c,new Path2D(`M${-196*w},${len-190} C${-120*w},${len-150} ${-90*w},${len-90} ${-84*w+clo*1.3},${len-20} C${-110*w},${len-80} ${-140*w},${len-120} ${-196*w},${len-150} Z M${-196*w},${len+14} C-60,${len+34} 60,${len+34} ${196*w},${len+14} L220,${len+90} L-220,${len+90} Z`),C.shirtS);
 line(c,`M${-190*w},${len-176} C${-130*w},${len-146} ${-100*w},${len-96} ${-88*w+clo*1.3},${len-26} M${186*w},${len-230} C${130*w},${len-190} ${112*w},${len-130} ${116*w+clo*1.3},${len-50}`,C.shirtL,3);c.restore();
 const COLL=nomes=>{ // tapeta, botons i coll del polo (traçat de la il·lustració)
 c.save();c.translate(px,0);c.scale(mix(1,.86,at),1);
 if(!nomes){fillP(c,new Path2D('M-22,112 L-20,268 L18,268 L20,112 Z'),C.shirt);line(c,'M0,112 C-14,132 -20,152 -20,176 L-20,268 L18,268 C17,200 18,140 26,112',C.shirtL,3.6);line(c,'M-19,256 L17,256',C.shirtS,2.6);for(const y of[158,214]){c.beginPath();c.arc(-1,y,7.5,0,TAU);c.fillStyle='#fff';c.fill();c.lineWidth=3;c.strokeStyle=C.shirtL;c.stroke()}}
 const vn=new Path2D('M-84,-10 C-72,36 -46,62 -22,74 L0,112 L26,76 C52,58 74,30 86,-10 L70,-60 L-70,-60 Z');if(!nomes){c.save();c.clip(vn);c.fillStyle=C.skin;c.fillRect(-100,-70,200,190);fillP(c,new Path2D('M-90,-46 C-54,34 54,34 90,-46 L90,-150 L-90,-150 Z'),C.skinD);fillP(c,new Path2D('M-30,72 L0,96 L30,72 L10,120 L-10,120 Z'),C.skinS);c.restore();}
 const cl=new Path2D('M-84,-38 C-104,-32 -112,-2 -126,15 C-128,50 -118,84 -104,108 C-84,96 -70,72 -48,73 C-42,72 -34,74 -28,78 L0,112 L-18,72 C-46,62 -72,34 -82,-2 C-88,-14 -88,-28 -84,-38 Z'),cr=new Path2D('M82,-38 C104,-32 112,-2 126,15 C128,50 118,84 104,108 C84,96 70,72 56,73 L46,74 L46,94 C28,98 12,108 0,122 L0,112 L18,80 C46,62 70,34 80,-2 C86,-14 86,-28 82,-38 Z');
 c.save();c.translate(4,9);fillP(c,cl,'rgba(150,165,182,.45)');fillP(c,cr,'rgba(150,165,182,.45)');c.restore();
 for(const q of[cl,cr]){OL(c,q,C.shirtL,2.6);fillP(c,q,C.shirt)}fillP(c,new Path2D('M82,-38 C104,-32 112,-2 126,15 L127,34 C112,18 96,4 84,14 C82,4 84,-18 82,-38 Z'),'#ccd6e0');c.restore();};COLL();c.restore();
 c.save();c.translate(nk.x+tr*22,nk.y-6);c.rotate(lean*.35+(P.tilt||0));c.translate(-512,-619);drawHead(c,P);c.restore();
 P.mid&&P.mid(c);if(at>.35){arm(P['arm'+near],kk[near]);c.save();c.translate(nk.x,nk.y);c.rotate(lean);COLL(1);c.restore()}else(P.order||['L','R']).forEach(q=>arm(P['arm'+q],kk[q]));if(!P.nocoll){c.save();c.translate(nk.x,nk.y);c.rotate(lean);COLL(1);c.restore()}if(P.over)P.over(c,RED[-1],RED[1]);c.restore()}

/* caminar amb captura de moviment (CMU 02_01) */
function walkRow(p){p=((p%1)+1)%1*64;const i=Math.floor(p),u=p-i,a=WALK.leg[i%64],b=WALK.leg[(i+1)%64];return a.map((v,k)=>mix(v,b[k],u))}
const LL=LEG*2*.997;
// un peu: turmell (x,z), gir r i flexió de la punta b; pts = punts de la sola respecte del turmell
const SOLE=[[-42*1.22,60*1.22],[54*1.22,60*1.22]],TOE=[108*1.22,60*1.22];
function footAt(p){const q=walkRow(p),r=clamp(q[2],-.32,1.0),b=clamp((r-.06)*.95,0,.75);let low=-1e9;for(const[x,y]of SOLE)low=Math.max(low,x*Math.sin(r)+y*Math.cos(r));if(b<.02){low=Math.max(low,TOE[0]*Math.sin(r)+TOE[1]*Math.cos(r))}const d=Math.hypot(q[0],q[1]),k0=clamp((d-.82)/.12),kk=k0*k0*(3-2*k0),f=mix(d,1-(1-d)*.26,kk)/d;return{x:q[0]*LL*f,z:q[1]*LL*f,r,b,low}}
// punt de contacte (taló, planta o punta) en x: serveix per saber quant avança el cos sense que el peu llisqui
const contactX=f=>{const t=clamp((f.r+.12)/.3);return f.x+mix(SOLE[0][0]*Math.cos(f.r)-SOLE[0][1]*Math.sin(f.r),SOLE[1][0]*Math.cos(f.r)-SOLE[1][1]*Math.sin(f.r),t)};
const ADV=(()=>{const N=256,o=[0];for(let i=0;i<N;i++){const p=i/N,q=(i+1)/N,g=[0,.5].map(k=>{const A=footAt(p+k),B=footAt(q+k);return{h:A.z+A.low,d:contactX(A)-contactX(B)}});const w=1/(1+Math.exp(-(g[0].h-g[1].h)/9));o.push(o[i]+Math.max(0,g[0].d*w+g[1].d*(1-w)))}return o})(),STRIDE=ADV[256];
const advance=p=>{const n=Math.floor(p),u=(p-n)*256,i=Math.min(255,u|0);return n*STRIDE+mix(ADV[i],ADV[i+1],u-i)};
const HIPS=(()=>{const N=128,o=[];for(let i=0;i<N;i++){const A=footAt(i/N),B=footAt(i/N+.5);o.push(Math.max(A.z+A.low,B.z+B.low))}return o.map((_,i)=>{let v=0,W=0;for(let k=-5;k<=5;k++){const g=Math.exp(-k*k/10);v+=o[(i+k+N)%N]*g;W+=g}return v/W})})();
function walk(ph,dir=1){const u=(((ph%1)+1)%1)*128,i=u|0,low=mix(HIPS[i%128],HIPS[(i+1)%128],u-i),A=footAt(ph),B=footAt(ph+.5),hip=(-HIPY)-low;// la sola toca terra (y=0)
 const g=q=>{let y=q.z-low+73;const over=q.z+q.low-low;if(over>0)y-=over;return{x:dir*q.x,y,r:q.r,b:q.b}};const a=walkRow(ph),b=walkRow(ph+.5),arm=r=>[Math.PI/2-dir*r[3]*1.12,Math.PI/2-dir*(r[4]*.95+.05)];return{near:g(A),far:g(B),hip,armN:arm(a),armF:arm(b),lean:dir*.045}}
function talkAt(t,k){const a=TALK[k],p=clamp(t*30,0,a.length-1.01),i=p|0,u=p-i;return typeof a[0]==='number'?mix(a[i],a[i+1],u):a[i].map((v,n)=>mix(v,a[i+1][n],u))}
/* boca: del text en castellà a formes, repartint les lletres dins de cada paraula */
const VIS={a:{w:30,h:27,r:.42,s:.45},e:{w:33,h:17,r:.18,s:.7},i:{w:35,h:10,r:.04,s:.95},o:{w:21,h:24,r:1,s:.05},u:{w:15,h:13,r:1,s:0},m:{w:30,h:0,r:.1,s:.35},f:{w:31,h:3,r:.1,s:.5},c:{w:31,h:9,r:.2,s:.55},l:{w:30,h:14,r:.25,s:.5,t:1}},REST={w:35,h:0,r:0,s:.95};
function buildVis(words){const ev=[];for(const[a,b,txt]of words){const L=txt.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g,'').replace(/qu(?=[ei])/g,'k').replace(/gu(?=[ei])/g,'g').replace(/ll/g,'y').replace(/ch/g,'x').replace(/[^a-z ]/g,'').replace(/h/g,'');
  const u=[...L].filter(x=>x!==' ').map(x=>[x,'aeiou'.includes(x)?1.7:'mbp'.includes(x)?1:.75]);const T=u.reduce((s,x)=>s+x[1],0);let t=a;for(const[x,w]of u){const d=(b-a)*w/T;const v='aeiou'.includes(x)?VIS[x]:'mbp'.includes(x)?VIS.m:'fv'.includes(x)?VIS.f:x==='y'?VIS.i:x==='l'||x==='n'||x==='d'||x==='t'?VIS.l:VIS.c;ev.push([t,t+d,v]);t+=d}}return ev}
function mouthAt(ev,t){const at=q=>{const e=ev.find(x=>q>=x[0]&&q<x[1]);return e?e[2]:REST};let o={w:0,h:0,r:0,s:0,t:0},W=0;
 // coarticulació: la forma s'avança una mica al so i passa suaument d'una lletra a l'altra
 for(let k=-8;k<=8;k++){const v=at(t+.035+k*.012),g=Math.exp(-k*k/17);for(const n in o)o[n]+=(v[n]||0)*g;W+=g}for(const n in o)o[n]/=W;
 // l'obertura segueix el volum real de la veu
 if(typeof ENV!=='undefined'){const f=q=>ENV[clamp(Math.round(q*60),0,ENV.length-1)]||0,e=t<0||t>21.3?0:(f(t)+f(t+.017)+f(t+.034))/3;o.h*=.28+.85*e}
 // la p, la b i la m tanquen de debò els llavis
 let c0=0;for(let k=-3;k<=3;k++)if(at(t+.03+k*.01)===VIS.m)c0+=Math.exp(-k*k/3);o.h*=1-clamp(c0/2.6);return o}
let BL=[];const blinkAt=t=>{for(const b of BL){const d=t-b;if(d>=0&&d<.2)return d<.06?d/.06:d<.11?1:1-(d-.11)/.09}return 0};
