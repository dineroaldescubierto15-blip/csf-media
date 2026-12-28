"""Interiores 3D del personaje (docs/personaje.md §6). El chico sigue siendo el dibujado: aquí solo se hacen el fondo y la mesa.
Uso: python interiores.py <nombre> sala|mesa <ancho=1800> <muestras=40> salida.png   (bpy 5.3; ~3 min por sala en 4 núcleos)
Después: python publicar.py <nombre> <carpeta con <nombre>_sala.png y <nombre>_mesa.png> → ../../personaje/fondos/
Coordenadas = las de generator/personaje/entornos.js (píxeles de escenario sobre la pared; y0 = distancia a la pared, prof = grosor, 1 = 100 px).
Letreros: la placa se deja vacía y el texto lo escribe entornos.js (`rotulo`), para poder cambiarlo en cada Reel."""
import sys,bpy,math,pathlib
sys.path.insert(0,str(pathlib.Path(__file__).resolve().parents[2]))
import blender3d as B
nom,capa,W,S,out=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]),sys.argv[5]
sc=B.reset();B.render_setup(sc,(W,round(W*2500/1800)),S);sc.view_settings.view_transform='Standard';sc.view_settings.look='None'
sc.render.image_settings.file_format='PNG'
def lin(h):
    v=[int(h[i:i+2],16)/255 for i in(1,3,5)];return tuple(((x+.055)/1.055)**2.4 if x>.04045 else x/12.92 for x in v)
M={}
def m(h,r=.6,metal=0,emi=0,bump=None):
    k=(h,r,metal,emi)
    if k not in M:
        M[k]=B.mat_principled(str(k),lin(h),r,metal,bump)
        if emi: b=M[k].node_tree.nodes['Principled BSDF'];b.inputs['Emission Color'].default_value=(*lin(h),1);b.inputs['Emission Strength'].default_value=emi
    return M[k]
P=lambda x,y:((x-540)/100,(1640-y)/100)
def fin(o,mat,bev=0,seg=4,smooth=True):
    o.data.materials.append(mat)
    if bev: d=o.modifiers.new('b','BEVEL');d.width=bev;d.segments=seg
    if smooth:
        for p in o.data.polygons:p.use_smooth=True
        if bev:o.modifiers.new('n','WEIGHTED_NORMAL')
    return o
def box(x,y,w,h,y0,prof,mat,bev=.04):# rectangle en píxels; y0 = distància a la paret, prof = gruix
    X,Z=P(x+w/2,y+h/2);bpy.ops.mesh.primitive_cube_add(size=1,location=(X,-(y0+prof/2),Z));o=bpy.context.object;o.scale=(w/100,prof,h/100);bpy.ops.object.transform_apply(scale=True);return fin(o,mat,bev)
def torn(pts,x,y,y0,mat,n=64):# perfil (radi,alçada) girat
    X,Z=P(x,y);vs=[];fs=[]
    for r,z in pts:
        for i in range(n):a=2*math.pi*i/n;vs.append((X+r*math.cos(a),-y0+r*math.sin(a),Z+z))
    for j in range(len(pts)-1):
        for i in range(n):fs.append((j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i))
    me=bpy.data.meshes.new('t');me.from_pydata(vs,[],fs);o=bpy.data.objects.new('t',me);bpy.context.collection.objects.link(o)
    bpy.context.view_layer.objects.active=o;return fin(o,mat)
def tub(a,b,r,mat):
    c=bpy.data.curves.new('c','CURVE');c.dimensions='3D';c.bevel_depth=r;s=c.splines.new('POLY');s.points.add(1);s.points[0].co=(*a,1);s.points[1].co=(*b,1);o=bpy.data.objects.new('c',c);bpy.context.collection.objects.link(o);c.materials.append(mat)
def taza(x,y,y0,col):
    torn([(0,.02),(.17,.02),(.23,.08),(.25,.2),(.26,.5),(.235,.5),(.22,.2),(.18,.08),(0,.06)],x,y,y0,m(col,.25));X,Z=P(x+30,y-26);bpy.ops.mesh.primitive_torus_add(major_radius=.13,minor_radius=.035,location=(X,-y0,Z),rotation=(math.pi/2,0,0));fin(bpy.context.object,m(col,.25))
def text(s,x,y,sz,y0,mat):
    X,Z=P(x,y);bpy.ops.object.text_add(location=(X,-y0,Z),rotation=(math.pi/2,0,0));o=bpy.context.object;o.data.body=s;o.data.size=sz;o.data.align_x='CENTER';o.data.align_y='CENTER';o.data.extrude=.01
    try:o.data.font=bpy.data.fonts.load(FONT)
    except Exception as e:print(e)
    o.data.materials.append(mat)
import glob;FONT=next(iter([f for f in glob.glob('/usr/share/fonts/**/*nter*old*.[to]tf',recursive=True) if 'talic' not in f]+glob.glob('/usr/share/fonts/**/DejaVuSans-Bold.ttf',recursive=True)),'')

def paret(col): box(-1400,-1400,3800,3040,-.2,.2,m(col,.9),0)
def socol(col='#f6f3ea'): box(-1400,1604,3800,36,0,.12,m(col,.5),.03)
def fusta(cols,sep='#8f6a40'):
    box(-1400,1642,3800,30,-.1,26,m(sep,.6),0).location.z-=.12
    for i in range(16):
        for j in range(-6,7):
            bpy.ops.mesh.primitive_cube_add(size=1,location=(j*4+(i%2)*2,-.45-i*.9,-.05));o=bpy.context.object;o.scale=(3.98,.88,.1);bpy.ops.object.transform_apply(scale=True);fin(o,m(cols[(i*3+j*5)%len(cols)],.42),.015,2)
def rajoles(a,b,junta,r=.3,p=1.7):
    box(-1400,1642,3800,30,-.1,26,m(junta,.7),0).location.z-=.12
    for i in range(9):
        for j in range(-9,10):
            bpy.ops.mesh.primitive_cube_add(size=1,location=(j*p,-p/2-i*p,-.05));o=bpy.context.object;o.scale=(p-.03,p-.03,.1);bpy.ops.object.transform_apply(scale=True);fin(o,m(b if (i+j)%5==0 else a,r),.012,2)
