import bpy,math,random,sys,os,json
import numpy as np
from mathutils import Vector,Euler
SHOT,OUT,W_,SPP,A,B,ST=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]),int(sys.argv[5]),int(sys.argv[6]),int(sys.argv[7])
HERE=os.path.dirname(os.path.abspath(__file__));os.chdir(HERE);T=os.path.abspath('tex')+'/';os.makedirs(OUT,exist_ok=True);random.seed(5);np.random.seed(5)
bpy.ops.wm.read_factory_settings(use_empty=True);S=bpy.context.scene;C=S.collection;PI=math.pi
def hx(h):return tuple((x/12.92 if x<=.04045 else((x+.055)/1.055)**2.4) for x in[int(h[i:i+2],16)/255 for i in(1,3,5)])+(1,)
cl=lambda x,a=0,b=1:max(a,min(b,x))
ez=lambda x:(lambda x:x*x*(3-2*x))(cl(x))
eo=lambda x:1-(1-cl(x))**3
ei=lambda x:cl(x)**3
def bk(x):x=cl(x);return 1+2.7*(x-1)**3+1.7*(x-1)**2
def lerp(a,b,u):return tuple(p+(q-p)*u for p,q in zip(a,b))
# ---------- material
_m={}
def mat(n,col='#888888',rough=.5,metal=0,coat=0,emit=0,bump=0,scale=40,var=0,img=None,mask=None,trans=0,ior=1.45,spec=.5,sub=0):
    if n in _m:return _m[n]
    m=bpy.data.materials.new(n);m.use_nodes=True;N,L=m.node_tree.nodes,m.node_tree.links;p=N['Principled BSDF'];I=p.inputs
    I['Base Color'].default_value=hx(col);I['Roughness'].default_value=rough;I['Metallic'].default_value=metal;I['Coat Weight'].default_value=coat;I['Coat Roughness'].default_value=.06;I['IOR'].default_value=ior;I['Specular IOR Level'].default_value=spec
    if trans:I['Transmission Weight'].default_value=trans
    if sub:I['Subsurface Weight'].default_value=sub;I['Subsurface Radius'].default_value=(.02,.02,.02)
    if img:
        t=N.new('ShaderNodeTexImage');t.image=bpy.data.images.load(T+img,check_existing=True);t.interpolation='Cubic';L.new(t.outputs[0],I['Base Color'])
        if emit:L.new(t.outputs[0],I['Emission Color']);I['Emission Strength'].default_value=emit
    elif emit:I['Emission Color'].default_value=hx(col);I['Emission Strength'].default_value=emit
    if bump or var or mask:
        tc=N.new('ShaderNodeTexCoord');q=N.new('ShaderNodeTexNoise');q.inputs['Scale'].default_value=scale;q.inputs['Detail'].default_value=8;L.new(tc.outputs['Object'],q.inputs['Vector'])
        b=N.new('ShaderNodeBump');b.inputs['Strength'].default_value=bump or .001;b.inputs['Distance'].default_value=.004;L.new(q.outputs[0],b.inputs['Height'])
        if mask:
            k=N.new('ShaderNodeTexImage');k.image=bpy.data.images.load(T+mask,check_existing=True);k.image.colorspace_settings.name='Non-Color';b2=N.new('ShaderNodeBump');b2.inputs['Strength'].default_value=.55;b2.inputs['Distance'].default_value=.006;L.new(k.outputs[0],b2.inputs['Height']);L.new(b.outputs[0],b2.inputs['Normal']);L.new(b2.outputs[0],I['Normal'])
            mr=N.new('ShaderNodeMapRange');mr.inputs[3].default_value=rough;mr.inputs[4].default_value=.18;L.new(k.outputs[0],mr.inputs[0]);L.new(mr.outputs[0],I['Roughness'])
        else:L.new(b.outputs[0],I['Normal'])
        if var:
            q2=N.new('ShaderNodeTexNoise');q2.inputs['Scale'].default_value=scale*.12;q2.inputs['Detail'].default_value=7;L.new(tc.outputs['Object'],q2.inputs['Vector']);r=N.new('ShaderNodeValToRGB');c=hx(col);e=r.color_ramp.elements;e[0].position=.32;e[1].position=.68;e[0].color=tuple(x*(1-var) for x in c[:3])+(1,);e[1].color=tuple(min(1,x*(1+var*.5)) for x in c[:3])+(1,);L.new(q2.outputs[0],r.inputs[0]);L.new(r.outputs[0],I['Base Color'])
    _m[n]=m;return m
