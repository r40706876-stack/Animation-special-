import re,sys,math,random,json,os
if len(sys.argv)>1 and sys.argv[1]=='safe':exec(open('safe.py').read());sys.exit()
SHOT=sys.argv[1];_a=sys.argv[:];SRC=open('set3d.py').read()
head=SRC[:SRC.index("INFO={}; anim=None")];tail=SRC[SRC.index("R=S.render; R.engine"):SRC.index("import time\nfor f in range")]
exec(head)
depth_out=lambda*a:None
INFO={};anim=None;expo=0
def block(n):
    i=SRC.index(f"if SET=='{n}':");m=re.search(r"\n(?=\S)",SRC[i:]);return SRC[i:i+m.start()]
i_=SRC.index('def batti(');exec(SRC[i_:SRC.index("if SET=='fon3'")])
def use(n):
    g=globals();g['SET']=n;exec(block(n),g)
w2=lambda v:w2c(S,co,Vector(v))
def foot(x,y,h=2.9,z=0):
    a=w2((x,y,z));b=w2((x,y,z+h));return [round(a.x,5),round(1-a.y,5),round((b.y-a.y),5)]
def q2(v):p=w2(v);return [round(p.x,5),round(1-p.y,5)]
def smo(x):x=max(0,min(1,x));return x*x*(3-2*x)
def hh(f,k=1,s=0):   # haath me camera
    t=f/30+s;return Vector((.030*math.sin(t*2.1)+.014*math.sin(t*5.3+1),0,.022*math.sin(t*2.7+2)+.010*math.sin(t*6.1)))*k
# ── kirdaar seen ke andar ──
KD=[];TX={}
def lmat(n,alpha=1,em=.10,nrm=1,rough=.55):
    m=bpy.data.materials.new(n);m.use_nodes=True;Nn,Ll=m.node_tree.nodes,m.node_tree.links;b=Nn['Principled BSDF'];i=Nn.new('ShaderNodeTexImage');Ll.new(i.outputs['Color'],b.inputs['Base Color']);b.inputs['Roughness'].default_value=rough
    if alpha:Ll.new(i.outputs['Alpha'],b.inputs['Alpha'])
    if em:Ll.new(i.outputs['Color'],b.inputs['Emission Color']);b.inputs['Emission Strength'].default_value=em
    j=None
    if nrm:j=Nn.new('ShaderNodeTexImage');nm=Nn.new('ShaderNodeNormalMap');nm.inputs['Strength'].default_value=1.0;Ll.new(j.outputs['Color'],nm.inputs['Color']);Ll.new(nm.outputs['Normal'],b.inputs['Normal'])
    return m,i,j
def setimg(node,path,data=False):
    old=node.image;im=bpy.data.images.load(os.path.abspath(path));node.image=im
    if data:im.colorspace_settings.name='Non-Color'
    if old:bpy.data.images.remove(old)
def uvplane(w,h,m,loc=(0,0,0)):   # origin neeche beech me, -y ki taraf muh
    me=mesh([(-w/2,0,0),(w/2,0,0),(w/2,0,h),(-w/2,0,h)],[(0,1,2,3)]);uv=me.uv_layers.new()
    for k,c in enumerate([(0,0),(1,0),(1,1),(0,1)]):uv.data[k].uv=c
    return obj(me,m,loc)
def kird(who,x,y,h,key=70,rim=45,kc='#FFD2A0',rc='#7FA8FF'):
    u=h/440;m,i,j=lmat('kd'+who,em=.07);o=uvplane(460*u,540*u,m,(x,y,.004));KD.append((who,i,j,o));k=h/2.5
    area((x-1.5*k,y-3.0*k,2.6*k),(x,y,h*.6),.9*k,key*.62*k*k,kc)
    for sx in(-1,1):area((x+sx*1.9*k,y-.45*k,h*.95),(x,y,h*.62),.35*k,rim*k*k,rc)
def kd_anim(f):
    for who,i,j,o in KD:setimg(i,f'sp/{SHOT}_{who}_{f:04d}.webp');setimg(j,f'sp/{SHOT}_{who}_{f:04d}_n.webp',True)