FUSTA=['#b89670','#c2a17b','#ad8b65','#bd9b74']
def finestra(x,y,w,h,edif,muntants=(),travesser=None,sol=None):
    box(x-18,y-18,w+36,h+36,0,.1,m('#fbf9f3',.45),.03);box(x,y,w,h,.08,.05,m('#d5e8f1',.5,0,.25),0)
    if sol: X,Z=P(*sol);bpy.ops.mesh.primitive_cylinder_add(radius=.42,depth=.02,location=(X,-.14,Z),rotation=(math.pi/2,0,0),vertices=64);fin(bpy.context.object,m('#fbeec0',.5,0,.5))
    for i,(a,bw,bh) in enumerate(edif):
        a0=max(a,x);a1=min(a+bw,x+w)
        if a1-a0<8: continue
        box(a0,y+h-bh,a1-a0,bh,.12+.03*(i%3),.04,m(['#c2ced4','#b1c0c8'][i%2],.8),.01)
        for r in range(int(bh/36)-1):
            for k in range(3):
                wx=a+12+k*(bw-16)/3
                if wx>x+4 and wx+14<x+w: box(wx,y+h-bh+16+r*36,13,18,.16+.03*(i%3),.012,m('#f2dc93' if (r*3+k*5+i)%6==0 else '#e3ecf0',.6,0,.15),0)
    for a in muntants: box(a-7,y,14,h,.08,.2,m('#fbf9f3',.45),.02)
    if travesser: box(x,travesser-6,w,12,.08,.17,m('#fbf9f3',.45),.02)
    for a,b,c,d,g in((x-18,y-18,18,h+36,.24),(x+w,y-18,18,h+36,.24),(x-1,y-17,w+2,17,.2),(x-1,y+h,w+2,17,.2)): box(a,b,c,d,.11,g,m('#fbf9f3',.45),.02)
    box(x-40,y+h+16,w+80,20,0,.55,m('#fbf9f3',.45),.04)
def planta(x,y,y0,s=1.,n=11):
    X,Z=P(x,y);torn([(0,0),(.55*s,0),(.72*s,1.1*s),(.78*s,1.1*s),(.78*s,1.3*s),(.68*s,1.3*s),(.64*s,1.1*s),(0,1.05*s)],x,y,y0,m('#c07a4c',.7))
    for i in range(n):
        a=i*2.4;bpy.ops.mesh.primitive_uv_sphere_add(radius=1,location=(X+math.cos(a)*.45*s,-y0+math.sin(a)*.4*s,Z+(2.3+(i%3)*.35)*s),rotation=(math.sin(a)*-.45,math.cos(a)*.45,a));o=bpy.context.object;o.scale=(.26*s,.07*s,1.15*s);fin(o,m(['#6f8f68','#85a37c'][i%2],.5))
def quadre(x,y,w,h,marc='#2f2d29'):
    box(x,y,w,h,0,.12,m(marc,.45),.03);box(x+12,y+12,w-24,h-24,.1,.03,m('#fbf8f0',.9),0)
def polilinia(pts,y0,r,mat):
    for (a,b),(c_,d_) in zip(pts,pts[1:]):
        A=P(a,b);C_=P(c_,d_);tub((A[0],-y0,A[1]),(C_[0],-y0,C_[1]),r,mat)
    for a,b in pts: X,Z=P(a,b);bpy.ops.mesh.primitive_uv_sphere_add(radius=r,location=(X,-y0,Z));fin(bpy.context.object,mat)
OR=('#F4C542',.5,0,.3)
def habitacion():
    paret('#f3efe6');socol();fusta(FUSTA);finestra(630,788,356,404,[[630,70,230],[706,60,300],[770,84,190],[860,60,270],[926,70,210]],(808,),985,(900,858))
    # cortines
    for x0,x1,s in((592,664,1),(952,1026,-1)):
        n=7
        for i in range(n): X,Z=P(x0+(x1-x0)*(i+.5)/n,748);bpy.ops.mesh.primitive_cylinder_add(radius=.068,depth=5,location=(X,-.62-.05*(i%2),Z-2.5));fin(bpy.context.object,m('#dccfb6',.95))
    A=P(566,744);C_=P(1054,744);tub((A[0],-.62,A[1]),(C_[0],-.62,C_[1]),.05,m('#8c7a5e',.4))
    box(-60,1010,300,20,0,.95,m('#a5733f',.45),.03)
    for a,h,w,q in((-44,96,30,'#35506f'),(-12,112,26,'#C9A03A'),(16,88,34,'#7d5a4a'),(52,104,24,'#8aa08a')): box(a,1010-h,w,h,.12,.7,m(q,.6),.03)
    planta(204,1010,.5,.3);quadre(20,788,172,132);polilinia([(48,886),(82,858),(110,868),(162,820)],.15,.035,m(*OR))
