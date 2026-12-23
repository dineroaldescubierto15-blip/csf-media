#!/usr/bin/env python3
"""Recortes del personaje (busto, fondo transparente) para portadas, carruseles y destacadas → generator/portada/noi/<pose>.webp
Mismo dibujo que los Reels (generator/personaje/motor.js). Uso: python3 generator/portada/poses.py"""
import base64, io, json, pathlib, sys
R0 = pathlib.Path(__file__).resolve().parent.parent; sys.path.insert(0, str(R0 / "personaje"))
import render as R
from PIL import Image
from playwright.sync_api import sync_playwright
JS = """()=>{const out={},W=1500,H=1500;
const base=(o={})=>({x:0,y:0,s:1,turn:0,hx:0,cloth:0,lift:0,lean:0,roll:0,hip:0,jump:0,air:0,breath:0,yaw:0,pitch:0,tilt:0,lx:0,ly:0,smile:1,squint:.35,brow:.6,browT:0,browA:0,wide:0,wink:0,blink:0,mouth:{w:35,h:0,r:0,s:.95,a:0},jaw:0,footL:{x:-92,y:0,r:0},footR:{x:92,y:0,r:0},
 armL:{t:LD,hand:HAND.relax,b:-.5,m:[1.5,1.5],mw:0},armR:{t:RD,hand:HAND.relax,b:.5,m:[1.5,1.5],mw:0},...o});
const mk1=(n,o)=>{const k=mk(W,H),old=c;c=k.getContext('2d');c.imageSmoothingQuality='high';c.save();c.translate(W/2,520);c.scale(1.15,1.15);c.translate(0,1790);drawNoi(c,base(o));c.restore();c=old;out[n]=k.toDataURL('image/png').split(',')[1]};
const m=(a=0,s=.95)=>({w:35,h:0,r:0,s,a});
mk1('sonrie',{tilt:.03,yaw:-.05});
mk1('moneda',{tilt:.06,yaw:.1,lx:.25,armR:{t:V(402,-1500),hand:HAND.pinch,b:.35,m:[1.5,1.5],mw:0,ha:-1.9,hw:1,fl:1,front:(cx,p,an,g)=>{const o=c;c=cx;coin(g.x+10,g.y-66,98);c=o}}});
mk1('senala',{tilt:-.04,yaw:.06,brow:1,wide:.2,armR:{t:V(392,-1560),hand:HAND.point,b:.35,m:[1.5,1.5],mw:0,ha:-1.57,hw:1}});
mk1('sorpresa',{smile:0,squint:0,brow:1.6,wide:.95,browT:.2,mouth:{w:24,h:34,r:.9,s:0,a:0}});
mk1('duda',{smile:0,squint:.2,brow:.35,browT:.7,browA:1,tilt:-.07,yaw:-.08,lx:.5,ly:-.5,mouth:m(.5,.1)});
mk1('complice',{smile:0,squint:.25,browA:.9,brow:.3,browT:-.4,tilt:.05,mouth:m(.9)});
mk1('serio',{smile:0,squint:.2,brow:-.1,browT:-.5,mouth:m(0,-.15)});
mk1('alegria',{brow:.9,wide:.25,tilt:.04,armL:{t:V(-420,-1560),hand:HAND.fist,b:-.35,m:[1.5,1.5],mw:0,ha:-1.57,hw:1},armR:{t:V(420,-1560),hand:HAND.fist,b:.35,m:[1.5,1.5],mw:0,ha:-1.57,hw:1}});
mk1('saluda',{tilt:.05,yaw:.05,armR:{t:V(410,-1540),hand:HAND.open,b:.35,m:[1.5,1.5],mw:0,ha:-1.57,hw:1}});
return out}"""
if __name__ == "__main__":
    pl = R.plan(json.load(open(R0 / "specs/prova-personatge_laborables.json")), None, None); O = R0 / "portada/noi"
    with sync_playwright() as p:
        b, pg = R.abre(pl, p)
        for n, x in pg.evaluate(JS).items():
            im = Image.open(io.BytesIO(base64.b64decode(x))).convert("RGBA"); im = im.crop((0, 0, 1500, 1430)); im.save(O / f"{n}.webp", quality=92, method=6)
        b.close()
    print("OK", sorted(q.name for q in O.glob("*.webp")))