def dim(k):
    for o in list(S.objects):
        if o.type=='LIGHT' and o.data.type=='AREA':o.data.energy*=k
# ── bijli ki ladiyan ──
BUL=[]
def ladi(p,q,n,sag,seed=0):
    cols=['#FFC65A','#FF5A4E','#5AD1FF','#8CFF8A'];P=[]
    for k in range(n+1):
        u=k/n;v=Vector(p).lerp(Vector(q),u);v.z-=sag*4*u*(1-u);P.append(v)
    wm=mat('taar','#15120F',.6)
    for a,b in zip(P,P[1:]):tube(a,b,.008,wm)
    for k,v in enumerate(P[1:-1]):
        c=(k+seed)%4;m=mat('bul%d'%c,cols[c],.4,emit=3);bpy.ops.mesh.primitive_uv_sphere_add(radius=.055,segments=12,ring_count=8,location=(v.x,v.y,v.z-.07));bpy.context.object.data.materials.append(m)
def bul_anim(f):
    for c in range(4):
        m=_m.get('bul%d'%c)
        if m:m.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=1.6+3.2*(.5+.5*math.sin(f*.22+c*1.57))
# ── 3D pataakhe ──
BR=[]
PC=['#FFC23A','#FF4A4A','#49C8FF','#B26BFF','#5BFF86','#FF8A2A']
def patakha(t0,x,z,R,c,y=20,li=1):
    m=bpy.data.materials.new('pk%d'%len(BR));m.use_nodes=True;b=m.node_tree.nodes['Principled BSDF'];b.inputs['Base Color'].default_value=(0,0,0,1);b.inputs['Emission Color'].default_value=hx(PC[c]);n=110;rg=np.random.default_rng(len(BR)+3)
    d=rg.normal(size=(n,3));d/=np.linalg.norm(d,axis=1)[:,None];sp=rg.uniform(.82,1.05,n)
    o=obj(mesh([(0,0,0)]*(n*4+4),[(4*i,4*i+1,4*i+2,4*i+3) for i in range(n+1)]),m);o.visible_shadow=False
    l=bpy.data.lights.new('pl','POINT');l.color=hx(PC[c])[:3];l.shadow_soft_size=.6;lo=bpy.data.objects.new('pl',l);C.objects.link(lo);lo.location=(x*.55,-2.2,6.2)
    BR.append((t0,x,y,z,R,c,m,o,d,sp,l,li))
def pk_anim(f):
    t=f/30;fl=np.zeros(3)
    for t0,x,y,z,R_,c,m,o,d,sp,l,li in BR:
        u=(t-t0);V=np.zeros((len(d)*4+4,3));V[:]=(x,y,-50);e=0
        if -.55<u<0:   # upar jaati lakeer
            v=1+u/.55;zz=z-9*(1-v)**1.4;V[-4:]=[(x-.05,y,zz-1.1),(x+.05,y,zz-1.1),(x+.07,y,zz),(x-.07,y,zz)];e=5
        elif 0<=u<1.9:
            r=R_*(1-math.exp(-3.2*u));r2=R_*(1-math.exp(-3.2*max(0,u-.10-.12*u)));g=.55*u*u*R_*.35;P=np.array((x,y,z))+d*(r*sp)[:,None]-np.array((0,0,g));Q=np.array((x,y,z))+d*(r2*sp)[:,None]-np.array((0,0,g*.8))
            ax=P-Q;n_=np.stack([ax[:,2],0*ax[:,0],-ax[:,0]],1);n_/=np.linalg.norm(n_,axis=1)[:,None]+1e-6;wd=.055*(1-.45*u/1.9);W_=np.stack([Q-n_*wd*.25,Q+n_*wd*.25,P+n_*wd,P-n_*wd],1).reshape(-1,3);V[:-4]=W_;e=6.5*max(0,1-u/1.9)**1.1
            k=math.exp(-u*3.4)*min(1,u*25+.3);l.energy=850*k*li;fl+=np.array(hx(PC[c])[:3])*k*li
        if not(0<=u<1.9):l.energy=0
        m.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=e;o.data.vertices.foreach_set('co',V.reshape(-1));o.data.update();o.hide_render=(e<=0)
    return [round(float(min(1.5,v)),3) for v in fl]