def cocina():
    paret('#ebe8df');rajoles('#dad7ce','#d0cdc3','#b9b6ac')
    for r in range(8):
        for i in range(-6,19): box(i*82+(r%2)*41+2,882+r*41,78,37,-.02,.07,m('#dfe8e6',.16),.018)
    for i in range(4):
        a=212+i*212;box(a-1,520,214,340,0,1.1,m('#e4e1d6',.5),.008);box(a+16,540,172,300,1.08,.05,m('#ece9df',.5),.02);box(a+(22 if i%2 else 168),770,12,52,1.12,.1,m('#a8a698',.3,.8),.02)
    box(200,1236,1300,404,0,2.0,m('#8fa39a',.5),.03);box(190,1208,1320,30,0,2.15,m('#f4f1e8',.25),.04)
    for i in range(5): box(224+i*212,1258,190,360,1.98,.06,m('#9db0a7',.5),.03);box(284+i*212,1284,70,11,2.03,.1,m('#e9e7df',.3,.6),.03)
    box(-90,770,262,870,0,2.2,m('#d5dadb',.28,.35),.12);box(-86,1062,254,8,2.18,.04,m('#8f999c',.5),0)
    for y,h in((910,120),(1110,170)): box(142,y,12,h,2.2,.16,m('#a9b1b3',.25,.8),.04)
    box(0,850,52,66,2.2,.02,m('#f4e3a4',.9),0);box(68,872,46,46,2.2,.02,m('#c6dbe6',.9),0)
    torn([(0,0),(.62,0),(.72,.08),(.74,.86),(.7,.86),(.68,.1),(0,.06)],715,1208,1.0,m('#47555e',.3,.2));torn([(.78,.86),(.78,.92),(.5,1.02),(.12,1.07),(.12,1.2),(0,1.22)],715,1208,1.0,m('#37434b',.3,.2))
    for s in(-1,1): X,Z=P(715,1208);bpy.ops.mesh.primitive_torus_add(major_radius=.12,minor_radius=.035,location=(X+s*.8,-1.0,Z+.62));fin(bpy.context.object,m('#37434b',.3,.2))
    taza(868,1208,1.0,'#c9604a');taza(958,1208,1.0,'#f7f4ec')
    A=P(850,906);C_=P(1090,906);tub((A[0],-.3,A[1]),(C_[0],-.3,C_[1]),.045,m('#a9b1b3',.25,.8))
    for a,q in((884,'#C9A03A'),(944,'#47555e'),(1004,'#b5774c')):
        A=P(a,906);tub((A[0],-.3,A[1]),(A[0],-.3,A[1]-.62),.04,m(q,.5));bpy.ops.mesh.primitive_uv_sphere_add(radius=1,location=(A[0],-.3,A[1]-.86));o=bpy.context.object;o.scale=(.17,.06,.28);fin(o,m(q,.5))
def oficina():
    paret('#e9e7e0');socol('#d9d6cc');fusta(['#b9b6ad','#c0bdb4','#b2afa6','#bcb9b0'],'#8d8a82')
    finestra(576,756,900,438,[[576,90,250],[676,70,340],[756,110,210],[876,80,300],[966,120,240]],(777,987))
    box(610,1286,900,24,.1,2.0,m('#c9a477',.4),.03)
    for x in(650,1012): box(x,1310,20,330,1.6,.2,m('#8f8f88',.4,.5),.03)
    box(796,1270,44,18,.7,.6,m('#22262b',.4),.03);box(812,1240,12,40,1.0,.1,m('#22262b',.4),.02);box(700,1120,236,146,1.05,.1,m('#22262b',.35),.04);box(712,1132,212,122,1.14,.02,m('#33505f',.3,0,.25),0);polilinia([(730,1228),(772,1192),(808,1208),(852,1164),(904,1150)],1.18,.03,m(*OR))
    taza(965,1286,1.0,'#c9604a');box(-96,1176,240,464,0,1.6,m('#aeb4b2',.4,.3),.05)
    for i in range(3): box(-82,1194+i*148,212,132,1.58,.06,m('#bfc5c3',.4,.3),.03);box(-6,1226+i*148,60,12,1.63,.1,m('#7c8380',.3,.7),.03)
    planta(84,1176,.8,.55);quadre(-80,800,250,172,'#a9aaa4')
    for a,h,q in((-44,42,'#b9c4ca'),(12,74,'#b9c4ca'),(68,108,'#F4C542')): box(a,952-h,38,h,.13,.05,m(q,.6),.01)
def banco():
    paret('#ebe6da');rajoles('#ddd7c8','#d2cbb9','#b9b19d',.18)
    for a in(-30,500,1030):
        X,Z=P(a+45,1640);torn([(.62,0),(.62,.3),(.5,.36),(.45,.42),(.43,9.6),(.5,9.7),(.6,9.9),(.6,10.2)],a+45,1640,.5,m('#e6e0cf',.6))
        for k in range(14): t=math.pi*(k/13);tub((X+math.cos(t)*.44,-.5-math.sin(t)*.44,.45),(X+math.cos(t)*.43,-.5-math.sin(t)*.43,9.6),.028,m('#d3ccb8',.7))
    box(626,764,372,100,0,.2,m('#0c0c0c',.3),.05)
    box(620,896,390,336,0,.1,m('#f5f1e6',.4),.03);box(636,910,358,322,.08,.05,m('#cfe1e8',.08,0,.15),0);box(808,910,14,322,.1,.14,m('#f5f1e6',.4),.02)
    box(590,1230,900,30,0,2.1,m('#8c7a5e',.3),.05);box(606,1258,880,382,0,1.8,m('#ab9a7c',.45),.03)
    for i in range(4): box(632+i*150,1286,128,326,1.78,.06,m('#b9a98c',.45),.04)
    box(774,1172,86,58,.9,.7,m('#f5f1e6',.4),.06)
    box(104,786,132,96,.5,.16,m('#22262b',.35),.05);A=P(170,786);tub((A[0],-.58,A[1]),(A[0],-.58,A[1]+12),.03,m('#d8d0bc',.6));planta(168,1640,1.5,1.15,13)
def supermercado():
    paret('#eeece6');rajoles('#dcdbd6','#d3d2cc','#bdbcb6',.2,1.9)
    K=['#c9604a','#8fa39a','#e0b84d','#5f87a5','#b58d5c','#a9b8a0','#d9917a']
    for x0,x1 in((-420,196),(566,1420)):
        box(x0,772,x1-x0,868,0,.1,m('#d3d1c8',.6),0)
        for x in(x0-1,x1-13): box(x,772,14,868,0,1.56,m('#f2f0e9',.4),.03)
        box(x0,734,x1-x0,38,0,1.6,m('#7f8482',.4),.04)
        for r in range(5):
            y=930+r*168;box(x0,y,x1-x0,16,0,1.5,m('#f4f2ec',.35),.02);a=x0+22;i=r*3
            while a<x1-60:
                w=36+(i*17)%28;h=72+(i*29)%48;q=K[(i*5+r)%7]
                for n in range(2):
                    if a+w>x1-18: break
                    if i%3: box(a,y-h,w,h,.45,.8,m(q,.45),.035);box(a+4,y-h*.62,w-8,h*.26,1.24,.02,m('#f7f5ee',.6),.004)
                    else:
                        R=w/200;H=h/100;torn([(0,0),(R*.95,0),(R,.04),(R,H*.62),(R*.4,H*.8),(R*.38,H*.94),(R*.46,H*.94),(R*.46,H),(0,H)],a+w/2,y,.95,m(q,.25));torn([(R*1.02,H*.2),(R*1.02,H*.46)],a+w/2,y,.95,m('#f7f5ee',.6))
                    a+=w+5
                a+=7;i+=1
            b=x0+34
            while b<x1-70: box(b,y-2,58,22,1.5,.02,m('#F4C542' if (b+r)%3==0 else '#ffffff',.5),.004);b+=128