def wood(n='lakdi',c1='#3A1C0E',c2='#7A4524',ax=(1.2,9,1),rough=.32,coat=.35):
    if n in _m:return _m[n]
    m=mat(n,c1,rough,coat=coat);N,L=m.node_tree.nodes,m.node_tree.links;p=N['Principled BSDF'];tc=N.new('ShaderNodeTexCoord');mp=N.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=ax;L.new(tc.outputs['Object'],mp.inputs[0])
    q=N.new('ShaderNodeTexNoise');q.inputs['Scale'].default_value=1.6;q.inputs['Detail'].default_value=12;q.inputs['Distortion'].default_value=1.1;L.new(mp.outputs[0],q.inputs['Vector']);r=N.new('ShaderNodeValToRGB');e=r.color_ramp.elements;e[0].position=.34;e[1].position=.66;e[0].color=hx(c1);e[1].color=hx(c2);L.new(q.outputs[0],r.inputs[0]);L.new(r.outputs[0],p.inputs['Base Color'])
    b=N.new('ShaderNodeBump');b.inputs['Strength'].default_value=.12;b.inputs['Distance'].default_value=.006;L.new(q.outputs[0],b.inputs['Height']);L.new(b.outputs[0],p.inputs['Normal']);return m
# ---------- shapes
def add(me,m=None,loc=(0,0,0),rot=(0,0,0),bev=0,sm=False,par=None):
    o=bpy.data.objects.new('o',me);C.objects.link(o);o.location=loc;o.rotation_euler=rot
    if m:
        for q in(m if isinstance(m,(list,tuple)) else[m]):me.materials.append(q)
    if sm:
        for p in me.polygons:p.use_smooth=True
    if bev:d=o.modifiers.new('b','BEVEL');d.width=bev;d.segments=3;d.limit_method='ANGLE'
    if par:o.parent=par
    return o
def mesh(v,f):me=bpy.data.meshes.new('m');me.from_pydata([tuple(map(float,q)) for q in v],[],f);me.update();return me
def empty(loc=(0,0,0),rot=(0,0,0),par=None):o=bpy.data.objects.new('e',None);C.objects.link(o);o.location=loc;o.rotation_euler=rot;o.parent=par;return o
def box(loc,size,m,bev=.01,rot=(0,0,0),par=None):
    x,y,z=[s/2 for s in size];v=[(a,b,c) for a in(-x,x) for b in(-y,y) for c in(-z,z)];return add(mesh(v,[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)]),m,loc,rot,bev,par=par)
def lathe(loc,prof,m,n=64,rot=(0,0,0),par=None):
    v=[(r*math.cos(2*PI*i/n),r*math.sin(2*PI*i/n),z) for r,z in prof for i in range(n)];f=[(j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i) for j in range(len(prof)-1) for i in range(n)]+[tuple(range(n))[::-1],tuple((len(prof)-1)*n+i for i in range(n))]
    o=add(mesh(v,f),m,loc,rot,sm=True,par=par);d=o.modifiers.new('e','EDGE_SPLIT');d.split_angle=.65;return o
def cyl(loc,r,h,m,n=48,rot=(0,0,0),bev=0,par=None):
    b=min(bev,r*.4,h*.4);return lathe(loc,[(r-b,-h/2),(r,-h/2+b),(r,h/2-b),(r-b,h/2)] if b else[(r,-h/2),(r,h/2)],m,n,rot,par)
def tube(p,q,r,m,par=None):
    p,q=Vector(p),Vector(q);d=q-p;o=cyl((p+q)/2,r,d.length,m,18,par=par);o.rotation_mode='QUATERNION';o.rotation_quaternion=d.to_track_quat('Z','Y');return o
def torus(loc,R,r,m,rot=(0,0,0),par=None):
    n,k=96,14;v=[((R+r*math.cos(2*PI*j/k))*math.cos(2*PI*i/n),(R+r*math.cos(2*PI*j/k))*math.sin(2*PI*i/n),r*math.sin(2*PI*j/k)) for i in range(n) for j in range(k)];return add(mesh(v,[(i*k+j,((i+1)%n)*k+j,((i+1)%n)*k+(j+1)%k,i*k+(j+1)%k) for i in range(n) for j in range(k)]),m,loc,rot,sm=True,par=par)