# ── udte note ──
NT=[]
def note_mesh():
    v=[];f=[]
    for i in range(7):
        x=-.21+.07*i;b=.035*math.sin(i/6*math.pi*1.6)
        v+=[(x,-.0925,b),(x,.0925,b*.6)]
    for i in range(6):f.append((2*i,2*i+2,2*i+3,2*i+1))
    me=mesh(v,f);uv=me.uv_layers.new()
    for p in me.polygons:
        for li in p.loop_indices:
            q=me.loops[li].vertex_index;uv.data[li].uv=((q//2)/6,q%2)
    return me
def notes(n,src,dst,per=1.5,spread=1.2,seed=1,sc=1.5):
    r=random.Random(seed)
    for k in range(n):
        o=obj(note_mesh(),imgmat('note',.6),smooth=True);o.scale=(sc,)*3;NT.append((o,k/n+r.uniform(0,.03),Vector(src),Vector(dst),per,Vector((r.uniform(-1,1),r.uniform(-.6,.4),r.uniform(-.5,1)))*spread,[r.uniform(2,6)*r.choice((-1,1)) for _ in range(3)],r.uniform(.3,.9)))
def nt_anim(f,on=0,pre=2):
    t=f/30+pre
    for o,ph,s,d,per,j,w,ra in NT:
        u=(t/per+ph)%1;a=u*7+ph*20;p=s.lerp(d,u**1.25)+j*math.sin(u*math.pi)+Vector((math.cos(a),.5*math.sin(a),0))*ra*u;p.z+=.5*math.sin(u*math.pi)
        o.location=p;o.rotation_euler=(w[0]*t,w[1]*t,w[2]*t);o.hide_render=(f/30<on);o.scale=(1.5*min(1,u*9),)*3
def rangoli(x,y,r):
    for i,(R_,n,c) in enumerate(((r,28,'#FF6FA0'),(r*.78,22,'#FFD34A'),(r*.56,16,'#5AD1C8'),(r*.34,10,'#FFFFFF'),(r*.15,5,'#FF8A2A'))):
        for k in range(n):
            a=k/n*2*math.pi+i*.2;cyl((x+R_*math.cos(a),y+R_*math.sin(a),.008),r*.062,.012,mat('rg%d'%i,c,.9),12)
def diya(x,y,z=0,s=1):
    lathe((x,y,z),[(.02*s,0),(.07*s,.02*s),(.10*s,.055*s),(.085*s,.05*s),(.02*s,.03*s)],mat('diya','#A6532B',.7),20);lathe((x,y,z+.05*s),[(.004,0),(.022*s,.035*s),(.002,.12*s)],mat('lau','#FF9A2E',.5,emit=7))
def yard(red=0):
    global expo
    use('aangan');expo=.42
    ladi((-4.4,1.9,4.05),(0,1.5,4.0),13,.42,0);ladi((0,1.5,4.0),(4.4,1.9,4.05),13,.42,2);ladi((-3.8,-1.4,5.0),(3.9,1.3,4.7),20,.55,1)
    for k in range(17):
        x=-1.55+k*.075*1.0;bpy.ops.mesh.primitive_uv_sphere_add(radius=.055,segments=10,ring_count=7,location=(-1.52+k*.0725,2.30,2.42-.10*abs(math.sin(k*.55))));bpy.context.object.data.materials.append(mat('genda%d'%(k%2),['#FF8A12','#FFC21A'][k%2],.8))
    rangoli(.55,-.55,.85)
    for k in range(9):diya(-3.4+k*.85,2.05,0,1.2)
    for a in range(6):diya(.55+1.1*math.cos(a*1.047),-.55+1.1*math.sin(a*1.047),0,1)
def cta(p,t,lens=42,fst=.42,fd=None):
    look(Vector(p),Vector(t),lens,fst)
    if KD and not fd:fd=(KD[0][3].location-Vector(p)).length
    if fd:cam.dof.focus_distance=fd
    bpy.context.view_layer.update()

if SHOT=='h1':      # amma: 70
    yard();dim(.45);kird('A',-.50,-1.9,2.80);[patakha(*q) for q in((-.35,2.9,10.2,3.0,1),(.35,-1.6,11.5,2.6,2),(1.05,3.4,11.0,2.8,0),(1.6,-2.6,9.8,2.4,4))];notes(34,(.05,-1.7,1.55),(3.6,-1.5,6.5),1.35,.9,3)
    def anim(f):
        u=f/70;fl=pk_anim(f);nt_anim(f);bul_anim(f);cta(Vector((.55-.5*u,-8.6+.9*smo(u),1.55))+hh(f,1.4),Vector((.18-.1*u,0,2.10))+hh(f,.8,5));INFO[f]=dict(fl=fl)
if SHOT=='h2':      # chacha: 56
    use('sadak');expo=.12;_o=anim;ladi((-4.2,1.5,5.6),(4.4,1.4,4.9),20,.5,1);[patakha(*q) for q in((-.2,-1.2,12.6,2.4,3),(.6,2.2,12.2,2.4,5),(1.2,-3,12.8,2.2,2))];notes(34,(.15,-1.9,1.5),(-3.4,-1.6,6.8),1.35,.9,8);S.world.node_tree.nodes['Background'].inputs['Color'].default_value=hx('#1C2A5E');dim(.5);kird('C',.60,-1.9,2.80,80,60,rc='#FF7A6A')
    def anim(f):
        _o(f+30);INFO.clear() if f==A else None;u=f/56;fl=pk_anim(f);nt_anim(f);bul_anim(f);cta(Vector((-.9+.7*u,-8.7+.8*smo(u),1.45))+hh(f,1.6,3),Vector((-.05,0,2.10))+hh(f,.8,9));INFO.pop(f+30,None);INFO[f]=dict(fl=[x+.5*(.5+.5*math.sin((f+30)*.84))*(i==0) for i,x in enumerate(fl)])
if SHOT=='h3':      # golu: 52
    use('andar');expo=.05
    for o in list(S.objects):
        if o.type=='LIGHT':
            if o.data.type=='SUN':o.data.color=hx('#8FB0FF')[:3];o.data.energy=2.2
            else:o.data.energy*=.30;o.data.color=hx('#B9CCFF')[:3]
    S.world.node_tree.nodes['Background'].inputs['Strength'].default_value=.10;kird('G',-.52,-.8,2.25,60,40);wl=area((0,-3.4,3.3),(-.4,0,1.2),1.6,70,'#FFD9A8');notes(30,(.1,-.7,1.35),(2.3,-.4,3.9),1.3,.55,12,1.1);ladi((-3.1,2.85,3.35),(3.1,2.85,3.35),18,.22,0);tb=_m['tube'].node_tree.nodes['Principled BSDF'].inputs['Emission Strength']
    fan=[o for o in S.objects if o.type=='MESH' and abs(o.location.z-3.32)<.002];ct=Vector((0,.8,0))
    fr=[(o,o.location.copy(),o.rotation_euler.copy()) for o in fan]
    def anim(f):
        u=f/52;nt_anim(f);bul_anim(f);k=1 if (f*7)%11>2 else .25;tb.default_value=5*k;wl.data.energy=70*(.75+.25*k)
        for o,l0,r0 in fr:a=f*.35;v=l0-ct;o.location=(ct.x+v.x*math.cos(a)-v.y*math.sin(a),ct.y+v.x*math.sin(a)+v.y*math.cos(a),l0.z);o.rotation_euler=(r0.x,r0.y,r0.z+a)
        cta(Vector((.55-.6*u,-5.7+.55*smo(u),1.35))+hh(f,1.0,1),Vector((.10,1.0,1.62))+hh(f,.5,7),32);INFO[f]=dict(fl=[.12*k,.14*k,.2*k])
if SHOT in('p1','p2','p3','p4','p5'):   # bada phone
    use('fon3');_o=anim;expo=.30;ladi((-4.4,4.4,4.6),(4.4,4.3,4.6),22,.5,0);ladi((-3.6,-1.2,5.6),(4.0,2.6,5.0),20,.55,2)
    NF=dict(p1=92,p2=120,p3=52,p4=106,p5=78)[SHOT];BL=[(.1,-3.0,11.5,2.6,0),(.9,2.4,12.2,2.8,2),(1.7,-1.4,12.4,2.5,1),(2.5,3.4,11.4,2.6,4),(3.2,-3.0,12.0,2.6,3)]
    if SHOT!='p4':[patakha(a_-(.5 if SHOT!='p1' else 0),*r) for a_,*r in BL]
    dust=[];kird('G' if SHOT in('p2','p3','p5') else 'B',-1.10,-1.2,2.2,75,60,rc=dict(p1='#B07AFF',p2='#6E9BFF',p3='#8FE0C0',p4='#FF5A4A',p5='#8FE0C0')[SHOT]);um,ui,_=lmat('ui',0,1.25,0,.25);uo=uvplane(PW-.24,PH-.30,um,(0,-.180,.15));uo.parent=P;um.node_tree.nodes['Principled BSDF'].inputs['Coat Weight'].default_value=0;um.node_tree.nodes['Principled BSDF'].inputs['Specular IOR Level'].default_value=0
    _b=um.node_tree.nodes['Principled BSDF'];um.node_tree.links.remove(_b.inputs['Base Color'].links[0]);_b.inputs['Base Color'].default_value=(.01,.01,.012,1)
    if SHOT=='p1':
        for k in range(46):a_=random.uniform(0,6.28);bpy.ops.mesh.primitive_ico_sphere_add(radius=random.uniform(.015,.05),subdivisions=1,location=(0,0,-9));o=bpy.context.object;o.data.materials.append(mat('dhool','#C9A878',.9));dust.append((o,a_,random.uniform(1.2,4.2),random.uniform(1.5,4.2)))
    COL=dict(p1='#8A2BFF',p2='#2F6BFF',p3='#3FBF8F',p4='#FF140A',p5='#3FBF8F')[SHOT]
    sbn=_m['parda'].node_tree.nodes['Principled BSDF']
    def anim(f):
        _o(100);t=f/30;u=f/NF;h=0;ry=0;rz=-.16;shk=0
        if SHOT=='p1':
            g=t/.40;h=5.2*(1-g*g) if g<1 else (.55*abs(math.sin((t-.40)*8.5))*math.exp(-(t-.40)*5.5));ry=.32*(1-g) if g<1 else .07*math.exp(-(t-.4)*4)*math.sin((t-.4)*19);shk=math.exp(-(t-.4)*7) if g>=1 else 0
            for o,a_,v,vz in dust:
                q=t-.40
                if q>=0:o.location=(.84+math.cos(a_)*(1.0+v*q),-.2+math.sin(a_)*(.3+v*.6*q),max(.02,vz*q-4.9*q*q))
        c=COL
        if SHOT=='p1' and t>2.0:c='#FF140A'
        sbn.inputs['Base Color'].default_value=hx('#000000');sbn.inputs['Emission Color'].default_value=hx(c);sbn.inputs['Emission Strength'].default_value=1.6;L1.color=hx(c)[:3];L1.energy=300*(1+(.7*math.sin(f*.5) if c=='#FF140A' else 0))
        P.location=(.84,0,h);fl=pk_anim(f);bul_anim(f)
        if SHOT=='p1':cp=Vector((-1.3+.5*smo(u),-9.0+.9*smo(u),.75+.55*smo(u)));tg=Vector((.02,0,2.25))
        if SHOT=='p2':cp=Vector((-2.6+2.4*smo(u),-9.0+.8*smo(u),1.0+.6*smo(u)));tg=Vector((-.02,0,2.15));rz=-.20
        if SHOT=='p3':cp=Vector((-.5+.2*u,-8.3+.9*smo(u),1.7));tg=Vector((-.02,0,2.15))
        if SHOT=='p4':cp=Vector((-.12,-9.7+.6*smo(u*2.4),1.6));tg=Vector((.06,0,2.15))
        if SHOT=='p5':cp=Vector((.9-1.1*smo(u),-8.9+.9*smo(u),1.55));tg=Vector((-.02,0,2.15))
        P.rotation_euler=(0,ry,rz);n=Vector((.10*shk*math.sin(f*2.9),0,.16*shk*math.cos(f*3.7)));cta(cp+hh(f,.8)+n,tg+hh(f,.5,4)+n)
        INFO.clear() if f==A else None;INFO.pop(100,None);setimg(ui,f'sp/{SHOT}_ui_{f:04d}.webp');INFO[f]=dict(fl=[a*.8+b*.25 for a,b in zip(fl,hx(c)[:3])])
if SHOT=='lif':     # lifafa: 78
    yard();S.world.node_tree.nodes['Background'].inputs['Strength'].default_value=.10
    for o in list(S.objects):
        if o.type=='LIGHT' and o.data.type=='AREA':o.data.energy*=.30
    [patakha(*q) for q in((-.4,-2.6,11.0,2.6,3),(.7,2.6,11.8,2.8,1),(1.6,-1.0,12.2,2.6,0))];EW,EH=3.5,2.3;E_=bpy.data.objects.new('E',None);C.objects.link(E_)
    dk=mat('landar','#5E0C11',.8);rd=mat('llaal','#C4242B',.55,bump=.08,scale=30);b=box((0,.06,EH/2),(EW,.03,EH),dk,.0);b.parent=E_
    fv=[(-EW/2,-.03,0),(EW/2,-.03,0),(EW/2,-.03,EH*.96),(0,-.05,EH*.47),(-EW/2,-.03,EH*.96)];me=mesh(fv,[(0,1,3),(1,2,3),(0,3,4)]);uv=me.uv_layers.new()
    for p in me.polygons:
        for li in p.loop_indices:v=me.vertices[me.loops[li].vertex_index].co;uv.data[li].uv=(v.x/EW+.5,v.z/EH*.99)
    fo=obj(me,imgmat('env',.5));fo.parent=E_;fd=fo.modifiers.new('s','SOLIDIFY');fd.thickness=.012
    fp=obj(mesh([(-EW/2,0,0),(EW/2,0,0),(0,0,-EH*.60)],[(0,1,2)]),rd,(0,-.075,EH*.985));fp.parent=E_;sd=fp.modifiers.new('s','SOLIDIFY');sd.thickness=.014
    gl=bpy.data.lights.new('g','POINT');gl.color=(1,.08,.05);gl.shadow_soft_size=.3;go=bpy.data.objects.new('g',gl);C.objects.link(go);go.location=(0,-.9,2.6)
    k2=area((-2.4,-6.5,3.6),(0,0,1.4),1.6,170,'#FFD0A0');sp=[]
    for k in range(50):bpy.ops.mesh.primitive_ico_sphere_add(radius=random.uniform(.012,.03),subdivisions=1,location=(0,0,-9));o=bpy.context.object;o.data.materials.append(mat('chingari','#FF5A14',.5,emit=7));sp.append((o,random.uniform(-1,1),random.uniform(2.2,5),random.uniform(-.8,.6),random.uniform(0,.25)))
    tm,ti,tj=lmat('thief',1,.5);setimg(ti,'sp/thief.png');setimg(tj,'sp/thief_n.png',True);th=uvplane(1.9,2.375,tm,(0,.012,0));th.parent=E_;OT=[]
    for k in(0,1):om,oi,_=lmat('ot%d'%k,0,.5,0);setimg(oi,f'sp/otp{k}.png');oo=uvplane(1.05,.5,om,(0,0,-9));OT.append(oo)
    def anim(f):
        t=f/30;T0=.34;o_=smo((t-T0)/.22);a=math.radians(-8+200*o_+(10*math.exp(-(t-T0-.2)*7)*math.sin((t-T0-.2)*22) if t>T0+.2 else 0));fp.rotation_euler=(-a if 0 else a*-1,0,0);fp.location=(0,-.075+.13*o_,EH*.985)
        r_=t-T0-.16;b_=(1+2.7*(min(1,r_/.4)-1)**3+1.7*(min(1,r_/.4)-1)**2) if r_>0 else 0;th.location.z=-.75+1.62*b_+.05*math.sin(t*6)*(r_>.4);th.rotation_euler=(0,.06*math.sin(t*4.4)*(r_>.4),0)
        for k,oo in enumerate(OT):
            v=(t-1.30-k*.16)/.62;sx=-1 if k==0 else 1
            oo.hide_render=not(0<v<1);v=max(0,min(1,v));e=smo(v);oo.location=(sx*(2.0-1.8*e),-3.3+1.0*e,1.0+1.9*e+.7*math.sin(v*math.pi));oo.rotation_euler=(0,sx*.5*(1-e),sx*.7*(1-e));oo.scale=(1-.55*e,)*3
        w=.035*math.sin(f*2.2)*(t<T0);E_.rotation_euler=(-.05,w,.06*math.sin(t*1.3));E_.location=(0,-2.0,.05+.10*abs(math.sin(f*1.1))*(t<T0));gl.energy=900*o_*(.8+.2*math.sin(f*.9));fl=pk_anim(f);bul_anim(f)
        for o,x,vz,vy,dl in sp:
            q=t-T0-dl
            if q>0:o.location=(x*(.5+1.5*q),-2.4+vy*q,2.0+vz*q-3.6*q*q)
        cta(Vector((-.8+.8*smo(t/1.6),-11.0+1.0*smo(t/2),1.0+.45*smo(t))) +hh(f,.8),Vector((0,0,2.0))+hh(f,.5,3),42,.5,8.3);m=E_.matrix_world;INFO[f]=dict(fr=[q2(m@Vector(v)) for v in fv],top=q2(m@Vector((0,0,EH))),w=q2(m@Vector((EW/2,0,EH)))[0]-q2(m@Vector((-EW/2,0,EH)))[0],o=o_,fl=[fl[0]+.5*o_,fl[1],fl[2]])
if SHOT in('kat','tk2','tk3'):
    use('andar');expo=.10
    for o in list(S.objects):
        if o.type=='LIGHT':
            if o.data.type=='SUN':o.data.energy=0
            else:o.data.energy*=.55
    S.world.node_tree.nodes['Background'].inputs['Strength'].default_value=.12;ladi((-3.1,2.85,3.35),(3.1,2.85,3.35),18,.22,0);NF=dict(kat=64,tk2=72,tk3=160)[SHOT]
    if SHOT=='kat':   # counter par 4 phone, ek-ek karke laal
        cm=mat('dhatu','#2A2E3A',.22,.9,coat=1);cn=box((.0,-.55,.45),(4.4,.7,.9),wood('lakdi2','#6F4422','#A87440',2.2,.4,(12,1,1)),.03);box((.0,-.58,.93),(4.6,.82,.07),wood('lakdi','#5B3418','#94602F',2.2,.38),.02);PH_=[]
        for k in range(4):
            x=-1.30+k*.55;e=bpy.data.objects.new('e',None);C.objects.link(e);e.location=(x,-.62,.965);o=box((0,0,.52),(.51,.06,1.04),cm,.03);o.parent=e;m,mi_,_=lmat('sk%d'%k,0,1.15,0,.25);o=uvplane(.465,.97,m,(0,-.0375,.035));o.parent=e;m.node_tree.links.remove(m.node_tree.nodes['Principled BSDF'].inputs['Base Color'].links[0]);m.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=(.01,.01,.01,1);l=bpy.data.lights.new('q','POINT');l.shadow_soft_size=.15;lo=bpy.data.objects.new('q',l);C.objects.link(lo);lo.location=(x,-1.05,1.45);PH_.append((e,mi_,l,x))
        kird('B',1.07,-1.15,1.72,60,45,rc='#FF6A5A')
        def anim(f):
            t=f/30;D={}
            for k,(e,b,l,x) in enumerate(PH_):
                q=t-(.62+k*.2);c='#3FBF8F' if q<0 else '#FF140A';setimg(b,f'sp/kat{k}{int(q>=0)}.png');l.color=hx(c)[:3];l.energy=6 if q<0 else 16+40*math.exp(-q*6);e.rotation_euler=(-.10+(.22*math.exp(-q*6)*math.sin(q*26) if q>0 else 0),0,.05*(1.5-k)+(.16*math.exp(-q*6)*math.sin(q*30) if q>0 else 0));e.location.z=.965+(.12*max(0,math.sin(min(q,.25)/.25*math.pi)) if q>0 else 0)
            u=t/2.13;cta(Vector((-1.2+1.15*smo(u),-6.0-.15*smo(u),1.75))+hh(f,.5),Vector((-.12+.02*smo(u),0,1.42))+hh(f,.3,3),36)
            D['fl']=[.3*sum(t>.62+k*.2 for k in range(4))/2,.08,.08];INFO[f]=D
    else:   # rassi se jhoolte board
        n=2 if SHOT=='tk2' else 3;BW,BH=2.42,(.86 if n==2 else .72);T_=(0,1.05) if n==2 else (.95,2.42,4.05);BD=[];wb=wood('lakdi','#5B3418','#94602F',2.2,.38);ro_=mat('rassi','#C8A468',.9)
        for k in range(n):
            z=(3.18-k*1.02) if n==2 else (3.22-k*.80);e=bpy.data.objects.new('e',None);C.objects.link(e);e.location=(0,-.3,z);o=box((0,0,-BH/2),(BW+.10,.07,BH+.10),wb,.02);o.parent=e;m,mi_,_=lmat('bd%d'%k,0,.12,0,.6);setimg(mi_,f'sp/{SHOT}{k}.png');o=uvplane(BW,BH,m,(0,-.042,-BH));o.parent=e
            for sx in(-1,1):o=tube((sx*BW*.38,.0,.02),(sx*BW*.38,.0,3.2 if k==0 else (.16 if n==2 else .08)),.014,ro_);o.parent=e
            BD.append((e,z))
        area((-1.4,-4.2,3.2),(0,0,1.9),1.6,95,'#FFE3BC');kird('B',.90,-1.4,1.14,40,28)
        def anim(f):
            t=f/30;D={}
            for k,(e,z) in enumerate(BD):
                q=t-T_[k];d=max(0,1-q/.20) if q>0 else 1;bn=.10*math.exp(-(q-.20)*7)*abs(math.sin((q-.20)*15)) if q>.20 else 0;e.location.z=z+3.4*d*d+bn;s=math.exp(-max(0,q-.20)*1.9);e.rotation_euler=(.42*s*math.cos(max(0,q-.20)*8.5) if q>.2 else .42,.05*s*math.sin(q*7),.10*s*math.sin(q*5.2))
            u=f/NF;cta(Vector((.65-.9*smo(u),-5.9+.35*smo(u),1.62))+hh(f,.7),Vector((0,0,1.66))+hh(f,.4,3),33)
            D['fl']=[.1,.09,.06];INFO[f]=D
if SHOT=='ant':     # sab saath: 178
    yard();dim(.5);kird('A',-1.24,-1.55,2.05,19,14);kird('G',-.43,-1.95,2.05,19,14);kird('B',.43,-1.85,2.15,19,14);kird('C',1.24,-1.55,2.08,19,14);[patakha(*q) for q in((-.5,-2.8,11.2,3.0,0),(.15,2.6,12.4,3.0,2),(.8,-1.0,13.0,2.8,1),(1.5,3.6,11.2,2.8,4),(2.1,-3.4,12.2,3.0,3),(2.7,1.0,13.2,3.2,5),(3.3,3.6,12.6,2.8,1),(3.9,-1.8,11.8,3.2,0),(4.4,2.2,12.8,3.2,2),(4.9,-3.4,12.8,3.0,4),(5.4,.6,12.2,3.3,0))]
    def anim(f):
        u=f/178;fl=pk_anim(f);bul_anim(f);cta(Vector((-.9+1.2*smo(u),-8.9+.5*smo(u),1.1+.75*smo(u)))+hh(f,.7),Vector((0,0,2.05+.30*smo(u)))+hh(f,.4,3));INFO[f]=dict(fl=fl)
SET=SHOT
exec(tail)
S.view_settings.exposure=expo;S.cycles.adaptive_threshold=.04;S.cycles.max_bounces=4;S.cycles.diffuse_bounces=2;S.cycles.glossy_bounces=2
R.use_motion_blur=False
import time
for f in range(A,B,STEP):
    t=time.time();S.frame_set(f);kd_anim(f);anim(f);R.filepath=os.path.abspath(f'{OUT}/{SHOT}_{f:04d}.jpg');bpy.ops.render.render(write_still=True);print(SHOT,f,round(time.time()-t,1),'s',flush=True)
json.dump({k:v for k,v in INFO.items()},open(f'{OUT}/{SHOT}_{A:04d}.json','w'))