def piso_vacio():
    paret('#f3f0e8');socol();fusta(FUSTA)
    finestra(608,778,384,444,[[600,120,170],[730,90,250],[830,130,150],[950,80,220]],(800,))
    box(600,806,352,112,.3,.06,m('#0c0c0c',.35),.02).rotation_euler[1]=.04
    A=P(150,850);tub((A[0],-1.2,A[1]+.5),(A[0],-1.2,A[1]+14),.025,m('#d2cbbb',.6));torn([(.09,.1),(.13,.1),(.13,.5),(.06,.56)],150,850,1.2,m('#4c4a45',.4));bpy.ops.mesh.primitive_uv_sphere_add(radius=.27,location=(A[0],-1.2,A[1]-.08));fin(bpy.context.object,m('#ffe7ac',.4,0,2.5))
    l=bpy.data.lights.new('p','POINT');l.energy=45;l.color=B.kelvin(3200);l.shadow_soft_size=.3;o=bpy.data.objects.new('p',l);bpy.context.collection.objects.link(o);o.location=(A[0],-1.9,A[1]-.3)
    def caixa(x,y,w,h,y0,pr,g=0):
        q=[box(x,y-h,w,h,y0,pr,m('#c69c68',.8),.03),box(x+w*.42,y-h-1,w*.16,h*.42,y0+pr-.01,.02,m('#e0c899',.5),0),box(x+w*.42,y-h-1.5,w*.16,3,y0,pr,m('#e0c899',.5),0),box(x+w*.1,y-h*.24,w*.26,7,y0+pr,.01,m('#7d5d36',.8),0),box(x,y-h*.995,w,3,y0+pr/2-.01,.02,m('#8d6b40',.8),0)]
    caixa(640,1640,250,190,.5,1.9);caixa(905,1640,220,160,.4,1.8);caixa(690,1450,180,130,.7,1.4);caixa(-90,1640,220,180,.5,1.9);caixa(-60,1460,150,100,.8,1.2)
def cafeteria():
    paret('#efe6d6');fusta(FUSTA)
    # sòcol de llistons
    box(-1400,1226,3800,414,0,.06,m('#93a68b',.6),0)
    for i in range(-16,28):box(-20+i*62,1236,56,360,.05,.07,m('#a5b89c',.55),.03)
    box(-1400,1200,3800,28,0,.26,m('#8a9d82',.5),.05);box(-1400,1596,3800,44,.05,.16,m('#8a9d82',.5),.04)
    # pissarra
    box(596,756,328,278,0,.14,m('#a5733f',.45),.04);box(614,774,292,242,.1,.05,m('#23221f',.85),0)
    for i in range(4):
        w=120+(i*37)%45;box(640,866+i*36,w,7,.15,.02,m('#d9d6cc',.8),0);box(842,866+i*36,38,7,.15,.02,m('#F4C542',.8),0)
    # prestatge
    box(590,1120,500,20,0,.9,m('#a5733f',.45),.03)
    for i,q in enumerate(['#f7f4ec','#c9604a','#f7f4ec','#5f87a5','#f7f4ec']):taza(632+i*84,1120,.5,q)
    # quadre
    box(-60,950,230,250,0,.12,m('#fbf8f0',.5),.03);box(-36,974,182,202,.1,.03,m('#d8c19a',.9),0)
    X,Z=P(55,1075);bpy.ops.mesh.primitive_uv_sphere_add(radius=1,location=(X,-.16,Z),rotation=(0,-.5,0));o=bpy.context.object;o.scale=(.46,.1,.62);fin(o,m('#7b4f28',.5))
    # llums
    for x in(70,985):
        torn([(.05,.62),(.12,.6),(.3,.5),(.52,.26),(.62,0),(.6,0),(.5,.24),(.28,.46),(0,.54)],x,884,1.3,m('#3a4d43',.35));X,Z=P(x,874);bpy.ops.mesh.primitive_uv_sphere_add(radius=.2,location=(X,-1.3,Z));fin(bpy.context.object,m('#ffe1a0',.4,0,4))
        tub((X,-1.3,Z+.6),(X,-1.3,Z+12),.02,m('#cfc4ae',.6));l=bpy.data.lights.new('p','POINT');l.energy=60;l.color=B.kelvin(3000);l.shadow_soft_size=.3;o=bpy.data.objects.new('p',l);bpy.context.collection.objects.link(o);o.location=(X,-1.3,Z-.35)
    # planta al terra, dreta
    X,Z=P(1010,1640);torn([(0,0),(.55,0),(.72,1.1),(.78,1.1),(.78,1.3),(.68,1.3),(.64,1.1),(0,1.05)],1010,1640,1.6,m('#c07a4c',.7))
    for i in range(11):
        a=i*2.4;bpy.ops.mesh.primitive_uv_sphere_add(radius=1,location=(X+math.cos(a)*.45,-1.6+math.sin(a)*.4,2.4+(i%3)*.35),rotation=(math.sin(a)*-.45,math.cos(a)*.45,a));o=bpy.context.object;o.scale=(.26,.07,1.15);fin(o,m(['#6f8f68','#85a37c'][i%2],.5))