def card(w,h,t,mf,mb,me_,rad=(0,0,0,0),loc=(0,0,0),rot=(0,0,0),par=None,nx=1):
    """patta: rad=(bl,br,tr,tl); upar mf, neeche mb, kinara me_"""
    P=[]
    for (cx,cy,a0),r in zip(((-w/2,-h/2,PI),(w/2,-h/2,1.5*PI),(w/2,h/2,0),(-w/2,h/2,.5*PI)),rad):
        sx,sy=(1 if cx<0 else -1),(1 if cy<0 else -1)
        if r<=0:P.append((cx,cy));continue
        for k in range(13):a=a0+k/12*PI/2;P.append((cx+sx*r+r*math.cos(a),cy+sy*r+r*math.sin(a)))
    n=len(P);v=[(x,y,t/2) for x,y in P]+[(x,y,-t/2) for x,y in P];f=[tuple(range(n)),tuple(range(2*n-1,n-1,-1))]+[(i,n+i,n+(i+1)%n,(i+1)%n) for i in range(n)]
    me=mesh(v,f);uv=me.uv_layers.new()
    for p in me.polygons:
        p.material_index=0 if p.index==0 else 1 if p.index==1 else 2
        for li in p.loop_indices:
            x,y,_=me.vertices[me.loops[li].vertex_index].co;u=x/w+.5;uv.data[li].uv=((1-u) if p.index==1 else u,y/h+.5)
    return add(me,[mf,mb,me_],loc,rot,par=par)
def plane(loc,w,h,m,rot=(0,0,0),par=None):
    me=mesh([(-w/2,-h/2,0),(w/2,-h/2,0),(w/2,h/2,0),(-w/2,h/2,0)],[(0,1,2,3)]);uv=me.uv_layers.new()
    for i,c in enumerate([(0,0),(1,0),(1,1),(0,1)]):uv.data[i].uv=c
    return add(me,m,loc,rot,par=par)
def paper(w,h,m,par=None,n=24):
    v=[(w*(i/n-.5),h*(j/n-.5),0) for j in range(n+1) for i in range(n+1)];f=[(j*(n+1)+i,j*(n+1)+i+1,(j+1)*(n+1)+i+1,(j+1)*(n+1)+i) for j in range(n) for i in range(n)];me=mesh(v,f);uv=me.uv_layers.new()
    for l in me.loops:x,y,_=me.vertices[l.vertex_index].co;uv.data[l.index].uv=(x/w+.5,y/h+.5)
    o=add(me,m,sm=True,par=par);d=o.modifiers.new('s','SOLIDIFY');d.thickness=.004;o['b']=[c for q in v for c in q[:2]];return o
def bend(o,fn):
    b=o['b'];me=o.data
    for i,v in enumerate(me.vertices):v.co=fn(b[2*i],b[2*i+1])
    me.update()
def txt(s,font,size,depth,m,bev=.012,par=None,loc=(0,0,0),rot=(PI/2,0,0),wt=800):
    from PIL import Image,ImageDraw,ImageFont
    import cv2
    f=ImageFont.truetype(font,360,layout_engine=ImageFont.Layout.RAQM)
    try:f.set_variation_by_axes([wt] if 'baloo' in font else [wt,100])
    except Exception:
        try:f.set_variation_by_axes([wt,100])
        except Exception:pass
    bb=f.getbbox(s);w,h=bb[2]-bb[0]+40,bb[3]-bb[1]+40;im=Image.new('L',(w,h),0);ImageDraw.Draw(im).text((20-bb[0],20-bb[1]),s,font=f,fill=255)
    a=cv2.GaussianBlur(np.array(im),(0,0),1.2);a=(a>127).astype(np.uint8);cs,_=cv2.findContours(a,cv2.RETR_CCOMP,cv2.CHAIN_APPROX_NONE);k=size/360
    cu=bpy.data.curves.new('t','CURVE');cu.dimensions='2D';cu.fill_mode='BOTH';cu.extrude=depth/2;cu.bevel_depth=bev;cu.bevel_resolution=3
    for c in cs:
        c=c[:,0].astype(float)
        if len(c)<14:continue
        n=len(c);g=np.exp(-.5*(np.arange(-6,7)/2.6)**2);g/=g.sum();c=np.stack([np.convolve(np.r_[c[-6:,q],c[:,q],c[:6,q]],g,'valid') for q in(0,1)],1);c=cv2.approxPolyDP(c.astype(np.float32)[:,None],.45,True)[:,0]
        sp=cu.splines.new('POLY');sp.points.add(len(c)-1);sp.use_cyclic_u=True
        for p,(x,y) in zip(sp.points,c):p.co=((x-w/2)*k,-(y-h/2)*k,0,1)
    o=bpy.data.objects.new('t',cu);C.objects.link(o);cu.materials.append(m);o.location=loc;o.rotation_euler=rot;o.parent=par;return o
