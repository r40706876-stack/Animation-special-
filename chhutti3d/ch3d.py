# GDS chhutti reel: real 3D gullak, pieces, notes and leave tiles. Every frame is independent, so frames can be shared between machines.
import sys
exec(open('n2sc.py').read().split("if M in('K','KP'):")[0]);exec(open('cmn.py').read());common()
import json as J_,numpy as np
from mathutils import Matrix,Quaternion,Euler
TL=J_.load(open('tl.json'))[M];N=int(TL['n']);FRS=eval(a.get('f','range(N)'));fps=24;rs=np.random.RandomState(11)
SUB=6
def objc(nt,scale,det=8):
    n=nt.nodes.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=scale;n.inputs['Detail'].default_value=det;tc=nt.nodes.new('ShaderNodeTexCoord');nt.links.new(tc.outputs['Object'],n.inputs['Vector']);return n
def claym(n,lab=None,c1=(.30,.085,.03),c2=(.56,.20,.075)):
    m,b,nt=mat(n,rough=.62);x=objc(nt,5,10);c=ramp(nt,x.outputs[0],[(.32,c1),(.66,c2)]);col=c.outputs[0]
    if lab:
        uv=nt.nodes.new('ShaderNodeUVMap');uv.uv_map='lab';i=img(nt,lab);nt.links.new(uv.outputs[0],i.inputs['Vector']);mx=nt.nodes.new('ShaderNodeMix');mx.data_type='RGBA';nt.links.new(i.outputs['Alpha'],mx.inputs['Factor']);nt.links.new(col,mx.inputs[6]);nt.links.new(i.outputs['Color'],mx.inputs[7]);col=mx.outputs[2]
    nt.links.new(col,b.inputs['Base Color']);y=objc(nt,42,6);bump(nt,b,y.outputs[0],.22,.006);b.inputs['Coat Weight'].default_value=.18;b.inputs['Coat Roughness'].default_value=.35;return m
PROF=[(.0,-.86),(.46,-.86),(.72,-.66),(.92,-.34),(1.0,.0),(.95,.30),(.80,.56),(.56,.76),(.34,.88),(.28,.96),(.30,1.03),(.20,1.10),(.0,1.13)]
def potmesh(Rr,seg=40,th=.055):
    import bisect
    # smooth the outline
    P=np.array(PROF);t=np.linspace(0,len(P)-1,34);x=np.interp(t,range(len(P)),P[:,0]);z=np.interp(t,range(len(P)),P[:,1])
    for _ in range(2):x[1:-1]=(x[:-2]+2*x[1:-1]+x[2:])/4;z[1:-1]=(z[:-2]+2*z[1:-1]+z[2:])/4
    bm=bmesh.new()
    def surf(s,inv):
        rings=[]
        for r_,z_ in zip(x,z):
            if r_<.02:rings.append([bm.verts.new((0,0,z_*Rr*s))])
            else:rings.append([bm.verts.new((r_*Rr*s*cos(q/seg*2*pi),r_*Rr*s*sin(q/seg*2*pi),z_*Rr*s)) for q in range(seg)])
        for A,B in zip(rings[:-1],rings[1:]):
            for q in range(seg):
                w=(q+1)%seg;f=[A[q%len(A)],A[w%len(A)],B[w%len(B)],B[q%len(B)]];f=list(dict.fromkeys(f))
                if len(f)>2:f=bm.faces.new(f[::-1] if inv else f);f.smooth=True;f.material_index=0
    surf(1,False);surf(1-th,True);return bm
def uvl(bm,Rr):
    l=bm.loops.layers.uv.get('lab') or bm.loops.layers.uv.new('lab')
    for f in bm.faces:
        c=f.calc_center_median();n=f.normal;ok=n.y<.12 and c.y<0 and n.dot(c)>0
        for k in f.loops:v=k.vert.co;k[l].uv=(v.x/(2*Rr)+.5+(0 if ok else 9),v.z/(2*Rr)+.5)
def tob(bm,n,ms):
    me=bpy.data.meshes.new(n);bm.to_mesh(me);o=bpy.data.objects.new(n,me);S.collection.objects.link(o);[me.materials.append(m) for m in ms];return o
def pot(Rr,lab,n):
    bm=potmesh(Rr);bm.normal_update();uvl(bm,Rr);o=tob(bm,n,[lab]);s=box(n+'s',(.34*Rr,.05*Rr,.12*Rr),(0,-.30*Rr,.985*Rr),mat(n+'d',(.02,.01,.005),.9)[0],0);s.parent=o;return o