def salon_navidad():
    paret('#f1e9dd');socol();fusta(FUSTA)
    finestra(590,790,250,340,[[590,80,190],[680,60,250],[750,80,170]],(715,),960)
    # arbre
    X,Z=P(925,1640);torn([(0,0),(.4,0),(.5,.55),(.44,.55),(0,.5)],925,1640,1.9,m('#a5733f',.6));torn([(0,.5),(.13,.5),(.13,1.2),(0,1.2)],925,1640,1.9,m('#7b4f28',.7))
    for r,z,h in((1.75,1.0,2.2),(1.45,2.2,2.1),(1.1,3.4,1.9),(.75,4.5,1.6)): torn([(0,z+.12),(r*.7,z+.03),(r,z),(r*.96,z+.08),(r*.5,z+h*.5),(.02,z+h)],925,1640,1.9,m('#5f8262',.75))
    for i in range(26):
        a=i*2.4;k=i/26;r=1.62*(1-k)+.12;z=1.25+k*4.3;bpy.ops.mesh.primitive_uv_sphere_add(radius=.12,location=(X+math.cos(a)*r,-1.9-abs(math.sin(a))*r,Z+z));fin(bpy.context.object,m(['#F4C542','#c9604a','#f7f4ec'][i%3],.2,.2 if i%3==0 else 0))
    bpy.ops.mesh.primitive_uv_sphere_add(radius=.2,location=(X,-1.9,Z+6.2));fin(bpy.context.object,m('#F4C542',.3,0,1.2))
    def regal(x,y,w,h,y0,c1,c2): box(x,y-h,w,h,y0,w/100,m(c1,.5),.03);box(x+w*.42,y-h-1,w*.16,h+1,y0-.01,w/100+.03,m(c2,.35),.005);torn([(0,0),(.12,.03),(.17,.12),(.1,.2),(0,.2)],x+w*.5,y-h,y0+w/200,m(c2,.35))
    regal(610,1640,130,100,1.6,'#c9604a','#F4C542');regal(746,1640,96,140,1.9,'#5f87a5','#f7f4ec');regal(680,1540,84,66,1.8,'#F4C542','#c9604a')
    box(-80,1000,300,20,0,.9,m('#a5733f',.45),.03)
    for x,c in((-50,'#c9604a'),(20,'#f7f4ec'),(90,'#5f8262')): box(x,1016,40,84,.86,.08,m(c,.8),.03);box(x,1084,66,28,.86,.08,m(c,.8),.03);box(x-4,1010,48,18,.84,.12,m('#fbf8f0',.9),.03)
    planta(170,1000,.45,.3);quadre(-60,820,150,120);polilinia([(-34,910),(4,880),(34,892),(68,846)],.15,.035,m(*OR))
def aeropuerto():
    paret('#eceae5');rajoles('#d6d7d6','#cccdcc','#b4b5b4',.12,2.2)
    finestra(560,790,1000,560,[[560,1000,60]],(760,960))
    # avio al vidre
    X,Z=P(800,1180);mm=m('#f7f7f4',.3)
    bpy.ops.mesh.primitive_uv_sphere_add(radius=1,location=(X,-.3,Z));o=bpy.context.object;o.scale=(1.75,.14,.3);fin(o,mm)
    for pts,c in(([(-1.55,.1),(-1.9,.95),(-1.55,.95),(-1.05,.18)],'#F4C542'),([(-.3,-.05),(-1.0,-.55),(-.6,-.55),(.5,-.1)],'#d9dcdc')):
        me=bpy.data.meshes.new('p');v=[(X+a,-.46,Z+b) for a,b in pts]+[(X+a,-.40,Z+b) for a,b in pts];me.from_pydata(v,[],[(0,1,2,3),(7,6,5,4),(0,4,5,1),(1,5,6,2),(2,6,7,3),(3,7,4,0)]);o=bpy.data.objects.new('p',me);bpy.context.collection.objects.link(o);o.data.materials.append(m(c,.35))
    for i in range(8): bpy.ops.mesh.primitive_uv_sphere_add(radius=.055,location=(X-.9+i*.27,-.45,Z+.06));fin(bpy.context.object,m('#4d6b7d',.3))
    # panell de sortides
    box(-90,770,300,230,.2,.16,m('#0c0c0c',.35),.04);A=P(60,770)
    for x in(-40,160): B_=P(x,770);tub((B_[0],-.28,B_[1]),(B_[0],-.28,B_[1]+12),.03,m('#dcdad3',.6))
    for r in range(4): box(-64,834+r*38,110,10,.36,.02,m('#d9d6cc',.6,0,.3),0);box(74,834+r*38,50,10,.36,.02,m('#F4C542',.6,0,.4),0);box(146,834+r*38,38,10,.36,.02,m('#7DB47A',.6,0,.3),0)
    # bancs
    for x0 in(600,): 
        for i in range(4): box(x0+i*118,1462,108,20,.9,1.0,m('#5b7083',.5),.08);box(x0+i*118,1350,108,110,.8,.16,m('#5b7083',.5),.07)
        box(x0-6,1486,480,12,1.3,.12,m('#8f979b',.3,.7),.02)
        for x in(x0+30,x0+420): box(x,1492,14,148,1.3,.12,m('#8f979b',.3,.7),.02)
    # maletes
    for x,w,h,c in((-70,120,200,'#c9604a'),(66,96,150,'#F4C542')):
        box(x,1630-h,w,h,1.5,.7,m(c,.35),.12)
        for k in range(3): box(x+w*(.2+.27*k),1630-h+14,7,h-28,2.18,.04,m(c,.5),.015)
        for q in(.3,.7): box(x+w*q-4,1630-h-60,8,64,1.8,.06,m('#8f979b',.3,.7),.01)
        box(x+w*.26,1630-h-66,w*.48,12,1.78,.1,m('#33383c',.4),.03)
