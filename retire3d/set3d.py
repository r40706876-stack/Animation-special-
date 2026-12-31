import bpy,math,random,sys,json,os
from mathutils import Vector
import numpy as np
from bpy_extras.object_utils import world_to_camera_view as w2c
SET,OUT,SC,SPP,A,B,STEP=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]),int(sys.argv[5]),int(sys.argv[6]),int(sys.argv[7])
TEX=os.path.abspath('tex'); os.makedirs(OUT,exist_ok=True); random.seed(7); np.random.seed(7)
bpy.ops.wm.read_factory_settings(use_empty=True); S=bpy.context.scene; C=S.collection
def hx(h): v=[int(h[i:i+2],16)/255 for i in(1,3,5)]; return tuple((x/12.92 if x<=.04045 else((x+.055)/1.055)**2.4) for x in v)+(1,)
_m={}
def mat(n,col,rough=.6,metal=0,bump=0,scale=8,var=.0,coat=0,trans=0,emit=0):
    if n in _m: return _m[n]
    m=bpy.data.materials.new(n); m.use_nodes=True; N,L=m.node_tree.nodes,m.node_tree.links; p=N['Principled BSDF']
    p.inputs['Base Color'].default_value=hx(col); p.inputs['Roughness'].default_value=rough; p.inputs['Metallic'].default_value=metal
    if coat: p.inputs['Coat Weight'].default_value=coat
    if trans: p.inputs['Transmission Weight'].default_value=trans
    if emit: p.inputs['Emission Color'].default_value=hx(col); p.inputs['Emission Strength'].default_value=emit
    if bump or var:
        tc=N.new('ShaderNodeTexCoord'); t=N.new('ShaderNodeTexNoise'); t.inputs['Scale'].default_value=scale; t.inputs['Detail'].default_value=8; L.new(tc.outputs['Object'],t.inputs['Vector'])
        if bump: b=N.new('ShaderNodeBump'); b.inputs['Strength'].default_value=bump; b.inputs['Distance'].default_value=.02; L.new(t.outputs['Fac'],b.inputs['Height']); L.new(b.outputs['Normal'],p.inputs['Normal'])
        if var:
            t2=N.new('ShaderNodeTexNoise'); t2.inputs['Scale'].default_value=scale*.18; t2.inputs['Detail'].default_value=6; L.new(tc.outputs['Object'],t2.inputs['Vector'])
            r=N.new('ShaderNodeValToRGB'); c=hx(col); r.color_ramp.elements[0].position=.3; r.color_ramp.elements[1].position=.7
            r.color_ramp.elements[0].color=tuple(x*(1-var) for x in c[:3])+(1,); r.color_ramp.elements[1].color=tuple(min(1,x*(1+var*.5)) for x in c[:3])+(1,); L.new(t2.outputs['Fac'],r.inputs['Fac']); L.new(r.outputs['Color'],p.inputs['Base Color'])
    _m[n]=m; return m
def wood(n,c1,c2,scale=3,rough=.45,ax=(1,12,1)):
    if n in _m: return _m[n]
    m=bpy.data.materials.new(n); m.use_nodes=True; N,L=m.node_tree.nodes,m.node_tree.links; p=N['Principled BSDF']; tc=N.new('ShaderNodeTexCoord'); mp=N.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=ax
    t=N.new('ShaderNodeTexNoise'); t.inputs['Scale'].default_value=scale; t.inputs['Detail'].default_value=10; t.inputs['Distortion'].default_value=.6; r=N.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].color=hx(c1); r.color_ramp.elements[1].color=hx(c2); r.color_ramp.elements[0].position=.35; r.color_ramp.elements[1].position=.68
    b=N.new('ShaderNodeBump'); b.inputs['Strength'].default_value=.18; b.inputs['Distance'].default_value=.01
    L.new(tc.outputs['Object'],mp.inputs['Vector']); L.new(mp.outputs['Vector'],t.inputs['Vector']); L.new(t.outputs['Fac'],r.inputs['Fac']); L.new(r.outputs['Color'],p.inputs['Base Color']); L.new(t.outputs['Fac'],b.inputs['Height']); L.new(b.outputs['Normal'],p.inputs['Normal']); p.inputs['Roughness'].default_value=rough; p.inputs['Coat Weight'].default_value=.15
    _m[n]=m; return m
def imgmat(n,rough=.5,emit=0):
    k='i'+n
    if k in _m: return _m[k]
    m=bpy.data.materials.new(k); m.use_nodes=True; N,L=m.node_tree.nodes,m.node_tree.links; p=N['Principled BSDF']; t=N.new('ShaderNodeTexImage'); t.image=bpy.data.images.load(f'{TEX}/{n}.png'); L.new(t.outputs['Color'],p.inputs['Base Color']); p.inputs['Roughness'].default_value=rough
    if emit: L.new(t.outputs['Color'],p.inputs['Emission Color']); p.inputs['Emission Strength'].default_value=emit
    _m[k]=m; return m
def obj(me,m,loc=(0,0,0),rot=(0,0,0),bev=0,smooth=False):
    o=bpy.data.objects.new('o',me); C.objects.link(o); o.location=loc; o.rotation_euler=rot
    if m: me.materials.append(m)
    if smooth:
        for f in me.polygons: f.use_smooth=True
    if bev: d=o.modifiers.new('b','BEVEL'); d.width=bev; d.segments=3; d.limit_method='ANGLE'
    return o
def mesh(v,f): me=bpy.data.meshes.new('m'); me.from_pydata(v,[],f); me.update(); return me
def box(loc,size,m,bev=.01,rot=(0,0,0)):
    x,y,z=[s/2 for s in size]; v=[(a,b,c) for a in(-x,x) for b in(-y,y) for c in(-z,z)]
    return obj(mesh(v,[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)]),m,loc,rot,bev)
def lathe(loc,prof,m,n=48,rot=(0,0,0),smooth=True):
    v=[(r*math.cos(2*math.pi*i/n),r*math.sin(2*math.pi*i/n),z) for r,z in prof for i in range(n)]; f=[(j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i) for j in range(len(prof)-1) for i in range(n)]
    f+=[tuple(range(n))[::-1],tuple((len(prof)-1)*n+i for i in range(n))]; o=obj(mesh(v,f),m,loc,rot,0,smooth)
    if smooth: d=o.modifiers.new('e','EDGE_SPLIT'); d.split_angle=.7
    return o
def cyl(loc,r,h,m,n=32,rot=(0,0,0),bev=0): b=min(bev,r*.4,h*.4); return lathe(loc,[(r-b,-h/2),(r,-h/2+b),(r,h/2-b),(r-b,h/2)] if b else [(r,-h/2),(r,h/2)],m,n,rot)
def tube(p,q,r,m): p,q=Vector(p),Vector(q); d=q-p; o=cyl((p+q)/2,r,d.length,m,14); o.rotation_mode='QUATERNION'; o.rotation_quaternion=d.to_track_quat('Z','Y'); return o
def torus(loc,R,r,m,rot=(0,0,0)): bpy.ops.mesh.primitive_torus_add(major_radius=R,minor_radius=r,location=loc,rotation=rot,major_segments=56,minor_segments=12); o=bpy.context.object; o.data.materials.append(m); [setattr(f,'use_smooth',True) for f in o.data.polygons]; return o
def pic(loc,w,h,n,rot=(math.pi/2,0,0),emit=0,rough=.5):
    me=mesh([(-w/2,-h/2,0),(w/2,-h/2,0),(w/2,h/2,0),(-w/2,h/2,0)],[(0,1,2,3)]); uv=me.uv_layers.new(); 
    for i,c in enumerate([(0,0),(1,0),(1,1),(0,1)]): uv.data[i].uv=c
    return obj(me,imgmat(n,rough,emit),loc,rot)
def leaves(center,R,n,m,size=.09,squash=.8):
    """asli patte: hazaaron chhote chaukor, gol jhurmut par"""
    P=np.random.normal(size=(n,3)); P/=np.linalg.norm(P,axis=1)[:,None]; P*=(R*np.random.uniform(.55,1.05,n)**.6)[:,None]; P[:,2]*=squash; P+=np.array(center)
    a=np.random.normal(size=(n,3)); a/=np.linalg.norm(a,axis=1)[:,None]; b=np.cross(a,np.random.normal(size=(n,3))); b/=np.linalg.norm(b,axis=1)[:,None]; s=size*np.random.uniform(.6,1.3,n)[:,None]
    V=np.stack([P-a*s,P+b*s*.45,P+a*s,P-b*s*.45],1).reshape(-1,3); return obj(mesh(V.tolist(),[(4*i,4*i+1,4*i+2,4*i+3) for i in range(n)]),m)
def grass(n,xr,yr,m,h=.12,avoid=None):
    V=[];F=[]
    while len(F)<n:
        x,y=random.uniform(*xr),random.uniform(*yr)
        if avoid and avoid(x,y): continue
        k=len(V); a=random.uniform(0,6.28); hh=h*random.uniform(.5,1.4); lx,ly=random.uniform(-.05,.05),random.uniform(-.05,.05); w=.007
        V+=[(x-w*math.cos(a),y-w*math.sin(a),0),(x+w*math.cos(a),y+w*math.sin(a),0),(x+lx,y+ly,hh)]; F.append((k,k+1,k+2))
    obj(mesh(V,F),m)