def shards(Rr,lab,inner,k=34,seed=3):
    r=np.random.RandomState(seed);sd=[]
    while len(sd)<k:
        v=r.normal(size=3);v/=np.linalg.norm(v);sd.append(v*Rr*np.array([1,1,.95])*r.uniform(.86,1.0))
    base=potmesh(Rr,30);base.normal_update();uvl(base,Rr);out=[]
    for i,p in enumerate(sd):
        bm=base.copy()
        for j in sorted((j for j in range(k) if j!=i),key=lambda j:np.linalg.norm(sd[j]-p))[:16]:
            q=sd[j];g=bm.verts[:]+bm.edges[:]+bm.faces[:]
            if not g:break
            e=bmesh.ops.bisect_plane(bm,geom=g,plane_co=Vector((p+q)/2),plane_no=Vector(q-p),clear_outer=True)['geom_cut'];e=[z for z in e if isinstance(z,bmesh.types.BMEdge)]
            if e:
                for f in bmesh.ops.holes_fill(bm,edges=e)['faces']:f.material_index=1;f.smooth=False
        if len(bm.verts)<4:continue
        c=sum((v.co for v in bm.verts),Vector())/len(bm.verts);bmesh.ops.translate(bm,verts=bm.verts[:],vec=-c);out.append((tob(bm,'shd',[lab,inner]),c))
    return out
def key(o,fn,vis=None):
    o.rotation_mode='QUATERNION'
    for f in KF:
        t=f/fps;L,Q=fn(t);o.location=L;o.rotation_quaternion=Q;o.keyframe_insert('location',frame=f);o.keyframe_insert('rotation_quaternion',frame=f)
        if vis:
            h=not vis(t)
            for q in [o]+list(o.children):
                q.hide_render=h;q.keyframe_insert('hide_render',frame=f)
KF=list(range(min(FRS)-1,max(FRS)+2))
def sim(p,v,w,t0,r=.02,fl=lambda x,y:0,drag=.0,flut=0,ph=0,e=.32,T_=None):
    """one body: gravity, drag, bounce, roll to rest -> table of (pos, quat)"""
    p=np.array(p,float);v=np.array(v,float);w=np.array(w,float);q=Quaternion();tb=[];dt=1/fps/SUB;n=int((KF[-1]/fps-t0)/dt)+3
    for i in range(max(1,n)):
        if i%SUB==0:tb.append((tuple(p),q.copy()))
        sp=np.linalg.norm(v);v=v+np.array([0,0,-9.8])*dt-v*(drag*sp)*dt
        if flut:tt=i*dt;v+=np.array([sin(tt*7+ph),cos(tt*5.3+ph)*.6,0])*flut*dt
        p=p+v*dt;z=fl(p[0],p[1])+r
        if p[2]<z:
            p[2]=z;fr_=.55;v=np.array([v[0]*fr_,v[1]*fr_,-v[2]*e if abs(v[2])>.5 else 0]);w=w*.45
            if v[2]==0:v[:2]*=.5;w*=.3
        a_=np.linalg.norm(w)*dt
        if a_>1e-5:q=Quaternion(Vector(w).normalized(),a_)@q
    def at(t):
        k=max(0,min(len(tb)-1.001,(t-t0)*fps));i=int(k);u=k-i;A,B=tb[i],tb[i+1] if len(tb)>i+1 else tb[i];return tuple(x+(y-x)*u for x,y in zip(A[0],B[0])),A[1].slerp(B[1],u)
    return at