def restaurante():
    paret('#efe4d6');fusta(FUSTA);box(-1400,1210,3800,430,0,.08,m('#7d3f35',.6),0);box(-1400,1190,3800,26,0,.22,m('#5f2f28',.45),.04)
    for i in range(-10,18): box(i*140+8,1236,124,372,.07,.05,m('#8a483d',.55),.03)
    box(-1400,1600,3800,40,.04,.14,m('#5f2f28',.45),.03)
    # banc encoixinat i taula del fons
    box(600,1330,900,150,.1,.35,m('#b5674c',.7),.12);box(600,1470,900,60,.1,1.3,m('#b5674c',.7),.12);box(610,1530,880,110,.1,1.1,m('#5f2f28',.5),.02)
    box(690,1392,240,16,1.5,1.3,m('#f7f2e8',.6),.04);X,Z=P(810,1640);torn([(0,0),(.45,0),(.45,.05),(.07,.12),(.07,2.3),(0,2.3)],810,1640,2.1,m('#33302c',.4,.4))
    for x in(750,868): torn([(0,0),(.17,0),(.17,.02),(.02,.04),(.02,.32),(.15,.45),(.18,.72),(.165,.72),(.13,.46),(0,.38)],x,1392,2.0,m('#dfeaee',.08));torn([(0,0),(.26,.0),(.3,.04),(0,.05)],x+(-52 if x<800 else 52),1392,2.3,m('#ffffff',.25))
    torn([(0,0),(.09,0),(.09,.22),(0,.22)],810,1392,2.2,m('#fbf3df',.5));X,Z=P(810,1362);bpy.ops.mesh.primitive_uv_sphere_add(radius=.05,location=(X,-2.2,Z+.06));o=bpy.context.object;o.scale=(1,1,1.9);fin(o,m('#ffcf70',.4,0,6))
    for x in(60,810):
        X,Z=P(x,870);torn([(.05,.75),(.1,.74),(.16,.6),(.5,.12),(.52,0),(.49,0),(.45,.12),(.1,.56),(0,.6)],x,876,1.4,m('#2f3a36',.4));bpy.ops.mesh.primitive_uv_sphere_add(radius=.17,location=(X,-1.4,Z+.02));fin(bpy.context.object,m('#ffe1a0',.4,0,4));tub((X,-1.4,Z+.7),(X,-1.4,Z+12),.02,m('#d3c6b3',.6));l=bpy.data.lights.new('p','POINT');l.energy=70;l.color=B.kelvin(2900);l.shadow_soft_size=.3;o=bpy.data.objects.new('p',l);bpy.context.collection.objects.link(o);o.location=(X,-1.4,Z-.35)
    quadre(-70,960,170,190,'#a5733f');X,Z=P(15,1055);bpy.ops.mesh.primitive_uv_sphere_add(radius=1,location=(X,-.16,Z));o=bpy.context.object;o.scale=(.5,.05,.5);fin(o,m('#c9604a',.6))
    planta(1040,1640,1.7,1.2)
# --- 28-12-2026: salón, gimnasio, biblioteca, tienda de ropa y lavandería (preparados para futuros Reels)
def llum(x,y,y0,en=55,k=3000):
    X,Z=P(x,y);l=bpy.data.lights.new('p','POINT');l.energy=en;l.color=B.kelvin(k);l.shadow_soft_size=.3;o=bpy.data.objects.new('p',l);bpy.context.collection.objects.link(o);o.location=(X,-y0,Z)
def disc(x,y,r,y0,g,mat,bev=.02):# cilindre mirant a càmera
    X,Z=P(x,y);bpy.ops.mesh.primitive_cylinder_add(radius=r,depth=g,location=(X,-(y0+g/2),Z),rotation=(math.pi/2,0,0),vertices=64);return fin(bpy.context.object,mat,bev,3)
def anell(x,y,R,r,y0,mat):
    X,Z=P(x,y);bpy.ops.mesh.primitive_torus_add(major_radius=R,minor_radius=r,major_segments=64,location=(X,-y0,Z),rotation=(math.pi/2,0,0));return fin(bpy.context.object,mat)
def salon():
    paret('#efe9dc');socol();fusta(FUSTA)
    quadre(640,790,170,210,'#a5733f');quadre(830,790,170,210,'#a5733f');disc(725,890,.46,.13,.03,m('#c9604a',.7),0)
    for i,(w,h) in enumerate(((110,30),(90,30),(66,30))): box(915-w/2,950-i*34,w,h,.13,.03,m(['#8fa39a','#F4C542','#5f87a5'][i],.7),.008)
    # catifa i sofà
    box(560,1636,560,6,1.2,3.2,m('#e3d6bd',.95),.02)
    q=m('#6f8a8c',.8);q2=m('#7f9a9b',.85)
    for x in(612,1140): box(x,1590,16,50,1.0,.16,m('#7b4f28',.5),.02);box(x,1590,16,50,2.3,.16,m('#7b4f28',.5),.02)
    box(600,1470,580,126,.4,2.2,q,.14);box(600,1272,580,220,.35,.7,q,.2);box(566,1376,78,222,.35,2.3,q,.2)
    for x in(652,826,1000): box(x,1434,170,64,.95,1.72,q2,.16);box(x,1290,170,160,.95,.42,q2,.16)
    o=box(664,1330,112,112,1.42,.3,m('#F4C542',.85),.14);o.rotation_euler[1]=.16;o=box(1010,1334,106,106,1.42,.3,m('#f3e9d6',.9),.14);o.rotation_euler[1]=-.12
    # llum de peu i moble amb tele petita a l'esquerra
    torn([(0,0),(.42,0),(.42,.05),(.05,.1),(.035,.12),(.035,7.0),(0,7.0)],150,1640,1.0,m('#33383c',.35,.4));torn([(.36,0),(.62,0),(.4,.86),(.36,.86)],150,1000,1.0,m('#f7ecd2',.8,0,.55));llum(150,985,1.0,45,2900)
    box(-120,1430,210,210,.1,1.1,m('#a5733f',.45),.03);box(-108,1444,186,84,1.18,.04,m('#b98650',.45),.02);box(-108,1540,186,84,1.18,.04,m('#b98650',.45),.02)
    planta(-10,1430,.6,.42)