# ---------- light, camera
def world(c='#050102',s=1):
    w=bpy.data.worlds.new('w');S.world=w;w.use_nodes=True;b=w.node_tree.nodes['Background'];b.inputs[0].default_value=hx(c);b.inputs[1].default_value=s;return b
def area(loc,to,size,e,col='#FFFFFF',sy=None,vis=False,spread=PI):
    l=bpy.data.lights.new('l','AREA');l.energy=e;l.color=hx(col)[:3];l.size=size;l.spread=spread
    if sy:l.shape='RECTANGLE';l.size_y=sy
    o=bpy.data.objects.new('l',l);C.objects.link(o);o.location=loc;o.rotation_euler=(Vector(to)-Vector(loc)).to_track_quat('-Z','Y').to_euler();o.visible_camera=vis;return o
cam=bpy.data.cameras.new('c');co=bpy.data.objects.new('c',cam);C.objects.link(co);S.camera=co;cam.sensor_fit='VERTICAL';cam.sensor_height=36;cam.clip_start=.02;cam.clip_end=500
def look(p,t,lens=50,fst=None,foc=None,roll=0):
    q=(Vector(t)-Vector(p)).to_track_quat('-Z','Y');co.location=p;co.rotation_euler=(q.to_matrix()@Euler((0,0,roll)).to_matrix()).to_euler();cam.lens=lens;cam.dof.use_dof=bool(fst);cam.dof.focus_distance=(Vector(foc or t)-Vector(p)).length;cam.dof.aperture_fstop=fst or 8
def hand(f,a=.004):return Vector((a*math.sin(f*.11)+a*.6*math.sin(f*.23+1),a*math.sin(f*.13+2),a*math.sin(f*.17+.5)))
# ---------- passbook: 1 unit = 10 cm
def book(par=None,open_=False,s=1):
    r=empty(par=par);r.scale=(s,)*3;W,H=2.1,.9;red=mat('laal','#B51D22',.42,coat=.25);pg=mat('panna','#F4EFE4',.8)
    fr=mat('front',rough=.38,coat=.45,bump=.05,scale=160,img='front.png',mask='front_m.png');bc=mat('back',rough=.38,coat=.45,bump=.05,scale=160,img='back.png',mask='back_m.png');rad=(.09,.09,.012,.012)
    hg=empty((0,H/2,.021),par=r);card(W,H,.007,fr,pg,red,rad,(0,-H/2,.0),par=hg)
    for k in range(6):card(W-.03,H-.03,.0052,mat('inner',rough=.7,img='inner.png') if k==5 else pg,pg,pg,(.085,.085,0,0),(0,-.0,-.013+k*.0056),par=r)
    card(W,H,.007,red,bc,red,rad,(0,0,-.02),par=r);cyl((0,H/2,0),.0245,W,red,24,(0,PI/2,0),par=r)
    return r,hg
def oldbook(par=None,s=1):
    r=empty(par=par);r.scale=(s,)*3;W,H=1.05,1.45;k=mat('kagaz','#E9DFC8',.8);o=mat('old',rough=.62,coat=.05,bump=.25,scale=90,img='old.png');card(W,H,.008,o,k,k,(.02,.05,.05,.02),(0,0,.022),par=r)
    for j in range(6):card(W-.03,H-.03,.0055,mat('panna','#F4EFE4',.8),k,k,(0,)*4,(.0,0,-.014+j*.006),par=r)
    card(W,H,.008,k,mat('oldb','#C9B892',.7,bump=.2,scale=80),k,(.02,.05,.05,.02),(0,0,-.022),par=r);return r
