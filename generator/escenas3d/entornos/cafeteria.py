"""Cafetería 3D para el personaje (docs/personaje.md §6). Uso: python cafeteria.py sala|mesa 1800 40 salida.png → fondos/cafeteria.jpg y cafeteria_mesa.webp"""
import sys,bpy,math,pathlib
sys.path.insert(0,str(pathlib.Path(__file__).resolve().parents[2]))
import blender3d as B
capa,W,S,out=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]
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
if capa=='sala':
    box(-1400,-1400,3800,3040,-.2,.2,m('#efe6d6',.9),0)
    # terra de fusta
    for i in range(16):
        for j in range(-6,7):
            t=['#b89670','#c2a17b','#ad8b65','#bd9b74'][(i*3+j*5)%4];bpy.ops.mesh.primitive_cube_add(size=1,location=(j*4+(i%2)*2,-.45-i*.9,-.05));o=bpy.context.object;o.scale=(3.98,.88,.1);bpy.ops.object.transform_apply(scale=True);fin(o,m(t,.42),.015,2)
    box(-1400,1642,3800,30,-.1,26,m('#8f6a40',.6),0).location.z-=.12
    # sòcol de llistons
    box(-1400,1226,3800,414,0,.06,m('#93a68b',.6),0)
    for i in range(-16,28):box(-20+i*62,1236,56,360,.05,.07,m('#a5b89c',.55),.03)
    box(-1400,1200,3800,28,0,.26,m('#8a9d82',.5),.05);box(-1400,1596,3800,44,.05,.16,m('#8a9d82',.5),.04)
    # pissarra
    box(596,756,328,278,0,.14,m('#a5733f',.45),.04);box(614,774,292,242,.1,.05,m('#23221f',.85),0)
    text('CAFÉ',760,820,.52,.17,m('#F4C542',.5,0,.35))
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
else:
    sc.render.film_transparent=True;sc.render.image_settings.color_mode='RGBA'
    D=5.6;k=(20-D)/20;p=lambda x,y:((x-540)/100*k,6.4+((1640-y)/100-6.4)*k)
    def bx(x,y,w,h,y0,prof,mat,bev=.04):
        X,Z=p(x+w/2,y+h/2);bpy.ops.mesh.primitive_cube_add(size=1,location=(X,-(y0),Z));o=bpy.context.object;o.scale=(w/100*k,prof,h/100*k);bpy.ops.object.transform_apply(scale=True);return fin(o,mat,bev)
    bx(110,1430,860,34,D,1.5,m('#b98650',.4),.06)
    for x in(170,868):bx(x,1462,44,700,D+.5,.32,m('#96683a',.5),.04);bx(x+(30 if x<500 else -30),1462,38,560,D-.5,.3,m('#7e5630',.5),.04)
# llum: finestra gran a l'esquerra + farciment
B.world_hdri(sc,None,.62,(1,.97,.92))
B.area_light('key',(-9,-13,13),(1,0,4),1750,5,5900);B.area_light('fill',(9,-15,8),(0,0,4),380,7,6200)
d=bpy.data.cameras.new('c');cam=bpy.data.objects.new('c',d);bpy.context.collection.objects.link(cam);cam.location=(0,-20,6.4);cam.rotation_euler=(math.pi/2,0,0);sc.camera=cam
d.sensor_fit='VERTICAL';d.sensor_height=24;d.lens=24*20/25;d.shift_x=-.4/25;d.shift_y=1.5/25;d.clip_end=100
sc.render.filepath=out;bpy.ops.render.render(write_still=True)