def gimnasio():
    paret('#e9e8e3');rajoles('#9aa0a2','#a5abad','#7d8386',.6,2.0);box(-1400,1330,3800,310,0,.06,m('#a9bcc0',.6),0);box(-1400,1316,3800,16,0,.12,m('#F4C542',.5),.02)
    box(596,770,470,300,0,.1,m('#fbf9f3',.45),.03);box(612,786,438,268,.08,.04,m('#cddfe6',.06,0,.18),0)
    # prestatge de manuelles
    for x in(604,1050): box(x,1190,18,450,.5,1.2,m('#22262b',.4),.03)
    K=['#c9604a','#5f87a5','#F4C542','#8fa39a']
    for r,y in enumerate((1250,1400,1550)):
        box(596,y,480,16,.45,1.3,m('#33383c',.4),.02)
        for i in range(4):
            x=660+i*112;R=.23+.05*r;c=m(K[(i+r)%4],.45)
            box(x-24,y-R*100-7,48,14,1.0,.16,m('#c9cdcf',.25,.8),.03)
            for s in(-1,1):
                X,Z=P(x+s*30,y-R*100);bpy.ops.mesh.primitive_cylinder_add(radius=R,depth=.24,location=(X,-1.08,Z),rotation=(0,math.pi/2,0),vertices=8);fin(bpy.context.object,c,.04,3,False)
    # sac de boxa i pilota
    X,Z=P(60,1000);torn([(0,0),(.42,0),(.52,.12),(.55,.4),(.55,3.2),(.5,3.4),(0,3.44)],60,1290,1.1,m('#b5503c',.45));torn([(.56,2.5),(.565,2.5),(.565,2.8),(.56,2.8)],60,1290,1.1,m('#f5f1e6',.5))
    for s in(-1,1): tub((X+s*.4,-1.1,P(0,1290)[1]+3.38),(X,-1.1,P(0,1290)[1]+4.3),.02,m('#8f979b',.3,.7))
    tub((X,-1.1,P(0,1290)[1]+4.3),(X,-1.1,P(0,1290)[1]+18),.025,m('#8f979b',.3,.7))
    X,Z=P(120,1640);bpy.ops.mesh.primitive_uv_sphere_add(radius=.62,segments=64,ring_count=32,location=(X,-2.0,Z+.62));fin(bpy.context.object,m('#5f87a5',.4))