gold=lambda:mat('sona','#FFB52E',.16,1,bump=.03,scale=60)
def sparks(n,c,seed=1,sp=(2,6),col='#FFB040',r=.012,g=-4.,emit=40):
    rg=np.random.default_rng(seed);d=rg.normal(size=(n,3));d/=np.linalg.norm(d,axis=1)[:,None];v=d*rg.uniform(*sp,n)[:,None];rr=r*rg.uniform(.4,1.6,n);m=mat('sp'+col+str(emit),col,emit=emit)
    t=(1+5**.5)/2;V=np.array([(-1,t,0),(1,t,0),(-1,-t,0),(1,-t,0),(0,-1,t),(0,1,t),(0,-1,-t),(0,1,-t),(t,0,-1),(t,0,1),(-t,0,-1),(-t,0,1)])/1.9;Fc=[(0,11,5),(0,5,1),(0,1,7),(0,7,10),(0,10,11),(1,5,9),(5,11,4),(11,10,2),(10,7,6),(7,1,8),(3,9,4),(3,4,2),(3,2,6),(3,6,8),(3,8,9),(4,9,5),(2,4,11),(6,2,10),(8,6,7),(9,8,1)]
    me=mesh(np.zeros((n*12,3)),[tuple(12*i+q for q in fc) for i in range(n) for fc in Fc]);o=add(me,m)
    def up(t):
        if t<0:o.hide_render=True;return
        o.hide_render=False;dr=1/(1+1.3*t);p=np.array(c)+v*t*dr;p[:,2]+=.5*g*t*t*.5;st=np.maximum(0,1-t/rg.__class__(np.random.PCG64(seed)).uniform(.5,1.6,n));P=(p[:,None]+V[None]*(rr*st)[:,None,None]).reshape(-1,3);me.vertices.foreach_set('co',P.astype(np.float32).ravel());me.update()
    return up
def embers(n,rng,seed=3,col='#FF7A30',r=.006,emit=25):
    rg=np.random.default_rng(seed);lo,hi=map(np.array,rng);P=rg.uniform(lo,hi,(n,3));sz=r*rg.uniform(.4,1.8,n);ph=rg.uniform(0,6.3,(n,3));m=mat('em'+col,col,emit=emit);V=np.array([(1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1)],float);Fc=[(0,2,4),(2,1,4),(1,3,4),(3,0,4),(2,0,5),(1,2,5),(3,1,5),(0,3,5)]
    me=mesh(np.zeros((n*6,3)),[tuple(6*i+q for q in fc) for i in range(n) for fc in Fc]);add(me,m)
    def up(f):
        p=P+.12*np.sin(ph+f*.05*np.array([1,.8,.6]));p[:,2]=lo[2]+(P[:,2]-lo[2]+f*.012)%(hi[2]-lo[2]);me.vertices.foreach_set('co',(p[:,None]+V[None]*(sz*(.6+.4*np.sin(ph[:,0]+f*.3)))[:,None,None]).astype(np.float32).ravel());me.update()
    return up
def halo(z=2.2,e=2600,col='#FF2A18',e2=700):
    area((0,15,z),(0,30,z),2.5,e,col);area((0,17,z),(0,30,z),1.2,e2,'#FFB060')
def studio(floor='#1A0305'):
    world('#0A0103',1);m=mat('farsh',floor,.10,coat=1,bump=.02,scale=3);plane((0,0,0),80,80,m)
    # peeche gol parda
    n=60;v=[(30*math.sin(a),6+18*math.cos(a)*.9,z) for z in(0,24) for a in np.linspace(-1.5,1.5,n)];add(mesh(v,[(i,i+1,n+i+1,n+i) for i in range(n-1)]),mat('parda','#2A0407',.85),sm=True)