def note(m,sz=.21,bend=.03):
    v=[];f=[];w,h=sz,sz*.467
    for i in range(9):
        u=i/8;z=bend*sin(u*pi*1.3);v+=[((u-.5)*w,-h/2,z),((u-.5)*w,h/2,z)]
        if i:f.append((2*i-2,2*i,2*i+1,2*i-1))
    o=mesh('nt',v,f,m,True);l=o.data.uv_layers.new(name='UVMap')
    for p in o.data.polygons:
        for k in p.loop_indices:q=o.data.loops[k].vertex_index;l.data[k].uv=((q//2)/8,q%2)
    return o
def tile_(tm,ed,s=.15):
    o=box('tl',(s,.016,s),(0,0,0),ed,.003)
    for k in(-1,1):p=plane('tp',s*.96,s*.96,(0,k*.0088,0),tm,90);p.rotation_euler=(R(90),0,0 if k<0 else R(180));p.parent=o
    return o
def burst(Rr,c,t0,lab,inner,k,seed,fl,pw=1.):
    for o,cc in shards(Rr,lab,inner,k,seed):
        d=np.array(cc)/Rr;r=rs;v=d*np.array([2.3,1.5,1.4])*r.uniform(.6,1.25)*pw+np.array([0,-.35,1.3*r.uniform(.2,1.)*pw]);w=r.normal(size=3)*7;at=sim(np.array(c)+np.array(cc),v,w,t0,.022,fl,.05);key(o,at,lambda t:t>=t0)
def go2(fov,cam_):
    cam=camera(fov);S.render.use_motion_blur=True;S.render.motion_blur_shutter=.26
    cam.rotation_mode='QUATERNION'
    key(cam,lambda t:(cam_(t)[0],(Vector(cam_(t)[1])-Vector(cam_(t)[0])).to_track_quat('-Z','Y')))
    os.makedirs(OUT,exist_ok=True);H=S.render.resolution_y;vl=bpy.context.view_layer
    dm=bpy.data.materials.new('dm');dm.use_nodes=True;nt=dm.node_tree;cd=nt.nodes.new('ShaderNodeCameraData');em=nt.nodes.new('ShaderNodeEmission');mu=nt.nodes.new('ShaderNodeMath');mu.operation='MULTIPLY';mu.inputs[1].default_value=1/12;nt.links.new(cd.outputs['View Z Depth'],mu.inputs[0]);nt.links.new(mu.outputs[0],em.inputs[0]);nt.links.new(em.outputs[0],[q for q in nt.nodes if q.type=='OUTPUT_MATERIAL'][0].inputs[0]);bg=S.world.node_tree.nodes['Background']
    lk=bg.inputs[0].links[0].from_socket if bg.inputs[0].links else None;c0=tuple(bg.inputs[0].default_value);st=bg.inputs[1].default_value;V=S.view_settings;IS=S.render.image_settings
    for f in FRS:
        T=time.time();S.frame_set(f);P=cam.calc_matrix_camera(bpy.context.evaluated_depsgraph_get(),x=W,y=H)@cam.matrix_world.inverted();p=f'{OUT}/{M}_{f:04d}';J_.dump([list(r) for r in P],open(p+'.json','w'))
        IS.file_format='JPEG';IS.quality=96;S.render.filepath=os.path.abspath(p+'.jpg');bpy.ops.render.render(write_still=True)
        # depth, one sample, for the 2D characters to stand behind things
        vl.material_override=dm;C.use_denoising=False;C.samples=1;V.view_transform='Raw';V.look='None';S.render.use_motion_blur=False;S.render.resolution_percentage=50
        if lk:S.world.node_tree.links.remove(bg.inputs[0].links[0])
        bg.inputs[0].default_value=(1,1,1,1);bg.inputs[1].default_value=1;IS.file_format='PNG';IS.color_mode='BW';IS.color_depth='16';S.render.filepath=os.path.abspath(p+'_z.png');bpy.ops.render.render(write_still=True)
        vl.material_override=None;C.use_denoising=True;C.samples=SPP;V.view_transform='AgX';V.look='AgX - Medium High Contrast';S.render.use_motion_blur=True;S.render.resolution_percentage=100;IS.color_depth='8';IS.color_mode='RGB';bg.inputs[0].default_value=c0;bg.inputs[1].default_value=st
        if lk:S.world.node_tree.links.new(lk,bg.inputs[0])
        print('FR',M,f,round(time.time()-T),flush=True)
def upq():return Quaternion()
inner=claym('inn',None,(.42,.15,.06),(.62,.27,.12));LM=claym('lm_',os.path.abspath('tx/pot_mts.png'));LG_=claym('lg_',os.path.abspath('tx/pot_gds.png'))
ntm=tex('ntm','tx/note.png',.7);zrm=tex('zrm','tx/zero.png',.7);tg=tex('tgm','tx/tile_g.png',.6);tm_=tex('tmm','tx/tile_m.png',.6);ed=mat('edg',(.80,.74,.60),.6)[0];gold=mat('gold',(.95,.60,.12),.18,1)[0]
def garl(x0,x1,y,z,sag,n):
    for k in range(n):u=k/(n-1);ball(.026,(x0+(x1-x0)*u,y,z-sag*sin(u*pi)),mg if k%2 else mg2)
def cutp(rope_x,y,zb,zt,tc,L):   # rope: whole before the cut, a short swinging stub after
    o=cyl(.011,L,(0,0,-L/2),mat('rp',(.42,.28,.12),.9)[0],10);bpy.ops.object.select_all(action='DESELECT');o.select_set(True);bpy.context.view_layer.objects.active=o;bpy.ops.object.transform_apply(location=True);return o
if M=='H':   # hook: two hanging gullak in the yard of a post office; one gives money, one gives nothing
    ta,tb=TL['mts'],TL['gds'];skyw([(0,(.98,.88,.72)),(.2,(.55,.74,.94)),(.8,(.12,.34,.76))],.85);sun((.50,.66,-.72),5.2,(1,.88,.68));ground((.26,.15,.085),(.50,.33,.21),(.5,.98))
    y=3.1;mr=plaster('mar',(.30,.03,.02),(.46,.07,.045),.6);wt=plaster('trm',(.74,.70,.60),(.92,.88,.80));warm=plaster('inw',(.60,.42,.20),(.84,.64,.36))
    def wl(x0,x1,z0,z1,m):box('w',(x1-x0,.3,z1-z0),((x0+x1)/2,y,(z0+z1)/2),m,0)
    for x0,x1,z0,z1 in((-5,-1.35,0,3.7),(-.55,.55,0,3.7),(1.35,5,0,3.7),(-1.35,-.55,2.25,3.7),(.55,1.35,2.25,3.7),(-1.35,-.55,0,1.0),(.55,1.35,0,1.0)):wl(x0,x1,z0,z1,cr)
    box('ds',(10,.04,.85),(0,y-.17,.43),mr,.004);box('dl',(10,.05,.05),(0,y-.18,.88),wt,.004);box('in',(4,.1,3),(0,5.2,1.5),warm,0);light('POINT',(0,4.2,2.3),90,(1,.76,.45),.3)
    for s in(-1,1):
        X=s*.95
        for sx,sz,dx,dz in((.92,.08,0,2.27),(.92,.08,0,1.0),(.08,1.3,-.42,1.63),(.08,1.3,.42,1.63)):box('wf',(sx,.36,sz),(X+dx,y-.02,dz),wd,.012)
        for k in range(6):cyl(.010,1.22,(X-.33+k*.132,y-.05,1.63),iron,10)
        cyl(.085,3.0,(s*1.62,1.95,1.5),cr,32);box('pb',(.27,.27,.40),(s*1.62,1.95,.20),mr,.02);garl(-1.62 if s<0 else 0,0 if s<0 else 1.62,1.90,2.93,.20,30)
    box('sg',(1.75,.06,.44),(0,y-.20,2.72),iron,.01);plane('sf',1.68,.41,(0,y-.236,2.72),tex('sdm','tx/s_dak.png',.4,.05),90)
    box('ch',(5.2,1.5,.12),(0,2.35,3.10),cr,.02);box('ce',(5.3,.12,.20),(0,1.62,3.06),mr,.02);tree(-3.3,6.8,4.4,2.2,2600,.17);tree(3.4,7.4,4.6,2.4,2600,.18);palm(2.4,8,6.2)
    ty=.20;tz=.74;tw=1.02
    box('tt',(2*tw,.72,.06),(0,ty,tz-.03),wdh,.012);box('tf',(2*tw-.06,.03,.16),(0,ty-.34,tz-.14),wd,.006);[box('tl_',(.07,.07,.70),(sx*(tw-.08),ty+sy*.28,.35),wd,.008) for sx in(-1,1) for sy in(-1,1)]
    garl(-tw+.04,0,ty-.37,tz-.08,.13,26);garl(0,tw-.04,ty-.37,tz-.08,.13,26)
    bmb=mat('bmb',(.46,.30,.10),.45)[0];tube((-2.4,ty,2.86),(2.4,ty,2.86),.035,bmb);[torus(.036,.008,(k*.4,ty,2.86),mat('bn',(.24,.14,.04),.6)[0],(0,R(90),0)) for k in range(-5,6)]
    fl=lambda x,yy:tz if abs(x)<tw and abs(yy-ty)<.36 else 0
    Rr=.305;z0=2.04;zl=tz+.86*Rr
    for s,lm_,t0 in((-1,LM,ta),(1,LG_,tb)):
        X=s*.47;fall=math.sqrt(2*(z0-zl)/9.8);tc=t0-fall;sw=lambda t,s=s:.045*sin(t*4.2+s)*(1+.8*max(0,1-abs(t-ta-.15)/.5)) 
        p=pot(Rr,lm_,'pt%d'%s)
        def pp(t,X=X,tc=tc,sw=sw):
            tt=min(t,tc);an=sw(tt);L=2.86-z0;x=X+L*sin(an);z=2.86-L*cos(an);d=max(0,t-tc);return (x*(1-min(1,d*2))+X*min(1,d*2),ty,z-4.9*d*d),Quaternion((0,1,0),-an*(1-min(1,d*3)))
        key(p,pp,lambda t,t0=t0:t<t0)
        L=2.86-z0-1.0*Rr;ro=cutp(X,ty,0,0,tc,L);key(ro,lambda t,X=X,sw=sw,tc=tc:((X,ty,2.86),Quaternion((0,1,0),-(sw(t) if t<tc else .5*math.exp(-(t-tc)*1.6)*sin((t-tc)*9)))),lambda t,tc=tc:t<tc)
        r2=cutp(X,ty,0,0,tc,L*.55);key(r2,lambda t,X=X,tc=tc:((X,ty,2.86),Quaternion((0,1,0),.5*math.exp(-max(0,t-tc)*1.6)*sin((t-tc)*9))),lambda t,tc=tc:t>=tc)
        burst(Rr,(X,ty,zl),t0,lm_,inner,38,5+s,fl,1.0)
        if s<0:
            for i in range(210):
                v=(rs.normal(.08,.80),rs.normal(-.10,.45),rs.uniform(1.6,8.2));at=sim((X+rs.normal(0,.10),ty+rs.normal(0,.07),zl+rs.uniform(-.1,.15)),v,rs.normal(size=3)*5,t0,.012+.002*(i%9),fl,.42,2.2,i,.05);key(note(ntm,.25,rs.uniform(.01,.045)),at,lambda t,t0=t0:t>=t0)
            for i in range(120):   # money keeps raining on this side while the other pot still hangs
                tr=.35+i*.030;at=sim((rs.uniform(-1.05,.10),rs.uniform(-.55,.75),rs.uniform(3.2,3.5)),(rs.normal(0,.3),0,-1.2),rs.normal(size=3)*4,tr,.03+.002*(i%9),fl,.9,3.0,i,.05);key(note(ntm,.25,rs.uniform(.01,.045)),at,lambda t,tr=tr:t>=tr)
            for i in range(70):
                v=(rs.normal(0,.9),rs.normal(-.2,.5),rs.uniform(.8,4.2));at=sim((X+rs.normal(0,.10),ty+rs.normal(0,.08),zl+rs.uniform(-.1,.1)),v,rs.normal(size=3)*14,t0,.006+.004*(i%4),fl,.02,0,i,.42);key(cyl(.034,.008,(0,0,0),gold,24),at,lambda t,t0=t0:t>=t0)
        else:
            o=note(zrm,.30,.02)
            def zr(t,t0=t0,X=X):
                q=max(0,t-t0);u=1-math.exp(-q*3.2);return (X+.10*sin(q*3)*math.exp(-q),ty-.12,zl+.05+.36*u-.10*max(0,q-.7)*0),Quaternion((1,0,0),R(90-10*sin(q*2.6)))@Quaternion((0,1,0),.16*sin(q*3.4)*math.exp(-q*.6))
            key(o,zr,lambda t,t0=t0:t>=t0)
    light('AREA',(2.0,-2.8,3.0),85,(1,.88,.68),1.4,(0,.3,1.2));light('AREA',(-2.4,-2.2,2.2),30,(.66,.80,1),1.4,(0,.3,1.2))
    go2(54,lambda t:((-.05+.03*t/ (N/fps),-2.95+.12*t/(N/fps),1.56),(0,.6,1.53)))

def room(wall1,wall2,das,sk,y=2.3):
    w_=plaster('wal',wall1,wall2);box('bw',(9,.2,5.6),(0,y+.1,2.8),w_,0);box('bd',(9,.04,.75),(0,y-.02,.375),das,.004);box('bl',(9,.05,.05),(0,y-.03,.77),wd,.004);return w_
def slot(o,Rr):pass
def drop_in(tm,x,y,ztop,ts,s=.13,h=1.5):
    for i,t0 in enumerate(ts):
        o=tile_(tm,ed,s);dx=rs.normal(0,.05);a0=rs.uniform(-.5,.5);T=.42
        def fn(t,t0=t0,dx=dx,a0=a0):
            u=max(0,min(1,(t-t0)/T));return (x+dx*(1-u),y,ztop+h*(1-u*u)),Quaternion((0,1,0),a0*(1-u))
        key(o,fn,lambda t,t0=t0:t0<=t<t0+T+.02)
if M in('G','J'):   # his own room: the gullak that leaked, then the gullak that holds
    day=M=='J';y=2.3
    world((1,.80,.55) if day else (.40,.52,.80),.45 if day else .32);m_=plaster('ground',(.30,.13,.06),(.46,.22,.11),.6);plane('g',12,12,(0,0,0),m_,0)
    room((.62,.38,.10),(.86,.60,.22),plaster('ds',(.10,.20,.16),(.16,.32,.25),.6),0,y)
    # window with morning or night outside
    wx=-.72;box('wo',(.62,.06,.82),(wx,y-.02,1.92),mat('sky_',(1,.72,.36) if day else (.05,.09,.26),em=1.5 if day else 1.2)[0],0)
    for sx,sz,dx,dz in((.72,.07,0,.43),(.72,.07,0,-.43),(.07,.86,-.33,0),(.07,.86,.33,0)):box('wf',(sx,.12,sz),(wx+dx,y-.05,1.92+dz),wd,.01)
    for k in range(5):cyl(.010,.80,(wx-.22+k*.11,y-.07,1.92),iron,10)
    if not day:
      box('sh',(.95,.26,.04),(.80,y-.16,1.98),wdh,.006)
    if not day:
     for i,(r_,h_) in enumerate(((.075,.20),(.09,.15),(.07,.24),(.085,.12))):cyl(r_,h_,(.46+i*.22,y-.17,2.0+h_/2),steel if i%2 else brass,40);torus(r_,.006,(.46+i*.22,y-.17,2.0+h_),steel if i%2 else brass,(0,0,0))
    garl(-1.3,0,y-.10,2.92,.16,28);garl(0,1.3,y-.10,2.92,.16,28)
    Rr=.40;tz=.72;py=.45;zc=tz+.86*Rr;pv=(0,py,zc)
    cyl(.40,.05,(0,py,tz-.025),wdh,48);[tube((.27*cos(q),py+.27*sin(q),tz-.05),(.36*cos(q),py+.36*sin(q),0),.028,wd) for q in(.8,2.3,3.9,5.5)]
    p=pot(Rr,LG_,'pt');wb=TL.get('hits',[])
    key(p,lambda t:(pv,Quaternion((0,1,0),sum(.05*math.exp(-(t-h)*7)*sin((t-h)*30) for h in wb if t>=h))))
    top=zc+1.10*Rr
    if M=='G':
        ts=TL['seal'];h_=Vector((.50*Rr,-.70*Rr,-.50*Rr));nr=h_.normalized();qh=nr.to_track_quat('Z','Y');hw=Vector(pv)+h_*1.03
        hm=mat('hole',(.008,.004,.002),1)[0];o=mesh('hl',[(.10*(1+.35*rs.uniform(-1,1))*cos(q/11*2*pi),.10*(1+.35*rs.uniform(-1,1))*sin(q/11*2*pi),0) for q in range(11)],[tuple(range(11))],hm);o.location=hw+nr*.018;o.rotation_mode='QUATERNION';o.rotation_quaternion=qh
        for k in range(7):q=k/7*2*pi;c_=mesh('ck',[(.08*cos(q),.08*sin(q),0),(.08*cos(q+.12),.08*sin(q+.12),0),(rs.uniform(.15,.22)*cos(q+.1),rs.uniform(.15,.2)*sin(q+.1),-.012)],[(0,1,2)],hm);c_.location=hw+nr*.026;c_.rotation_mode='QUATERNION';c_.rotation_quaternion=qh
        n=26
        for i in range(n):
            t0=-.7+i*(ts+.55)/n;o=tile_(tg,ed,.15);vx,vy,vz=rs.uniform(.5,1.2),rs.uniform(-.9,-.45),rs.uniform(.2,.9);p0=np.array(hw+nr*.04);ax=Vector(rs.normal(size=3)).normalized();sp=rs.uniform(4,8);th=(vz+math.sqrt(vz*vz+2*9.8*(p0[2]-.03)))/9.8
            def fn(t,t0=t0,vx=vx,vy=vy,vz=vz,p0=p0,ax=ax,sp=sp,th=th,i=i):
                q=max(0,t-t0)
                if q<th:return (p0[0]+vx*q,p0[1]+vy*q,p0[2]+vz*q-4.9*q*q),Quaternion(ax,sp*q)
                r_=q-th;return (p0[0]+vx*th+1.3*r_+1.6*r_*r_,p0[1]+vy*th-.12*r_,.05+.16*abs(sin(r_*7+i))*min(1,r_*3)),Quaternion((0,1,0),4*r_)@Quaternion(ax,sp*th)
            key(o,fn,lambda t,t0=t0:t>=t0)
        # brass plate slaps over the hole
        pl=cyl(.155,.014,(0,0,0),brass,48);rv=[ball(.012,(.125*cos(k/8*2*pi),.125*sin(k/8*2*pi),.009),gold) for k in range(8)]
        for b_ in rv:b_.parent=pl
        def pf(t):
            u=max(0,min(1,(t-ts+.24)/.24));u=u*u;d=(1-u);return tuple(hw+nr*(.045+1.3*d)+Vector((.2*d,0,-.1*d))),qh@Quaternion((0,0,1),3*d)
        key(pl,pf,lambda t:t>ts-.24);drop_in(tg,0,py,top,TL['in'],.15)
    else:
        cx,cz=.62,2.12;tm=TL['flip'];pl0=plane('c1',.60,.70,(cx,y-.10,cz),tex('d1m','tx/d1.png',.6),90);box('cb',(.66,.03,.78),(cx,y-.07,cz),wd,.01)
        o=plane('c31',.60,.70,(0,0,-.35),tex('d31m','tx/d31.png',.6),90);bpy.ops.object.select_all(action='DESELECT');o.select_set(True);bpy.context.view_layer.objects.active=o;bpy.ops.object.transform_apply(location=True,rotation=True,scale=True);o.data.materials[0].use_backface_culling=False
        def cf(t):
            u=max(0,(t-tm)/.30);v=max(0,t-tm-.22);return (cx+.9*v,y-.115-.5*v,cz+.35+1.2*v-4.9*v*v),Quaternion((0,0,1),1.5*v)@Quaternion((1,0,0),-min(1,u)**2*2.2-v*3)
        key(o,cf)
        drop_in(tg,0,py,top,TL['in'],.17,1.2)
        rg=[mat('rg%d'%k,c,.8)[0] for k,c in enumerate(((.8,.05,.10),(.95,.60,.05),(.95,.92,.85),(.05,.35,.55)))]
        for r_ in range(1,5):
            for k in range(8*r_):q=k/(8*r_)*2*pi;ball(.030,(.12*r_*cos(q)*1.6,-.55+.12*r_*sin(q),.012),rg[r_%4],(1.2,1.2,.3))
    light('AREA',(-2.2,-1.6,2.8),95 if day else 34,(1,.80,.50) if day else (.55,.70,1),1.2,(0,.6,1.1));light('AREA',(2.2,-2.2,2.4),45 if day else 62,(1,.86,.66),1.2,(0,.5,1.1));light('POINT',(0,.9,2.75),16 if day else 34,(1,.72,.40),.08)
    go2(54,lambda t:((.10-.14*t/(N/fps),-2.95+.16*t/(N/fps),1.52),(0,.6,1.50)))
if M=='R':   # farewell hall: the big gullak of an MTS colleague
    y=2.6;world((.9,.86,.8),.5);m_=plaster('ground',(.34,.26,.20),(.48,.38,.30),.35);plane('g',14,14,(0,0,0),m_,0)
    room((.30,.46,.46),(.52,.68,.66),plaster('ds',(.30,.03,.02),(.46,.07,.045),.6),0,y);box('sg',(2.06,.05,.52),(0,y-.06,2.66),iron,.01);plane('sf',2.0,.488,(0,y-.09,2.66),tex('srm','tx/s_ret.png',.4,.05),90)
    bc=[mat('bl%d'%k,c,.16)[0] for k,c in enumerate(((.75,.03,.04),(.95,.55,.03),(.04,.35,.18),(.93,.90,.84)))]
    for s in(-1,1):
        for k in range(15):b=ball(.115,(s*(1.20+rs.normal(0,.10)),y-.25+rs.normal(0,.08),1.55+k*.10+rs.normal(0,.03)),bc[k%4],(1,1,1.18))
    for k in range(25):x=-1.5+k*.125;mesh('bt',[(x,y-.12,3.02-.10*abs(sin(k*.5))),(x+.11,y-.12,3.02-.10*abs(sin(k*.5))),(x+.055,y-.12,2.87-.10*abs(sin(k*.5)))],[(0,1,2)],bc[k%4])
    Rr=.50;tz=.60;py=.55;zc=tz+.86*Rr;pv=(0,py,zc);cl=mat('clth',(.50,.03,.03),.7)[0];cyl(.62,.60,(0,py,.30),cl,64,r2=.60);torus(.61,.014,(0,py,.58),gold,(0,0,0));[ball(.024,(.63*cos(k/60*2*pi),py+.63*sin(k/60*2*pi),.50-.05*abs(sin(k/60*2*pi*6))),mg if k%2 else mg2) for k in range(60)]
    p=pot(Rr,LM,'pt');tp=TL['pay'];key(p,lambda t:(pv,Quaternion((0,1,0),.020*sin(t*46)*(tp-.45<t<tp+.9)+.012*sin(t*30)*(t<tp-.45))))
    top=zc+1.08*Rr;drop_in(tm_,0,py,top,TL['in'],.16,1.4)
    lid=cyl(.16,.05,(0,0,0),inner,40,r2=.05);at=sim((0,py,top+.02),(.9,-.3,5.2),(3,8,2),tp,.03,lambda x,yy:0,.02);key(lid,at,lambda t:t>=tp)
    fl=lambda x,yy:.60 if (x*x+(yy-py)**2)<.36 else 0
    for i in range(330):
        t0=tp+(i/330)**1.25*TL['long'];v=(rs.normal(0,.95),rs.normal(-.15,.55),rs.uniform(3.8,8.6));key(note(ntm,.25,rs.uniform(.01,.045)),sim((rs.normal(0,.04),py+rs.normal(0,.04),top),v,rs.normal(size=3)*6,t0,.012+.002*(i%9),fl,.40,2.2,i,.05),lambda t,t0=t0:t>=t0)
    for i in range(110):
        t0=tp+rs.uniform(0,TL['long']);key(cyl(.034,.008,(0,0,0),gold,24),sim((0,py,top),(rs.normal(0,1.),rs.normal(-.2,.6),rs.uniform(2.5,5.6)),rs.normal(size=3)*14,t0,.006+.004*(i%4),fl,.02,0,i,.42),lambda t,t0=t0:t>=t0)
    light('AREA',(-2.0,-2.4,3.0),105,(1,.88,.70),1.3,(0,.5,1.2));light('AREA',(2.4,-1.8,2.6),55,(.80,.88,1),1.3,(0,.5,1.2));light('POINT',(0,1.6,2.9),30,(1,.80,.52),.2)
    go2(54,lambda t:((-.12+.14*t/(N/fps),-3.05+.12*t/(N/fps),1.56),(0,.6,1.52)))
if M=='Y':   # office wall: one year's leave, tile by tile
    y=2.0;world((.85,.88,.95),.45);m_=plaster('ground',(.26,.17,.12),(.42,.29,.21),.4);plane('g',14,14,(0,0,0),m_,0)
    room((.60,.46,.30),(.88,.76,.56),plaster('ds',(.08,.16,.24),(.13,.25,.36),.6),0,y)
    for s,tm,nm,rw in((-1,tm_,'b_mts',6),(1,tg,'b_gds',6)):
        X=s*.50;box('bd',(.95,.05,1.36),(X,y-.03,2.10),wdh,.012);box('bi',(.89,.03,1.06),(X,y-.055,1.98),mat('fl%d'%s,(.05,.12,.09),.9)[0],.004);plane('bh',.88,.183,(X,y-.07,2.645),tex('bh%d'%s,f'tx/{nm}.png',.4,.05),90)
        k0=TL['mts' if s<0 else 'gds'];cnt=30 if s<0 else 20
        for i in range(cnt):
            c_,r_=i%5,i//5;gx,gz=X+(c_-2)*.170,1.545+r_*.170+(.0);t0=k0+i*(.95 if s<0 else .75)/cnt;o=tile_(tm,ed,.155)
            def fn(t,t0=t0,gx=gx,gz=gz,s=s):
                u=max(0,min(1,(t-t0)/.24));e=1-(1-u)**2;q=max(0,t-t0-.24);return (gx+(-s*.55)*(1-e),y-.085-1.5*(1-e)-.05*math.exp(-q*14)*abs(sin(q*30))*(u>=1),gz-.7*(1-e)+.35*sin(e*pi)*(1-e)),Quaternion((0,1,0),3.2*(1-e)*s)
            key(o,fn,lambda t,t0=t0:t>=t0)
    lamp(-.50,1.35,2.92);lamp(.50,1.35,2.92);box('tb',(2.3,.5,.06),(0,.0,.60),wdh,.012);[box('tl',(.07,.4,.57),(k,.0,.285),wd,.008) for k in(-1.0,1.0)]
    for i in range(6):box('fi',(.30,.36,.035),(-.62+.01*rs.normal(),.0,.65+i*.038),(kraft,paper)[i%2],.004)
    cyl(.05,.12,(.60,-.05,.69),brass,40,r2=.04);[tube((.60,-.05,.72),(.60+.03*k,-.05,.92),.006,(red,iron,mat('pnb',(.05,.15,.5),.3)[0])[k%3]) for k in(-1,0,1)]
    light('AREA',(-2.0,-2.4,3.0),90,(1,.88,.70),1.3,(0,1,1.4));light('AREA',(2.2,-2.2,2.6),50,(.75,.85,1),1.3,(0,1,1.4))
    go2(54,lambda t:((.08-.12*min(1,t/(N/fps)),-2.42+.12*min(1,t/(N/fps)),1.66),(0,.6,1.66)))