def llibres(x0,x1,y,k,y0=.25,pr=.75):
    K=['#c9604a','#35506f','#C9A03A','#8aa08a','#7d5a4a','#b58d5c','#5f87a5','#efe4cc','#6b4a5a','#4d6b5c'];a=x0;i=k
    while a<x1-16:
        w=15+(i*13)%15;h=78+(i*29)%36
        if i%9==7: 
            a+=20;i+=1;continue
        if a+w>x1: break
        q=K[(i*7+i//4)%10];box(a,y-h,w-1,h,y0,pr,m(q,.6),.02)
        if i%2: box(a+1.5,y-h+14,w-4,6,y0+pr-.004,.012,m('#F1DFA6',.4,.2),0)
        a+=w;i+=1
def biblioteca():
    paret('#efe7d8');fusta(['#a57f58','#ad8760','#9b754f','#a88259'],'#7a5635')
    f1,f2=m('#8f6237',.5),m('#7c532d',.55)
    for x0,x1,s in((-420,184,0),(590,1420,5)):
        box(x0,760,x1-x0,880,0,.1,f2,0);box(x0-10,728,x1-x0+20,34,0,1.35,f1,.04)
        for x in((x0,x1-16) if x0<0 else (x0,x0+262,x0+524,x1-16)): box(x,762,16,878,0,1.25,f1,.02)
        for r in range(6):
            y=906+r*142;box(x0,y,x1-x0,16,0,1.22,f1,.015)
            if x0<0: llibres(x0+20,x1-20,y,r*7+s)
            else:
                for j in range(3): llibres(x0+18+262*j,x0+258+262*j if j<2 else x1-20,y,r*11+j*5+s)
    # escala
    for dx in(0,92): A=P(900+dx,1640);C_=P(900+dx,742);tub((A[0],-2.1,A[1]),(C_[0],-1.42,C_[1]),.055,m('#c39a63',.45))
    for i in range(8): k=(i+.7)/8.4;Z=P(0,1640)[1]+k*8.98;y=-2.1+.68*k;A=P(900,0)[0];tub((A,y,Z),(A+.92,y,Z),.045,m('#c39a63',.45))
    A=P(-400,744);C_=P(1420,744);tub((A[0],-1.42,A[1]),(A[0]+5.9,-1.42,A[1]),.03,m(*OR[:1],.3,.6));tub((P(590,0)[0],-1.42,C_[1]),(C_[0],-1.42,C_[1]),.03,m('#C9A03A',.3,.6))
def tienda_ropa():
    paret('#f1ebe0');fusta(['#c9b393','#d0bb9c','#c1aa89','#ccb697'],'#9c8361')
    box(620,764,420,96,0,.18,m('#0c0c0c',.35),.04)
    def roba(x,y,w,h,c,y0):
        X,Z=P(x,y);me=bpy.data.meshes.new('r');W=w/200;H=h/100
        v=[(-.09,0),(-W*.72,-.13),(-W*1.22,-.72),(-W*.86,-.86),(-W*.72,-.58),(-W*.78,-H),(W*.78,-H),(W*.72,-.58),(W*.86,-.86),(W*1.22,-.72),(W*.72,-.13),(.09,0),(0,-.12)]
        me.from_pydata([(X+a,-y0,Z+b) for a,b in v],[],[tuple(range(len(v)))]);o=bpy.data.objects.new('r',me);bpy.context.collection.objects.link(o)
        d=o.modifiers.new('s','SOLIDIFY');d.thickness=.2;d.offset=0;d=o.modifiers.new('b','BEVEL');d.width=.05;d.segments=4;o.data.materials.append(m(c,.85))
        A=(X,-y0,Z+.02);bpy.ops.mesh.primitive_torus_add(major_radius=.07,minor_radius=.014,location=(X,-y0,Z+.12),rotation=(math.pi/2,0,0));fin(bpy.context.object,m('#8f979b',.3,.7))
    A=P(600,934);C_=P(1300,934);tub((A[0],-.8,A[1]),(C_[0],-.8,C_[1]),.04,m('#33383c',.35,.5))
    for x in(604,1060): X,Z=P(x,934);tub((X,0,Z),(X,-.8,Z),.04,m('#33383c',.35,.5))
    for i,c in enumerate(['#c9604a','#f5efe2','#5f87a5','#F4C542','#8aa08a']): roba(664+i*92,953,104,168,c,.62+.1*(i%2)+.05*i)
    # taula baixa amb roba plegada
    box(610,1440,440,22,.6,1.7,m('#a5733f',.45),.04)
    for x in(626,1012): box(x,1462,22,178,.8,.2,m('#7e5630',.5),.02);box(x,1462,22,178,1.9,.2,m('#7e5630',.5),.02)
    for j,(x,cs) in enumerate(((640,['#5f87a5','#f5efe2','#5f87a5','#f5efe2']),(778,['#c9604a','#d98d7a','#c9604a']),(916,['#8aa08a','#f5efe2','#F4C542','#8aa08a','#f5efe2']))):
        for i,c in enumerate(cs): box(x+(i%2)*2,1440-(i+1)*22,112,20,.9,1.0,m(c,.9),.07)
    # mirall i planta
    box(-70,800,220,620,0,.12,m('#a5733f',.45),.05);box(-54,816,188,588,.1,.03,m('#d5e2e4',.05,0,.2),0);planta(30,1640,1.3,.95)
def lavanderia():
    paret('#eef0ec');rajoles('#e4e6e2','#c7d6d6','#b3b9b6',.2,1.5)
    for r in range(5):
        for i in range(-10,24): box(i*82+(r%2)*41+2,1000+r*0-r*41,78,37,-.02,.06,m('#cfe0df',.16),.018)
    box(-1400,1040,3800,14,0,.1,m('#5f87a5',.4),.02)
    for c in range(-3,9):
        x=584+c*168
        if 170<x+160 and x<560: continue
        for r in range(2):
            y=1068+r*286;box(x,y,162,280,0,1.7,m('#f6f6f2',.35),.05);box(x+8,y+10,146,46,1.68,.05,m('#d9dedd',.4),.02);disc(x+128,y+33,.13,1.72,.09,m('#5f87a5',.4),.02);box(x+20,y+24,64,18,1.72,.03,m('#22262b',.3),.01)
            disc(x+81,y+164,.68,1.66,.12,m('#b9c1c2',.25,.8),.04);disc(x+81,y+164,.54,1.77,.03,m('#30414a',.15),0);anell(x+81,y+164,.6,.05,1.8,m('#dfe4e4',.2,.8))
            for n in range(4):# roba a dins
                a=n*1.7+c+r;X,Z=P(x+81,y+176);bpy.ops.mesh.primitive_uv_sphere_add(radius=1,location=(X+math.cos(a)*.24,-1.78,Z+math.sin(a)*.2-.08));o=bpy.context.object;o.scale=(.2,.03,.15);fin(o,m(['#c9604a','#F4C542','#f5efe2','#5f87a5'][(n+c+r)%4],.7))
    # rellotge i cistell
    disc(812,884,.62,.05,.1,m('#22262b',.4));disc(812,884,.54,.14,.03,m('#fbf8f0',.6),0);polilinia([(812,884),(812,846)],.2,.025,m('#22262b',.4));polilinia([(812,884),(838,896)],.2,.025,m('#c9604a',.4))
    torn([(0,0),(.62,0),(.78,.95),(.84,.95),(.84,1.05),(.74,1.05),(.6,.08),(0,.06)],80,1640,2.7,m('#7fa3bd',.5))
    for i,(a,b,c) in enumerate(((-.3,.02,'#f5efe2'),(.28,.08,'#c9604a'),(0,.2,'#F4C542'))): X,Z=P(80,1640);bpy.ops.mesh.primitive_uv_sphere_add(radius=1,location=(X+a,-2.7,Z+.95+b));o=bpy.context.object;o.scale=(.4,.36,.26);fin(o,m(c,.9))
TAULA=dict(salon=('#b98650','#96683a','#7e5630'),gimnasio=('#33383c','#22262b','#1a1d21'),biblioteca=('#a5733f','#7c532d','#65431f'),tienda_ropa=('#f3ece0','#a5733f','#7e5630'),lavanderia=('#dfe3e1','#8f979b','#767d81'),salon_navidad=('#b98650','#96683a','#7e5630'),aeropuerto=('#d9dbda','#8f979b','#767d81'),restaurante=('#f3ece0','#7d5b3a','#634629'),habitacion=('#b98650','#96683a','#7e5630'),cocina=('#cfae7c','#b08a58','#8f6d42'),oficina=('#dcd7ca','#a8a292','#8b8678'),banco=('#e9e3d5','#8c7a5e','#6f604a'),supermercado=('#474c51','#33373b','#26292c'),cafeteria=('#b98650','#96683a','#7e5630'),piso_vacio=('#c39a63','#a07a48','#7f5f37'))
if capa=='sala': globals()[nom]()
else:
    sc.render.film_transparent=True;sc.render.image_settings.color_mode='RGBA'
    D=5.6;k=(20-D)/20;p=lambda x,y:((x-540)/100*k,6.4+((1640-y)/100-6.4)*k)
    def bx(x,y,w,h,y0,prof,mat,bev=.04):
        X,Z=p(x+w/2,y+h/2);bpy.ops.mesh.primitive_cube_add(size=1,location=(X,-(y0),Z));o=bpy.context.object;o.scale=(w/100*k,prof,h/100*k);bpy.ops.object.transform_apply(scale=True);return fin(o,mat,bev)
    bx(110,1430,860,34,D,1.5,m(TAULA[nom][0],.4),.06)
    for x in(170,868):bx(x,1462,44,700,D+.5,.32,m(TAULA[nom][1],.5),.04);bx(x+(30 if x<500 else -30),1462,38,560,D-.5,.3,m(TAULA[nom][2],.5),.04)
CALID=('cafeteria','habitacion','piso_vacio','salon_navidad','restaurante','salon','biblioteca','tienda_ropa')
# llum: finestra gran a l'esquerra + farciment
B.world_hdri(sc,None,.62 if nom=='cafeteria' else .82,(1,.97,.92) if nom in CALID else (.98,.99,1))
B.area_light('key',(-9,-13,13),(1,0,4),1750 if nom=='cafeteria' else 1350,5,5900 if nom in CALID else 6800);B.area_light('fill',(9,-15,8),(0,0,4),380 if nom=='cafeteria' else 900,7,6200)
d=bpy.data.cameras.new('c');cam=bpy.data.objects.new('c',d);bpy.context.collection.objects.link(cam);cam.location=(0,-20,6.4);cam.rotation_euler=(math.pi/2,0,0);sc.camera=cam
d.sensor_fit='VERTICAL';d.sensor_height=24;d.lens=24*20/25;d.shift_x=-.4/25;d.shift_y=1.5/25;d.clip_end=100
sc.render.filepath=out;bpy.ops.render.render(write_still=True)
