import sys,json,base64,io
sys.path.insert(0,'/home/user/csf-media/generator/personaje')
import render as R
from playwright.sync_api import sync_playwright
O=sys.argv[1]+'/'  # carpeta de salida
pl=R.plan(json.load(open('/home/user/csf-media/generator/specs/prova-personatge_laborables.json')),None,None)
JS=r"""()=>{const out=[],N=1080,G='#F4C542',K='#0A0A0A',W='#FFFFFF',CR='#E7E7E3';
const m=(a=0,s=.95)=>({w:35,h:0,r:0,s,a});
const base=(o={})=>({x:0,y:0,s:1,turn:0,hx:0,cloth:0,lift:0,lean:0,roll:0,hip:0,jump:0,air:0,breath:0,yaw:0,pitch:0,tilt:0,lx:0,ly:0,smile:1,squint:.3,brow:.7,browT:0,browA:0,wide:0,wink:0,blink:0,mouth:m(),jaw:0,footL:{x:-92,y:0,r:0},footR:{x:92,y:0,r:0},armL:{t:LD,hand:HAND.relax,b:-.5,m:[1.5,1.5],mw:0},armR:{t:RD,hand:HAND.relax,b:.5,m:[1.5,1.5],mw:0},...o});
const withC=(k,f)=>{const old=c;c=k.getContext('2d');c.imageSmoothingQuality='high';f(k);c=old;return k};
const noi=(cx,cy,s,o,top)=>withC(mk(N,N),()=>{c.save();c.translate(cx,cy);c.scale(s,s);c.translate(0,1780);drawNoi(c,base(o));top&&top();c.restore()});
const tint=(k,col)=>withC(mk(N,N),()=>{c.drawImage(k,0,0);c.globalCompositeOperation='source-in';c.fillStyle=col;c.fillRect(0,0,N,N)});
const stick=(k,col,w)=>{const t=tint(k,col);for(let i=0;i<72;i++){const a=i/72*TAU;c.drawImage(t,Math.cos(a)*w,Math.sin(a)*w)}c.drawImage(k,0,0)};
const fill=(a,b=a,y=480)=>{const g=c.createRadialGradient(540,y,40,540,y,780);g.addColorStop(0,a);g.addColorStop(1,b);c.fillStyle=g;c.fillRect(0,0,N,N)};
const rays=(a,b,n,cy=520)=>{c.fillStyle=a;c.fillRect(0,0,N,N);c.fillStyle=b;for(let i=0;i<n;i++){const t=i/n*TAU;c.beginPath();c.moveTo(540,cy);c.lineTo(540+Math.cos(t)*1400,cy+Math.sin(t)*1400);c.lineTo(540+Math.cos(t+Math.PI/n)*1400,cy+Math.sin(t+Math.PI/n)*1400);c.fill()}};
const euro=(x,y,s,col)=>{c.fillStyle=col;c.font=`900 ${s}px Inter`;c.textAlign='center';c.textBaseline='middle';c.fillText('€',x,y+s*.04)};
const rr=(x,y,w,h,r)=>{c.beginPath();c.roundRect(x,y,w,h,r)};
const cal=(x,y,w,h,num,rot)=>{c.save();c.translate(x,y);c.rotate(rot);c.shadowColor='rgba(0,0,0,.3)';c.shadowBlur=30;c.shadowOffsetY=12;c.fillStyle=W;rr(-w/2,-h/2,w,h,w*.1);c.fill();c.shadowColor='transparent';c.fillStyle=K;rr(-w/2,-h/2,w,h*.27,[w*.1,w*.1,0,0]);c.fill();c.fillStyle=G;for(const q of[-.25,.25]){c.beginPath();c.arc(q*w,-h/2+h*.135,w*.055,0,TAU);c.fill()}c.fillStyle=K;c.font=`900 ${h*.56}px Inter`;c.textAlign='center';c.textBaseline='middle';c.fillText(num,0,h*.15);c.restore()};
const pic=f=>out.push(withC(mk(N,N),f).toDataURL('image/png').split(',')[1]);
// 1 primeríssim pla, vora blanca
pic(()=>{fill('#FFDB6B','#F2BC2C');stick(noi(540,590,2.25,{tilt:.05,yaw:-.06}),W,20)});
// 2 ulleres amb €
pic(()=>{fill('#1f1f1c',K);const k=noi(540,560,2.2,{squint:.3});stick(k,G,18);const L=[[408,553],[673,553]];for(const[x,y]of L){c.save();c.beginPath();c.ellipse(x,y,89,79,0,0,TAU);c.clip();c.fillStyle=G;c.fillRect(x-100,y-100,200,200);c.fillStyle='rgba(255,255,255,.5)';c.beginPath();c.moveTo(x-80,y-20);c.lineTo(x-20,y-90);c.lineTo(x+4,y-90);c.lineTo(x-80,y+12);c.fill();euro(x,y,112,K);c.restore()}});
// 3 calendari darrere
pic(()=>{fill('#FFDB6B','#F2BC2C');stick(noi(455,530,1.85,{tilt:-.05,yaw:.08,lx:.2}),W,16);cal(790,745,350,350,'31',.09)});
// 4 moneda a l'ull
pic(()=>{fill('#1f1f1c',K);stick(noi(540,575,2.15,{smile:0,browA:.9,brow:.4,mouth:m(.9)}),G,16);{coin(670,566,124)}});
// 5 meitat i meitat
pic(()=>{c.fillStyle=K;c.fillRect(0,0,N,N);c.fillStyle=G;c.beginPath();c.moveTo(620,0);c.lineTo(N,0);c.lineTo(N,N);c.lineTo(460,N);c.fill();stick(noi(540,570,2.1,{smile:0,squint:.25,browA:.9,brow:.3,browT:-.4,tilt:.05,mouth:m(.9)}),W,18)});
// 6 moneda gegant
pic(()=>{c.fillStyle=K;c.fillRect(0,0,N,N);c.fillStyle='#B07A12';c.beginPath();c.arc(540,540,520,0,TAU);c.fill();c.fillStyle=G;c.beginPath();c.arc(540,540,502,0,TAU);c.fill();c.strokeStyle='#B07A12';c.lineWidth=20;c.beginPath();c.arc(540,540,430,0,TAU);c.stroke();c.lineWidth=14;for(let i=0;i<40;i++){const a=i/40*TAU;c.beginPath();c.moveTo(540+Math.cos(a)*454,540+Math.sin(a)*454);c.lineTo(540+Math.cos(a)*486,540+Math.sin(a)*486);c.stroke()}c.save();c.beginPath();c.arc(540,540,502,0,TAU);c.clip();stick(noi(540,560,1.95,{}),K,12);c.restore()});
// 7 treu el cap d'una muntanya de monedes
pic(()=>{fill('#1f1f1c',K);stick(noi(540,500,1.8,{brow:1.2,wide:.3}),W,14);const P=[];for(let r=0;r<4;r++)for(let i=-1;i<9;i++)P.push([i*135+(r%2)*68,800+r*92+Math.abs(i-3.7)*-9]);P.forEach(([x,y],i)=>coin(x,y,86,1,(i*37%7-3)*.09))});
// 8 sorpresa amb raigs
pic(()=>{rays(G,'#FFE28A',14);stick(noi(540,570,2.15,{smile:0,squint:0,brow:1.6,wide:.95,browT:.2,mouth:{w:26,h:38,r:.9,s:0,a:0}}),K,16)});
// 9 anell de progrés del repte
pic(()=>{fill('#1f1f1c',K);c.lineCap='round';c.lineWidth=66;c.strokeStyle='#3a3a34';c.beginPath();c.arc(540,540,474,0,TAU);c.stroke();c.strokeStyle=G;c.beginPath();c.arc(540,540,474,-Math.PI/2,-Math.PI/2+TAU*.78);c.stroke();c.save();c.beginPath();c.arc(540,540,441,0,TAU);c.clip();c.drawImage(noi(540,545,1.8,{tilt:.04}),0,0);c.restore()});
// 10 moneda a la mà, gran
pic(()=>{fill('#FFDB6B','#F2BC2C');stick(noi(455,530,1.85,{tilt:-.05,yaw:.08,lx:.2}),W,16);c.fillStyle=W;c.beginPath();c.arc(795,740,196,0,TAU);c.fill();coin(795,740,176)});
return out}"""
with sync_playwright() as p:
    b,pg=R.abre(pl,p); pg.evaluate("document.fonts.load('900 40px Inter')")
    for i,x in enumerate(pg.evaluate(JS)): open(O+f'{i+1:02d}.png','wb').write(base64.b64decode(x))
    b.close()
from PIL import Image,ImageDraw,ImageFont
F=lambda z:ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-Bold.otf',z)
def cer(im,s):
    k=im.resize((s*3,s*3),1);m=Image.new('L',(s*3,)*2,0);ImageDraw.Draw(m).ellipse((0,0,s*3-1,s*3-1),fill=255);return k.resize((s,s),1),m.resize((s,s),1)
H=560;M=Image.new('RGB',(5*400,2*H),'#fff');d=ImageDraw.Draw(M)
for i in range(10):
    im=Image.open(O+f'{i+1:02d}.png').convert('RGB');X,Y=i%5*400,i//5*H
    d.rectangle((X+200,Y+420,X+385,Y+535),fill='#0c1014')
    d.text((X+16,Y+8),str(i+1),font=F(44),fill='#0A0A0A')
    for s,x,y in((330,45,40),(86,30,434),(40,140,457),(86,215,434),(40,325,457)):
        k,mm=cer(im,s);M.paste(k,(X+x,Y+y),mm)
M.save(O+'resum_10_opcions.png')