# ---------- imaarat (1 = 1 m)
def leaves(c,R,n,m,sz=.09,sq=.8,par=None):
    n=int(n)
    P=np.random.normal(size=(n,3));P/=np.linalg.norm(P,axis=1)[:,None];P*=(np.random.uniform(.5,1.05,n)**.6)[:,None];P=P*np.array(R if isinstance(R,tuple) else(R,R,R*sq))+np.array(c);a=np.random.normal(size=(n,3));a/=np.linalg.norm(a,axis=1)[:,None];b=np.cross(a,np.random.normal(size=(n,3)));b/=np.linalg.norm(b,axis=1)[:,None];s=sz*np.random.uniform(.6,1.3,n)[:,None]
    return add(mesh(np.stack([P-a*s,P+b*s*.45,P+a*s,P-b*s*.45],1).reshape(-1,3),[(4*i,4*i+1,4*i+2,4*i+3) for i in range(n)]),m,par=par)
def dakghar(par=None,det=1):
    w=mat('deewar','#E9DFCB',.75,bump=.35,scale=26,var=.10);r=mat('lalpatti','#B5181E',.45,coat=.2,bump=.08,scale=40);g=mat('sheesha','#0E1A22',.05,coat=1,spec=.9);fr=mat('chaukhat','#6B1014',.4);st=mat('patthar','#A9A196',.6,bump=.3,scale=30,var=.15);k=mat('loha','#1b1b1e',.4,.8);wl=mat('andar','#FFC98A',emit=1.6)
    B=lambda l,s,m,b=.02:box(l,s,m,b,par=par)
    B((0,3,3.6),(12,6,7.2),w,.04);B((0,-.06,7.0),(12.4,6.3,.55),r);B((0,-.06,7.35),(12.6,6.5,.14),w);B((0,-.05,3.55),(12.2,6.15,.34),r);B((0,-.02,.35),(12.15,6.1,.7),st)
    for x in(-4.2,4.2):B((x-1.65,-.05,3.6),(.22,.16,6.8),w);B((x+1.65,-.05,3.6),(.22,.16,6.8),w)
    for x in(-4.2,0,4.2):
        for z in(1.95,5.2):
            if x==0 and z<3:continue
            ww=2.0 if x else 2.4;B((x,-.02,z),(ww+.3,.14,1.75),fr);B((x,-.07,z),(ww,.1,1.5),g,.005);plane((x,-.045,z),ww-.1,1.4,wl,(PI/2,0,0),par)
            for q in range(1,4):B((x-ww/2+q*ww/4,-.14,z),(.05,.05,1.5),fr,.005)
            for q in range(7):B((x,-.2,z-.65+q*.215),(ww,.018,.018),k,.003)
            B((x,-.42,z+1.02),(ww+.6,.85,.10),r);B((x,-.16,z-.95),(ww+.4,.3,.09),st)
    B((0,-1.35,3.35),(5.0,2.9,.32),r);B((0,-1.35,3.55),(5.2,3.1,.1),w);plane((0,-2.86,4.15),4.9,.86,mat('board',rough=.35,coat=.4,img='board.png',emit=.35),(PI/2,0,0),par);B((0,-2.78,4.15),(5.05,.14,1.0),fr)
    for x in(-2.05,2.05):lathe((x,-2.45,0),[(.36,.45),(.36,.75),(.28,.82),(.24,1.0),(.22,2.9),(.3,3.05),(.34,3.2)],r,par=par);B((x,-2.45,.3),(.8,.8,.6),st)
    B((0,-.03,1.75),(2.6,.2,2.6),fr);plane((0,-.14,1.72),2.3,2.4,mat('daravaza','#FFB56A',emit=2.4),(PI/2,0,0),par)
    for q in range(13):B((-1.1+q*.183,-.2,1.7),(.022,.022,2.4),k,.003)
    for q in range(4):B((0,-2.2-q*.36,.52-q*.13),(3.2,.9,.14),st,.015)
    area((0,-1.4,3.1),(0,-1.4,0),1.6,60,'#FFD6A0').parent=par
    gr=[mat('p0','#2F5D22',.5,var=.3,scale=6),mat('p1','#4C8432',.5,var=.3,scale=6)]
    for s in(-1,1):
        for i in range(4):leaves((s*(2.9+i*.95),-.95,.75),(.62,.42,.42),1500*det,gr[i%2],.055,par=par)
        lathe((s*1.55,-3.0,0),[(.16,0),(.24,.42),(.27,.44)],mat('gamla','#9C4A2A',.7,bump=.2,scale=20),par=par)
        for q in range(16):
            a=q*2.4;V=[];n=9
            for t in range(n):u=t/(n-1);R=.72*u;z=.42+.95*u-.62*u*u*(1+.4*math.sin(q));wd=.05*math.sin(PI*min(1,u+.08));V+=[(R*math.cos(a)-wd*math.sin(a),R*math.sin(a)+wd*math.cos(a),z),(R*math.cos(a)+wd*math.sin(a),R*math.sin(a)-wd*math.cos(a),z)]
            add(mesh(V,[(2*i,2*i+1,2*i+3,2*i+2) for i in range(n-1)]),gr[q%2],(s*1.55,-3.0,0),par=par)