def tree(x,y,h,R,n=9000):
    b=wood('chhaal','#4A3524','#7A5C40',4,.9); tube((x,y,0),(x+.1,y,h*.6),.17,b)
    for i in range(6): a=i*1.05; tube((x+.1,y,h*.5),(x+math.cos(a)*R*.7,y+math.sin(a)*R*.7,h*.8+.3*math.sin(i*2)),.06,b)
    for i in range(7): a=i*.9; r=R*(.0 if i==0 else .62); leaves((x+math.cos(a)*r,y+math.sin(a)*r,h*.88+.35*math.sin(i*1.7)),R*.62,n//7,mat('patta%d'%(i%2),['#3E7A2C','#5A9638'][i%2],.55,var=.25,scale=6))
def sky(el=32,rot=140,st=.28,sun=True):
    w=bpy.data.worlds.new('w'); S.world=w; w.use_nodes=True; N,L=w.node_tree.nodes,w.node_tree.links; t=N.new('ShaderNodeTexSky'); t.sky_type='NISHITA'; t.sun_elevation=math.radians(el); t.sun_rotation=math.radians(rot); t.sun_size=math.radians(1.6); t.sun_disc=sun; t.dust_density=1.6; L.new(t.outputs['Color'],N['Background'].inputs['Color']); N['Background'].inputs['Strength'].default_value=st
def flat(c,st): w=bpy.data.worlds.new('w'); S.world=w; w.use_nodes=True; b=w.node_tree.nodes['Background']; b.inputs['Color'].default_value=hx(c); b.inputs['Strength'].default_value=st
def area(loc,to,size,e,col='#FFFFFF'):
    l=bpy.data.lights.new('l','AREA'); l.size=size; l.energy=e; l.color=hx(col)[:3]; o=bpy.data.objects.new('l',l); C.objects.link(o); o.location=loc; o.rotation_euler=(Vector(to)-Vector(loc)).to_track_quat('-Z','Y').to_euler(); return o
cam=bpy.data.cameras.new('c'); co=bpy.data.objects.new('c',cam); C.objects.link(co); S.camera=co
def look(p,t,lens=35,fst=None): co.location=p; co.rotation_euler=(Vector(t)-Vector(p)).to_track_quat('-Z','Y').to_euler(); cam.lens=lens; cam.sensor_fit='VERTICAL'; cam.sensor_height=36; cam.dof.use_dof=bool(fst); cam.dof.focus_distance=(Vector(t)-Vector(p)).length; cam.dof.aperture_fstop=fst or 8
def cyc(loc,m,mr):   # cycle
    x,y=loc; R=.33
    for dx in(-.52,.52): 
        torus((x+dx,y,R),R,.018,m,(math.pi/2,0,0)); cyl((x+dx,y,R),.03,.1,mr,rot=(math.pi/2,0,0))
        for k in range(12): a=k*math.pi/6; tube((x+dx,y,R),(x+dx+R*math.cos(a),y,R+R*math.sin(a)),.0025,mr)
    f=mat('laalpaint','#8E1118',.3,.2,coat=.5); P=dict(b=(x-.52,y,R),k=(x-.08,y,R-.02),s=(x-.2,y,.82),h=(x+.36,y,.86),a=(x+.52,y,R))
    for p,q in(('b','k'),('k','s'),('b','s'),('s','h'),('k','h'),('h','a')): tube(P[p],P[q],.016,f)
    tube((x+.36,y,.86),(x+.34,y,1.02),.013,mr); tube((x+.34,y-.26,1.02),(x+.34,y+.26,1.02),.012,mr); box((x-.22,y,.9),(.26,.15,.06),mat('gaddi','#1D1512',.6),.03); box((x-.6,y,.70),(.34,.18,.02),mr,.003)
    box((x-.6,y-.02,.86),(.30,.16,.26),mat('thaila','#B3151B',.8,bump=.4,scale=60),.05)
def dabba(x,y,s=1):   # laal letter box
    r=mat('dabba','#B80F16',.28,.1,coat=.8,bump=.05,scale=40); k=mat('kaala','#15110F',.5); lathe((x,y,0),[(.27*s,0),(.27*s,.1*s),(.23*s,.12*s),(.23*s,1.12*s),(.29*s,1.15*s),(.29*s,1.2*s),(.22*s,1.28*s),(.1*s,1.34*s),(.0001,1.36*s)],r); box((x,y-.235*s,.98*s),(.24*s,.03*s,.035*s),k,.005); lathe((x,y,0),[(.275*s,0),(.275*s,.09*s)],k); pic((x,y-.242*s,.62*s),.24*s,.29*s,'patr')
def depth_out(near,far):
    S.view_layers[0].use_pass_z=True; S.use_nodes=True; N,L=S.node_tree.nodes,S.node_tree.links; N.clear(); r=N.new('CompositorNodeRLayers'); c=N.new('CompositorNodeComposite'); L.new(r.outputs['Image'],c.inputs['Image']); m=N.new('CompositorNodeMapRange'); m.inputs[1].default_value=near; m.inputs[2].default_value=far; m.inputs[3].default_value=0; m.inputs[4].default_value=1; m.use_clamp=True; L.new(r.outputs['Depth'],m.inputs[0]); o=N.new('CompositorNodeOutputFile'); o.base_path=OUT; o.format.file_format='PNG'; o.format.color_mode='BW'; o.format.color_depth='16'; o.file_slots[0].path=f'{SET}_z_'; L.new(m.outputs[0],o.inputs[0])
INFO={}; anim=None; expo=0
if SET=='bahar':
    sky(30,215,.115); expo=-.05
    g=mat('mitti','#B98B5A',.95,bump=.7,scale=9,var=.3); obj(mesh([(-1500,-14,0),(1500,-14,0),(1500,3000,0),(-1500,3000,0)],[(0,1,2,3)]),g)
    w=mat('chuna','#F3E2B8',.9,bump=.25,scale=22,var=.10); red=mat('geru','#9C2A20',.85,bump=.2,scale=22,var=.15); wh=mat('safed','#F6F1E4',.8,bump=.1,scale=30); bl=wood('darwaza','#1F5C56','#2F7D74',3,.5,(8,1,1)); iron=mat('loha','#2A2624',.45,.7); st=mat('patthar','#A99A86',.85,bump=.5,scale=14,var=.2)
    box((0,3.6,1.9),(8.4,3.6,3.8),w,.03); box((0,1.79,.45),(8.42,.06,.9),red,.01); box((0,1.9,3.95),(8.9,4.2,.18),wh,.03); box((0,-.05,4.2),(8.9,.14,.5),wh,.03)
    box((0,.9,3.0),(8.8,2.1,.14),wh,.02); box((0,.9,.12),(8.8,2.3,.24),st,.03); box((0,-.45,.06),(2.6,.5,.12),st,.02)
    for x in(-4.1,-1.75,1.75,4.1): box((x,0,1.6),(.26,.26,2.8),wh,.02); box((x,0,.55),(.30,.30,.7),red,.02); box((x,0,2.9),(.38,.38,.12),wh,.02)
    box((0,-.16,3.66),(4.6,.08,1.0),mat('patti','#7A1015',.5),.02); pic((0,-.206,3.66),4.4,.92,'naam',rough=.35)
    box((0,1.76,1.3),(1.3,.08,2.3),mat('chaukhat','#5A3B22',.6),.02); box((-.3,1.70,1.28),(.56,.05,2.12),bl,.015); box((.3,1.70,1.28),(.56,.05,2.12),bl,.015)
    for sx in(-.3,.3):
        for z in(.75,1.7): box((sx,1.67,z),(.38,.02,.62),bl,.02)
    for x in(-2.9,2.9):
        box((x,1.76,1.65),(1.4,.1,1.3),bl,.02); box((x,1.73,1.65),(1.16,.06,1.06),mat('kaanch','#20333B',.08,.0,coat=1),.005)
        for k in range(7): cyl((x-.48+k*.16,1.68,1.65),.011,1.1,iron,10)
    dabba(2.45,-1.0,1.15); cyc((-2.35,-1.0),mat('tyre','#171513',.8),mat('chrome','#C9CCD0',.2,1))
    for x,y in((-2.2,.25),(2.9,.3),(3.5,.25)): lathe((x,y,.24),[(.13,0),(.19,.2),(.21,.28),(.18,.29),(.17,.24)],mat('gamla','#B4562F',.85,bump=.3)); leaves((x,y,.72),.27,420,mat('pauda','#4C8C33',.5,var=.3),.07,1)
    box((1.05,1.45,.45),(.9,.35,.06),wood('bench','#6A4327','#9A6A3F')); [box((1.05+dx,1.45,.33),(.05,.3,.2),iron) for dx in(-.38,.38)]
    tree(-4.9,6.8,8.2,2.9,16000); tree(4.4,8.5,8.8,3.0,14000); [leaves((x,y,.35),.55,700,mat('jhaadi%d'%(i%2),['#3E7A2C','#6A9A3C'][i%2],.6,var=.3),.08,.8) for i,(x,y) in enumerate(((-3.9,-1.1),(3.8,-.9),(-4.5,-2.0),(4.4,-2.2)))]
    for i in range(16): x=-34+i*4.6; leaves((x,34+5*math.sin(i*2.1),2.2),3.2+math.sin(i),900,mat('door','#6C9455',.8,var=.2),.42,.8)
    grass(26000,(-11,11),(-5,16),mat('ghaas','#6F9A3E',.7,var=.3),.13,lambda x,y:(-4.7<x<4.7 and y>-.6) or abs(x+.25*math.sin(y*2))<1.7+.25*math.sin(x*5+y*3) )
    tube((7.4,1.5,0),(7.4,1.5,7.5),.09,mat('khamba','#8C8A84',.9)); tube((6.6,1.5,6.9),(8.2,1.5,6.9),.05,iron)
    for z in(6.95,6.9): tube((6.8 if z>6.92 else 8,1.5,z),(-20,4,z-.4),.008,iron)
    look((0,-9.6,1.7),(0,1,2.45),25,None); depth_out(5,45)
if SET=='andar':
    flat('#BFD6EA',.35); expo=.15
    w=mat('dw1','#F1DFB4',.9,bump=.2,scale=26,var=.08); r=mat('dw2','#8E2A24',.7,bump=.15,scale=26,var=.1); wd=wood('lakdi','#5B3418','#94602F',2.2,.38); wd2=wood('lakdi2','#6F4422','#A87440',2.2,.4,(12,1,1)); iron=mat('loha','#2A2624',.4,.8)
    fl=mat('farsh','#C9B48E',.35,bump=.05,var=.12,coat=.25); 
    for i in range(-5,6):
        for j in range(-6,7): box((i*.62,j*.62,-.02),(.612,.612,.04),fl if (i+j)%2 else mat('farsh2','#8F3A2E',.35,var=.12,coat=.25),.004)
    box((0,3.05,1.8),(6.6,.1,3.8),w); box((0,2.985,.55),(6.6,.04,1.1),r); box((0,2.97,1.12),(6.6,.05,.05),wd)
    box((3.25,0,1.8),(.1,7,3.8),w); box((3.19,0,.55),(.04,7,1.1),r); box((0,0,3.72),(6.6,7,.1),mat('chhat','#F7F2E6',.9))
    # khidki baayein: dhoop aati hai
    for y0,y1,z0,z1 in((-3.5,-.6,0,3.7),(1.5,3.1,0,3.7),(-.6,1.5,0,1.15),(-.6,1.5,2.75,3.7)): box((-3.25,(y0+y1)/2,(z0+z1)/2),(.12,y1-y0,z1-z0),w,.0)
    for z in(1.15,1.95,2.75): box((-3.22,.45,z),(.1,2.2,.07),wd)
    for y in(-.6,-.08,.45,.98,1.5): box((-3.22,y,1.95),(.07,.05,1.6),wd)
    for y in np.linspace(-.5,1.4,13): cyl((-3.25,float(y),1.95),.009,1.6,iron,8)
    l=bpy.data.lights.new('s','SUN'); l.energy=5.5; l.angle=.012; l.color=hx('#FFDFA8')[:3]; o=bpy.data.objects.new('s',l); C.objects.link(o); o.rotation_euler=(Vector((1,.55,-.62))).to_track_quat('-Z','Y').to_euler()
    area((-3.0,.4,2.0),(1,.8,1.0),1.6,55,'#DDEBFF'); area((0,-2.6,3.5),(0,2,1),2.6,150,'#FFEBD0')
    # chitthi ke khaane
    X,Z=.55,2.12; box((X,2.86,Z),(2.62,.30,1.72),wd,.015); 
    for a in range(6):
        for b in range(5):
            x=X-1.03+a*.412; z=Z-.66+b*.33; box((x,2.70,z),(.375,.05,.295),mat('andhera','#2C170B',.9),.004)
            for q in range(random.randint(3,8)): c=random.choice(['#FFF8E6','#F6E3B4','#E9B9A0','#F2DFAF','#DCE9F5','#F7EFD9','#E9C9A0']); box((x-.12+q*.042,2.665,z-.03+random.uniform(-.01,.02)),(.012,.06,.20+random.uniform(-.03,.02)),mat('chit'+c,c,.85),.001,(0,random.uniform(-.16,.10),0))
        box((X-1.236+a*.412,2.69,Z),(.03,.07,1.64),wd2,.004)
    for b in range(6): box((X,2.69,Z-.825+b*.33),(2.5,.07,.03),wd2,.004)
    # ghadi, calendar
    cyl((-1.55,2.95,2.75),.30,.06,wd,48,(math.pi/2,0,0),.015); cyl((-1.55,2.91,2.75),.255,.02,mat('mukh','#FFFBEF',.4),48,(math.pi/2,0,0)); 
    for k in range(12): a=k*math.pi/6; box((-1.55+.215*math.sin(a),2.895,2.75+.215*math.cos(a)),(.012,.006,.04),iron,.001,(0,a,0))
    tube((-1.55,2.89,2.75),(-1.43,2.89,2.85),.008,iron); tube((-1.55,2.888,2.75),(-1.60,2.888,2.94),.006,iron); pic((-1.55,2.955,1.86),.52,.70,'cal',rough=.7)
    # counter
    box((.2,1.75,.52),(4.6,.62,.95),wd2,.02); box((.2,1.70,1.02),(4.8,.78,.07),wd,.02)
    for k in range(5): box((-1.65+k*.92,1.425,.5),(.78,.03,.72),wd,.03)
    for x,y,s,c in((-1.65,1.75,(.42,.32,.28),'#B98553'),(-1.58,1.75,(.30,.26,.20),'#C99763'),(1.75,1.8,(.5,.36,.34),'#B07D4C')):
        z=1.055+s[2]/2+(.28 if c=='#C99763' else 0); box((x,y,z),s,mat('gatta'+c,c,.9,bump=.2,scale=30,var=.1),.008,(0,0,.12 if c!='#C99763' else -.2)); box((x,y-s[1]/2-.001,z),(.05,.004,s[2]),mat('tape','#E3CDA0',.3),0,(0,0,.12 if c!='#C99763' else -.2)) if 0 else None
    cyl((.95,1.62,1.075),.11,.03,mat('syahi','#1D2A63',.6),32,bev=.005); tube((1.12,1.6,1.06),(1.12,1.6,1.2),.03,wd2); cyl((1.12,1.6,1.21),.035,.04,wd,24,bev=.01)
    for k in range(9): box((.35+random.uniform(-.02,.02),1.65,1.062+k*.006),(.26,.17,.005),mat('patra%d'%(k%3),['#FFF8E6','#F2DFAF','#E8EEF6'][k%3],.85),.001,(0,0,random.uniform(-.25,.25)))
    # pankha, tubelight
    cyl((0,.8,3.35),.10,.16,wh2:=mat('pf','#EFE7D6',.4,.1),24,bev=.03); tube((0,.8,3.4),(0,.8,3.7),.015,iron); [box((.55*math.cos(a),.8+.55*math.sin(a),3.32),(.95,.15,.012),wh2,.004,(0.12,0,a)) for a in(.4,2.5,4.6)]
    box((1.9,2.93,3.25),(1.2,.06,.07),wh2); cyl((1.9,2.87,3.25),.02,1.15,mat('tube','#F4FAFF',.3,emit=5),16,(0,math.pi/2,0))
    look((0,-4.5,1.62),(0,2.4,1.72),30,None); depth_out(2,12)
def coin(): return [(.0001,-.0011),(.0118,-.0011),(.0125,-.0008),(.0125,.0008),(.0118,.0011),(.0108,.0011),(.0105,.0007),(.0001,.0007)]
if SET=='sikke':
    flat('#E8D3B0',.45); expo=-.1
    box((0,.6,-.01),(3.2,2.6,.02),wood('mez','#4A2812','#8A5529',5,.5,(1,14,1)),0); gold=mat('sona','#F2B53A',.24,1,bump=.10,scale=300); cop=mat('sona2','#FFD873',.18,1,bump=.08,scale=300)
    def stack(x,y,n,m,z0=0): 
        L=[]
        for i in range(n): L.append(lathe((x+random.uniform(-.0006,.0006),y+random.uniform(-.0006,.0006),.0012+z0+i*.0023),coin(),m,40,(0,0,random.random()*6)))
        return L
    for i in range(10): stack(-.062+(i%5)*.031,.052+(i//5)*.031,10,gold)
    three=[(-.030,-.018),(0,-.026),(.030,-.018)]; T=[stack(x,y,1,cop)[0] for x,y in three]
    six=[stack(-.0465+i%4*.031,-.012-(i//4)*.031,(10 if i<6 else 3),cop) for i in range(7)]
    area((-.25,-.10,.38),(0,0,0),.16,3.4,'#FFE2B0'); area((.3,.22,.28),(0,.02,0),.2,1.8,'#BFD4FF'); area((0,-.4,.25),(0,0,0),.3,.7,'#FFF3DC')
    area((0,.25,.35),(0,0,0),.35,2.2,'#FFFFFF'); look((0,-.34,.30),(0,.018,.004),44,7)
    def anim(f):
        a=f<30     # 0-29: teen sikke; 30-79: tirsath
        for i,o in enumerate(T): u=min(1,max(0,(f-3-i*7)/9)); o.location.z=.0012+(1-u*u)*.16 if u<1 else .0012; o.rotation_euler=((1-u)*2.2,(1-u)*1.4,0); o.hide_render=not a or u<=0
        k=0
        for s in six:
            for o in s: u=min(1,max(0,(f-32-k*.55)/7)); zz=.0012+s.index(o)*.0023; o.location.z=zz+(1-u*u)*.15; o.hide_render=a or u<=0; k+=1
if SET=='seedhi':
    sky(29,205,.105); expo=-.05
    st=mat('sangmar','#EFE3CB',.42,bump=.12,scale=16,var=.10,coat=.2); rd=mat('kaaleen','#A3151B',.9,bump=.5,scale=90,var=.12); gold=mat('sona','#E9AE3A',.25,1); wall=mat('diw','#D9C39A',.85,bump=.3,scale=10,var=.15)
    n,ry,rz=31,.44,.235; W=2.3
    for i in range(n):
        y,z=i*ry,(i+1)*rz; box((0,y,z/2-.6),(W,ry+.004,z+1.2),st,.012); box((0,y-.002,z+.006),(1.25,ry+.012,.014),rd,.004); box((0,y-ry/2-.006,z-rz/2),(1.25,.014,rz+.01),rd,.003)
        if i%2==0:
            for sx in(-1,1): cyl((sx*(W/2-.08),y,z+.32),.018,.64,gold,12); lathe((sx*(W/2-.08),y,z+.64),[(.0001,-.03),(.03,0),(.0001,.035)],gold,16)
    for sx in(-1,1): tube((sx*(W/2-.08),0,rz+.62),(sx*(W/2-.08),(n-1)*ry,n*rz+.62),.024,gold)
    top=n*rz; yt=(n-1)*ry
    for s,k in((0,1),(10,10),(20,20),(30,30)): 
        y,z=s*ry,(s+1)*rz; x=-(W/2+.30); box((x,y+.05,z-.2),(.8,.5,.4),st,.02); tube((x,y+.1,z),(x,y+.1,z+.95),.022,gold); box((x,y+.1,z+1.12),(.86,.05,.44),mat('phrame','#8E1118',.4),.02); pic((x,y+.070,z+1.12),.82,.40,f'm{k}',rough=.5)
    # aage kuch nahi: laal rok
    for k in range(9): box((-1.0+k*.25,yt+.34,top+.50),(.25,.07,.20),mat('rok%d'%(k%2),['#D8232A','#FFFFFF'][k%2],.5),.003,(0,0,0))
    for sx in(-1,1): tube((sx*1.05,yt+.34,top-.1),(sx*1.05,yt+.34,top+.62),.03,mat('loha','#2A2624',.4,.8))
    pic((0,yt+.30,top+.98),1.5,.6,'ant',rough=.4); box((0,yt+.335,top+.98),(1.56,.05,.66),mat('loha','#2A2624',.4,.8),.01)
    # MTS ka chabutra: oonchai (36940/39886) hisaab se
    H=rz+(top-rz)*(36940-16300)/(39886-16300); MX=4.9; MY=yt-.6; box((MX,MY,H/2-.6),(2.7,2.4,H+1.2),mat('mtsdiw','#C8D6E6',.6,bump=.15,scale=12,var=.08),.03); box((MX,MY,H+.03),(2.9,2.6,.1),st,.02); box((MX,MY,H+.085),(1.6,1.5,.02),mat('neelikaaleen','#17457A',.9,bump=.4,scale=80),.004)
    for sx in(-1,1): tube((MX+sx*1.15,MY+.9,H),(MX+sx*1.15,MY+.9,H+2.7),.04,gold)
    box((MX,MY+.9,H+2.45),(2.5,.07,.9),mat('nf','#0F2E52',.4),.02); pic((MX,MY+.86,H+2.45),2.36,.80,'mts',rough=.4)
    # neeche zameen, gaon, baadal
    obj(mesh([(-2500,-60,-1),(2500,-60,-1),(2500,4000,-1),(-2500,4000,-1)],[(0,1,2,3)]),mat('khet','#8FAE5A',.95,bump=.4,scale=2,var=.35))
    for i in range(26): leaves((random.uniform(-45,45),random.uniform(26,90),1.5),random.uniform(2.5,4.5),900,mat('patta%d'%(i%2),['#4F8A3A','#6BA548'][i%2],.6,var=.25),.45,.75)
    for i in range(14): x=-420+i*65; bpy.ops.mesh.primitive_uv_sphere_add(radius=60+22*math.sin(i*1.9),location=(x,430+30*math.sin(i*2.3),-38),segments=48,ring_count=24); o=bpy.context.object; o.scale.z=.62; o.data.materials.append(mat('pahaad%d'%(i%2),['#8FA9B8','#9DB5B0'][i%2],1)); [setattr(q,'use_smooth',True) for q in o.data.polygons]
    cl=mat('baadal','#FFFFFF',1.0,emit=.25)
    for i in range(15):
        cx,cy,cz=random.choice([-1,1])*random.uniform(4,30),random.uniform(26,75),random.uniform(6,26)
        for q in range(7): bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=4,radius=random.uniform(1.0,2.4),location=(cx+q*1.3-4,cy+random.uniform(-1,1),cz+random.uniform(-.5,.8))); o=bpy.context.object; o.scale.z=.62; o.data.materials.append(cl); [setattr(f,'use_smooth',True) for f in o.data.polygons]
    def ease(u): u=min(1,max(0,u)); return u*u*(3-2*u)
    def anim(f):
        """0-179 chadhna (kadam 0->30 barabar chaal), 180-239 MTS ki taraf"""
        s=min(30,30*f/179); g=ease((f-180)/59); y,z=s*ry,(s+1)*rz
        p=Vector((.30,y-6.6,z+1.75)).lerp(Vector((2.75,MY-11.2,H+2.3)),g); t=Vector((-.05,y+.5,z+1.15)).lerp(Vector((2.72,MY,H+.75)),g); look(p,t,33-3*g,None)
        q=lambda v:[round(x,4) for x in w2c(S,co,Vector(v))]; bpy.context.view_layer.update()
        INFO[f]=dict(kadam=round(s,3),golu=q((0,y-.02,z)),golu_up=q((0,y-.02,z+1.5)),mts=q((MX,MY-.2,H+.1)),mts_up=q((MX,MY-.2,H+1.6)))
if SET=='raasta':
    sky(30,212,.112); expo=-.05
    def ease(u): u=min(1,max(0,u)); return u*u*(3-2*u)
    before=set(bpy.data.objects)
    w=mat('chuna','#F0D9A2',.9,bump=.25,scale=14,var=.12); red=mat('geru','#A8402C',.85,bump=.2,scale=22,var=.15); wh=mat('safed','#F6F1E4',.8,bump=.1,scale=30); bl=wood('darwaza','#1D4E86','#2F6FAE',3,.5,(8,1,1)); lk=wood('lakdi','#5B3418','#94602F',2.2,.5); st=mat('patthar','#A99A86',.85,bump=.5,scale=14,var=.2)
    box((0,2.0,1.35),(4.6,3.4,2.7),w,.03); box((0,.28,.3),(4.62,.06,.6),red,.01); box((0,-.25,.1),(5.0,1.3,.2),st,.03)
    ty=mat('khaprail','#B5492B',.8,bump=.4,scale=30,var=.25)
    for side in(-1,1):
        a=.52
        for r in range(9):   # khaprail ki kataar
            d=(r+.5)*.40; y=2.0+side*(.05+d*math.cos(a)); z=4.05-d*math.sin(a); box((0,y,z),(5.5,.46,.09),ty,.03,(-side*a+side*.06,0,0))
            for q in range(18): cyl((-2.6+q*.306,y,z+.05),.075,.46,ty,10,(math.pi/2-side*a,0,0)) if side<0 else None
    obj(mesh([(-2.3,.3,2.7),(-2.3,3.7,2.7),(-2.3,2.0,3.9)],[(0,1,2)]),w); obj(mesh([(2.3,.3,2.7),(2.3,3.7,2.7),(2.3,2.0,3.9)],[(0,1,2)]),w)
    for x in(-2.2,-.95,.95,2.2): cyl((x,-.75,1.25),.07,2.2,lk,14)
    box((0,-.75,2.38),(4.8,.12,.12),lk,.01)
    box((0,.27,1.15),(1.15,.08,2.1),lk,.02); box((0,.225,1.12),(.98,.03,1.95),mat('andar','#3A2312',.9),0); box((-.62,.05,1.12),(.05,.5,1.95),bl,.01,(0,0,.5)); box((.62,.05,1.12),(.05,.5,1.95),bl,.01,(0,0,-.5))
    for x in(-1.55,1.55): box((x,.27,1.5),(.8,.08,.9),bl,.02); box((x,.23,1.5),(.62,.03,.72),mat('kaanch','#20333B',.1,coat=1),0); [cyl((x-.22+k*.11,.21,1.5),.01,.72,lk,8) for k in range(5)]
    box((0,-1.42,2.78),(2.1,.06,.64),lk,.02); pic((0,-1.455,2.78),2.02,.58,'ghar')
    for x in(-2.15,2.15): lathe((x,-.95,.2),[(.13,0),(.19,.2),(.21,.28),(.18,.29),(.17,.24)],mat('gamla','#B4562F',.85,bump=.3)); leaves((x,-.95,.72),.28,420,mat('pauda','#4C8C33',.5,var=.3),.07,1)
    E=bpy.data.objects.new('gharE',None); C.objects.link(E)
    for o in set(bpy.data.objects)-before-{E}: o.parent=E
    far=mat('khet','#8FAE5A',.95,bump=.4,scale=2,var=.35); obj(mesh([(-2500,-60,-.02),(2500,-60,-.02),(2500,4000,-.02),(-2500,4000,-.02)],[(0,1,2,3)]),far)
    V=[];F=[]; ys=[-14+i*.8 for i in range(150)]
    for i,y in enumerate(ys): V+=[(-1.75-.12*math.sin(y*1.7),y,.004),(1.75+.12*math.sin(y*1.3+1),y,.004)]; F+=[(2*i-2,2*i-1,2*i+1,2*i)] if i else []
    obj(mesh(V,F),mat('mitti','#BE9160',.95,bump=.7,scale=9,var=.3))
    grass(30000,(-9,9),(-5,24),mat('ghaas','#6F9A3E',.7,var=.3),.16,lambda x,y:abs(x)<1.85)
    for i in range(7):
        for sx in(-1,1): tree(sx*(7.6+1.2*math.sin(i*2.3+sx)),6+i*8.5+sx*1.5,6.2+math.sin(i*1.7),2.3,5200)
    for i in range(10): 
        for sx in(-1,1): leaves((sx*(3.4+.4*math.sin(i*3)),1+i*5.2+sx,.35),.6,650,mat('jhaadi%d'%(i%2),['#3E7A2C','#6A9A3C'][i%2],.6,var=.3),.09,.8)
    for i in range(14): x=-420+i*65; bpy.ops.mesh.primitive_uv_sphere_add(radius=60+22*math.sin(i*1.9),location=(x,430+30*math.sin(i*2.3),-38),segments=48,ring_count=24); o=bpy.context.object; o.scale.z=.62; o.data.materials.append(mat('pahaad%d'%(i%2),['#8FA9B8','#9DB5B0'][i%2],1)); [setattr(q,'use_smooth',True) for q in o.data.polygons]
    cl=mat('baadal','#FFFFFF',1.0,emit=.25)
    for i,(cx,cy,cz) in enumerate(((-16,70,24),(14,80,30),(-4,95,36),(24,70,20),(-28,85,33))):
        for q in range(7): bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=4,radius=random.uniform(1.3,2.8),location=(cx+q*1.5-4,cy+random.uniform(-1,1),cz+random.uniform(-.5,.8))); o=bpy.context.object; o.scale.z=.62; o.data.materials.append(cl); [setattr(f,'use_smooth',True) for f in o.data.polygons]
    YP=[]
    for k,(x,y,s) in enumerate(((-2.0,6.5,1.0),(2.1,10.5,1.25),(-2.2,15.5,1.55),(2.3,22,1.95),(-2.4,30,2.5))):
        b4=set(bpy.data.objects); tube((0,.03,0),(0,.03,1.0),.035,mat('loha','#2A2624',.4,.8)); box((0,.0,1.35),(1.28,.05,.76),mat('phrame','#8E1118',.4),.02); pic((0,-.03,1.35),1.22,.69,f'y{k+1}'); e=bpy.data.objects.new('e',None); C.objects.link(e)
        for o in set(bpy.data.objects)-b4-{e}: o.parent=e
        e.location=(x,y,0); YP.append((e,s))
    b4=set(bpy.data.objects)
    for k in range(12): cyl((.2+k*.34,0,0),.06,.34,mat('rok%d'%(k%2),['#D8232A','#FFFFFF'][k%2],.4),20,(0,math.pi/2,0))
    P=bpy.data.objects.new('p',None); C.objects.link(P)
    for o in set(bpy.data.objects)-b4-{P}: o.parent=P
    P.location=(-2.05,2.4,1.12); KH=[box((-2.15,2.4,.62),(.26,.26,1.24),mat('rokk','#D8232A',.4),.03),box((2.12,2.4,.56),(.12,.12,1.12),mat('loha','#2A2624',.4,.8),.01)]
    def anim(f):
        """0-29 ghar paas aata hai, 30-62 ghar bhaagta hai, bore 1..5 nikalte hain, rok girti hai"""
        a=min(1,f/29); g=ease((f-30)/32); E.location=(0,(7.2-1.6*a)+(50-5.6)*g,0)
        for k,(e,s) in enumerate(YP): u=min(1,max(0,(f-35-k*5)/6)); q=max(.0001,(1+2.7*(u-1)**3+1.7*(u-1)**2) if u<1 else 1); e.scale=(s*q,)*3
        pu=min(1,max(.001,(f-44)/6)); P.scale=(pu,)*3; P.location.z=1.12*pu
        for o,h in zip(KH,(.62,.56)): o.scale.z=pu; o.location.z=h*pu
        for o in list(P.children)+KH: o.hide_render=f<44
        r=ease((f-54)/9); r=r+.05*math.sin((f-63)*.9)*math.exp(-(f-63)*.25) if f>=63 else r; P.rotation_euler=(0,-math.pi/2*.94*(1-r),0)
        look(Vector((0,-7.4+.5*a-1.0*g,1.75+1.0*g)),Vector((0,3,1.95-.15*g)),30-1.5*g,None); bpy.context.view_layer.update()
        q=lambda v:[round(x,4) for x in w2c(S,co,Vector(v))]; Y=E.location.y
        INFO[f]=dict(golu=q((0,0,0)),golu_up=q((0,0,1.6)),ghar=q((0,Y-.75,.2)),ghar_up=q((0,Y-.75,1.8)))
def kursi(x,y,z,s=1,ry=0):
    """daftar ki ghoomne wali kursi"""
    b4=set(bpy.data.objects); g=mat('gaddi','#1F4E8C',.55,bump=.15,scale=60,var=.1); k=mat('kaala','#17181F',.35,.3); cr=mat('chrome','#C9CDD4',.18,1)
    for a in range(5): tube((0,0,.09),(.30*math.cos(a*1.257),.30*math.sin(a*1.257),.06),.022,k); bpy.ops.mesh.primitive_uv_sphere_add(radius=.035,location=(.30*math.cos(a*1.257),.30*math.sin(a*1.257),.035)); bpy.context.object.data.materials.append(k)
    cyl((0,0,.25),.028,.32,cr,20); box((0,0,.45),(.52,.50,.11),g,.045); box((0,.25,.82),(.50,.09,.62),g,.045,(-.10,0,0))
    for sx in(-1,1): tube((sx*.29,.05,.45),(sx*.29,.05,.66),.018,k); box((sx*.29,-.02,.68),(.06,.32,.04),k,.015)
    e=bpy.data.objects.new('k',None); C.objects.link(e)
    for o in set(bpy.data.objects)-b4-{e}: o.parent=e
    e.location=(x,y,z); e.scale=(s,)*3; e.rotation_euler=(0,0,ry); return e
if SET in('khambe','barabar'):
    sky(30,205,.10); expo=-.32
    far=mat('khet','#8FAE5A',.95,bump=.4,scale=2,var=.35); obj(mesh([(-2500,-60,-.02),(2500,-60,-.02),(2500,4000,-.02),(-2500,4000,-.02)],[(0,1,2,3)]),far)
    obj(mesh([(-9,-12,.004),(9,-12,.004),(9,4.2,.004),(-9,4.2,.004)],[(0,1,2,3)]),mat('mitti','#C79C68',.95,bump=.6,scale=9,var=.25)); grass(22000,(-9,9),(4.0,16),mat('ghaas','#6F9A3E',.7,var=.3),.16)
    for i in range(6):
        for sx in(-1,1): tree(sx*(4.6+1.5*(i%2)),9+i*3.5,5.2+math.sin(i*1.7),2.1,5200)
    # peeche shaakha daakghar
    w=mat('chuna','#F0D9A2',.9,bump=.25,scale=14,var=.12); r=mat('geru','#A8402C',.85,bump=.2,scale=22,var=.15); box((0,11,1.5),(7.4,3,3.0),w,.03); box((0,9.47,.45),(7.42,.06,.9),r,.01); box((0,10.6,3.12),(8.2,4.2,.22),mat('chhat2','#B5492B',.8,bump=.3,scale=30),.04); pic((0,9.40,2.45),3.6,.56,'dg')
    for x in(-2.5,2.5): box((x,9.46,1.6),(1.2,.08,1.1),mat('khid','#2F6FAE',.5),.02); box((x,9.42,1.6),(1.0,.04,.9),mat('kaanch','#20333B',.1,coat=1),0)
    box((0,9.44,1.05),(1.2,.08,2.0),wood('lakdi','#5B3418','#94602F',2.2,.5),.02)
    H=.375 if SET=='khambe' else .315; BW=1.18
    def khamba(x,n,hue):
        L=[]
        for k in range(n):
            b4=set(bpy.data.objects); box((0,0,H/2),(BW,.8,H-.012),wood('bl'+hue,'#8A5A2E','#C08A4E',2.4,.5) ,.022); pic((0,-.408,H/2),BW-.10,H-.07,f'b{k+1}' if SET=='khambe' else ('hara' if hue=='g' else 'laal')); e=bpy.data.objects.new('e',None); C.objects.link(e)
            for o in set(bpy.data.objects)-b4-{e}: o.parent=e
            e.location=(x,0,k*H); L.append(e)
        return L
    LX,RX=-1.30,1.30; Lt=khamba(LX,5,'g'); Rt=khamba(RX,8,'r'); kl=kursi(LX+.30,.12,5*H,.72,-.25); kr=kursi(RX,.05,8*H,.95,.2)
    def anim(f):
        """0: aathwan khaana hawa me, girkar baithta hai (f 9). kursi upar uchhalti hai"""
        if SET=='barabar':
            up=sum((lambda u:u*u*(3-2*u)+.10*math.sin(u*math.pi)*(u<1))(max(0,min(1,(f-a)/6))) for a in(2,12,22)); off=(up-3)*H
            for k,e in enumerate(Rt): e.location.z=k*H+off
            kr.location.z=8*H+off; kr.rotation_euler=(0,.07*math.sin(f*1.1)*(f<30),.2)
            look(Vector((0,-9.3+.01*f,1.75)),Vector((0,0,2.06)),43,None); bpy.context.view_layer.update(); q=lambda v:[round(x,4) for x in w2c(S,co,Vector(v))]
            INFO[f]=dict(golu=q((0,-.55,0)),golu_up=q((0,-.55,1.5)),sur=q((LX-.22,-.05,5*H)),sur_up=q((LX-.22,-.05,5*H+1.5)),taj=q((RX,0,8*H+off))); return
        u=min(1,f/8); d=.34*(1-u*u) if f<8 else .05*abs(math.sin((f-8)*.75))*math.exp(-(f-8)*.28); Rt[7].location.z=7*H+d; Rt[7].rotation_euler=(0,.10*(1-u),0); kr.location.z=8*H+d*1.55; kr.rotation_euler=(0,.12*(1-u),.2)
        g=min(1,f/30); look(Vector((.10-.10*g,-9.3+.35*g,1.75)),Vector((0,0,2.06)),43,None); bpy.context.view_layer.update()
        q=lambda v:[round(x,4) for x in w2c(S,co,Vector(v))]
        INFO[f]=dict(golu=q((0,-.55,0)),golu_up=q((0,-.55,1.5)),sur=q((LX-.22,-.05,5*H)),sur_up=q((LX-.22,-.05,5*H+1.5)),taj=q((RX,0,8*H)))
if SET=='kadam':
    flat('#BFD6EA',.42); expo=.12; wd=wood('lakdi','#5B3418','#94602F',2.2,.38); wd2=wood('lakdi2','#6F4422','#A87440',2.2,.4,(12,1,1)); w=mat('dw1','#F1DFB4',.9,bump=.2,scale=26,var=.08); r=mat('dw2','#8E2A24',.7,bump=.15,scale=26,var=.1); iron=mat('loha','#2A2624',.4,.8)
    fl=mat('farsh','#D9C6A0',.35,bump=.05,var=.12,coat=.25)
    for i in range(-5,6):
        for j in range(-9,9): box((i*.62,j*.62,-.02),(.612,.612,.04),fl if (i+j)%2 else mat('farsh2','#A34A3B',.35,var=.12,coat=.25),.004)
    box((0,5.0,2.4),(6.6,.1,5.0),w); box((0,4.93,1.9),(6.6,.04,.10),wd); box((0,4.94,.95),(6.6,.04,1.9),r); box((3.25,0,2.4),(.1,11,5.0),w); box((3.19,0,.55),(.04,11,1.1),r); box((0,0,4.86),(6.6,11,.1),mat('chhat','#F7F2E6',.9))
    for y0,y1,z0,z1 in((-5.5,-.2,0,5),(2.6,5.1,0,5),(-.2,2.6,0,1.3),(-.2,2.6,3.2,5)): box((-3.25,(y0+y1)/2,(z0+z1)/2),(.12,y1-y0,z1-z0),w,0)
    for y in(-.2,.7,1.65,2.6): box((-3.22,y,2.25),(.07,.05,1.9),wd)
    l=bpy.data.lights.new('s','SUN'); l.energy=5; l.angle=.012; l.color=hx('#FFDFA8')[:3]; o=bpy.data.objects.new('s',l); C.objects.link(o); o.rotation_euler=(Vector((1,.40,-.60))).to_track_quat('-Z','Y').to_euler()
    area((-3.0,1.2,2.3),(1,1.2,1.0),1.8,70,'#DDEBFF'); area((0,-3.6,4.5),(0,1.5,1),3.0,330,'#FFEBD0'); area((0,2.2,4.6),(0,3.4,1.6),1.8,120,'#FFF3DC')
    # teen kadam + manch
    ST=[('C',-.9,.48),('B',.35,.96),('A',1.6,1.44)]; WW=3.0
    for n,y,h in ST: box((0,y+.62+1.2,h/2),(WW,1.25+2.4,h),wd2,.02); pic((0,y-.009,h-.23+.0),WW-.08,.40,'k'+n); box((0,y+.02,h-.012),(WW+.05,.08,.03),wd,.01)
    top=1.92; box((0,3.75,top/2),(WW,1.8,top),wd2,.02); box((0,2.87,top-.012),(WW+.05,.08,.03),wd,.01); box((0,2.845,top-.24),(WW-.1,.02,.40),mat('neela','#17457A',.4),.005)
    box((.0,3.35,top+.40),(1.55,.62,.78),wd,.02); box((0,3.30,top+.81),(1.70,.74,.05),wd2,.012); k=mat('kaala','#17181F',.3,.2)
    box((.38,3.42,top+1.08),(.50,.05,.34),k,.015); box((.38,3.391,top+1.08),(.45,.004,.29),mat('scr','#8FD0FF',.3,emit=1.6),0); box((.38,3.45,top+.88),(.06,.05,.12),k,.005); box((.36,3.16,top+.845),(.40,.14,.02),k,.006)
    for q in range(6): box((-.45+random.uniform(-.02,.02),3.25,top+.842+q*.012),(.28,.20,.010),mat('patra%d'%(q%3),['#FFF8E6','#F2DFAF','#E8EEF6'][q%3],.85),.001,(0,0,random.uniform(-.2,.2)))
    kursi(-.05,3.95,top,1.05,.15); tube((-.62,4.7,4.8),(-.62,4.7,4.35),.012,iron); tube((.62,4.7,4.8),(.62,4.7,4.35),.012,iron); box((0,4.7,3.98),(1.66,.07,.80),wd,.02); pic((0,4.655,3.98),1.58,.72,'pa')
    look((0,-6.9,2.55),(0,1.4,2.02),33,None); depth_out(4,13); bpy.context.view_layer.update(); q=lambda v:[round(x,4) for x in w2c(S,co,Vector(v))]
    for n,y,h in ST:
        for i,x in enumerate((-.75,0,.75)): INFO[n+str(i)]=q((x,y+.55,h)); INFO[n+str(i)+'_up']=q((x,y+.55,h+1.5))
    INFO['P']=q((-.05,3.2,top))
    for X in(-2.0,2.0):
        box((X,4.86,3.35),(1.10,.22,1.35),wd,.015)
        for a in range(3):
            for b in range(4):
                x=X-.345+a*.345; z=2.86+b*.325; box((x,4.745,z),(.31,.04,.29),mat('andhera','#2C170B',.9),.004)
                for q_ in range(random.randint(3,7)): c=random.choice(['#FFF8E6','#F6E3B4','#E9B9A0','#F2DFAF','#DCE9F5']); box((x-.11+q_*.036,4.715,z-.03),(.012,.05,.19+random.uniform(-.03,.02)),mat('chit'+c,c,.85),.001,(0,random.uniform(-.14,.10),0))
    for X in(-1.32,1.32):
        lathe((X,3.2,top),[(.12,0),(.17,.2),(.19,.27),(.16,.28),(.15,.23)],mat('gamla','#B4562F',.85,bump=.3)); leaves((X,3.2,top+.52),.27,520,mat('pauda','#4C8C33',.5,var=.3),.075,1)
if SET in('natija','dilli','ulta','palat'):
    flat('#BFD6EA',.42); expo=.10; wd=wood('lakdi','#5B3418','#94602F',2.2,.38); w=mat('dw1','#F1DFB4',.9,bump=.2,scale=26,var=.08); r=mat('dw2','#8E2A24',.7,bump=.15,scale=26,var=.1)
    fl=mat('farsh','#D9C6A0',.35,bump=.05,var=.12,coat=.25); f2=mat('farsh2','#A34A3B',.35,var=.12,coat=.25)
    for i in range(-6,7):
        for j in range(-12,10): box((i*.62,j*.62,-.02),(.612,.612,.04),fl if (i+j)%2 else f2,.004)
    box((0,5.6,2.9),(8.2,.1,6.0),w); box((0,5.53,1.9),(8.2,.04,.10),wd); box((0,5.54,.95),(8.2,.04,1.9),r); box((0,0,5.8),(8.2,13,.1),mat('chhat','#F7F2E6',.9))
    for sx in(-1,1): box((sx*4.0,0,2.9),(.1,13,6.0),w); box((sx*3.94,0,.95),(.04,13,1.9),r)
    # suchna patt
    box((0,5.46,3.15),(3.5,.08,1.75),wd,.02); box((0,5.41,3.15),(3.3,.02,1.55),mat('kapda','#2F5E46',.95,bump=.3,scale=60),0); pic((0,5.38,3.70),2.5 if SET=='palat' else 1.9,.36,'gdsmts' if SET=='palat' else 'natija')
    for k in range(8): box((-1.25+(k%4)*.83,5.385,3.18-.50*(k//4)),(.60,.008,.40),mat('kagaz%d'%(k%3),['#FFFDF2','#F6E9C6','#E9F0F7'][k%3],.85),0,(0,random.uniform(-.06,.06),0))
    for sx in(-1,1):
        lathe((sx*2.75,4.7,0),[(.22,0),(.30,.34),(.33,.44),(.28,.45),(.26,.38)],mat('gamla','#B4562F',.85,bump=.3)); leaves((sx*2.75,4.7,.98),.50,1500,mat('pauda','#4C8C33',.5,var=.3),.10,1.1)
    l=bpy.data.lights.new('s','SUN'); l.energy=1.6; l.angle=.05; l.color=hx('#FFE3B8')[:3]; o=bpy.data.objects.new('s',l); C.objects.link(o); o.rotation_euler=(Vector((.35,.8,-.75))).to_track_quat('-Z','Y').to_euler(); area((0,-4.5,5.2),(0,1,1.2),3.4,420,'#FFEBD0'); area((0,2.5,5.4),(0,4.6,2.0),2.2,170,'#FFF3DC')
    X=1.04 if SET!='palat' else -1.04; WW=1.56
    def khamba(x,h,tx,c):
        b4=set(bpy.data.objects); box((0,0,h/2),(WW,1.1,h),wood('kh'+tx,'#7A4A24','#B5824A',2.4,.45),.03); box((0,0,h-.03),(WW+.10,1.2,.07),mat('sona'+c,c,.35,.3),.015); ph=min(1.30,h-.16); pic((0,-.556,(h-.07)/2),WW-.12,ph,tx); e=bpy.data.objects.new('e',None); C.objects.link(e)
        for o in set(bpy.data.objects)-b4-{e}: o.parent=e
        e.location=(x,0,0); return e
    q=lambda v:[round(x,4) for x in w2c(S,co,Vector(v))]
    if SET=='dilli': HL,HR=.86,1.62; khamba(-X,HL,'n38','#2E9A57'); khamba(X,HR,'n96','#C9382C')
    else:
        HL,HR=(1.62,1.62) if SET=='natija' else (.86,1.62); khamba(-X,HL,'n96' if SET=='natija' else 'n38','#D9A83A' if SET=='natija' else '#2E9A57'); kr=khamba(X,HR,'n96','#D9A83A' if SET=='natija' else '#C9382C'); box((X,0,.004),(WW+.34,1.46,.008),mat('gaddha','#160D0A',.95),0)
        for a,b,cx,cy in((WW+.46,.07,0,-.76),(WW+.46,.07,0,.76),(.07,1.52,-(WW+.40)/2,0),(.07,1.52,(WW+.40)/2,0)): box((X+cx,cy,.018),(a,b,.036),mat('peela','#E0A32B',.4),.008)
    def anim(f):
        d=0
        if SET!='dilli': u=max(0,min(1,(f-2)/17)); d=(1.50)*(u*u*(3-2*u))+(.05*abs(math.sin((f-19)*.8))*math.exp(-(f-19)*.25)*-1 if f>19 else 0); kr.location.z=-d; kr.rotation_euler=(0,.035*math.sin(f*1.9)*(1-u)*(f>0),0)
        look(Vector((0,-9.6,2.05)),Vector((0,0,2.02)),42,None); bpy.context.view_layer.update()
        INFO[f]=dict(sur=q((-X,-.2,HL)),sur_up=q((-X,-.2,HL+1.5)),golu=q((X,-.2,HR-d)),golu_up=q((X,-.2,HR-d+1.5)),zam=q((X,-.56,0)))
if SET in('darwaza','raat'):
    RT=SET=='raat'; flat('#27406E' if RT else '#FFE3BF',.10 if RT else .40); expo=.12 if RT else .05; w=mat('dw1','#E9C98A',.92,bump=.28,scale=16,var=.12); r=mat('dw2','#A23C2A',.85,bump=.2,scale=22,var=.12); wh=mat('safed','#F6F1E4',.8,bump=.1,scale=30); lk=wood('lakdi','#4A2A14','#86552A',2.2,.38); bl=wood('neela','#1D4E86','#2F6FAE',3,.5,(8,1,1)); fl=mat('farsh','#C98F62',.55,bump=.12,scale=9,var=.15,coat=.1); f2=mat('farsh2','#B4784E',.55,bump=.12,scale=9,var=.15,coat=.1)
    for i in range(-6,7):
        for j in range(-14,4): box((i*.7,j*.7,-.02),(.69,.69,.04),fl if (i+j)%2 else f2,.006)
    box((0,1.6,4.6),(9,.1,9.4),w); box((0,1.53,.5),(9,.05,1.0),r); box((0,1.51,1.02),(9,.06,.06),wh)
    box((1.38,1.52,1.32),(1.36,.10,2.64),lk,.02); box((1.38,1.46,1.27),(1.12,.04,2.46),mat('andhera','#1A0F0A',.95)); 
    for sx in(-1,1): o=box((1.38+sx*.80,1.18,1.27),(.05,.60,2.44),bl,.01,(0,0,sx*.35))
    for k in range(9): box((.86+k*.13,1.40,2.62-.05*(k%2)),(.12,.012,.16),mat('toran%d'%(k%2),['#F08A1C','#2F8F3B'][k%2],.8),.02)
    PX,PZ,PW,PH=-.36,3.30,1.92,2.20; box((PX,1.50,PZ),(PW,.10,PH),lk,.03); box((PX,1.44,PZ),(PW-.2,.02,PH-.2),mat('gatta','#F3E7CC',.9)); ph=bpy.data.objects.new('mala',None); C.objects.link(ph); ph.location=(PX,1.36,PZ+PH/2)
    og=[mat('genda%d'%k,c,.85,bump=.6,scale=60) for k,c in enumerate(('#D9500A','#E88A06','#C93F08'))]; pts=[]
    for k in range(104):   # asli genda phool ki mala, frame ke kinare se latakti
        u=k/103; a=-math.pi*.999+u*math.pi*1.998; x=(PW/2-.04)*math.copysign(abs(math.sin(a))**.55,math.sin(a)); z=-PH*.52-(PH*.60)*math.copysign(abs(math.cos(a))**.7,math.cos(a)); pts.append((x,z))
    for k,(x,z) in enumerate(pts):
        bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2,radius=.070+.012*(k%3==0),location=(x,-.02,z+.10)); o=bpy.context.object; o.data.materials.append(og[k%3]); o.parent=ph; d=o.modifiers.new('d','DISPLACE'); tx=bpy.data.textures.get('tx') or bpy.data.textures.new('tx','CLOUDS'); tx.noise_scale=.03; d.texture=tx; d.strength=.035
    box((PX,1.30,1.72),(1.7,.42,.06),lk,.015); lathe((PX,1.26,1.75),[(.05,0),(.13,.03),(.16,.08),(.15,.085)],mat('mitti2','#A6532B',.8,bump=.3,scale=30)); fm=lathe((PX,1.20,1.83),[(.004,0),(.030,.05),(.022,.11),(.002,.19)],mat('lau','#FFB347',.5,emit=26)); 
    for sx in(-1,1): cyl((PX+sx*.42,1.26,1.86),.012,.24,mat('agar','#5B3A22',.9)); cyl((PX+sx*.42,1.26,1.985),.010,.02,mat('angaar','#FF5A1F',.5,emit=9))
    dl=bpy.data.lights.new('d','POINT'); dl.energy=16; dl.color=hx('#FF9A3C')[:3]; dl.shadow_soft_size=.10; do=bpy.data.objects.new('d',dl); C.objects.link(do); do.location=(PX,.95,2.0)
    l=bpy.data.lights.new('s','SUN'); l.energy=.10 if RT else 1.5; l.angle=.06; l.color=hx('#8FB2FF' if RT else '#FFDCAE')[:3]; o=bpy.data.objects.new('s',l); C.objects.link(o); o.rotation_euler=(Vector((.55,.8,-.7))).to_track_quat('-Z','Y').to_euler(); area((0,-5,5.0),(0,1,1.6),3.4,26 if RT else 330,'#9DB8F0' if RT else '#FFF0DC')
    q=lambda v:[round(x,4) for x in w2c(S,co,Vector(v))]
    def anim(f):
        u=f/31; u=u*u*(3-2*u); ph.rotation_euler=(0,.05*math.sin(f*.55),0); dl.energy=(46 if RT else 16)*(1+.30*math.sin(f*2.3)+.18*math.sin(f*3.9)); fm.scale=(1,1,1+.18*math.sin(f*1.9)); look(Vector((0,-9.9+1.15*u,2.02)),Vector((0,0,2.05)),42,None); bpy.context.view_layer.update()
        INFO[f]=dict(golu=q((-1.12,-.35,0)),beta=q((1.16,-.35,0)),pa=q((PX-PW/2+.12,1.42,PZ+PH/2-.12)),pb=q((PX+PW/2-.12,1.42,PZ-PH/2+.12)))
if SET=='imarat':
    sky(32,212,.115); expo=-.42; w=mat('chuna','#F0DDB0',.9,bump=.22,scale=16,var=.10); w2=mat('chuna2','#E3B98A',.9,bump=.22,scale=16,var=.10); wh=mat('safed','#F6F1E4',.8,bump=.1,scale=30); bl=wood('hara','#1F5C56','#2F7D74',3,.5,(8,1,1)); red=mat('laal','#B3151B',.35,coat=.4); iron=mat('loha','#2A2624',.45,.7); st=mat('patthar','#A99A86',.85,bump=.5,scale=14,var=.2); g=mat('mitti','#B98B5A',.95,bump=.6,scale=9,var=.25)
    obj(mesh([(-1500,-14,0),(1500,-14,0),(1500,3000,0),(-1500,3000,0)],[(0,1,2,3)]),g); H1=1.42
    box((0,1.7,H1*1.5),(3.7,2.6,H1*3),w,.02); box((0,1.6,H1*3+.10),(4.0,2.9,.20),wh,.03)
    for k in range(3):
        z=k*H1; 
        if k: box((0,.02,z),(3.86,.92,.12),wh,.02); [cyl((-1.84+i*.184,-.40,z+.26),.012,.44,iron,8) for i in range(21)]; box((0,-.40,z+.49),(3.76,.04,.04),iron,.008)
        box((-.95,.38,z+.62),(.62,.06,1.14),mat('chaukhat','#5A3B22',.6),.01); box((-.95,.35,z+.61),(.50,.05,1.04),bl,.012)
        box((.55,.38,z+.78),(.86,.06,.66),bl,.012); box((.55,.35,z+.78),(.70,.05,.52),mat('kaanch','#20333B',.08,coat=1),.005)
    box((1.36,-.02,.62),(.92,.16,.96),st,.02)
    for i in range(3): x=1.08+i*.28; box((x,-.14,.70),(.25,.18,.56),red,.03); box((x,-.235,.86),(.17,.02,.035),mat('chhed','#120606',.9),.004); box((x,-.235,.66),(.17,.012,.16),wh,.006)
    tree(-3.1,2.4,3.4,1.25); tree(3.3,3.0,3.6,1.35); l=bpy.data.lights.new('s','SUN'); l.energy=.6; o=bpy.data.objects.new('s',l); C.objects.link(o); o.rotation_euler=(Vector((.5,.8,-.7))).to_track_quat('-Z','Y').to_euler()
    look(Vector((0,-10.6,2.35)),Vector((0,0,2.30)),42,None); bpy.context.view_layer.update(); q=lambda v:[round(x,4) for x in w2c(S,co,Vector(v))]
    INFO['p']=dict(upar=q((-.30,-.15,2*H1+.06)),beech=q((-.30,-.15,H1+.06)),neeche=q((.10,-.75,0)),dabba=q((1.36,-.25,.72)),dwar=q((-.95,.3,2*H1+.6)))
if SET=='pariksha':
    flat('#CFE2F2',.44); expo=.10; wd=wood('lakdi','#5B3418','#94602F',2.2,.38); w=mat('dw1','#CFE3EA',.9,bump=.2,scale=26,var=.08); r=mat('dw2','#2F6E8C',.7,bump=.15,scale=26,var=.1); fl=mat('farsh','#D8D2C2',.35,bump=.05,var=.12,coat=.25); f2=mat('farsh2','#B9B3A4',.35,var=.12,coat=.25); lo=mat('loha','#2A2F36',.4,.7)
    for i in range(-6,7):
        for j in range(-12,10): box((i*.62,j*.62,-.02),(.612,.612,.04),fl if (i+j)%2 else f2,.004)
    box((0,5.6,2.9),(8.2,.1,6.0),w); box((0,5.53,1.3),(8.2,.04,.10),wd); box((0,5.54,.65),(8.2,.04,1.3),r); box((0,0,5.8),(8.2,13,.1),mat('chhat','#F7F2E6',.9))
    for sx in(-1,1): box((sx*4.0,0,2.9),(.1,13,6.0),w); box((sx*3.94,0,.65),(.04,13,1.3),r)
    box((0,5.46,3.3),(4.6,.08,1.7),wd,.02); box((0,5.41,3.3),(4.4,.02,1.5),mat('kapda','#1F5A44',.9,bump=.2,scale=60),0); 
    l=bpy.data.lights.new('s','SUN'); l.energy=1.6; l.angle=.05; l.color=hx('#FFEBD0')[:3]; o=bpy.data.objects.new('s',l); C.objects.link(o); o.rotation_euler=(Vector((.35,.8,-.75))).to_track_quat('-Z','Y').to_euler(); area((0,-4.5,5.2),(0,1,1.2),3.4,420,'#FFF3E2'); area((0,2.5,5.4),(0,4.6,2.0),2.2,170,'#FFF3DC')
    X=1.04; WW,HH=1.88,3.95
    def parcha(x,tx,c):
        b4=set(bpy.data.objects); box((0,0,HH/2),(WW,.09,HH),mat('kin'+tx,c,.5),.02); pic((0,-.055,HH/2),WW-.12,HH-.12,tx); e=bpy.data.objects.new('e',None); C.objects.link(e)
        for o in set(bpy.data.objects)-b4-{e}: o.parent=e
        e.location=(x,.55,0); return e
    gl=parcha(-X,'u5','#C9382C'); gr=parcha(X,'u10','#2E9A57'); pod=box((X,.55,-.36),(2.0,1.3,.70),mat('manch','#E2B23A',.35,.3),.03); q=lambda v:[round(x,4) for x in w2c(S,co,Vector(v))]
    def anim(f):   # 0-5 dono dhamm se girte, 12-22 laal peeche girta, 23-31 hara manch par chadhta
        d=.75*max(0,1-(f/5)**2); wb=.05*math.sin((f-5)*1.5)*math.exp(-(f-5)*.45) if f>5 else 0; u=max(0,min(1,(f-12)/10)); v=max(0,min(1,(f-23)/7)); v=v*v*(3-2*v)
        gl.rotation_euler=(-1.52*u*u-wb,.05*math.sin(f*1.6)*u*(1-u)*4,0); gl.location=(-X,.55,d); h=.42*v; gr.location=(X,.55,d+h); gr.rotation_euler=(-wb,0,0); pod.location=(X,.55,-.36+h+(-.02 if h==0 else 0))
        look(Vector((0,-9.6,2.05)),Vector((0,0,2.02)),42,None); bpy.context.view_layer.update(); INFO[f]=dict(golu=q((-X,-.35,0)),sur=q((X,-.35,0)),surh=q((X,-.15,h)),lal=q((-X,.5,HH*.72+d)),hara=q((X,.5,HH*.72+d+h)))
if SET=='sadak':
    flat('#5C74B4',.42); expo=.18; g=mat('sadakm','#6B6A70',.7,bump=.35,scale=12,var=.2,coat=.15); obj(mesh([(-60,-14,0),(60,-14,0),(60,40,0),(-60,40,0)],[(0,1,2,3)]),g); st=mat('patthar','#B9AD9C',.8,bump=.4,scale=14,var=.15); box((0,1.55,.07),(9,1.3,.14),st,.02)
    gl=mat('sheesha','#28506E',.08,.2,coat=1); bk=mat('bankdiw','#C3CCD6',.6,bump=.1,scale=20,var=.06); dk=mat('neelp','#1E3E60',.5); mt=mat('shutter','#9AA3AD',.35,.8); iron=mat('loha','#2A2624',.45,.7)
    X=-1.62; box((X,3.9,2.5),(3.0,3.4,5.0),bk,.03); box((X,2.17,3.02),(2.9,.10,.62),dk,.02); pic((X,2.11,3.02),2.6,.52,'bank',rough=.35)
    for i in range(3): box((X-.92+i*.92,2.18,4.15),(.74,.06,1.0),gl,.01)
    box((X,2.19,1.35),(2.0,.05,2.5),mat('andar2','#0E1622',.5),0); box((X,2.17,1.35),(1.9,.02,2.4),mat('batti','#9FC4E6',.4,emit=.35),0); [box((X+sx*1.06,2.10,1.40),(.12,.16,2.6),dk,.01) for sx in(-1,1)]
    sh=bpy.data.objects.new('sh',None); C.objects.link(sh)
    for k in range(20): o=cyl((0,0,.07+k*.128),.066,2.02,mt,12,(0,math.pi/2,0)); o.parent=sh
    o=box((0,-.01,.02),(2.04,.10,.09),iron,.01); o.parent=sh; box((X,2.03,2.72),(2.2,.24,.26),dk,.02)
    lb=mat('laalbatti','#FF1E14',.3,emit=30); cyl((X,2.30,5.12),.20,.08,iron,24); lathe((X,2.30,5.16),[(.17,0),(.17,.16),(.11,.27),(.0001,.31)],lb,24); rl=bpy.data.lights.new('r','SPOT'); rl.energy=2200; rl.color=(1,.05,.03); rl.spot_size=1.5; rl.spot_blend=.8; ro=bpy.data.objects.new('r',rl); C.objects.link(ro); ro.location=(X,1.2,5.6); r2=bpy.data.lights.new('r2','POINT'); r2.color=(1,.05,.03); r2.energy=260; r2.shadow_soft_size=.2; o=bpy.data.objects.new('r2',r2); C.objects.link(o); o.location=(X,.9,4.4)
    X2=1.62; w=mat('chuna','#F3E2B8',.9,bump=.25,scale=22,var=.10); red=mat('geru','#9C2A20',.85,bump=.2,scale=22,var=.15); wh=mat('safed','#F6F1E4',.8,bump=.1,scale=30); bl=wood('darwaza','#1F5C56','#2F7D74',3,.5,(8,1,1)); box((X2,3.9,1.95),(3.0,3.4,3.9),w,.03); box((X2,2.18,.45),(3.02,.06,.9),red,.01); box((X2,3.7,3.98),(3.2,3.9,.18),wh,.03); box((X2,1.95,2.72),(3.2,.7,.10),red,.02); box((X2,2.12,3.32),(2.9,.08,.62),red,.02); pic((X2,2.07,3.32),2.6,.52,'dakg',rough=.35)
    box((X2-.35,2.18,1.25),(1.10,.06,2.22),mat('chaukhat','#5A3B22',.6),.02); box((X2-.35,2.14,1.22),(.92,.02,2.05),mat('garam','#FFB454',.6,emit=.55),0); [box((X2-.35+sx*.60,1.90,1.22),(.05,.50,2.05),bl,.01,(0,0,sx*.35)) for sx in(-1,1)]; box((X2+.92,2.16,1.62),(.78,.06,.90),bl,.02); box((X2+.92,2.12,1.62),(.62,.02,.72),mat('garam','#FFB454',.6,emit=.55),0); [cyl((X2+.68+k*.16,2.09,1.62),.011,.76,iron,8) for k in range(4)]
    dabba(2.30,1.05,.92); area((X2-.3,.2,3.4),(X2-.3,1.6,.6),1.2,120,'#FFC98A'); area((0,-6.5,6.0),(0,0,1.2),4,520,'#FFF0DC'); tree(-4.3,8,7.5,2.6,9000); tree(4.4,8,7.0,2.6,9000)
    for i in range(9): box((-9+i*2.3,16,2.2+math.sin(i*2.1)),(2.1,3,5+2*math.sin(i*2.1)),mat('door%d'%(i%2),['#7385A8','#8794B2'][i%2],.9),.02)
    q=lambda v:[round(x,4) for x in w2c(S,co,Vector(v))]
    def anim(f):   # 0-9 shutter dhadaam se girta, uske baad laal batti ghoomti
        u=min(1,f/8); z=2.45*(1-u*u) if f<8 else .10*abs(math.sin((f-8)*.8))*math.exp(-(f-8)*.35); sh.location=(X,2.02,.13+z)
        for o in sh.children: o.hide_render=(o.location.z+z>2.75)
        a=f*.42; ro.rotation_euler=(1.05,0,a); k=.5+.5*math.sin(f*.42*2); lb.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=2.5+9*k; r2.energy=30+230*k
        g_=min(1,f/47); look(Vector((0,-9.9+.55*g_,1.95)),Vector((0,0,2.05)),42,None); bpy.context.view_layer.update(); INFO[f]=dict(amma=q((-.10,-.9,0)),golu=q((1.42,-.35,0)),bank=q((X,2.1,1.4)),bn=q((X,2.1,3.02)),dn=q((X2,2.1,3.32)),bt=q((X,2.3,5.3)))
if SET=='tijori':
    flat('#BFD0EA',.34); expo=.12; wd=wood('lakdi','#5B3418','#94602F',2.2,.38); w=mat('dw1','#EAD9B4',.9,bump=.2,scale=26,var=.08); r=mat('dw2','#8E2A24',.7,bump=.15,scale=26,var=.1); fl=mat('farsh','#D9C6A0',.30,bump=.05,var=.12,coat=.3); f2=mat('farsh2','#A34A3B',.30,var=.12,coat=.3); go=mat('sona','#E9AE3A',.25,1); sl=mat('steel','#AEB6C0',.25,.9); hole=mat('gaddha','#120A0A',.95)
    for i in range(-6,7):
        for j in range(-14,8):
            x,y=i*.62,j*.62
            box((x,y,-.02),(.612,.612,.04),fl if (i+j)%2 else f2,.004)
    box((0,3.6,2.9),(8.2,.1,6.0),w); box((0,3.54,.65),(8.2,.04,1.3),r); box((0,3.53,1.32),(8.2,.06,.06),wd); [box((sx*4.0,0,2.9),(.1,13,6.0),w) for sx in(-1,1)]
    PX=1.00; PH=.95; HW=.84
    for sx,n in((-1,'bank'),(1,'dakg')): box((sx*1.42,3.50,3.12),(2.50,.08,.62),wd,.02); pic((sx*1.42,3.45,3.12),2.38,.50,n,rough=.35)
    ng=mat('gaddi1','#7FA07A',.75,bump=.15,scale=60,var=.12); nb=mat('gaddi2','#CDBB93',.8); bnd=mat('patta_','#FFF9E3',.7)
    def gaddi(p):
        b4=set(bpy.data.objects); box((0,0,.115),(.74,.40,.215),ng,.015); [box((0,-.2005,.045+k*.035),(.735,.002,.004),nb,0) for k in range(5)]; box((0,0,.115),(.36,.408,.221),bnd,.004); pic((0,-.2065,.115),.35,.125*1.0,'gaddi',rough=.7); e=bpy.data.objects.new('g',None); C.objects.link(e)
        for o in set(bpy.data.objects)-b4-{e}: o.parent=e
        e.location=p; return e
    def ped(x,wid,tx,c):
        b4=set(bpy.data.objects); box((0,0,PH/2),(wid,.80,PH),wood('ped'+tx,'#6F4422','#A87440',2.4,.42),.02); box((0,0,PH-.02),(wid+.03,.84,.05),go if c else sl,.01); 
        if tx: pic((0,-.405,PH*.50),wid-.08,(wid-.08)/3 if tx!='sarkar' else (wid-.08)/6.333,tx,rough=.4)
        e=bpy.data.objects.new('p',None); C.objects.link(e)
        for o in set(bpy.data.objects)-b4-{e}: o.parent=e
        e.location=(x,0,0); return e
    pl=ped(-PX-HW/2,HW-.01,'bima',0); pr_=ped(-PX+HW/2,HW-.01,'baaki',0); po=ped(PX,2*HW,'sarkar',1); box((-PX+HW/2,0,.004),(HW+.10,.95,.008),hole,0)
    L=[gaddi((-PX-HW/2,0,PH+k*.225)) for k in range(5)]; Rr=[gaddi((-PX+HW/2,0,PH+k*.225)) for k in range(5)]; [gaddi((PX+sx*HW/2,0,PH+k*.225)) for k in range(5) for sx in(-1,1)]
    gm=mat('kaanchd','#FFFFFF',.02,trans=1); gm.node_tree.nodes['Principled BSDF'].inputs['IOR'].default_value=1.05; gm.node_tree.nodes['Principled BSDF'].inputs['Coat Weight'].default_value=.6
    b4=set(bpy.data.objects); [tube((sx*.90,-.46,.70),(sx*.90,.46,.70),.012,go) for sx in(-1,1)]; [box((sx*.90,sy*.46,.66),(.045,.045,1.34),go,.008) for sx in(-1,1) for sy in(-1,1)]; box((0,0,1.34),(1.90,1.02,.07),go,.015); box((0,0,.02),(1.90,1.02,.06),go,.015)
    lk=cyl((0,-.52,.06),.10,.05,go,32,(math.pi/2,0,0),.008); TJ=bpy.data.objects.new('t',None); C.objects.link(TJ)
    for o in set(bpy.data.objects)-b4-{TJ}: o.parent=TJ
    cn=[lathe((PX-.50+.25*(k%5),-.18,PH+1.125+.035*(k//5)),[(.0001,-.014),(.092,-.014),(.098,-.008),(.098,.008),(.092,.014),(.0001,.014)],go,32) for k in range(15)]
    for x in(-2.25,2.25): lathe((x,2.7,0),[(.22,0),(.30,.34),(.33,.44),(.28,.45),(.26,.38)],mat('gamla','#B4562F',.85,bump=.3)) ; leaves((x,2.7,.98),.50,1500,mat('pauda','#4C8C33',.5,var=.3),.10,1.1)
    area((0,-4.2,5.2),(0,.3,1.2),3.0,360,'#FFEBD0'); area((0,1.8,5.2),(0,2.8,1.8),2.2,150,'#FFF3DC'); hs=bpy.data.lights.new('h','SPOT'); hs.energy=0; hs.color=hx('#FFE09A')[:3]; hs.spot_size=.62; hs.spot_blend=.6; o=bpy.data.objects.new('h',hs); C.objects.link(o); o.location=(PX,-2.2,5.4); o.rotation_euler=(Vector((PX,0,1.4))-o.location).to_track_quat('-Z','Y').to_euler()
    q=lambda v:[round(x,4) for x in w2c(S,co,Vector(v))]; rz=[(k*37%11-5)*.16 for k in range(5)]
    def anim(f):   # 0-7 kaampta, 8-22 aadha khamba dhansta aur gaddiyan girti; 32-46 sunehri tijori utarti; 48-62 sikke
        sk=.02*math.sin(f*2.4)*(f<9)*(f>0); u=max(0,min(1,(f-8)/13)); d=u*u*(PH+.02); pr_.location=(-PX+HW/2+sk,0,-d); pr_.rotation_euler=(0,.10*math.sin(u*math.pi),0)
        for k,e in enumerate(Rr): v=max(0,(f-8-(4-k)*.6)/13); zz=PH+k*.225; e.location=(-PX+HW/2+sk+.05*math.sin(k*2)*min(1,v),-.02*k*min(1,v),zz-3.6*v*v); e.rotation_euler=(rz[k]*min(1,v)*1.6,rz[4-k]*min(1,v)*1.8,0); e.scale=(1,1,1) if e.location.z>-.5 else (0.0001,)*3
        z=max(0,min(1,(f-32)/11)); dz=3.4*(1-z*z) if f<43 else .09*abs(math.sin((f-43)*.9))*math.exp(-(f-43)*.4); TJ.location=(PX,0,PH+dz); 
        for o in TJ.children: o.hide_render=f<30
        hs.energy=1100*max(0,min(1,(f-40)/8))
        for k,o in enumerate(cn): a=max(0,min(1,(f-46-k*.9)/4)); o.hide_render=a<=0; o.location.z=PH+1.143+.030*(k//5)+(1-a*a)*.35
        g=max(0,min(1,(f-24)/14)); g=g*g*(3-2*g); look(Vector((-.12+.24*g,-8.6+.25*min(1,f/31)-.25*g,1.75)),Vector((-.12+.24*g,0,1.02)),42,None); bpy.context.view_layer.update()
        INFO[f]=dict(golu=q((-1.02,-2.9,0)),bh=q((1.02,-2.9,0)),lt=q((-PX-HW/2,-.4,PH+1.2)),rt=q((-PX+HW/2,-.4,PH+1.2)),rb=q((-PX+HW/2,-.4,0)),po=q((PX,-.4,PH+1.4)),pof=q((PX,-.4,PH*.5)),mid=q((0,0,PH+1.6)))
if SET=='aangan':
    flat('#22386E',.24); expo=.30; w=mat('dw1','#E2C08A',.92,bump=.3,scale=14,var=.14); r=mat('geru','#9C4A30',.88,bump=.25,scale=20,var=.15); mi=mat('aangan','#B07F50',.95,bump=.5,scale=8,var=.22); lk=wood('lakdi','#4A2A14','#86552A',2.2,.42); bl=wood('neela','#1D4E86','#2F6FAE',3,.5,(8,1,1)); obj(mesh([(-30,-14,0),(30,-14,0),(30,20,0),(-30,20,0)],[(0,1,2,3)]),mi)
    box((0,2.6,1.75),(9,.3,3.5),w,.03); box((0,2.43,.45),(9.02,.05,.9),r,.01); ty=mat('khaprail','#A8482C',.85,bump=.4,scale=30,var=.25)
    for a in range(4):
        for b in range(26): cyl((-4+b*.32,2.25-.02*a+.32*a-.5,3.45+.17*a),.09,.46,ty,10,(math.pi/2-.45,0,0))
    box((-.95,2.42,1.15),(1.15,.08,2.3),lk,.02); box((-.95,2.38,1.12),(.95,.02,2.1),mat('garam','#FFA83E',.6,emit=.6),0); box((-1.52,2.1,1.12),(.05,.5,2.1),bl,.01,(0,0,.4)); box((-.38,2.1,1.12),(.05,.5,2.1),bl,.01,(0,0,-.4)); box((1.2,2.42,1.6),(.95,.08,.95),bl,.02); box((1.2,2.38,1.6),(.78,.02,.78),mat('garam','#FFA83E',.6,emit=.6),0); [cyl((.92+k*.14,2.36,1.6),.012,.8,lk,8) for k in range(5)]
    # charpai, tulsi, matka
    for x in(.75,2.25):
        for y in(.55,1.45): cyl((x,y,.24),.045,.50,lk,16)
    [tube((.75,y,.42),(2.25,y,.42),.035,lk) for y in(.55,1.45)]; [tube((x,.55,.42),(x,1.45,.42),.035,lk) for x in(.75,2.25)]; box((1.5,1.0,.44),(1.45,.86,.035),mat('bunai','#D9C49A',.9,bump=.8,scale=90),.01); box((1.98,1.0,.52),(.36,.70,.13),mat('takiya','#B3423A',.9,bump=.2,scale=30),.05)
    box((-2.05,1.3,.35),(.52,.52,.70),r,.03); box((-2.05,1.3,.72),(.60,.60,.06),w,.01); leaves((-2.05,1.3,1.05),.30,900,mat('tulsi','#3F8A3A',.55,var=.3),.05,1.1); lathe((-2.05,.98,.74),[(.02,0),(.05,.02),(.06,.04),(.05,.04)],r,20); lathe((-2.05,.98,.78),[(.004,0),(.018,.03),(.002,.10)],mat('lau','#FFB347',.5,emit=24))
    lathe((.18,2.0,0),[(.10,0),(.22,.12),(.25,.26),(.17,.40),(.11,.44),(.14,.48)],mat('mitti2','#A6532B',.8,bump=.3,scale=30),36)
    area((-.95,1.6,1.6),(-.9,-2,0),.9,42,'#FFB35C'); area((1.2,1.7,1.8),(1.2,-2,0),.7,30,'#FFB35C'); area((-1.5,-5.5,4.8),(0,0,1.0),3.0,150,'#C7D4FF'); area((1.8,-5.0,3.4),(0,0,1.2),2.0,120,'#FFDDB0'); bpy.ops.mesh.primitive_uv_sphere_add(radius=.62,location=(3.2,22,9.2)); bpy.context.object.data.materials.append(mat('chaand','#FFF4D0',.9,emit=5)); random.seed(4)
    for k in range(40): bpy.ops.mesh.primitive_uv_sphere_add(radius=.035,segments=8,ring_count=6,location=(random.uniform(-7,7),23,random.uniform(5.5,15))); bpy.context.object.data.materials.append(mat('taara','#FFFFFF',.9,emit=8))
    tree(-4.2,7.5,7.0,2.4,9000); look(Vector((0,-9.6,2.0)),Vector((0,0,2.05)),42,None); depth_out(5,20); bpy.context.view_layer.update(); q=lambda v:[round(x,4) for x in w2c(S,co,Vector(v))]; INFO['p']=dict(amma=q((-1.05,-.9,0)),right=q((1.1,-.9,0)))
if SET=='signal':
    flat('#3E4F8C',.30); expo=.25; g=mat('sadakm','#7A6A58',.75,bump=.4,scale=10,var=.22,coat=.12); obj(mesh([(-60,-14,0),(60,-14,0),(60,40,0),(-60,40,0)],[(0,1,2,3)]),g)
    w=mat('chuna','#F3E2B8',.9,bump=.25,scale=22,var=.10); red=mat('geru','#9C2A20',.85,bump=.2,scale=22,var=.15); wh=mat('safed','#F6F1E4',.8,bump=.1,scale=30); bl=wood('darwaza','#1F5C56','#2F7D74',3,.5,(8,1,1)); ir=mat('loha','#1D1B1E',.4,.7)
    for sx in(-1,1):
        X=sx*1.32; box((X,3.6,1.45),(2.46,3.0,2.9),w,.03); box((X,2.09,.40),(2.48,.05,.80),red,.01); box((X,3.5,2.96),(2.6,3.4,.14),wh,.03); box((X,2.03,2.52),(2.30,.10,.52),red,.02); pic((X,1.97,2.52),2.10,.42,'dakg',rough=.35)
        box((X,2.08,1.05),(.98,.06,2.02),mat('chaukhat','#5A3B22',.6),.02); box((X,2.04,1.02),(.82,.02,1.88),mat('andh','#2A1A10',.7),0); [box((X+q*.54,1.82,1.02),(.05,.46,1.88),bl,.01,(0,0,q*.35)) for q in(-1,1)]
        [cyl((X+q*.42,2.35,3.30),.05,.62,ir,16) for q in(-1,1)]
    def lamp(X,c,n):
        b4=set(bpy.data.objects); box((X,2.30,4.38),(1.86,.40,1.72),ir,.12); cyl((X,2.07,4.38),.76,.10,mat('steel','#AEB6C0',.25,.9),64,(math.pi/2,0,0)); m_=mat(n,c,.25,emit=1,coat=1); bpy.ops.mesh.primitive_uv_sphere_add(radius=.70,segments=64,ring_count=32,location=(X,2.10,4.38)); o=bpy.context.object; o.scale=(1,.34,1); o.data.materials.append(m_); bpy.ops.object.shade_smooth(); box((X,1.86,5.20),(1.70,.60,.07),ir,.02,(.25,0,0))
        e=bpy.data.objects.new('l',None); C.objects.link(e)
        for q in set(bpy.data.objects)-b4-{e}: q.parent=e
        l=bpy.data.lights.new(n,'AREA'); l.size=1.2; k=bpy.data.objects.new(n,l); C.objects.link(k); k.location=(X,.9,4.1); k.rotation_euler=(Vector((X*.9,-1.6,0))-k.location).to_track_quat('-Z','Y').to_euler(); return e,m_,l
    A_,ma,la=lamp(-1.32,'#FF1206','lalb'); B_,mb,lb_=lamp(1.32,'#05B52E','harab'); ha=bpy.data.materials['lalb'].node_tree.nodes['Principled BSDF']; hb=mb.node_tree.nodes['Principled BSDF']; lb_.color=(.05,1,.18)
    area((0,-6.5,6.0),(0,0,1.0),4,430,'#FFF0DC'); tree(-4.3,8,7.0,2.6,9000); tree(4.4,8,7.4,2.6,9000)
    q=lambda v:[round(x,4) for x in w2c(S,co,Vector(v))]
    def anim(f):   # 0-5 dono hare, 6 par baayi batti laal, dhadaam se jhoolti; phir dhadakti
        r=f>=6; d=f-6; c=(.95,.004,.002,1) if r else (.002,.48,.02,1); ha.inputs['Base Color'].default_value=c; ha.inputs['Emission Color'].default_value=c; la.color=(1,.03,.015) if r else (.05,1,.18); p=.5+.5*math.cos(d*.42) if r else .3; ha.inputs['Emission Strength'].default_value=(.55+.55*p) if r else .55; la.energy=(220+330*p) if r else 160; hb.inputs['Emission Strength'].default_value=.75; lb_.energy=300
        A_.location=(0,0,(-.16*math.exp(-d*.30)*abs(math.cos(d*.8)) if r else 0)); A_.rotation_euler=(0,(.05*math.exp(-d*.22)*math.sin(d*.9) if r else 0),0); u=min(1,f/47)
        look(Vector((0,-9.9+.5*u,2.0)),Vector((0,0,2.05)),42,None); bpy.context.view_layer.update(); INFO[f]=dict(tu=q((-1.18,-.9,0)),saath=q((1.18,-.9,0)),la=q((-1.32,1.9,4.38)),lb=q((1.32,1.9,4.38)))
if SET=='meter':
    flat('#BFD0EA',.32); expo=.10; wd=wood('lakdi','#5B3418','#94602F',2.2,.38); w=mat('dw1','#EAD9B4',.9,bump=.2,scale=26,var=.08); r=mat('dw2','#8E2A24',.7,bump=.15,scale=26,var=.1); fl=mat('farsh','#D9C6A0',.30,bump=.05,var=.12,coat=.3); f2=mat('farsh2','#A34A3B',.30,var=.12,coat=.3); go=mat('sona','#E9AE3A',.25,1); ir=mat('loha','#201C1E',.35,.6)
    for i in range(-6,7):
        for j in range(-14,8):
            x,y=i*.62,j*.62; box((x,y,-.02),(.612,.612,.04),fl if (i+j)%2 else f2,.004)
    box((0,3.6,2.9),(8.2,.1,6.0),w); box((0,3.54,.45),(8.2,.04,.9),r,.01); box((0,3.53,.92),(8.2,.06,.06),wd); [box((sx*4.0,0,2.9),(.1,13,6.0),w) for sx in(-1,1)]
    CZ=1.42; RR=2.02; cy0=1.2; T_=lambda s:math.pi*(1-min(1,max(0,s/150)))
    def sect(a,b,r0,r1,y,th,m):
        n=max(3,int((b-a)/2)); v=[]; F=[]
        for i in range(n+1):
            t=T_(a+(b-a)*i/n); 
            for yy in(y,y+th): v+=[(r0*math.cos(t),yy,CZ+r0*math.sin(t)),(r1*math.cos(t),yy,CZ+r1*math.sin(t))]
        for i in range(n): p=i*4; F+=[(p,p+4,p+5,p+1),(p+2,p+3,p+7,p+6),(p+1,p+5,p+7,p+3),(p,p+2,p+6,p+4)]
        F+=[(0,1,3,2),(n*4,n*4+2,n*4+3,n*4+1)]; return obj(mesh(v,F),m)
    sect(0,150,.0,RR+.16,cy0+.10,.22,ir); sect(0,150,RR+.06,RR+.18,cy0-.02,.14,go); box((0,cy0+.10,CZ-.16),(2*RR+.36,.44,.34),wood('aadhar','#6F4422','#A87440',2.4,.42),.03); box((0,cy0+.10,CZ-.34),(2*RR+.50,.50,.05),go,.01); [box((sx*1.7,cy0+.15,(CZ-.36)/2),(.26,.30,CZ-.36),wd,.02) for sx in(-1,1)]
    for a,b,c in((0,75,'#E0160F'),(75,87.5,'#FFB400'),(87.5,100,'#7ED321'),(100,110,'#35B53A'),(110,120,'#149443'),(120,150,'#04703A')): sect(a+.35,b-.35,.98,RR,cy0,.10,mat('s%d'%a,c,.45,emit=.10))
    for s_ in range(0,151,10): t=T_(s_); o=box((( .90)*math.cos(t),cy0+.02,CZ+.90*math.sin(t)),(.09,.03,.022),mat('nish','#FFF3D0',.5),0,(0,-t,0))
    nd=bpy.data.objects.new('n',None); C.objects.link(nd); nd.location=(0,cy0-.12,CZ); nm=mat('sui','#FFFFFF',.25,coat=1); o=obj(mesh([(-.10,-.02,0),(.10,-.02,0),(0,-.02,1.72),(-.10,.03,0),(.10,.03,0),(0,.03,1.72)],[(0,1,2),(3,5,4),(0,2,5,3),(1,4,5,2),(0,3,4,1)]),nm); o.parent=nd; o=cyl((0,-.02,0),.24,.14,go,48,(math.pi/2,0,0),.02); o.parent=nd; o=cyl((0,-.10,0),.12,.06,ir,32,(math.pi/2,0,0),.01); o.parent=nd
    for x in(-2.35,2.35): lathe((x,2.7,0),[(.22,0),(.30,.34),(.33,.44),(.28,.45),(.26,.38)],mat('gamla','#B4562F',.85,bump=.3)) ; leaves((x,2.7,.98),.50,1500,mat('pauda','#4C8C33',.5,var=.3),.10,1.1)
    area((0,-4.2,5.4),(0,1.0,1.8),3.0,330,'#FFEBD0'); area((0,2.2,5.4),(0,3.4,2.2),2.4,130,'#FFF3DC'); q=lambda v:[round(x,4) for x in w2c(S,co,Vector(v))]
    def anim(f):   # f*2.5 = score, sui wahin
        sc=f*2.5; nd.rotation_euler=(0,math.pi/2-T_(sc),0); look(Vector((0,-8.6,1.75)),Vector((0,0,1.02)),42,None); bpy.context.view_layer.update(); lab=lambda s,r_:q((r_*math.cos(T_(s)),cy0-.05,CZ+r_*math.sin(T_(s))))
        INFO[f]=dict(hub=q((0,cy0-.2,CZ)),tip=lab(sc,1.7),r=lab(37,1.5),y=lab(81,1.5),g=lab(94,1.5),p3=lab(135,1.5),n75=lab(75,2.34),n87=lab(87.5,2.34),n120=lab(120,2.34),base=q((0,cy0-.2,CZ-.17)),golu=q((-1.05,-2.9,0)),bh=q((1.05,-2.9,0)))
def batti(n,loc,to,size,col):
    l=bpy.data.lights.new(n,'AREA'); l.size=size; l.color=hx(col)[:3]; k=bpy.data.objects.new(n,l); C.objects.link(k); k.location=loc; k.rotation_euler=(Vector(to)-Vector(loc)).to_track_quat('-Z','Y').to_euler(); return l
Q3=lambda v:[round(x,4) for x in w2c(S,co,Vector(v))]
if SET=='fon3':
    flat('#1B2A5C',.30); expo=.35; g=mat('geela','#1B1F2C',.16,bump=.10,scale=5,coat=.5); obj(mesh([(-60,-14,0),(60,-14,0),(60,40,0),(-60,40,0)],[(0,1,2,3)]),g)
    w=mat('chuna','#F0DDB0',.9,bump=.25,scale=22,var=.10); red=mat('geru','#8E2119',.8,bump=.2,scale=22,var=.15); wh=mat('safed','#F6F1E4',.8); warm=mat('ujala','#FFC26B',.5,emit=5)
    box((0,6.4,1.9),(6.6,3.0,3.8),w,.03); box((0,4.88,.5),(6.62,.06,1.0),red,.01); box((0,6.2,3.9),(7.0,3.8,.18),wh,.03); box((0,4.80,3.35),(4.6,.12,.80),red,.02); pic((0,4.72,3.35),4.3,.70,'dakg',emit=.55)
    for x in(-2.3,2.3): box((x,4.86,1.95),(1.15,.06,1.25),mat('chaukhat','#4A2E1A',.6),.02); box((x,4.82,1.95),(.98,.04,1.08),warm,0); [box((x+q*.25,4.78,1.95),(.04,.04,1.08),mat('salakh','#1D1512',.6),0) for q in(-1,0,1)]
    box((0,4.84,1.3),(1.3,.08,2.6),mat('chaukhat','#4A2E1A',.6),.02); box((0,4.79,1.25),(1.06,.04,2.44),warm,0); tree(-4.6,8.5,7.2,2.7,9000); tree(4.7,8.5,7.6,2.7,9000)
    P=bpy.data.objects.new('ph',None); C.objects.link(P); PW,PH=2.5,4.7; ch=mat('dhatu','#2A2E3A',.22,.9,coat=1)
    b=box((0,0,PH/2),(PW,.30,PH),ch,.13); b.parent=P; b=box((0,-.140,PH/2),(PW-.10,.05,PH-.10),mat('kaala','#050609',.12,coat=1),.02); b.parent=P
    sm=mat('parda','#FF1A10',.4,emit=1); b=box((0,-.168,PH/2),(PW-.24,.012,PH-.30),sm,0); b.parent=P; sb=sm.node_tree.nodes['Principled BSDF']; [setattr(o_,'parent',P) for o_ in(box((PW/2+.02,0,3.3),(.05,.12,.55),ch,.015),box((PW/2+.02,0,2.55),(.05,.12,.30),ch,.015))]
    L1=batti('aage',(.3,-1.0,2.6),(.0,-5,.2),2.2,'#FF1A10'); L1.shape='RECTANGLE'; L1.size_y=4; area((-3.6,-6.0,5.5),(0,0,2),3,260,'#8FB0FF'); area((4.2,-3.5,5.0),(0,0,2.4),2,240,'#FFD9A8'); area((0,3.2,3.2),(0,5,1.6),2.5,60,'#FFC98A')
    SCR=[Vector((sx*(PW-.24)/2,-.178,PH/2+sz*(PH-.30)/2)) for sz in(1,-1) for sx in(-1,1)]
    def anim(f):   # 0-41 laal: gir kar tikta, phir camera ghoomta; 100+ neela
        lal=f<100; u=(f if lal else f-100); d=u*1.0; c='#FF140A' if lal else '#2F7BFF'; k=.5+.5*math.cos(d*.55); sb.inputs['Base Color'].default_value=hx(c); sb.inputs['Emission Color'].default_value=hx(c); sb.inputs['Emission Strength'].default_value=2.4; L1.color=hx(c)[:3]; L1.energy=(330+300*k) if lal else 330
        h=max(0,.55-.16*d-.03*d*d) if lal else 0; hil=(.05*math.exp(-max(0,d-3)*.35)*math.sin((d-3)*1.2) if d>3 else .05) if lal else 0; P.location=(.42,0,h); P.rotation_euler=(0,hil,-.20+.006*u)
        look(Vector((-.55+.022*u,-9.9+.016*u,1.75)),Vector((0,0,2.05)),42,None); bpy.context.view_layer.update(); INFO[f]=dict(scr=[Q3(P.matrix_world@v) for v in SCR])
if SET=='gulla':
    flat('#B9C6E8',.25); expo=.15; wl=mat('dw1','#2F5E63',.85,bump=.15,scale=26,var=.10); wd=wood('lakdi','#4E2C14','#92602F',2.2,.35); go=mat('sona','#F0A91E',.20,1,emit=.05); fl=mat('farshK','#232838',.14,bump=.03,coat=.6)
    box((0,3.4,5),(16,.1,10.2),wl); box((0,3.33,.7),(16,.08,1.4),wd,.02); box((0,3.30,1.42),(16,.12,.08),wd,.02); box((0,-2,-.03),(20,12,.06),fl,.0)
    for sx in(-1,1):
        box((sx*1.75,3.12,3.55),(1.25,.46,.07),wd,.01); [box((sx*1.75-.42+i*.17,3.12,3.80+.03*(i%3)),(.13,.32,.42+.06*(i%3)),mat('bahi%d'%(i%4),['#8E2A24','#2C5580','#C08A34','#3F6B45'][i%4],.6),.01) for i in range(6)]
        box((sx*1.75,3.12,2.45),(1.25,.46,.07),wd,.01); [box((sx*1.75-.30+i*.33,3.10,2.63),(.28,.34,.28),mat('dibba','#C79A5E',.8,bump=.1),.01,(0,0,.1*i)) for i in range(3)]
    lathe((0,.3,0),[(.55,0),(.55,.05),(.16,.12),(.14,.74),(1.22,.80),(1.25,.86),(1.22,.92),(.02,.92)],wd,64); lathe((0,.3,.92),[(.84,0),(.92,.06),(.92,1.45),(.80,1.62),(.80,1.74),(.75,1.74),(.75,1.60),(.865,1.43),(.865,.10),(.80,.05)],mat('kaanch','#FFFFFF',.02,trans=1),72).visible_shadow=False; torus((0,.3,2.60),.79,.035,go)
    OB=[]
    e=bpy.data.objects.new('o0',None); C.objects.link(e); a=box((0,0,0),(1.62,.09,1.08),mat('lifafa','#FFF3D0',.6),.02); a.parent=e; a=pic((0,-.05,0),1.56,1.02,'spost',emit=.0); a.parent=e; OB.append(e)
    e=bpy.data.objects.new('o1',None); C.objects.link(e); sh=[(0,.80),(.34,.62),(.72,.60),(.70,.05),(.46,-.42),(0,-.80),(-.46,-.42),(-.70,.05),(-.72,.60),(-.34,.62)]; n=len(sh)
    for sc_,y0,y1,m_ in((1.10,-.05,.10,go),(1.0,-.10,.0,mat('neelm','#1E66B8',.28,.2,coat=1))): a=obj(mesh([(x*sc_,y0,z*sc_) for x,z in sh]+[(x*sc_,y1,z*sc_) for x,z in sh],[tuple(range(n)),tuple(range(2*n-1,n-1,-1))]+[(i,i+n,(i+1)%n+n,(i+1)%n) for i in range(n)]),m_,bev=.025); a.parent=e
    a=pic((0,-.115,.10),.98,.46,'bimaS',emit=.0); a.parent=e; OB.append(e)
    e=bpy.data.objects.new('o2',None); C.objects.link(e); a=box((0,0,0),(1.10,.15,1.46),mat('jild','#A3151B',.5),.02); a.parent=e; a=box((.03,0,0),(1.08,.10,1.40),mat('panne','#F4EBD3',.9),.0); a.parent=e; a=pic((0,-.08,0),1.08,1.44,'pbook',emit=.0); a.parent=e; OB.append(e)
    CO=[]; random.seed(4)
    for i in range(3):
        for k in range(10):
            e=bpy.data.objects.new('c',None); C.objects.link(e); a=cyl((0,0,0),.27,.085,go,40,(0,0,0),.012); a.parent=e; a=pic((0,0,.045),.31,.31,'plus1',(0,0,0)); a.parent=e
            r_,an=(.56,k*2*math.pi/7+i*.45) if k<7 else (.20,k*2.1+i); CO.append((e,i,k,Vector((r_*math.cos(an),.3+r_*math.sin(an),1.06+.36*i+.15*(k>=7)+.03*(k%3))),(random.uniform(-.28,.28),random.uniform(-.28,.28),random.uniform(-.5,.5))))
    area((-2.6,-5.0,5.6),(0,0,2),2.4,250,'#FFE6C4'); area((3.2,-3.6,3.6),(0,.3,1.8),1.8,130,'#BFD4FF'); area((0,2.4,5.6),(0,3.3,2.6),2.2,90,'#FFD79A'); gl=batti('chamak',(0,-1.2,3.7),(0,.3,1.8),.7,'#FFC24A'); OZ=3.62
    def anim(f):   # har kaam 16 frame: aata, chamakta, sikke bankar martabaan me
        gl.energy=0
        for i,e in enumerate(OB):
            p=f-16*i; v=min(1,max(0,(p+1)/6)); q=1-(1-v)**3; z=OZ+2.6*(1-q); s_=1 if p<9 else max(0,1-(p-8)/2.6); s_*=(1+.10*math.exp(-((p-7.5)/1.2)**2)); vis=0<=p<11; e.location=(0,-.35,z if vis else 40); e.rotation_euler=(.0,.05*math.sin(p*.7),2.4*(1-q)+(p-8)*.5*(p>8)); e.scale=(max(s_,.01),)*3
            if 7<=p<16: gl.energy=max(gl.energy,75*math.exp(-abs(p-9)*.38))
        for e,i,k,R_,ro in CO:
            v=(f-16*i-8.6-.30*k)/6.0
            if v<=0: e.location=(0,0,40); continue
            v=min(1,v); a0=Vector((.75*math.cos(k*2.4),-.5+.2*math.sin(k*1.7),OZ+.42*math.sin(k*2.4))); mid=Vector((R_.x*.8,.3,3.05)); p_=(1-v)**2*a0+2*v*(1-v)*mid+v*v*R_; e.location=p_; w_=v**3; e.rotation_euler=((1-w_)*(1.4+v*5)+w_*ro[0],w_*ro[1],(1-w_)*(k*.6)+w_*ro[2])
        look(Vector((-.35+.012*f,-9.9,2.15)),Vector((0,0,2.05)),42,None); bpy.context.view_layer.update(); INFO[f]=dict(ob=Q3((0,-.35,OZ)),jar=Q3((0,-.6,1.7)))
if SET=='kainchi':
    flat('#24345E',.35); expo=.25; fl=mat('farshK','#232838',.14,bump=.03,coat=.6); wl=mat('dwK','#31406B',.9,bump=.12,scale=20,var=.12); go=mat('sona','#F0B030',.22,1); obj(mesh([(-30,-14,0),(30,-14,0),(30,4,0),(-30,4,0)],[(0,1,2,3)]),fl); box((0,4.0,5),(30,.1,10),wl)
    lathe((0,.3,0),[(1.50,0),(1.50,.10),(1.34,.16),(1.34,.84),(1.46,.90),(1.46,1.0),(.02,1.0)],mat('sangm','#E9DFCF',.25,var=.10,scale=6,coat=.4),80); torus((0,.3,.90),1.47,.03,go); gr=mat('note','#6FA56A',.65,bump=.12,scale=40,var=.12); bd=mat('patti','#FFF9E3',.6)
    for j in range(4): z=1.0+.17+j*.335; box((0,.3,z),(1.58,.72,.315),gr,.02,(0,0,.05*(-1)**j)); [box((0,.3,z-.12+q*.06),(1.585,.725,.006),mat('dhari','#4B7D49',.8),0,(0,0,.05*(-1)**j)) for q in range(5)]; box((0,.3,z),(.62,.735,.325),bd,.01,(0,0,.05*(-1)**j)); pic((.02*(-1)**j,-.075,z),.50,.27,'rup',(math.pi/2,0,.05*(-1)**j),emit=.1)
    K_=bpy.data.objects.new('k',None); C.objects.link(K_); st=mat('ispat','#D7DDE6',.16,1); hr=mat('hattha','#D8101A',.25,coat=1); BL=[]
    for sg in(-1,1):
        e=bpy.data.objects.new('b',None); C.objects.link(e); e.parent=K_; y0=-.05*sg; a=obj(mesh([(sg*.02,y0-.035,.10),(sg*.27,y0-.035,.05),(sg*.20,y0-.035,-1.2),(0,y0-.035,-1.85),(sg*.02,y0+.035,.10),(sg*.27,y0+.035,.05),(sg*.20,y0+.035,-1.2),(0,y0+.035,-1.85)],[(0,1,2,3),(7,6,5,4),(0,4,5,1),(1,5,6,2),(2,6,7,3),(3,7,4,0)]),st,bev=.012); a.parent=e
        a=tube((sg*.10,y0,.0),(-sg*.30,y0,.72),.085,hr); a.parent=e; a=torus((-sg*.46,y0,1.10),.36,.10,hr,(math.pi/2,0,0)); a.scale=(1,1.25,1); a.parent=e; BL.append((e,sg))
    a=cyl((0,-.13,.0),.10,.07,go,32,(math.pi/2,0,0),.01); a.parent=K_
    D=bpy.data.objects.new('d',None); C.objects.link(D); pr=[(1.16,0),(1.16,1.15)]+[(1.16*math.cos(q*math.pi/20),1.15+.72*math.sin(q*math.pi/20)) for q in range(1,10)]; pi_=[(r-.035,z-.02) for r,z in pr[::-1]]; a=lathe((0,0,0),pr+[(.05,1.87),(.04,1.84)]+pi_,mat('kaanchD','#EFFFF4',.02,trans=1),80); a.parent=D; a.visible_shadow=False; hm=mat('haraR','#19E05A',.4,emit=7); a=torus((0,0,.03),1.19,.045,hm); a.parent=D; a=lathe((0,0,1.86),[(.02,0),(.12,.03),(.14,.12),(.02,.22)],go,32); a.parent=D
    area((-3.0,-5.5,5.2),(0,0,1.8),2.2,300,'#FFE9CF'); area((3.6,-1.5,5.0),(0,.3,2),1.8,200,'#A9C4FF'); RL=batti('laal',(0,2.6,3.0),(0,3.9,3.0),2.5,'#FF1A10'); FL_=batti('saamne',(0,-3.2,4.8),(0,.3,1.6),1.4,'#FF2A18')
    def anim(f):   # 0-23 kainchi kat-kat; 24+ kaanch ka gumbad girta, kainchi udti
        sn=.5+.5*math.cos(f*2*math.pi/12); th=.10+.42*sn; d=f-24; hit=max(0,f-28); K_.location=(.05*math.sin(f*.5)+.55*hit*.42,-.35,3.22+.10*sn+.10*hit+.012*hit*hit); K_.rotation_euler=(0,.05*math.sin(f*.52)+hit*.17,0)
        if hit>9: K_.location=(40,0,0)
        for e,sg in BL: e.rotation_euler=(0,-sg*(th if d<4 else .62),0)
        z=40 if d<0 else 1.0+max(0,4.6*(1-(d/5.0)**2))+(.12*math.exp(-(d-5)*.6)*abs(math.sin((d-5)*1.1)) if d>5 else 0); D.location=(0,.3,z); gk=d>=5; c='#19E05A' if gk else '#FF1A10'
        for l,b_,e0 in((RL,240,150),(FL_,90,90)): l.color=hx(c)[:3]; l.energy=(e0+b_*(.5+.5*math.cos(f*.52))) if not gk else (e0+b_*math.exp(-(d-5)*.12))
        look(Vector((-.5+.018*f,-9.9,2.25)),Vector((0,0,2.05)),42,None); bpy.context.view_layer.update(); INFO[f]=dict(cash=Q3((0,-.1,1.7)),k=Q3((0,-.4,3.2)))
if SET=='rangseedhi':
    flat('#24345E',.45); expo=.25; fl=mat('farshK','#1C2234',.14,bump=.03,coat=.6); wl=mat('dwK','#2C3C6E',.9,bump=.12,scale=20,var=.12); go=mat('sona','#F2B437',.28,1,emit=.10); obj(mesh([(-30,-14,0),(30,-14,0),(30,12,0),(-30,12,0)],[(0,1,2,3)]),fl); box((0,9.5,6),(40,.1,14),wl)
    CL=['#E5140C','#FFB000','#5FCB2A','#22B040','#0F9447','#04703A']; ST=[]; HH,DD,WW=.66,.86,4.3
    for i,c in enumerate(CL):
        z=HH*(i+1); y0=i*DD; box((0,y0+ (6*DD-y0+0)/2-0+0,z-HH/2),(WW,6*DD-y0+.0,HH-.02),mat('pt%d'%i,'#E8E1D4',.35,var=.06,scale=8,coat=.3),.03); mm=mat('rg%d'%i,c,.35,emit=1,coat=1); box((0,y0-.03,z-HH/2),(WW-.10,.08,HH-.14),mm,.03); box((0,y0+DD/2-.02,z+.005),(WW-.16,DD-.16,.02),mat('kl%d'%i,c,.6,bump=.2,scale=60),.005); box((0,y0-.055,z-.03),(WW+.02,.07,.05),go,.015)
        l=batti('sl%d'%i,(0,y0-.5,z+.25),(0,y0-3,z-1.2),1.0,c); l.shape='RECTANGLE'; l.size=3.6; l.size_y=.3; ST.append((mm.node_tree.nodes['Principled BSDF'],l))
    for sx in(-1,1): lathe((sx*2.75,-.2,0),[(.30,0),(.30,.10),(.12,.18),(.10,1.5),(.20,1.6),(.05,1.66)],go,32); a=mat('gola','#FFE2A6',.4,emit=5); bpy.ops.mesh.primitive_uv_sphere_add(radius=.24,location=(sx*2.75,-.2,1.86)); bpy.context.object.data.materials.append(a); bpy.ops.object.shade_smooth()
    sv=[]; [sv.append(((.62 if q%2==0 else .27)*math.sin(q*math.pi/5),(.62 if q%2==0 else .27)*math.cos(q*math.pi/5))) for q in range(10)]
    TA=bpy.data.objects.new('tara',None); C.objects.link(TA); a=obj(mesh([(x,-.10,z) for x,z in sv]+[(x,.10,z) for x,z in sv],[tuple(range(10)),tuple(range(19,9,-1))]+[(q,q+10,(q+1)%10+10,(q+1)%10) for q in range(10)]),go,bev=.03); a.parent=TA; TA.location=(0,5*DD+.4,6*HH+.95)
    area((-3.6,-6.5,6.5),(0,1,1.8),2.6,430,'#FFE9CF'); area((4.0,-3.5,6.5),(0,2,2),2.2,260,'#A9C4FF'); area((0,8,8),(0,9.4,5),3,180,'#5B78D8')
    def anim(f):   # har rang 6 frame me jalta hai
        g=f/6.0
        for i,(b_,l) in enumerate(ST):
            on=min(1,max(0,g-(i+1)+1/6*1)) if g>=i+1-.01 else 0; on=min(1,on*1.6)
            nxt=min(1,max(0,(g-(i+2))*1.6)) if i<2 or (i==2) else 0
            if i<2: on*=1-nxt*.85
            b_.inputs['Emission Strength'].default_value=.06+.52*on; l.energy=70*on
        TA.rotation_euler=(0,0,.35*math.sin(f*.3)); look(Vector((-.35+.012*f,-9.9,4.05)),Vector((0,1.2,2.25)),42,None); bpy.context.view_layer.update()
        INFO[f]=dict(pair=[Q3((-1.30,i*DD+.42,HH*(i+1))) for i in range(6)],lab=[Q3((.22,i*DD-.08,HH*(i+.5))) for i in range(6)],zam=Q3((-1.30,-.75,0)),up=[Q3((-1.30,i*DD+.42,HH*(i+1)+1)) for i in range(6)])
if SET=='ghadi':
    flat('#24345E',.45); expo=.25; fl=mat('farshK','#1C2234',.14,bump=.03,coat=.6); wl=mat('dwK','#23506A',.9,bump=.12,scale=20,var=.12); go=mat('sona','#F2B437',.30,1,emit=.10); wd=wood('lakdi','#4E2C14','#92602F',2.2,.35); obj(mesh([(-30,-14,0),(30,-14,0),(30,4,0),(-30,4,0)],[(0,1,2,3)]),fl); box((0,4,5),(30,.1,12),wl)
    X90=(math.pi/2,0,0); cyl((0,.35,3.05),1.45,.34,go,96,X90,.05); cyl((0,.20,3.05),1.30,.10,mat('mukh','#FFF8E6',.4),96,X90,.01); ir=mat('kaala','#1B1D26',.4)
    for q in range(60): an=q*math.pi/30; big=q%5==0; box((1.17*math.sin(an),.13,3.05+1.17*math.cos(an)),(.05 if big else .018,.03,.20 if big else .09),ir,0,(0,an,0))
    hd=[]
    for L,wv,m_ in((.72,.09,ir),(1.02,.055,mat('laalS','#D8101A',.3,coat=1))): e=bpy.data.objects.new('h',None); C.objects.link(e); e.location=(0,.06-.02*len(hd),3.05); a=box((0,0,L/2-.08),(wv,.03,L),m_,.008); a.parent=e; hd.append(e)
    cyl((0,.02,3.05),.10,.08,go,32,X90,.01)
    for sx in(-1,1): cyl((sx*.72,.35,4.52),.34,.24,go,40,(0,sx*.5,0),.05); box((sx*.80,.35,1.68),(.14,.16,.55),go,.03,(0,-sx*.35,0))
    lathe((0,.3,0),[(1.75,0),(1.75,.12),(1.55,.2),(1.55,1.25),(1.72,1.32),(1.72,1.42),(.02,1.42)],wd,72); random.seed(3); CN=[]
    def sikka(n):
        e=bpy.data.objects.new('c',None); C.objects.link(e); a=cyl((0,0,0),.27,.085,go,40,(0,0,0),.012); a.parent=e; a=pic((0,0,.045),.31,.31,'plus1',(0,0,0)); a.parent=e; return e
    for q in range(9): e=sikka(q); e.location=(-1.15+.29*q,-.75+.12*(q%3),1.47+.02*(q%2)); e.rotation_euler=(.10*(q%2),.08*(q%3),q)
    CN=[sikka(0) for _ in range(3)]
    area((-3.0,-5.5,5.6),(0,0,2.2),2.2,330,'#FFE9CF'); area((3.6,-3.0,5.0),(0,.3,2.6),1.8,170,'#A9C4FF'); batti('pich',(0,2.2,3.2),(0,3.9,3.2),2.4,'#FFB040').energy=220
    def anim(f):
        hd[1].rotation_euler=(0,f*2*math.pi/24,0); hd[0].rotation_euler=(0,.9+f*2*math.pi/288,0)
        for i,e in enumerate(CN):
            v=((f-8*i)%24)/15.0
            if v>1: e.location=(0,0,40); continue
            x=(-.75,.75,0)[i]; e.location=(x*(.25+.75*v),-.35-.9*v,2.9+1.5*v-3.6*v*v+.15); e.rotation_euler=(1.4+v*7,.2,i); e.scale=(min(1,v*6),)*3
        look(Vector((-.35+.02*f,-9.9,2.6)),Vector((0,0,2.35)),42,None); bpy.context.view_layer.update(); INFO[f]=dict(g=Q3((0,0,3.05)))
if SET=='mohar':
    flat('#24345E',.45); expo=.25; fl=mat('farshK','#1C2234',.14,bump=.03,coat=.6); wl=mat('dwK','#2C3C6E',.9,bump=.12,scale=20,var=.12); go=mat('sona','#F2B437',.30,1,emit=.10); wd=wood('lakdi','#4E2C14','#92602F',2.2,.35); obj(mesh([(-30,-14,0),(30,-14,0),(30,4,0),(-30,4,0)],[(0,1,2,3)]),fl); box((0,4,5),(30,.1,12),wl)
    box((0,.55,2.75),(3.5,.14,4.1),wd,.04); [box((sx*1.3,.75,.5),(.14,.14,1.6),wd,.02) for sx in(-1,1)]; PP=bpy.data.objects.new('p',None); C.objects.link(PP); PP.location=(0,.45,2.75); a=box((0,0,0),(3.0,.03,3.72),mat('kagaz','#FFFDF2',.8),0); a.parent=PP; a=pic((0,-.02,0),3.0,3.72,'patr'); a.parent=PP; cyl((0,.40,4.50),.09,.14,mat('pinL','#D8101A',.3,coat=1),32,(math.pi/2,0,0),.03)
    MK=pic((.05,.415,1.95),2.35,.86,'prast'); MK.rotation_euler[1]+=0; MK.rotation_euler=(math.pi/2,.16,0)
    SS=bpy.data.objects.new('s',None); C.objects.link(SS); a=box((0,-.18,0),(2.5,.30,1.0),wd,.06); a.parent=SS; a=box((0,.0,0),(2.42,.10,.94),mat('rabar','#1B3FA0',.6),.02); a.parent=SS; a=lathe((0,0,0),[(.34,0),(.30,.12),(.16,.34),(.15,.85),(.34,1.12),(.36,1.32),(.20,1.52),(.02,1.55)],mat('hatthaM','#A3151B',.22,coat=1),48); a.rotation_euler=(math.pi/2,0,0); a.location=(0,-.30,0); a.parent=SS
    area((-3.2,-6.0,6.0),(0,0,2.4),2.4,360,'#FFE9CF'); area((3.8,-3.0,5.4),(0,.3,2.4),1.8,190,'#A9C4FF'); area((0,2.6,6.4),(0,3.9,3.4),2.4,130,'#7C95E8')
    def anim(f):   # 0-5 mohar aati hai, 6 par dhapp, 9 se uthti hai
        if f<=6: v=1-(1-f/6.0)**1; v=v*v; SS.location=Vector((2.3,-4.2,4.3)).lerp(Vector((.05,.30,1.95)),v); SS.rotation_euler=(.5*(1-v),.16+.5*(1-v),.4*(1-v))
        elif f<=8: SS.location=(.05,.30,1.95); SS.rotation_euler=(0,.16,0)
        else: v=min(1,(f-8)/9.0); v=v*v; SS.location=Vector((.05,.30,1.95)).lerp(Vector((4.6,-3.6,3.4)),v); SS.rotation_euler=(.3*v,.16+.6*v,.5*v)
        MK.hide_render=f<6; PP.rotation_euler=(0,.012*math.exp(-(f-6)*.4)*math.sin((f-6)*1.5) if f>6 else 0,0); look(Vector((-.4+.02*f,-9.9,2.6)),Vector((0,0,2.25)),42,None); bpy.context.view_layer.update(); INFO[f]=dict(m=Q3((.05,.4,1.95)))
if SET=='raaz':
    flat('#24345E',.35); expo=.25; fl=mat('farshK','#1C2234',.14,bump=.03,coat=.6); wl=mat('dwK','#3A1C5E',.9,bump=.12,scale=20,var=.12); go=mat('sona','#F2B437',.20,1,emit=.06); obj(mesh([(-30,-14,0),(30,-14,0),(30,4,0),(-30,4,0)],[(0,1,2,3)]),fl); box((0,4.0,5),(30,.1,12),wl)
    lathe((0,.3,0),[(1.50,0),(1.50,.10),(1.34,.16),(1.34,.84),(1.46,.90),(1.46,1.0),(.02,1.0)],mat('sangm','#E9DFCF',.25,var=.10,scale=6,coat=.4),80); torus((0,.3,.90),1.47,.03,go); torus((0,.3,1.03),1.20,.035,mat('neon','#C04BFF',.4,emit=8))
    E_=bpy.data.objects.new('e',None); C.objects.link(E_); E_.location=(0,.3,2.75); cu=bpy.data.curves.new('q','CURVE'); cu.dimensions='3D'; cu.bevel_depth=.27; cu.bevel_resolution=8; cu.resolution_u=24; cu.use_fill_caps=True
    pts=[(-.72,.55),(-.62,1.02),(-.18,1.30),(.30,1.24),(.70,.90),(.68,.42),(.36,.08),(.06,-.18),(.0,-.62)]; sp=cu.splines.new('NURBS'); sp.points.add(len(pts)-1); sp.use_endpoint_u=True; sp.order_u=4
    for q,(x,z) in zip(sp.points,pts): q.co=(x,0,z,1)
    a=bpy.data.objects.new('qm',cu); C.objects.link(a); a.data.materials.append(go); a.parent=E_; bpy.ops.mesh.primitive_uv_sphere_add(radius=.31,segments=48,ring_count=24,location=(0,0,-1.18)); o=bpy.context.object; o.data.materials.append(go); bpy.ops.object.shade_smooth(); o.parent=E_
    random.seed(8); CH=[]
    for i in range(26):
        bpy.ops.mesh.primitive_ico_sphere_add(radius=random.uniform(.018,.045),subdivisions=2,location=(0,0,0)); o=bpy.context.object; o.data.materials.append(mat('chin','#FFD36B',.4,emit=9)); CH.append((o,random.uniform(.9,2.0),random.uniform(0,6.28),random.uniform(1.2,4.4),random.choice((-1,1))))
    area((-3.0,-5.5,5.6),(0,0,2.4),2.2,330,'#FFE9CF'); area((3.6,-2.5,4.6),(0,.3,2.6),1.8,260,'#C79BFF'); batti('pich',(0,2.2,3.4),(0,3.9,3.4),2.4,'#A63CFF').energy=330; batti('neeche',(0,-.6,1.15),(0,.3,2.6),.8,'#D27BFF').energy=60
    def anim(f):   # 24 frame me jhoolta hua sawaal
        p=f*2*math.pi/24; E_.rotation_euler=(0,.05*math.sin(p),.55*math.sin(p)); E_.location=(0,.3,2.78+.07*math.sin(p*1))
        for o,r_,a0,z0,sg in CH: an=a0+sg*p; o.location=(r_*math.cos(an),.3+r_*.7*math.sin(an),z0+.10*math.sin(2*p+a0))
        look(Vector((-.2+.4*math.sin(p*.5),-9.9,2.3)),Vector((0,0,2.1)),42,None); bpy.context.view_layer.update(); INFO[f]=dict(q=Q3((0,0,2.78)))
if SET=='mez':
    flat('#4A5A9A',.55); expo=.45
    box((0,0,-.02),(1.8,1.2,.04),wood('mez','#4E2C14','#92602F',4,.35,(1,14,1)),.004); ph=mat('phone','#0D0F16',.18,.5,coat=1); 
    o=box((0,.02,.128),(.372,.012,.214),ph,.012,(-.20,0,0)); box((0,.09,.07),(.05,.012,.16),ph,.004,(.55,0,0))
    SCR=[Vector((sx*.178,.0,sz*.1001)) for sz in(1,-1) for sx in(-1,1)]
    for k,(x,y,a,c) in enumerate(((-.30,.02,.25,'#8E1118'),(-.30,.02,.18,'#17457A'),(-.30,.02,.33,'#2F6E3F'))): box((x,y,.012+k*.026),(.20,.27,.024),mat('kitab%d'%k,c,.55,bump=.1,scale=60),.003,(0,0,a)); box((x+.003,y,.012+k*.026),(.199,.262,.019),mat('panne','#F4EBD3',.9),.001,(0,0,a))
    box((.30,-.03,.006),(.20,.26,.012),mat('copy','#FFFBEF',.8),.002,(0,0,-.2)); [box((.30,-.12+k*.02,.0125),(.15,.0012,.0004),mat('rekha','#9DB4D6',.8),0,(0,0,-.2)) for k in range(10)]; tube((.24,-.10,.018),(.37,-.02,.018),.0045,mat('kalam','#B3151B',.3,coat=1))
    lathe((.30,.26,0),[(.026,0),(.028,.004),(.036,.09),(.034,.09),(.027,.008)],mat('kaanch','#FFFFFF',.03,trans=1),40); lathe((.30,.26,0),[(.0265,.008),(.033,.072),(.0001,.072)],mat('chai','#A8642E',.25),40)
    lathe((-.36,.34,0),[(.07,0),(.07,.012),(.012,.02),(.010,.34)],mat('peetal','#C99A3C',.3,1),40); lathe((-.36,.34,.32),[(.12,0),(.06,.13),(.055,.13),(.115,0)],mat('shade','#F6D9A0',.8,emit=1.4),48); area((-.36,.33,.32),(-.2,0,0),.1,5,'#FFC878'); area((.5,-.5,.7),(0,0,.1),.4,5,'#FFE3BF'); area((0,.9,.8),(0,0,.2),.6,4,'#7C95FF')
    box((0,1.7,.7),(5,.05,3),mat('neeldiw','#2B3A6B',.9,bump=.15,scale=20)); random.seed(3)
    for k in range(16): bpy.ops.mesh.primitive_uv_sphere_add(radius=.012,location=(random.uniform(-.7,.7),1.62,random.uniform(.25,1.0))); bpy.context.object.data.materials.append(mat('jhalar%d'%(k%3),['#FFC35A','#FF8A5A','#FFE9B0'][k%3],.5,emit=22))
    look((0,-1.20,.36),(0,.02,.15),46,3.2); bpy.context.view_layer.update()
    INFO['screen']=[[round(x,5) for x in w2c(S,co,o.matrix_world@(v+Vector((0,-.0065,0))))] for v in SCR]

# ---- GDS chhutti reel ----
def studio(c1='#2F5E63',neon=None):
    """bhavya daakghar hall: chitthi ke khaane, khambhe, mehraab, latakte bulb, chamakta farsh"""
    global area
    _a=area
    def area(*k,**q): o=_a(*k,**q); o.visible_camera=False; return o
    rn=random.Random(11); flat('#A9B8E0',.16); wl=mat('dwS'+c1,c1,.8,bump=.15,scale=26,var=.12); wd=wood('lakdi','#4E2C14','#92602F',2.2,.35); go=mat('sona','#F0A91E',.20,1,emit=.05); mr=mat('sangK','#EDE3D2',.22,var=.12,scale=5,coat=.5)
    box((0,6.7,5),(18,.1,10.6),wl)
    for i in range(-5,6):
        for j in range(-4,8): box((i*1.25,j*1.25,-.03),(1.235,1.235,.06),mat('farshA','#1B2140',.09,coat=.8) if (i+j)%2 else mat('farshB','#39426B',.10,coat=.8),.004)
    box((0,1.5,-.045),(14,16,.05),go,0)
    # mehraab
    for sx in(-1,1): box((sx*1.66,6.45,2.6),(.20,.3,5.2),mr,.03); box((sx*1.66,6.40,5.2),(.34,.42,.16),go,.03)
    N_=26
    for k in range(N_): a=math.pi*(k+.5)/N_; box((1.66*math.cos(a),6.45,5.28+1.66*math.sin(a)),(.215,.3,.20),mr,.015,(0,-a+math.pi/2,0))
    [tube((1.52*math.cos(math.pi*k/24),6.30,5.28+1.52*math.sin(math.pi*k/24)),(1.52*math.cos(math.pi*(k+1)/24),6.30,5.28+1.52*math.sin(math.pi*(k+1)/24)),.035,go) for k in range(24)]; [tube((sx*1.52,6.30,.1),(sx*1.52,6.30,5.28),.035,go) for sx in(-1,1)]
    for k in range(15): a=math.pi*(k+.5)/15; r1=1.38 if k%2 else 1.2; v=[(.42*math.cos(a-.05),6.60,5.28+.42*math.sin(a-.05)),(r1*math.cos(a-.045),6.60,5.28+r1*math.sin(a-.045)),(r1*math.cos(a+.045),6.60,5.28+r1*math.sin(a+.045)),(.42*math.cos(a+.05),6.60,5.28+.42*math.sin(a+.05))]; obj(mesh(v,[(0,1,2,3)]),mat('kiran','#E8A72C',.4,.6,emit=.5))
    cyl((0,6.58,5.28),.34,.06,go,40,(math.pi/2,0,0),.02)
    for k in range(17): a=math.pi*k/16; o=cyl((1.84*math.cos(a),6.25,5.28+1.84*math.sin(a)),.045,.05,mat('mbulb','#FF9A2E',.4,emit=5),14,(math.pi/2,0,0))
    for sx in(-1,1): [cyl((sx*1.84,6.25,.5+.42*k),.045,.05,mat('mbulb','#FF9A2E',.4,emit=5),14,(math.pi/2,0,0)) for k in range(12)]
    o=_a((0,5.6,1.0),(0,6.7,5.2),1.6,170,'#FFC27A'); o.visible_camera=False
    # chitthi ke khaane dono taraf
    cs=['#FFF4DC','#F6D9A0','#E98B72','#F2C36B','#BFD6F2','#F7EFD9','#D8564A','#9CC7A5']
    for sx in(-1,1):
        X=sx*3.02; box((X,6.50,3.9),(2.1,.30,7.4),mat('andhera2','#3A1F0E',.9),.01)
        for a in range(6): box((X-1.0+a*.4,6.20,3.9),(.045,.36,7.4),wd,.004)
        for b in range(14): box((X,6.20,.3+b*.55),(2.1,.36,.045),wd,.004)
        for a in range(5):
            for b in range(13):
                for q in range(rn.randint(2,5)): c=rn.choice(cs); box((X-.90+a*.4+q*.066,6.14,.52+b*.55+rn.uniform(-.02,.02)),(.022,.18,.36+rn.uniform(-.06,.05)),mat('ch'+c,c,.8),0,(0,rn.uniform(-.16,.12),0))
        for z in(1.9,4.65,7.2): o=_a((X,5.2,z+.5),(X,6.3,z-.5),.9,34,'#FFB765'); o.visible_camera=False
        # khambhe
        P=sx*2.98; lathe((P,4.3,0),[(.46,0),(.46,.16),(.38,.22),(.38,.34),(.30,.40),(.27,6.6),(.38,6.7),(.42,6.95),(.02,6.95)],mr,40); torus((P,4.3,.38),.32,.04,go); torus((P,4.3,6.62),.31,.045,go); torus((P,4.3,3.4),.295,.03,go)
        [torus((P,4.3,3.4+d),.295,.014,go) for d in(-.12,.12)]
    # latakte bulb
    for k,(x,y,z) in enumerate(((-2.2,3.4,6.0),(-1.25,4.6,6.9),(1.35,4.4,6.6),(2.25,3.2,6.15),(-2.5,2.2,5.6),(2.5,2.4,5.35),(.55,5.2,7.3),(-.5,5.0,7.15))):
        tube((x,y,z+.12),(x,y,10),.008,mat('taar','#0E0B0A',.6)); cyl((x,y,z+.13),.05,.10,go,20); bpy.ops.mesh.primitive_uv_sphere_add(radius=.095,location=(x,y,z)); bpy.context.object.data.materials.append(mat('bulb','#FF9226',.4,emit=8))
    for sx in(-1,1): o=_a((sx*3.6,1.6,4.6),(0,.3,1.8),1.2,150,'#FFB45C' if sx<0 else '#6FA8FF'); o.visible_camera=False
    return wd,go
def kam(f,n,x0,x1,d0,d1,h0,h1,tz,k=0):   # jhoolta-badhta camera
    u=min(1,max(0,f/n)); u=u*(1.6-.6*u); look(Vector((x0+(x1-x0)*u+k,-(d0+(d1-d0)*u),h0+(h1-h0)*u)),Vector((k,.1,tz)),42,.55)
def sikka(sc=1):
    e=bpy.data.objects.new('c',None); C.objects.link(e); go=mat('sona','#F0A91E',.20,1,emit=.05); a=cyl((0,0,0),.27*sc,.085*sc,go,40,(0,0,0),.012); a.parent=e; a=pic((0,0,.045*sc),.36*sc,.36*sc,'chh',(0,0,0)); a.parent=e; return e
def martaban(x,y,z,k=1,h=1.45):
    p=bpy.data.objects.new('mj',None); C.objects.link(p); go=mat('sona','#F0A91E',.20,1,emit=.05)
    a=lathe((0,0,0),[(.84*k,0),(.92*k,.06),(.92*k,h),(.80*k,h+.17),(.80*k,h+.29),(.75*k,h+.29),(.75*k,h+.15),(.865*k,h-.02),(.865*k,.10),(.80*k,.05)],mat('kaanch','#FFFFFF',.02,trans=1),72); a.visible_shadow=False; a.parent=p; a=torus((0,0,h+.23),.79*k,.035,go); a.parent=p; p.location=(x,y,z); return p
def dher(n,per,R,z0,dz,seed=4):   # n sikkon ki jagah
    rn=random.Random(seed); o=[]
    for i in range(n):
        l=i//per; k=i%per; inn=k>=per-2 and per>6; r_=R*.32 if inn else R; an=(k*math.pi if inn else k*2*math.pi/(per-2 if per>6 else per))+l*.47; o.append((Vector((r_*math.cos(an),r_*math.sin(an),z0+dz*l+(.10 if inn else 0)+rn.uniform(-.015,.015))),(rn.uniform(-.26,.26),rn.uniform(-.26,.26),rn.uniform(-.5,.5))))
    return o
def gir(p,q):  # girna aur halka uchhalna
    return max(0,p*(1-q*q)) if q<1 else .0
if SET=='dojar':
    wd,go=studio('#23506A'); expo=.20
    for sx,t_,c in((-1,'tu10','#D8101A'),(1,'saath30','#0E8F3C')):
        X=sx*1.24; lathe((X,.3,0),[(1.06,0),(1.06,.10),(.94,.16),(.94,.80),(1.08,.86),(1.08,.96),(.02,.96)],wd,64); torus((X,.3,.90),1.07,.028,go); martaban(X,.3,.96,1.0,1.85)
        box((X,.0,4.55),(2.12,.16,1.18),mat('fr'+t_,c,.35,emit=.08,coat=1),.05); pic((X,-.09,4.55),1.98,1.05,t_,emit=.10); [tube((X+q*.8,.0,5.15),(X+q*.8,.0,7.4),.022,go) for q in(-1,1)]
    rk=random.Random(5)
    for q in range(26): a_=rk.uniform(-2.6,.5); r_=rk.uniform(1.15,1.75); e=sikka(.8); e.location=(1.24+r_*math.cos(a_)*.95,.3+r_*math.sin(a_),.04+.07*rk.randint(0,1)); e.rotation_euler=(rk.uniform(-.25,.25),rk.uniform(-.25,.25),rk.uniform(0,6))
    DA=dher(10,9,.56,1.07,.30); B_=dher(30,9,.56,1.07,.30,9); ca=[sikka() for _ in DA]; cb=[sikka() for _ in B_]
    for e,(v,r) in zip(ca,DA): e.location=v+Vector((-1.24,.3,0)); e.rotation_euler=r
    area((-3.2,-5.4,5.8),(0,0,2),2.6,330,'#FFE6C4'); area((3.4,-3.8,4.6),(0,.3,1.8),2.0,180,'#CFE0FF'); area((0,2.4,6.2),(0,3.3,3),2.4,120,'#FFD79A'); L1=batti('l1',(-1.28,-1.9,3.6),(-1.28,.3,1.6),.8,'#FF3B28'); L2=batti('l2',(1.28,-1.9,3.6),(1.28,.3,1.6),.8,'#35FF7A')
    def anim(f):   # shuru se 20 dikhte, 10 aur dhadadhad girte
        for i,(e,(v,r)) in enumerate(zip(cb,B_)):
            q=1 if i<20 else min(1,max(0,(f-.5-(i-20)*.75)/4.0)); h=3.4*(1-q*q); e.location=v+Vector((1.24,.3,h if q>0 else 40)); e.rotation_euler=(r[0]+(1-q)*3,r[1]+(1-q)*2,r[2])
        p=.5+.5*math.cos(f*.45); L1.energy=40+50*p; L2.energy=80; kam(f,39,-.75,.55,10.55,10.05,2.75,2.25,2.15); bpy.context.view_layer.update(); INFO[f]=dict(tu=Q3((-1.28,-1.2,0)),saath=Q3((1.28,-1.2,0)),ja=Q3((-1.28,-.7,1.8)),jb=Q3((1.28,-.7,1.8)))
if SET=='purana':
    wd,go=studio('#3A3F78'); expo=.22; ir=mat('loha','#1D1B1E',.4,.7)
    # farsh me gaddha: chabootra jiske do palle khulte hain
    st=mat('pathar','#D9CDBA',.4,var=.10,scale=6,coat=.3); [box((x,y,.45),sz,st,.03) for x,y,sz in((-1.55,.3,(.5,2.9,.9)),(1.55,.3,(.5,2.9,.9)),(0,-.98,(2.6,.34,.9)),(0,1.58,(2.6,.34,.9)))]
    PL=[]
    for sg in(-1,1): e=bpy.data.objects.new('p',None); C.objects.link(e); e.location=(sg*1.30,.3,.88); a=box((-sg*.65,0,0),(1.29,2.18,.09),wd,.012); a.parent=e; a=box((-sg*1.18,-.0,.05),(.10,2.1,.03),go,.008); a.parent=e; PL.append((e,sg))
    box((0,.3,.03),(2.6,2.2,.04),mat('aag','#FF2A12',.5,emit=4),0); GL=batti('gadda',(0,.3,.25),(0,.3,4),1.6,'#FF2A12')
    J=martaban(0,.3,.93,1,1.45); CO=dher(10,9,.56,.11,.30); cs=[sikka() for _ in CO]
    for e,(v,r) in zip(cs,CO): e.parent=J; e.location=v; e.rotation_euler=r
    SN=bpy.data.objects.new('sn',None); C.objects.link(SN); SN.location=(0,1.9,4.55); a=box((0,0,0),(3.7,.16,1.36),go,.05); a.parent=SN; a=pic((0,-.09,0),3.5,1.18,'nypur',emit=.08); a.parent=SN; a=pic((0,.09,0),3.5,1.18,'nynaya',(math.pi/2,math.pi,math.pi),emit=.08); a.rotation_euler=(-math.pi/2,0,0); a.parent=SN
    [tube((q*2.02,1.9,4.55),(q*2.02,1.9,7.6),.025,go) for q in(-1,1)]; tube((-2.05,1.9,4.55),(2.05,1.9,4.55),.03,go)
    area((-3.2,-5.4,5.8),(0,0,2),2.6,330,'#FFE6C4'); area((3.4,-3.8,4.6),(0,.3,1.8),2.0,180,'#CFE0FF'); area((0,2.4,6.4),(0,3.3,3),2.4,100,'#A9B4FF')
    def anim(f):   # 0-5 thahra, 6 par palle khule, jar gira; 22 par board palta, 26 par jar laut aata
        d=f-6; o=min(1,max(0,d/3.0)); o*=1-min(1,max(0,(f-28)/4.0)); 
        for e,sg in PL: e.rotation_euler=(0,-sg*1.45*o,0)
        if f<8: z=.93
        elif f<22: z=.93-.10*(f-7)**2
        else: v=min(1,(f-22)/6.0); q=1-(1-v)**3; z=-2.4+(2.4+.93+.55*math.sin(math.pi*v)*(v>.0))*q
        J.location=(0,.3,z); J.rotation_euler=(0,.10*math.sin(d*.9) if 0<d<16 else 0,0); vis=z>-1.9
        for e in list(J.children): e.hide_render=not vis
        GL.energy=(260 if f<22 else max(0,260-60*(f-22)))*o+1; w=min(1,max(0,(f-21)/6.0)); SN.rotation_euler=(math.pi*(1-(1-w)**2),0,0)
        kam(f,39,.95,-.75,10.3,9.5,3.5,2.5,2.15); bpy.context.view_layer.update(); INFO[f]=dict(jar=Q3((0,-.6,max(z,.5)+.9)),sn=Q3((0,1.8,4.55)))
if SET=='teendas':
    wd,go=studio('#2F5E63'); expo=.18
    lathe((0,.3,0),[(1.40,0),(1.40,.10),(1.24,.16),(1.24,.76),(1.36,.82),(1.36,.92),(.02,.92)],mat('sangm','#E9DFCF',.25,var=.10,scale=6,coat=.4),80); torus((0,.3,.84),1.37,.03,go); martaban(0,.3,.92,1.0,1.55); OB=[]
    for i in range(3):
        e=bpy.data.objects.new('o',None); C.objects.link(e); a=box((0,0,0),(1.62,.13,1.62),mat('cf%d'%i,['#B3151B','#17457A','#0E7A3C'][i],.4,coat=.6),.04); a.parent=e; a=pic((0,-.072,0),1.50,1.50,'cj%d'%i,emit=.12); a.parent=e; [setattr(torus((x,0,.84),.085,.022,mat('steel','#AEB6C0',.25,.9),(0,math.pi/2,0)),'parent',e) for x in(-.45,.45)]; OB.append(e)
    D_=dher(30,9,.56,1.03,.30); cs=[sikka() for _ in D_]; area((-2.6,-5.0,5.6),(0,0,2),2.4,270,'#FFE6C4'); area((3.2,-3.6,3.6),(0,.3,1.8),1.8,140,'#BFD4FF'); area((0,2.4,6.2),(0,3.3,2.8),2.2,110,'#FFD79A'); gl=batti('chamak',(0,-1.2,3.9),(0,.3,1.8),.7,'#FFC24A'); OZ=4.05
    def anim(f):   # har calendar 16 frame: aata, chamakta, 10 sikke banta
        gl.energy=0
        for i,e in enumerate(OB):
            p=f-16*i; v=min(1,max(0,(p+1)/4)); q=1-(1-v)**3; z=OZ+2.8*(1-q); s_=1 if p<9 else max(0,1-(p-8)/2.6); s_*=(1+.10*math.exp(-((p-7.5)/1.2)**2)); vis=0<=p<11; e.location=(0,-.35,z if vis else 40); e.rotation_euler=(0,.04*math.sin(p*.7),1.6*(1-q)+(p-8)*.5*(p>8)); e.scale=(max(s_,.01),)*3
            if 7<=p<16: gl.energy=max(gl.energy,80*math.exp(-abs(p-9)*.38))
        for n,(e,(R_,ro)) in enumerate(zip(cs,D_)):
            i,k=n//10,n%10; v=(f-16*i-8.6-.28*k)/5.5
            if v<=0: e.location=(0,0,40); continue
            v=min(1,v); a0=Vector((.65*math.cos(k*2.4),-.4,OZ+.5*math.sin(k*2.4))); en=R_+Vector((0,.3,0)); mid=Vector((R_.x*.8,.3,3.25)); e.location=(1-v)**2*a0+2*v*(1-v)*mid+v*v*en; w_=v**3; e.rotation_euler=((1-w_)*(1.4+v*5)+w_*ro[0],w_*ro[1],(1-w_)*k*.6+w_*ro[2])
        kam(f,51,-1.0,.9,10.4,9.3,2.9,2.3,2.25); bpy.context.view_layer.update(); INFO[f]=dict(ob=Q3((0,-.35,OZ)),jar=Q3((0,-.6,1.8)))
if SET=='had45':
    wd,go=studio('#5A2A3A'); expo=.20; lathe((0,.3,0),[(1.50,0),(1.50,.10),(1.34,.16),(1.34,.70),(1.46,.76),(1.46,.86),(.02,.86)],mat('sangm','#E9DFCF',.25,var=.10,scale=6,coat=.4),80); torus((0,.3,.78),1.47,.03,go); martaban(0,.3,.86,1.18,1.62)
    rg=mat('ghera','#FF1A10',.35,emit=3); torus((0,.3,2.42),1.105,.045,rg); box((0,-.95,2.42),(1.30,.12,.50),mat('frl','#C4101A',.35,coat=1),.05); pic((0,-1.02,2.42),1.22,.44,'n45',emit=.10)
    D_=dher(45,11,.68,.97,.285); cs=[sikka() for _ in D_]; EX=[sikka() for _ in range(9)]; [setattr(e,'location',v+Vector((0,.3,0))) or setattr(e,'rotation_euler',r) for e,(v,r) in zip(cs,D_)]
    area((-3.0,-5.4,5.6),(0,0,2),2.6,320,'#FFE6C4'); area((3.4,-3.6,4.4),(0,.3,1.8),1.9,170,'#CFE0FF'); area((0,2.4,6.2),(0,3.3,3),2.4,110,'#FF9A8A'); RL=batti('laal',(0,-2.2,4.4),(0,.3,2.2),1.0,'#FF2A18')
    def anim(f):   # 45 poore, uske upar wale takra kar bahar girte
        n_=f; f=f*.55
        hit=0
        for i,e in enumerate(EX):
            p=(f-2-3.1*i)/1.0; an=-math.pi/2+(-1)**i*(.55+.32*(i%4)); 
            if p<=0: e.location=(0,0,40); continue
            if p<4: e.location=(.25*math.cos(i*2.1),.3+.2*math.sin(i*2.1),2.62+4.2*(1-(p/4)**2)); e.rotation_euler=(p*.9,p*.5,0)
            else:
                q=p-4; hit=max(hit,math.exp(-q*.5)); r_=.25+.30*q; z=2.62+.34*q-.075*q*q; b=2.62+.34*11-.075*121; 
                if z<.06: r_=.25+.30*min(q,9.4); z=.06; e.rotation_euler=(.05*i,0,i)
                else: e.rotation_euler=(q*.8,q*.6,q*.3)
                e.location=(r_*math.cos(an),.3+r_*math.sin(an),z)
        RL.energy=20+130*hit; kam(n_,65,1.0,-.8,10.3,9.4,3.1,2.4,2.10); bpy.context.view_layer.update(); INFO[n_]=dict(n=Q3((0,-1.05,2.42)),up=Q3((0,.3,3.6)))
if SET=='tijband':
    wd,go=studio('#1E3B4F'); expo=.22; st=mat('ispat','#6E7B8C',.28,.9,coat=.4); dk=mat('andar','#141A24',.6); hr=mat('hattha','#D8101A',.25,coat=1)
    BX,BZ=0,2.35; [box(l,s_,st,.05) for l,s_ in(((BX,.9,BZ+1.55),(3.5,2.0,.24)),((BX,.9,BZ-1.55),(3.5,2.0,.24)),((BX-1.64,.9,BZ),(.24,2.0,3.1)),((BX+1.64,.9,BZ),(.24,2.0,3.1)),((BX,1.85,BZ),(3.3,.12,3.1)))]; box((BX,1.0,.36),(3.2,1.7,.72),wd,.04); box((BX,.95,BZ-.22),(3.05,1.7,.06),dk,.01)
    gr=mat('note','#6FA56A',.65,bump=.12,scale=40,var=.12); bd=mat('patti','#FFF9E3',.6)
    for zz in(BZ-1.40,BZ-.16):
        for i in range(3):
            for j in range(3): box((-1.0+i*1.0,.62,zz+.14+j*.27),(.86,.62,.25),gr,.02); box((-1.0+i*1.0,.62,zz+.14+j*.27),(.34,.635,.262),bd,.01); pic((-1.0+i*1.0,.298,zz+.14+j*.27),.32,.22,'rup',emit=.12)
    IL=batti('under',(0,.1,BZ+1.2),(0,1.2,BZ-.6),1.6,'#FFD98A'); D=bpy.data.objects.new('d',None); C.objects.link(D); D.location=(-1.72,-.14,BZ); a=box((1.72,0,0),(3.36,.26,3.26),st,.07); a.parent=D; a=box((1.72,-.15,0),(2.9,.06,2.8),mat('ispat2','#8794A6',.25,.9),.05); a.parent=D
    WH=bpy.data.objects.new('wh',None); C.objects.link(WH); WH.parent=D; WH.location=(1.72,-.32,-.62); a=torus((0,0,0),.46,.06,go,(math.pi/2,0,0)); a.parent=WH; [setattr(tube((0,0,0),(.46*math.cos(k*2*math.pi/5),0,.46*math.sin(k*2*math.pi/5)),.04,go),'parent',WH) for k in range(5)]; a=cyl((0,-.02,0),.13,.14,hr,32,(math.pi/2,0,0),.02); a.parent=WH
    P0=bpy.data.objects.new('p0',None); C.objects.link(P0); P0.parent=D; P0.location=(1.72,-.24,.62); a=box((0,0,0),(2.36,.10,1.06),mat('frl','#C4101A',.35,emit=.2,coat=1),.05); a.parent=P0; a=pic((0,-.06,0),2.22,.94,'zero',emit=.10); a.parent=P0
    area((-3.2,-5.4,5.8),(0,0,2),2.6,340,'#FFE6C4'); area((3.4,-3.8,4.6),(0,.3,1.8),2.0,220,'#CFE0FF'); area((0,2.6,6.4),(0,3.3,3),2.4,110,'#8FC4FF'); RL=batti('laal',(0,-2.6,3.6),(0,0,2.4),1.0,'#FF2A18')
    def anim(f):   # 0-9 khuli, 10 par dhadaam band, pahiya ghoomta
        if f<10: a_=-1.95-.03*math.sin(f*.7)
        else: v=min(1,(f-9)/4.0); a_=-1.95*(1-v*v)-(.07*math.exp(-(f-13)*.8)*abs(math.sin((f-13)*1.4)) if f>13 else 0)
        D.rotation_euler=(0,0,a_); WH.rotation_euler=(0,max(0,f-13)*.42 if f<24 else 11*.42,0); IL.energy=120 if f<13 else 0; RL.energy=(110*math.exp(-(f-13)*.14)+15) if f>=13 else 0; k=.10*math.exp(-(f-13)*.5)*math.sin((f-13)*2) if f>=13 else 0
        kam(f,29,-1.0,.7,9.9,9.3,2.9,2.4,2.20,k); bpy.context.view_layer.update(); INFO[f]=dict(z=Q3((0,-.5,BZ+.62)))
if SET=='gair':
    wd,go=studio('#2C2F58'); expo=.22; box((0,.9,3.0),(4.0,.16,4.4),wood('dhaancha','#5B3418','#94602F',2.2,.38),.05); box((0,.80,2.86),(3.74,.05,3.96),mat('kaagaz','#FBF7EC',.8),.01); box((0,.77,4.82),(3.74,.09,.62),mat('laalp','#B3151B',.4,coat=.5),.03); pic((0,.72,4.82),3.4,.52,'haazri',emit=.05); TL=[]
    for r_ in range(5):
        for c_ in range(5):
            e=bpy.data.objects.new('t',None); C.objects.link(e); e.location=(-1.44+c_*.72,.66,4.08-r_*.70); a=box((0,0,0),(.64,.09,.62),mat('khaana','#E7F2E4',.5,coat=.3),.03); a.parent=e; a=pic((0,-.05,0),.56,.54,'p_sahi',emit=.05); a.parent=e; a=pic((0,.05,0),.56,.54,'p_gair',(-math.pi/2,0,0),emit=.08); a.parent=e; TL.append(e)
    area((-3.2,-5.4,5.8),(0,0,2),2.6,330,'#FFE6C4'); area((3.4,-3.8,4.6),(0,.3,1.8),2.0,190,'#CFE0FF'); area((0,2.4,6.6),(0,3.3,3.4),2.4,120,'#A9B4FF'); RL=batti('laal',(0,-2.6,4.2),(0,.6,2.8),1.6,'#FF2A18')
    def anim(f):
        n_=f; f=f*.66
        for i,e in enumerate(TL): v=min(1,max(0,(f-3-(i-6)*.80)/3.2)) if i>=6 else 0; e.rotation_euler=(math.pi*(1-(1-v)**2),0,0); e.location.y=.66-.35*math.sin(math.pi*v)
        RL.energy=min(90,max(0,f-3)*5); look(Vector((-.3+.012*f,-9.9,2.75)),Vector((0,0,2.30)),42,None); bpy.context.view_layer.update(); INFO[n_]=dict(b=Q3((0,.6,2.8)))
if SET=='fonh':
    wd,go=studio('#2A2C66'); expo=.22
    P=bpy.data.objects.new('ph',None); C.objects.link(P); PW,PH=2.5,4.7; ch=mat('dhatu','#E3B04A',.18,1,coat=1)
    b=box((0,0,PH/2),(PW,.30,PH),ch,.13); b.parent=P; b=box((0,-.140,PH/2),(PW-.10,.05,PH-.10),mat('kaala','#050609',.12,coat=1),.02); b.parent=P
    sm=mat('parda','#FF1A10',.4,emit=1); b=box((0,-.168,PH/2),(PW-.24,.012,PH-.30),sm,0); b.parent=P; sb=sm.node_tree.nodes['Principled BSDF']; [setattr(o_,'parent',P) for o_ in(box((PW/2+.02,0,3.3),(.05,.12,.55),ch,.015),box((PW/2+.02,0,2.55),(.05,.12,.30),ch,.015))]
    L1=batti('aage',(.3,-1.0,2.6),(.0,-5,.2),2.2,'#FF1A10'); L1.shape='RECTANGLE'; L1.size_y=4; area((-3.2,-5.4,5.8),(0,0,2),2.6,300,'#FFE6C4'); area((3.4,-3.8,4.6),(0,.3,1.8),2.0,170,'#CFE0FF')
    SCR=[Vector((sx*(PW-.24)/2,-.178,PH/2+sz*(PH-.30)/2)) for sz in(1,-1) for sx in(-1,1)]
    def anim(f):   # 0-41 laal: gir kar tikta, phir camera ghoomta; 100+ neela
        lal=f<100; u=(f if lal else f-100); d=u*1.0; c='#FF140A' if lal else '#2F7BFF'; k=.5+.5*math.cos(d*.55); sb.inputs['Base Color'].default_value=hx(c); sb.inputs['Emission Color'].default_value=hx(c); sb.inputs['Emission Strength'].default_value=2.4; L1.color=hx(c)[:3]; L1.energy=(200+190*k) if lal else 200
        h=max(0,.55-.16*d-.03*d*d) if lal else 0; hil=(.05*math.exp(-max(0,d-3)*.35)*math.sin((d-3)*1.2) if d>3 else .05) if lal else 0; P.location=(.42,0,h); P.rotation_euler=(0,hil,-.20+.006*u)
        kam(u,26,-.9,.5,10.3,9.75,2.5,1.9,2.10); bpy.context.view_layer.update(); INFO[f]=dict(scr=[Q3(P.matrix_world@v) for v in SCR])
if SET=='charj':   # shakha daakghar: chhutti ki arzi, mohar, charge ka saamaan, khaali aadmi
    flat('#CFE2F2',.40); expo=-.06; go=mat('sona','#F0A91E',.20,1,emit=.05); rn=random.Random(9)
    w=mat('dw1','#F3E2BA',.9,bump=.2,scale=26,var=.08); r=mat('dw2','#9A2420',.6,bump=.12,scale=26,var=.1,coat=.2); wd=wood('lakdi','#5B3418','#94602F',2.2,.32); wd2=wood('lakdi2','#6F4422','#A87440',2.2,.34,(12,1,1)); iron=mat('loha','#2A2624',.4,.8)
    for i in range(-6,7):
        for j in range(-4,8): box((i*1.0,j*1.0,-.03),(.985,.985,.06),mat('farshC','#D9C7A2',.22,var=.12,coat=.5) if (i+j)%2 else mat('farshD','#9A3B30',.22,var=.12,coat=.5),.004)
    for x0,x1,z0,z1 in((-7,-3.45,0,8.4),(-1.75,7,0,8.4),(-3.45,-1.75,5.35,8.4)): box(((x0+x1)/2,3.95,(z0+z1)/2),(x1-x0,.16,z1-z0),w,0)
    for x0,x1 in((-7,-3.45),(-1.75,7)): box(((x0+x1)/2,3.85,.95),(x1-x0,.06,1.9),r,0); box(((x0+x1)/2,3.82,1.93),(x1-x0,.10,.09),wd)
    for x in(-3.45,-1.75): box((x,3.85,2.7),(.16,.30,5.4),wd,.02)
    box((-2.6,3.85,5.38),(1.9,.30,.16),wd,.02); d_=box((-3.62,3.30,2.65),(.09,1.6,5.2),wd2,.02,(0,0,.32))
    # bahar: dhoop, ped, laal dabba
    box((-2.6,9,-.02),(9,10,.02),mat('zameen','#D8B98A',.9,var=.15),0); o=box((-2.6,14,5),(16,.1,14),mat('aasman','#BFE0F7',.9,emit=.9),0); leaves((-3.6,8.6,4.6),1.7,5200,mat('patta0','#4E8F36',.55,var=.25,scale=6),.13); leaves((-1.2,9.6,4.2),1.6,4200,mat('patta1','#6BAA45',.55,var=.25,scale=6),.13); dabba(-2.55,5.6,2.0)
    # chitthi ke khaane
    cs=['#FFF4DC','#F6D9A0','#E98B72','#F2C36B','#BFD6F2','#F7EFD9','#D8564A','#9CC7A5']; X,Z=1.55,4.05; box((X,3.72,Z),(3.5,.36,3.5),mat('andhera2','#3A1F0E',.9),.01)
    for a in range(9): box((X-1.75+a*.4375,3.48,Z),(.05,.40,3.5),wd,.004)
    for b in range(7): box((X,3.48,Z-1.75+b*.583),(3.55,.42,.05),wd,.004)
    for a in range(8):
        for b in range(6):
            for q in range(rn.randint(2,6)): c=rn.choice(cs); box((X-1.66+a*.4375+q*.064,3.42,Z-1.50+b*.583+rn.uniform(-.02,.02)),(.022,.2,.38+rn.uniform(-.07,.05)),mat('ch'+c,c,.8),0,(0,rn.uniform(-.16,.12),0))
    # counter
    box((0,.35,.60),(6.2,1.35,1.16),wd2,.02); box((0,.30,1.20),(6.4,1.55,.11),wd,.03)
    for k in range(6): box((-2.55+k*1.02,-.345,.58),(.86,.04,.86),wd,.03)
    # chhat ka pankha
    P=bpy.data.objects.new('pk',None); C.objects.link(P); wh=mat('pf','#EFE7D6',.35,.1,coat=.3); q=cyl((0,0,0),.24,.30,wh,32,bev=.06); q.parent=P
    for a in(0,2.094,4.189): q=box((1.05*math.cos(a),1.05*math.sin(a),-.04),(1.75,.34,.03),wh,.008,(.14,0,a)); q.parent=P
    P.location=(.2,1.9,6.95); tube((.2,1.9,7.0),(.2,1.9,9),.035,iron)
    # latakti patti: teri 10 chhutti
    BZ=5.02; HB=bpy.data.objects.new('hb',None); C.objects.link(HB); HB.location=(0,-.15,8.2)
    for q in(box((0,.05,BZ-8.2),(3.72,.10,1.30),wd,.03),pic((0,-.012,BZ-8.2),3.54,1.18,'das',emit=.12),tube((-1.5,.05,BZ-7.55),(-1.5,.05,.6),.016,iron),tube((1.5,.05,BZ-7.55),(1.5,.05,.6),.016,iron)): q.parent=HB
    CN=[sikka(.60) for _ in range(10)]; CP=[Vector((-1.53+.34*k,-.22,BZ-.27)) for k in range(10)]
    # arzi wali takhti
    AX,AY,AZ=-.72,-.30,2.76; AW,AH=2.18,2.874; TK=bpy.data.objects.new('tk',None); C.objects.link(TK); a0_=pic((0,-.045,0),AW,AH,'arzi0',emit=.10,rough=.7); a1_=pic((0,-.047,0),AW,AH,'arzi1',emit=.10,rough=.7)
    for q in(box((0,.02,0),(AW+.16,.09,AH+.16),wood('takhti','#7A4A22','#B9803F',2.0,.35),.03),a0_,a1_,box((0,-.08,AH/2+.05),(.72,.12,.16),mat('steel','#C6CCD4',.18,1),.03),cyl((0,-.10,AH/2+.15),.09,.62,mat('steel','#C6CCD4',.18,1),24,(0,math.pi/2,0))): q.parent=TK
    # mohar
    MH=bpy.data.objects.new('mh',None); C.objects.link(MH); laq=mat('laakh','#8E1118',.16,coat=1)
    for q in(box((0,.0,0),(1.45,.16,.72),mat('rabar','#C4101A',.5),.03),box((0,-.17,0),(1.55,.22,.82),wood('takhti2','#5B3418','#94602F',2.0,.3),.06),lathe((0,-.28,0),[(.001,0),(.20,0),(.17,.10),(.12,.28),(.15,.50),(.30,.74),(.33,.95),(.24,1.12),(.001,1.16)],laq,40,(math.pi/2,0,0))): q.parent=MH
    # charge ka saamaan
    def grp(*q): e=bpy.data.objects.new('g',None); C.objects.link(e); [setattr(x,'parent',e) for x in q]; return e
    har=mat('petiH','#2E5E3E',.28,.35,coat=.6); st=mat('steel','#C6CCD4',.18,1); kv=mat('kirmich','#B9A06B',.95,bump=.5,scale=60,var=.15); br=mat('peetal','#D9A032',.18,1)
    G1=grp(box((0,0,.34),(1.02,.66,.68),har,.05),box((0,0,.70),(1.06,.70,.10),har,.04),pic((0,-.335,.36),.62,.31,'nakad'),box((0,-.36,.66),(.16,.06,.16),st,.02),torus((0,0,.80),.15,.028,st,(math.pi/2,0,0)))
    ks=[torus((0,0,.34),.30,.032,br,(math.pi/2,0,0))]
    for a in(-.5,0,.5): u_=Vector((math.sin(a),0,-math.cos(a))); c_=Vector((0,0,.34)); ks+=[torus(c_+u_*.38,.10,.032,br,(math.pi/2,0,0)),tube(c_+u_*.46,c_+u_*.98,.034,br),box(c_+u_*.88+Vector((.075*math.cos(a),0,.075*math.sin(a))),(.15,.05,.10),br,.006,(0,-a,0))]
    G2=grp(*ks); bk=[]
    for q_,(c,dx,ro) in enumerate((('#7A0F18',.0,.06),('#17457A',.03,-.07),('#0E6B36',-.02,.04))): z=.13+.25*q_; bk+=[box((dx,0,z),(1.06,.76,.22),mat('jild'+c,c,.45,coat=.3),.02,(0,0,ro)),box((dx,-.01,z),(1.0,.78,.16),mat('panna','#FBF3DC',.9),.004,(0,0,ro)),pic((dx,-.405,z),.62,.155,'rejis',(math.pi/2,0,ro))]
    G3=grp(*bk); G4=grp(lathe((0,0,0),[(.001,0),(.40,.0),(.52,.12),(.54,.5),(.46,.90),(.20,1.12),(.17,1.18),(.30,1.36),(.001,1.30)],kv,40),torus((0,0,1.15),.19,.035,mat('rassi','#7A5A30',.9)),pic((0,-.545,.52),.60,.30,'dakth'))
    G1.scale=(.86,)*3; G2.scale=(.74,)*3; G3.scale=(.92,)*3; IT=[(G1,Vector((.84,-.02,1.26)),0),(G4,Vector((1.66,.52,1.26)),.1),(G3,Vector((1.60,-.50,1.26)),0),(G2,Vector((1.60,-.62,2.52)),0)]
    # khaali aadmi
    gh=bpy.data.materials.new('bhoot'); gh.use_nodes=True; p_=gh.node_tree.nodes['Principled BSDF']; p_.inputs['Base Color'].default_value=hx('#3F8FE8'); p_.inputs['Emission Color'].default_value=hx('#2F86F0'); p_.inputs['Emission Strength'].default_value=.45; p_.inputs['Roughness'].default_value=.4
    bpy.ops.mesh.primitive_uv_sphere_add(radius=.43,location=(0,0,2.02),segments=40,ring_count=24); h_=bpy.context.object; h_.data.materials.append(gh); [setattr(f_,'use_smooth',True) for f_ in h_.data.polygons]
    b_=lathe((0,0,0),[(.001,0),(.60,0),(.66,.6),(.70,1.05),(.60,1.32),(.24,1.50),(.18,1.62),(.001,1.64)],gh,48); b_.scale=(1,.55,1)
    cu=bpy.data.curves.new('q','FONT'); cu.body='?'; cu.size=.86; cu.extrude=.07; cu.bevel_depth=.018; cu.align_x='CENTER'; cu.align_y='CENTER'; qo=bpy.data.objects.new('q',cu); C.objects.link(qo); qo.location=(0,-.62,2.02); qo.rotation_euler=(math.pi/2,0,0); cu.materials.append(mat('prashn','#FFC21A',.3,coat=1,emit=1.6))
    GH=grp(h_,b_,qo)
    # roshni: khidki se dhoop + jaali ki parchhai
    l=bpy.data.lights.new('s','SUN'); l.energy=4.2; l.angle=.02; l.color=hx('#FFD79A')[:3]; o=bpy.data.objects.new('s',l); C.objects.link(o); o.rotation_euler=(Vector((.86,.62,-.62))).to_track_quat('-Z','Y').to_euler()
    for q in range(5): g_=box((-6.2,-6.6+q*1.75,6.6),(.12,.16,5.2),wd); g_.visible_camera=False
    for z in(4.6,6.2,7.8): g_=box((-6.2,-3,z),(.12,9,.14),wd); g_.visible_camera=False
    for e_ in(area((-2.6,-6.2,5.8),(0,0,2.6),2.6,300,'#FFF0D8'),area((3.6,-4.4,4.8),(.4,.2,2.2),2.0,170,'#DCE9FF'),area((1.5,1.9,6.6),(1.5,3.6,4.2),1.8,90,'#FFC988')): e_.visible_camera=False
    BL=batti('bhoot',(1.02,-.6,3.8),(1.02,1,3.4),.8,'#7CC0FF')
    MO=.87*15; DR=[21.4,24.0,28.4,32.8]; G0,GX=33.5,66.5; CF=72.2
    def anim(f):
        P.rotation_euler=(0,0,f*.42); HB.rotation_euler=(.012*math.sin(f*.13),.014*math.sin(f*.10+1),0)
        k=.10*math.exp(-abs(f-MO)*.35)*math.sin((f-MO)*2.1)*(f>=MO)+sum(.028*math.exp(-(f-d-3)*.4)*math.sin((f-d)*2.3)*(f>=d+3) for d in DR)
        TK.location=(AX,AY,AZ+(.0 if f<MO else .35*k)); TK.rotation_euler=(-.10-(.10*math.exp(-(f-MO)*.30)*math.cos((f-MO)*.9) if f>=MO else 0),0,.10+.02*math.sin(f*.09)); a0_.hide_render=f>=MO; a1_.hide_render=f<MO
        u=f/MO; hit=Vector((AX+.04,AY-.20,AZ-.70)); aa=Vector((.85,-3.0,3.55))
        if f<MO: v=max(0,(f-4.5)/(MO-4.5)); v=v**2.4; MH.location=aa+(hit-aa)*v+Vector((0,0,.06*math.sin(f*.8)*(1-v))); MH.rotation_euler=(-.35*(1-v),.32*(1-v)+.0,.45*(1-v)-.12*v)
        else: v=min(1,max(0,(f-MO-1.6)/7)); v=v*v*(3-2*v); MH.location=hit+(Vector((4.4,-4.4,4.6))-hit)*v; MH.rotation_euler=(-.35*v,.7*v,-.12+.5*v)
        for (e,p,ro),d in zip(IT,DR):
            v=(f-d)/3.4
            if v<0: e.location=(0,0,40); continue
            z=(1-min(1,v))**1*3.4*(1-min(1,v)**2); b=.14*abs(math.sin((f-d-3.4)*.62))*math.exp(-(f-d-3.4)*.36) if v>1 else 0; e.location=p+Vector((0,0,z+b)); e.rotation_euler=(0,.16*(1-min(1,v)),ro)
        a=min(1,max(0,(f-G0)/4)); a=1-(1-a)**3; g=max(0,(f-GX)/3.2); vis=0<a and g<1; s_=a*(1+.12*math.sin(math.pi*min(1,(f-G0)/7)) if f<G0+7 else 1)*(1-g*g); GH.location=(1.02,1.05,1.62+.05*math.sin(f*.22)) if vis else (0,0,40); GH.scale=(max(.01,s_*(1-.6*g)),max(.01,s_),max(.01,s_*(1+.7*g))); GH.rotation_euler=(0,0,.30*math.sin((f-G0)*.16)); BL.energy=(22+8*math.sin(f*.5))*(vis)*(1-g)
        for i,(e,p) in enumerate(zip(CN,CP)):
            v=f-CF-1.12*i; 
            if v<=0: e.location=p+Vector((0,0,.012*math.sin(f*.3+i))); e.rotation_euler=(math.pi/2,0,.10*math.sin(f*.25+i))
            else: e.location=p+Vector((.10*v*math.sin(i*2.3),-.16*v,.16*v-.085*v*v)); e.rotation_euler=(math.pi/2+v*.55,v*.35,v*.2)
        kam(f,87,-1.15,1.0,9.55,9.15,3.1,2.45,2.42,k*.6); bpy.context.view_layer.update(); M_=TK.matrix_world; N_=HB.matrix_world
        INFO[f]=dict(arzi=[Q3(M_@Vector((sx*AW/2,-.05,sz*AH/2))) for sz in(1,-1) for sx in(-1,1)],das=[Q3(N_@Vector((sx*1.77,-.02,BZ-8.2+sz*.59))) for sz in(1,-1) for sx in(-1,1)])
def kamra():   # shakha daakghar ka kamra (charj wala)
    flat('#CFE2F2',.40);  go=mat('sona','#F0A91E',.20,1,emit=.05); rn=random.Random(9)
    w=mat('dw1','#F3E2BA',.9,bump=.2,scale=26,var=.08); r=mat('dw2','#9A2420',.6,bump=.12,scale=26,var=.1,coat=.2); wd=wood('lakdi','#5B3418','#94602F',2.2,.32); wd2=wood('lakdi2','#6F4422','#A87440',2.2,.34,(12,1,1)); iron=mat('loha','#2A2624',.4,.8)
    for i in range(-6,7):
        for j in range(-4,8): box((i*1.0,j*1.0,-.03),(.985,.985,.06),mat('farshC','#D9C7A2',.22,var=.12,coat=.5) if (i+j)%2 else mat('farshD','#9A3B30',.22,var=.12,coat=.5),.004)
    for x0,x1,z0,z1 in((-7,-3.45,0,8.4),(-1.75,7,0,8.4),(-3.45,-1.75,5.35,8.4)): box(((x0+x1)/2,3.95,(z0+z1)/2),(x1-x0,.16,z1-z0),w,0)
    for x0,x1 in((-7,-3.45),(-1.75,7)): box(((x0+x1)/2,3.85,.95),(x1-x0,.06,1.9),r,0); box(((x0+x1)/2,3.82,1.93),(x1-x0,.10,.09),wd)
    for x in(-3.45,-1.75): box((x,3.85,2.7),(.16,.30,5.4),wd,.02)
    box((-2.6,3.85,5.38),(1.9,.30,.16),wd,.02); d_=box((-3.62,3.30,2.65),(.09,1.6,5.2),wd2,.02,(0,0,.32))
    # bahar: dhoop, ped, laal dabba
    box((-2.6,9,-.02),(9,10,.02),mat('zameen','#D8B98A',.9,var=.15),0); o=box((-2.6,14,5),(16,.1,14),mat('aasman','#BFE0F7',.9,emit=.9),0); leaves((-3.6,8.6,4.6),1.7,5200,mat('patta0','#4E8F36',.55,var=.25,scale=6),.13); leaves((-1.2,9.6,4.2),1.6,4200,mat('patta1','#6BAA45',.55,var=.25,scale=6),.13); dabba(-2.55,5.6,2.0)
    # chitthi ke khaane
    cs=['#FFF4DC','#F6D9A0','#E98B72','#F2C36B','#BFD6F2','#F7EFD9','#D8564A','#9CC7A5']; X,Z=1.55,4.05; box((X,3.72,Z),(3.5,.36,3.5),mat('andhera2','#3A1F0E',.9),.01)
    for a in range(9): box((X-1.75+a*.4375,3.48,Z),(.05,.40,3.5),wd,.004)
    for b in range(7): box((X,3.48,Z-1.75+b*.583),(3.55,.42,.05),wd,.004)
    for a in range(8):
        for b in range(6):
            for q in range(rn.randint(2,6)): c=rn.choice(cs); box((X-1.66+a*.4375+q*.064,3.42,Z-1.50+b*.583+rn.uniform(-.02,.02)),(.022,.2,.38+rn.uniform(-.07,.05)),mat('ch'+c,c,.8),0,(0,rn.uniform(-.16,.12),0))
    # counter
    box((0,.35,.60),(6.2,1.35,1.16),wd2,.02); box((0,.30,1.20),(6.4,1.55,.11),wd,.03)
    for k in range(6): box((-2.55+k*1.02,-.345,.58),(.86,.04,.86),wd,.03)
    return go,wd,wd2,iron
if SET=='hzr':   # golu counter ke peeche, bada phone: "daakghar aao!"
    go,wd,wd2,iron=kamra(); expo=-.06; BZ=5.28
    HB=bpy.data.objects.new('hb',None); C.objects.link(HB); HB.location=(0,-.10,8.2)
    for q in(box((0,.05,BZ-8.2),(4.05,.12,1.0),wd,.03),pic((0,-.022,BZ-8.2),3.86,.82,'naam',emit=.12),tube((-1.6,.05,BZ-7.7),(-1.6,.05,.6),.016,iron),tube((1.6,.05,BZ-7.7),(1.6,.05,.6),.016,iron)): q.parent=HB
    P=bpy.data.objects.new('ph',None); C.objects.link(P); PW,PH=2.20,3.42; ch=mat('dhatu','#E3B04A',.18,1,coat=1)
    for q in(box((0,0,PH/2),(PW,.26,PH),ch,.12),box((0,-.12,PH/2),(PW-.09,.05,PH-.09),mat('kaala','#050609',.12,coat=1),.02),box((PW/2+.02,0,2.4),(.05,.11,.45),ch,.015)): q.parent=P
    sm=mat('parda','#FF1A10',.4,emit=1); q=box((0,-.150,PH/2),(PW-.20,.012,PH-.24),sm,0); q.parent=P; sb=sm.node_tree.nodes['Principled BSDF']
    SCR=[Vector((sx*(PW-.20)/2,-.158,PH/2+sz*(PH-.24)/2)) for sz in(1,-1) for sx in(-1,1)]
    # counter ka saamaan: mohar, chitthiyan, tarazu
    laq=mat('laakh','#8E1118',.16,coat=1); lathe((-2.05,-.25,1.255),[(.001,0),(.13,0),(.13,.08),(.05,.14),(.05,.34),(.11,.46),(.09,.58),(.001,.62)],laq,32); [box((-.45+.02*k,-.20-.015*k,1.27+.028*k),(.62,.40,.024),mat('chi%d'%(k%3),['#FFF4DC','#F2C36B','#BFD6F2'][k%3],.8),.003,(0,0,.12*math.sin(k*2.2))) for k in range(8)]
    l=bpy.data.lights.new('s','SUN'); l.energy=4.2; l.angle=.02; l.color=hx('#FFD79A')[:3]; o=bpy.data.objects.new('s',l); C.objects.link(o); o.rotation_euler=(Vector((.86,.62,-.62))).to_track_quat('-Z','Y').to_euler()
    for q in range(5): g_=box((-6.2,-6.6+q*1.75,6.6),(.12,.16,5.2),wd); g_.visible_camera=False
    for z in(4.6,6.2,7.8): g_=box((-6.2,-3,z),(.12,9,.14),wd); g_.visible_camera=False
    for e_ in(area((-2.6,-6.2,5.8),(0,0,2.6),2.6,300,'#FFF0D8'),area((3.6,-4.4,4.8),(.4,.2,2.2),2.0,170,'#DCE9FF'),area((1.5,1.9,6.6),(1.5,3.6,4.2),1.8,90,'#FFC988')): e_.visible_camera=False
    L1=batti('aage',(1.0,-.8,2.9),(-.6,-4,1.2),1.6,'#FF1A10')
    def anim(f):   # 0-110 chauda drishya (laal), 120-215 phone ke paas (neela)
        lal=f<120; c='#FF140A' if lal else '#2F7BFF'; k=.5+.5*math.cos(f*.55); sb.inputs['Base Color'].default_value=hx(c); sb.inputs['Emission Color'].default_value=hx(c); sb.inputs['Emission Strength'].default_value=2.2; L1.color=hx(c)[:3]; L1.energy=(60+110*k) if lal else 90
        HB.rotation_euler=(.010*math.sin(f*.13),.012*math.sin(f*.10+1),0); P.location=(1.06,-.10,1.262); P.rotation_euler=(0,(.03*math.exp(-(f%16)*.35)*math.sin((f%16)*2.2)) if lal else 0,-.12+.02*math.sin(f*.07))
        if lal: kam(f,110,-.95,.75,9.5,9.0,3.0,2.5,2.42)
        else: u=min(1,(f-120)/95); u=u*(1.6-.6*u); look(Vector((1.5-1.5*u,-(7.9-.35*u),2.9-.2*u)),Vector((.50,.1,2.62)),42,.55)
        bpy.context.view_layer.update(); INFO[f]=dict(scr=[Q3(P.matrix_world@v) for v in SCR],kt=[Q3((-3.2,1.075,1.255)),Q3((3.2,1.075,1.255))],ph=[Q3(P.matrix_world@Vector((sx*PW/2,-.13,z))) for z in(PH,0) for sx in(-1,1)])
if SET=='ghera':   # daakghar ke chaaron taraf ghera, jagah ki pin bahar nikal jaati
    wd,go=studio('#1F4F63'); expo=.20; sm_=mat('sangm','#E9DFCF',.25,var=.10,scale=6,coat=.4); T0=1.42
    lathe((0,.4,0),[(2.06,0),(2.06,.12),(1.86,.20),(1.86,1.10),(2.04,1.18),(2.04,T0-.06),(.02,T0-.06)],sm_,96); torus((0,.4,1.26),2.05,.035,go); lathe((0,.4,0),[(1.98,T0-.07),(1.98,T0),(.02,T0)],mat('zam','#6FA244',.9,bump=.5,scale=30,var=.25),96)
    n_=2600; V=[];F=[]
    for q in range(n_):
        an=random.uniform(0,6.283); r_=1.94*math.sqrt(random.random()); x,y=r_*math.cos(an),.4+r_*math.sin(an)
        if abs(x)<.95 and -.15<y<1.35 or abs(x)<.16 and y<0: continue
        k=len(V); hh=random.uniform(.03,.075); V+=[(x-.008,y,T0),(x+.008,y,T0),(x+random.uniform(-.02,.02),y,T0+hh)]; F.append((k,k+1,k+2))
    obj(mesh(V,F),mat('ghaas','#7FB548',.7,var=.3)); box((0,-.80,T0+.006),(.34,1.5,.012),mat('raah','#D8B98A',.9,var=.2),0)
    w=mat('chuna','#F6E6BE',.85,bump=.15,scale=22,var=.08); red=mat('geru','#A32A20',.8,var=.1); wh=mat('safed','#F8F3E6',.7); bl=mat('darw','#1F6C74',.45,coat=.4); B0=.62
    box((0,B0,T0+.55),(1.62,.95,1.10),w,.015); box((0,B0,T0+.11),(1.66,.99,.22),red,.01); box((0,B0-.08,T0+1.13),(1.84,1.25,.10),wh,.02); box((0,B0-.52,T0+.06),(1.66,.34,.12),wh,.01)
    for x in(-.76,-.30,.30,.76): cyl((x,B0-.62,T0+.60),.036,1.0,wh,20)
    box((0,B0-.70,T0+1.32),(1.70,.07,.40),mat('patti','#7A1015',.5),.02); pic((0,B0-.74,T0+1.32),1.62,.345,'naam',rough=.35,emit=.10)
    box((0,B0-.485,T0+.44),(.36,.03,.72),bl,.01); [(box((x,B0-.485,T0+.56),(.34,.03,.36),bl,.01),box((x,B0-.505,T0+.56),(.25,.02,.27),mat('kaanch','#20333B',.08,coat=1),.003)) for x in(-.53,.53)]
    dabba(1.02,-.10,.42) if 0 else None; o0=len(C.objects); dabba(0,0,.44); D_=bpy.data.objects.new('dd',None); C.objects.link(D_); [setattr(q,'parent',D_) for q in list(C.objects)[o0:-1]]; D_.location=(-.98,-.18,T0)
    for k,(x,y,R_) in enumerate(((-1.40,1.10,.42),(1.42,1.20,.46),(-1.62,.25,.26),(-1.05,1.75,.38),(1.02,1.85,.40))): tube((x,y,T0),(x,y,T0+R_*1.5),.04,mat('chhaal2','#5B4028',.9)); leaves((x,y,T0+R_*2.1),R_,2200,mat('patta%d'%(k%2),['#3E8A2F','#66AB3F'][k%2],.55,var=.25,scale=6),.055,.9)
    rg=mat('ghera','#27B8FF',.35,emit=3); torus((0,.4,T0+.04),1.52,.036,rg); gb=rg.node_tree.nodes['Principled BSDF']
    dw=bpy.data.materials.new('deewar'); dw.use_nodes=True; dp=dw.node_tree.nodes['Principled BSDF']; dp.inputs['Alpha'].default_value=.13; dp.inputs['Emission Strength'].default_value=.9; q=obj(mesh([(1.52*math.cos(2*math.pi*k/96),.4+1.52*math.sin(2*math.pi*k/96),T0+z) for z in(.04,.85) for k in range(96)],[(k,(k+1)%96,96+(k+1)%96,96+k) for k in range(96)]),dw,smooth=True); q.visible_shadow=False
    PN=bpy.data.objects.new('pin',None); C.objects.link(PN); pm=mat('pinm','#1767D2',.18,coat=1,emit=.25); pb=pm.node_tree.nodes['Principled BSDF']; pr_=[(.001,0)]+[(.52*math.sin(a)*(1 if a<1.9 else 1)*(1-.0*a),1.02-.52*math.cos(a)) for a in[1.75+.09*k for k in range(16)]]
    pr_=[(.001,0),(.06,.05),(.20,.32),(.38,.62),(.49,.84),(.52,1.02),(.49,1.20),(.40,1.36),(.25,1.48),(.10,1.535),(.001,1.545)]
    for q in(lathe((0,0,0),pr_,pm,64),cyl((0,-.40,1.02),.36,.24,mat('dudh','#FFFFFF',.4,emit=.35),48,(math.pi/2,0,0),.03),pic((0,-.53,1.02),.50,.50,'pintu',emit=.35)): q.parent=PN
    SH=cyl((0,0,T0+.012),.16,.008,mat('nishan','#FF2A18',.5,emit=1.5),32); area((-3.2,-5.4,5.8),(0,0,2),2.6,340,'#FFE6C4'); area((3.4,-3.8,4.8),(0,.3,1.8),2.0,190,'#CFE0FF'); area((0,2.6,6.2),(0,3.3,3),2.4,110,'#FFD79A'); RL=batti('laal',(1.6,-2.2,4.4),(1.0,.2,1.6),1.0,'#FF2A18')
    def anim(f):   # 0-52 pin daakghar par; 58-68 phisal kar bahar; 118 tak
        v=min(1,max(0,(f-58)/9.0)); v=v*v*(3-2*v); a=Vector((0,.05,T0+1.62)); b=Vector((1.56,-.66,T0+.05)); up=.55*math.sin(math.pi*v); h=.07*math.sin(f*.33)*(1-v); d=f-67; bo=.22*abs(math.sin(d*.62))*math.exp(-d*.25) if d>0 else 0
        PN.location=a+(b-a)*v+Vector((0,0,up+h+bo)); PN.rotation_euler=(0,.35*math.sin(math.pi*v)+(.05*math.sin(d*.9)*math.exp(-d*.12) if d>0 else 0),.10*math.sin(f*.12)); e=min(1,max(0,(f-63)/4)); m_=lambda p,q:tuple(x+(y-x)*e for x,y in zip(hx(p),hx(q)))
        for n in(gb,dp): n.inputs['Base Color'].default_value=m_('#27B8FF','#FF1E12'); n.inputs['Emission Color'].default_value=m_('#27B8FF','#FF1E12')
        gb.inputs['Emission Strength'].default_value=2.6+1.4*math.sin(f*(.3+.35*e)); pb.inputs['Base Color'].default_value=m_('#1767D2','#D8101A'); pb.inputs['Emission Color'].default_value=m_('#1767D2','#D8101A'); RL.energy=e*(70+50*math.sin(f*.65)); SH.location=(1.56,-.66,T0+.012 if f>=66 else -40)
        kam(f,118,-1.1,1.0,10.3,9.7,4.5,3.7,2.35); bpy.context.view_layer.update(); INFO[f]=dict(pin=Q3(PN.location+Vector((0,-.5,1.02))),po=Q3((0,B0-.74,T0+1.32)))
if SET=='dobtn':   # IN aur OUT ke bade button
    wd,go=studio('#4A2F66'); expo=.20; pl=mat('panel','#1B2433',.35,.3,coat=.6); BT=[]
    for sx in(-1,1):
        X=sx*1.17; box((X,.35,.45),(2.0,1.3,.90),wd,.05); box((X,.35,.93),(2.08,1.38,.08),go,.02); box((X,.30,2.18),(2.10,.34,2.40),pl,.12); torus((X,.10,2.18),.92,.05,go,(math.pi/2,0,0)); e=bpy.data.objects.new('b',None); C.objects.link(e); e.location=(X,.10,2.18)
        m=mat('btn%d'%sx,'#0E8F3C',.22,coat=1,emit=.5); q=lathe((0,0,0),[(.86,0),(.86,.30),(.80,.40),(.66,.44),(.001,.44)],m,72,(math.pi/2,0,0)); q.parent=e; ps=[]
        cu=bpy.data.curves.new('tx','FONT'); cu.body='IN' if sx<0 else 'OUT'; cu.size=.78 if sx<0 else .60; cu.extrude=.05; cu.bevel_depth=.014; cu.offset=.018; cu.align_x='CENTER'; cu.align_y='CENTER'; q=bpy.data.objects.new('tx',cu); C.objects.link(q); q.location=(0,-.47,0); q.rotation_euler=(math.pi/2,0,0); cu.materials.append(mat('safedA','#FFFFFF',.3,coat=1,emit=.5)); q.parent=e
        BT.append((e,m.node_tree.nodes['Principled BSDF'],ps,batti('lb%d'%sx,(X,-1.5,2.4),(X,-6,.6),1.2,'#35FF7A')))
    SN=bpy.data.objects.new('sn',None); C.objects.link(SN); SN.location=(0,.9,4.55); [setattr(q,'parent',SN) for q in(box((0,0,0),(4.1,.16,1.36),go,.05),)]
    q=pic((0,-.09,0),3.9,1.18,'hzpoori',emit=.10); q.parent=SN; q=pic((0,.09,0),3.9,1.18,'hzadh',emit=.10); q.rotation_euler=(-math.pi/2,0,0); q.parent=SN; [tube((q*2.0,.9,4.6),(q*2.0,.9,7.8),.025,go) for q in(-1,1)]; tube((-2.05,.9,4.55),(2.05,.9,4.55),.03,go)
    area((-3.2,-5.4,5.8),(0,0,2),2.6,340,'#FFE6C4'); area((3.4,-3.8,4.6),(0,.3,1.8),2.0,190,'#CFE0FF'); area((0,2.6,6.4),(0,3.3,3),2.4,110,'#C9A4FF')
    def anim(f):   # 3 IN daba, 22 OUT daba (poori), 45 OUT bahar laal, 50-57 patti palti (adhoori)
        for i,(e,p,ps,l) in enumerate(BT):
            if i==0: d=min(1,max(0,(f-1)/2)); c='#0E8F3C' if f>=2.4 else '#4A5568'; on=f>=2.4
            else:
                d=min(1,max(0,(f-20)/2)) if f<45 else 1-min(1,(f-45)/2.2)+ (.25*math.exp(-(f-47)*.4)*math.sin((f-47)*1.6) if f>47 else 0); on=22<=f<45; c='#0E8F3C' if on else '#4A5568' if f<22 else '#D8101A'
            e.location.y=.10+.24*d; p.inputs['Base Color'].default_value=hx(c); p.inputs['Emission Color'].default_value=hx(c); laal=c=='#D8101A'; p.inputs['Emission Strength'].default_value=.55 if on else (.7+.5*math.sin(f*.9) if laal else .05); l.color=hx('#35FF7A' if on else '#FF2A18')[:3]; l.energy=60 if on else (90+60*math.sin(f*.9) if laal else 0)
        w=min(1,max(0,(f-50)/6.0)); w0=min(1,max(0,(f-21)/5.0)); SN.rotation_euler=(math.pi*(-(1-w0)**2 if f<40 else 1-(1-w)**2)+(.10*math.exp(-(f-56)*.25)*math.sin((f-56)*1.1) if f>56 else 0),0,0); k=.08*math.exp(-(f-45)*.45)*math.sin((f-45)*2) if f>=45 else 0
        kam(f,78,.95,-.8,10.3,9.5,3.2,2.5,2.42,k); bpy.context.view_layer.update(); INFO[f]=dict(o=Q3((1.17,-.35,2.18)),i=Q3((-1.17,-.35,2.18)))
R=S.render; R.engine='CYCLES'; S.cycles.device='CPU'; S.cycles.samples=SPP; S.cycles.use_adaptive_sampling=True; S.cycles.adaptive_threshold=.025; S.cycles.use_denoising=True; S.cycles.denoiser='OPENIMAGEDENOISE'; S.cycles.max_bounces=6; S.cycles.diffuse_bounces=3; S.cycles.glossy_bounces=3; S.cycles.transmission_bounces=6; S.cycles.sample_clamp_indirect=6; S.cycles.caustics_reflective=False; S.cycles.caustics_refractive=False
R.resolution_x,R.resolution_y=1080,1920; R.resolution_percentage=SC; R.use_persistent_data=True; S.view_settings.view_transform='AgX'; S.view_settings.look='AgX - High Contrast'; S.view_settings.exposure=expo; R.image_settings.file_format='JPEG'; R.image_settings.quality=95
import time
SUB={'dojar':.5,'purana':.5,'teendas':.25,'had45':.66,'tijband':.5,'fonh':.5,'charj':.5,'ghera':.5,'dobtn':.5}.get(SET,1)
for f in range(A,B,STEP):
    t=time.time(); S.frame_set(f); 
    if anim: anim(f*SUB if SUB!=1 else f)
    R.filepath=os.path.abspath(f'{OUT}/{SET}_{f:04d}.jpg'); bpy.ops.render.render(write_still=True); print(SET,f,round(time.time()-t,1),'s',flush=True)
json.dump(INFO,open(f'{OUT}/{SET}_{A:04d}.json','w'))