def letterbox(x,y,par=None,s=1):
    r=mat('dabba','#B80F16',.24,.05,coat=1,bump=.04,scale=30);k=mat('kaala','#100C0B',.5);L=lambda p,m:lathe((x,y,0),[(a*s,b*s) for a,b in p],m,par=par);L([(.29,0),(.29,.12),(.25,.15),(.25,1.12),(.31,1.16),(.31,1.22),(.24,1.30),(.11,1.37),(.001,1.39)],r);L([(.295,0),(.295,.1)],k);box((x,y-.25*s,.98*s),(.26*s,.04*s,.04*s),k,.005,par=par);box((x,y-.245*s,.6*s),(.26*s,.02*s,.34*s),mat('sona','#FFB52E',.16,1),.005,par=par)
def tree(x,y,h,R,n=9000,par=None):
    b=mat('chhaal','#5A4230',.9,bump=.8,scale=14);tube((x,y,0),(x+.1,y,h*.62),.17,b,par);gr=[mat('p0'),mat('p1')]
    for i in range(6):a=i*1.05;tube((x+.1,y,h*.5),(x+math.cos(a)*R*.7,y+math.sin(a)*R*.7,h*.8+.3*math.sin(i*2)),.06,b,par)
    for i in range(7):a=i*.9;r=0 if i==0 else R*.62;leaves((x+math.cos(a)*r,y+math.sin(a)*r,h*.88+.35*math.sin(i*1.7)),R*.62,n//7,gr[i%2],.10,par=par)
def sky(el=9,rot=-50,st=.35):
    w=bpy.data.worlds.new('w');S.world=w;w.use_nodes=True;N,L=w.node_tree.nodes,w.node_tree.links;t=N.new('ShaderNodeTexSky')
    try:t.sky_type='NISHITA'
    except TypeError:t.sky_type='MULTIPLE_SCATTERING'
    t.sun_elevation=math.radians(el);t.sun_rotation=math.radians(rot);t.sun_size=math.radians(1.2)
    L.new(t.outputs[0],N['Background'].inputs[0]);N['Background'].inputs[1].default_value=st
M=json.load(open('meta.json'));L_=M['L'];wd=lambda i,k:int(round((L_[i]['w'][k][1]-L_[i]['s'])*30))  # us line ke andar shabd ka frame
exec(open('shots4.py').read())
# ---------- render
RR=S.render;RR.engine='CYCLES';CY=S.cycles;CY.device='CPU';CY.samples=SPP;CY.use_adaptive_sampling=True;CY.adaptive_threshold=.04;CY.use_denoising=True;CY.denoiser='OPENIMAGEDENOISE';CY.max_bounces=globals().get("MXB",7);CY.diffuse_bounces=2;CY.glossy_bounces=4;CY.transmission_bounces=globals().get("TB",5);CY.transparent_max_bounces=8;CY.caustics_reflective=False;CY.caustics_refractive=False;CY.sample_clamp_indirect=4;CY.sample_clamp_direct=0;CY.blur_glossy=.6
RR.resolution_x=W_;RR.resolution_y=W_*16//9 if SHOT in('N1','INT') else W_*3//4;RR.use_persistent_data=True;RR.image_settings.file_format='JPEG';RR.image_settings.quality=96;S.view_settings.view_transform='AgX'
try:S.view_settings.look='AgX - Punchy'
except Exception:pass
S.view_settings.exposure=globals().get('EXP',0)
if globals().get('MB'):RR.use_motion_blur=False
for f in range(A,B,ST):
    anim(f);p=f'{OUT}/{SHOT}_{f:04d}.jpg';RR.filepath=os.path.abspath(p);bpy.context.view_layer.update();bpy.ops.render.render(write_still=True)
