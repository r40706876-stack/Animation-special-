UP=(PI/2,0,0);EXP={"H":.72,"D":.62,"C":.72,"B3":.75,"F":.72}.get(SHOT,.5)
def tick(par,m,s=1):
    a=box((-.13*s,0,-.02*s),(.09*s,.09*s,.30*s),m,.02,(0,-PI/4,0),par);b=box((.10*s,0,.08*s),(.09*s,.09*s,.58*s),m,.02,(0,PI/4,0),par);return a,b
def simple(par=None,s=1,new=True):   # halki copy, dher/udaan ke liye
    r=empty(par=par);r.scale=(s,)*3
    if new:e=mat('laal','#B51D22',.42,coat=.25);card(2.1,.9,.045,mat('front',rough=.38,coat=.45,bump=.05,scale=160,img='front.png',mask='front_m.png'),mat('back',rough=.38,coat=.45,bump=.05,scale=160,img='back.png',mask='back_m.png'),mat('kinara','#EADFD0',.8),(.09,.09,.01,.01),par=r)
    else:k=mat('kinara2','#DCCFB2',.85);card(1.05,1.45,.045,mat('old',rough=.62,coat=.05,bump=.25,scale=90,img='old.png'),mat('oldb','#C9B892',.7,bump=.2,scale=80),k,(.02,.05,.05,.02),par=r)
    return r
def flash(loc,col='#FFC070'):
    l=bpy.data.lights.new('f','POINT');l.color=hx(col)[:3];l.shadow_soft_size=.3;o=bpy.data.objects.new('f',l);C.objects.link(o);o.location=loc;return l
def mez(c1='#2E150A',c2='#6A3A1E'):
    world('#1A1410',.6);box((0,0,-.1),(14,12,.2),wood('mez',c1,c2,(.35,2.6,1)),.02)
def pen(par=None,c='#12131A'):
    e=empty(par=par);m=mat('pen'+c,c,.18,coat=1);s=mat('steel','#D8D8DC',.18,1);cyl((0,0,0),.045,1.0,m,32,(0,PI/2,0),.01,e);cyl((.52,0,0),.046,.06,s,32,(0,PI/2,0),.004,e);lathe((.55,0,0),[(.044,0),(.03,.1),(.01,.17),(.004,.2)],s,24,(0,PI/2,0),e);box((-.33,0,.052),(.34,.018,.012),s,.004,(0,0,0),e);return e
def coins(x,y,n,par=None):
    for q in range(n):r=random.Random(q+x);cyl((x+r.uniform(-.02,.02),y+r.uniform(-.02,.02),.012+q*.022),.13,.02,mat('sikka','#D9A441',.25,1),40,(0,0,0),.004)
def kalendar(x,y,r=0,s=1):
    e=empty((x,y,0),(0,0,r));e.scale=(s,)*3;card(.9,1.0,.02,mat('cal',rough=.6,img='cal.png'),mat('kagaz','#E9DFC8',.8),mat('kagaz'),(0,)*4,(0,0,.52),(PI/2-.28,0,0),e);box((0,.2,.40),(.9,.02,.95),mat('kagaz'),.004,(.35,0,0),e);[torus((-.35+q*.1,-.0+.13,1.0),.035,.006,mat('steel','#D8D8DC',.18,1),(0,PI/2,0),e) for q in range(8)];return e

EXP={"P1":.75,"P2":.55,"P3":1.1,"P4":.75,"P5":.8,"P6":-.15,"P7":.8,"P8":.8,"P9":.6,"Q1":.55,"Q2":.55}[SHOT]
if SHOT in("P1","P2","P4"):TB,MXB=8,10
def fr(i,k):return int(round(L_[i]['w'][k][1]*30))
F0=json.load(open('cuts.json'))[SHOT];W=lambda i,k:fr(i,k)-F0
def gaddi(par=None,s=1,loc=(0,0,0),rot=(0,0,0)):   # note ki gaddi 1.5 x .68 x .2
    r=empty(loc,rot,par);r.scale=(s,)*3;sd=mat('nside',rough=.8,img='noteside.png');nt=mat('note',rough=.65,img='note.png',bump=.08,scale=60);card(1.5,.68,.20,nt,nt,sd,(0,)*4,par=r)
    for q in range(3):card(1.5,.68,.006,nt,nt,sd,(0,)*4,(random.uniform(-.015,.015),random.uniform(-.012,.012),.105+q*.007),(0,0,random.uniform(-.012,.012)),r)
    box((0,0,0),(.26,.70,.225),mat('patti','#F2E9D2',.7),.004,par=r);return r
def barf():
    if 'barf' in _m:return _m['barf']
    m=bpy.data.materials.new('barf');m.use_nodes=True;N,L=m.node_tree.nodes,m.node_tree.links;tc=N.new('ShaderNodeTexCoord');n=N.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=2.6;n.inputs['Detail'].default_value=9;n.inputs['Distortion'].default_value=.6;L.new(tc.outputs['Object'],n.inputs['Vector']);n2=N.new('ShaderNodeTexVoronoi');n2.feature='DISTANCE_TO_EDGE';n2.inputs['Scale'].default_value=2.4;L.new(tc.outputs['Object'],n2.inputs['Vector'])
    b=N.new('ShaderNodeBump');b.inputs['Strength'].default_value=.55;b.inputs['Distance'].default_value=.05;L.new(n.outputs[0],b.inputs['Height'])
    t=N.new('ShaderNodeBsdfTransparent');t.inputs[0].default_value=(.74,.90,1,1);g=N.new('ShaderNodeBsdfGlossy');g.inputs[0].default_value=(.85,.95,1,1);g.inputs['Roughness'].default_value=.07;L.new(b.outputs[0],g.inputs['Normal']);d=N.new('ShaderNodeBsdfPrincipled');d.inputs['Base Color'].default_value=(.72,.88,1,1);d.inputs['Roughness'].default_value=.6;d.inputs['Emission Color'].default_value=(.25,.6,1,1);d.inputs['Emission Strength'].default_value=.12;L.new(b.outputs[0],d.inputs['Normal'])
    lw=N.new('ShaderNodeLayerWeight');lw.inputs[0].default_value=.38;L.new(b.outputs[0],lw.inputs['Normal']);mr=N.new('ShaderNodeMapRange');mr.inputs[1].default_value=0;mr.inputs[2].default_value=1;mr.inputs[3].default_value=.10;mr.inputs[4].default_value=.85;L.new(lw.outputs['Fresnel'],mr.inputs[0]);m1=N.new('ShaderNodeMixShader');L.new(mr.outputs[0],m1.inputs[0]);L.new(t.outputs[0],m1.inputs[1]);L.new(g.outputs[0],m1.inputs[2])
    f=N.new('ShaderNodeMapRange');f.inputs[1].default_value=.50;f.inputs[2].default_value=.72;f.inputs[3].default_value=.05;f.inputs[4].default_value=.46;L.new(n.outputs[0],f.inputs[0]);c=N.new('ShaderNodeMapRange');c.inputs[1].default_value=0;c.inputs[2].default_value=.018;c.inputs[3].default_value=.55;c.inputs[4].default_value=0;L.new(n2.outputs[0],c.inputs[0]);mx=N.new('ShaderNodeMath');mx.operation='MAXIMUM';L.new(f.outputs[0],mx.inputs[0]);L.new(c.outputs[0],mx.inputs[1]);m2=N.new('ShaderNodeMixShader');L.new(mx.outputs[0],m2.inputs[0]);L.new(m1.outputs[0],m2.inputs[1]);L.new(d.outputs[0],m2.inputs[2]);L.new(m2.outputs[0],N['Material Output'].inputs[0]);_m['barf']=m;return m
def barfm():return mat('barfm','#E9F8FF',.55,bump=.8,scale=22,sub=.3)
def ice(loc,size,seed=0,par=None):
    x,y,z=[q/2 for q in size];rg=np.random.default_rng(seed);n=7;V=[];F=[]
    def face(o,a,b):
        k=len(V)
        for i in range(n):
            for j in range(n):V.append(o+a*(i/(n-1))*2+b*(j/(n-1))*2)
        for i in range(n-1):
            for j in range(n-1):F.append((k+i*n+j,k+(i+1)*n+j,k+(i+1)*n+j+1,k+i*n+j+1))
    X,Y,Z=map(np.array,((x,0,0),(0,y,0),(0,0,z)));face(-X-Y-Z,X,Z);face(X+Y-Z,-X,Z);face(-X+Y-Z,-Y,Z);face(X-Y-Z,Y,Z);face(-X-Y+Z,X,Y);face(-X+Y-Z,X,-Y)
    U={};R_=[];G=[]
    for v in V:
        k=tuple(np.round(v,4))
        if k not in U:U[k]=len(G);e=np.array([v[0]/x,v[1]/y,v[2]/z]);c=np.sum(np.abs(np.abs(e)-1)<1e-3);G.append(v*(1-.035*(c-1))+rg.normal(0,.022,3))
        R_.append(U[k])
    o=add(mesh(G,[tuple(R_[q] for q in f) for f in F]),barf(),loc,sm=True,par=par);d=o.modifiers.new('s','SUBSURF');d.levels=d.render_levels=2;return o
def spikes(c,R,n,seed=1,par=None,h=.5):   # paale ke kristal
    rg=np.random.default_rng(seed);V=[];F=[]
    for i in range(n):
        a=rg.uniform(0,2*PI);r=R*rg.uniform(.75,1.15);p=np.array((r*math.cos(a),r*math.sin(a)*.62,0));d=np.array((math.cos(a)*.55+rg.normal(0,.2),math.sin(a)*.55+rg.normal(0,.2),1.0));d/=np.linalg.norm(d);L=h*rg.uniform(.3,1);w=.06*rg.uniform(.6,1.4);u=np.cross(d,(0,0,1.));u/=np.linalg.norm(u);v=np.cross(d,u);k=len(V)
        for q in range(6):e=q*PI/3;V.append(p+w*(u*math.cos(e)+v*math.sin(e)))
        for q in range(6):e=q*PI/3;V.append(p+d*L*.72+w*.85*(u*math.cos(e)+v*math.sin(e)))
        V.append(p+d*L)
        for q in range(6):t=(q+1)%6;F.append((k+q,k+t,k+6+t,k+6+q));F.append((k+6+q,k+6+t,k+12))
    return add(mesh(V,F),mat('barf2','#A9DCFF',.12,trans=.35,ior=1.25,sub=.3,emit=.10),c,par=par)
def tala(par=None):
    r=empty(par=par);b=mat('taala','#C9922E',.24,1,bump=.05,scale=50);s=mat('steel','#D8D8DC',.18,1);box((0,0,0),(.78,.26,.66),b,.07,par=r);h=empty((0,0,.30),par=r);n=40
    for sgn in(-1,1):cyl((sgn*.23,0,.14),.062,.34,s,24,par=h)
    v=[];K=14
    for i in range(n+1):
        a=PI*i/n
        for j in range(K):e=2*PI*j/K;q=.23+.062*math.cos(e);v.append((q*math.cos(a),.062*math.sin(e),.31+q*math.sin(a)))
    add(mesh(v,[(i*K+j,(i+1)*K+j,(i+1)*K+(j+1)%K,i*K+(j+1)%K) for i in range(n) for j in range(K)]),s,sm=True,par=h);cyl((0,-.135,.05),.075,.02,mat('ched','#1a1208',.6),24,(PI/2,0,0),par=r);box((0,-.135,-.08),(.06,.02,.2),mat('ched'),.005,par=r);return r,h
def zanjeer(p,q,par=None,n=13):
    s=mat('steel','#D8D8DC',.18,1);p,q=Vector(p),Vector(q);r=empty(par=par);d=(q-p)
    for i in range(n):
        o=torus(tuple(p+d*(i/(n-1))),.105,.030,s,par=r);o.scale=(1,1.0,1);Q=d.to_track_quat('X','Z');o.rotation_mode='QUATERNION';o.rotation_quaternion=Q@Euler((PI/2*(i%2)+.3,0,0)).to_quaternion();o.scale=(1.35,.85,1)
    return r
def cold(e=1):
    world('#02060C',1);m=mat('farsh','#04121E',.10,coat=1,bump=.02,scale=3);plane((0,0,0),80,80,m);n=60;v=[(30*math.sin(a),6+18*math.cos(a)*.9,z) for z in(0,24) for a in np.linspace(-1.5,1.5,n)];add(mesh(v,[(i,i+1,n+i+1,n+i) for i in range(n-1)]),mat('parda2','#0A2A44',.85),sm=True)
def khazana(par=None):   # passbook + gaddiyan
    r=empty(par=par);a=empty((-.02,.12,1.28),(PI/2-.10,0,0),r);oldbook(a,1.12)
    G=[gaddi(r,.92,(-.02,-.30,.12)),gaddi(r,.92,(.03,-.28,.33),(0,0,.06)),gaddi(r,.92,(-.62,.36,.12),(0,0,.25)),gaddi(r,.92,(.62,.36,.12),(0,0,-.22))];return r,a,G
if SHOT=='P1':
    cold();halo(2.4,2300,'#2FA8FF',600);cyl((0,0,.09),1.75,.18,mat('manch','#0B2438',.18,.3,coat=1),96,bev=.03);torus((0,0,.18),1.72,.012,mat('ring','#7FD8FF',emit=9));R0=empty((0,0,.18));khazana(R0)
    ic=empty((0,0,.18));BF=ice((0,0,1.18),(2.05,1.55,2.36),3,ic);S0=spikes((0,0,.0),1.25,46,2,ic,.75);S1=spikes((0,0,2.30),.62,16,5,ic,.40)
    lk=empty();l_,h=tala(lk);Z=[];zz=empty((0,-.86,1.36));Z.append(zanjeer((-1.35,.1,1.05),(1.35,.1,-1.05),zz,17));Z.append(zanjeer((-1.35,.1,-1.05),(1.35,.1,1.05),zz,17))
    area((-3.4,-4.5,5),(0,0,1.4),2.2,420,'#DDF2FF');area((3.6,-3.2,3.2),(0,0,1.4),1.5,260,'#58B8FF');area((0,3.6,5.2),(0,0,1.4),2.6,650,'#6FD0FF',sy=.8);area((0,-6,.6),(0,0,1.3),2,60,'#BFE6FF');wm=area((0,-3.5,2.6),(0,0,1.0),1.0,120,'#FFD9A0')
    em=embers(190,((-3,-4,0),(3,5,5)),3,'#DFF4FF',.009,9);sp=sparks(420,(0,-.2,1.3),2,(2.5,8),'#BFEAFF',.018,-3,14);s2=sparks(260,(0,-1.0,1.4),6,(2,7),'#FFC060',.014);fl=flash((0,-2,2.0),'#9FE0FF');ht=11;lt=W(0,11)
    def anim(f):
        g=cl((f+3)/(ht+3));k=max(0,f-ht);on=f>=ht;u=.42+.20*ez(g)+.38*(bk((f-ht+3)/6) if f>=ht-3 else 0)
        BF.scale=(.985,.985,max(.02,u));BF.location=(0,0,1.18*u);S0.scale=(1,1,.45+.55*u+.12*math.sin(k*.9)*math.exp(-k/4)*on);S1.hide_render=not on;S1.location=(0,0,2.30);s_=max(.001,bk((f-ht)/8));S1.scale=(s_,)*3
        sp(k/30 if on else -1);em(f);kk=max(0,f-lt);on2=f>=lt
        a=cl((f-lt+7)/7);b=cl((f-lt+12)/9);zz.hide_render=True
        for z,sg in zip(Z,(-1,1)):
            z.location=(sg*3.4*(1-b)**2,-1.2*(1-b),0)
            for q in z.children:q.hide_render=f<lt-12
        lk.location=(0,-1.12-2.6*(1-a)**2,1.30+1.7*(1-a)**2);lk.scale=(1.25,)*3;lk.rotation_euler=(-.6*(1-a),0,.7*(1-a)+.10*math.exp(-kk/6)*math.sin(kk*.8)*on2)
        for q in l_.children_recursive:q.hide_render=f<lt-7
        h.location=(0,0,.30+.18*(1-cl((f-lt-1)/3)));s2((f-lt-1)/30);fl.energy=900*math.exp(-k/4)*on+600*math.exp(-kk/4)*on2;fl.color=hx('#FFD9A0' if on2 else '#9FE0FF')[:3];r=random.Random(f);sh=.06*math.exp(-k/4)*on+.09*math.exp(-kk/4)*on2
        d=8.4-.7*eo(f/16)-.35*ez(f/70)-.3*math.exp(-kk/6)*on2;look(Vector((.55*math.sin(f*.022+.3),-d,1.75))+Vector((r.uniform(-1,1),0,r.uniform(-1,1)))*sh+hand(f,.012),(0,0,1.92),50,5.6,(0,-.5,1.4),.012*math.sin(f*.05))
if SHOT=='P2':
    cold();halo(2.4,1800,'#2FA8FF',500);cyl((0,0,.10),2.6,.2,mat('manch','#0B2438',.18,.3,coat=1),96,bev=.03);torus((0,0,.2),2.55,.012,mat('ring','#7FD8FF',emit=9));fb=mat('fback','#3a1a10',.5);k_=mat('kinara','#EADFD0',.8);F_=[]
    for q,(n,x) in enumerate((('rd',-1.06),('nsc',0),('kvp',1.06))):
        e=empty((x,(-.25 if q==1 else 0),.2));i=empty((0,0,.62),UP,e);card(.92,1.2,.02,mat(n,rough=.38,coat=.4,img=n+'.png'),fb,fb,(.04,)*4,(0,0,.07),par=i);card(.88,1.16,.11,k_,k_,k_,(.02,)*4,par=i);I=ice((0,0,.66),(1.02,.42,1.34),11+q,e);s=spikes((0,0,0),.52,16,20+q,e,.42);F_.append((e,I,s,[W(1,0),W(1,1),W(1,3)][q]))
    g=gold();t3=txt('3 साल','baloo.ttf',1.0,.24,g,.018,loc=(0,.2,2.75));area((-3.5,-4.5,4.5),(0,0,1.2),2.2,430,'#E6F4FF');area((3.8,-3,3),(0,0,1.2),1.4,200,'#7CC8FF');area((0,3.4,4.8),(0,0,1.4),2.6,520,'#5FC4FF',sy=.6);area((0,-9,3),(0,0,2.4),2.5,230,'#FFE2B0');em=embers(150,((-3,-4,0),(3,5,5)),5,'#DFF4FF',.008,9);sp=sparks(220,(0,0,2.9),6,(2,6));P_=[sparks(120,(x,-.3,.9),30+q,(1.5,5),'#BFEAFF',.013,-3,14) for q,x in enumerate((-1.06,0,1.06))];t=W(1,6);z0=W(1,6)+7
    def anim(f):
        for q,(e,I,s,t0) in enumerate(F_):
            u=bk((f-t0+5)/11) if q or f>-5 else 1;e.location=((q-1)*1.06,(-.25 if q==1 else 0)-3.5*(1-min(1,u)),.2+.10*math.exp(-max(0,f-t0-6)/4)*abs(math.sin((f-t0-6)*.5))*(f>t0+6));e.rotation_euler=(0,0,1.6*(1-u)-(q-1)*.10)
            for o in e.children_recursive:o.hide_render=f<t0-5
            w=ez((f-z0-q*4)/9);I.hide_render=w<=.01;I.scale=(1,1,max(.02,w));I.location=(0,0,.66*w);s.hide_render=w<=.01;s.scale=(1,1,max(.02,bk((f-z0-q*4)/11)));P_[q]((f-z0-q*4-8)/30)
        v=cl((f-t+6)/7);k=max(0,f-t-1);t3.location=(0,.2-4*(1-v)**2,2.75+1.8*(1-v)**2);t3.rotation_euler=(PI/2+(1-v)*1.0,0,.06*math.sin(f*.07));t3.hide_render=f<t-6;sp((f-t-1)/30);em(f);r=random.Random(f);sh=.05*math.exp(-k/4)*(f>t);look(Vector((-.4+.008*f,-8.7+.010*f,1.8))+Vector((r.uniform(-1,1),0,r.uniform(-1,1)))*sh+hand(f,.01),(0,0,1.5),50,5.6,(0,0,1))
if SHOT=='P3':
    mez('#241009','#54301A');A4=(2.1,2.97);pp=paper(*A4,mat('order',rough=.75,img='order.png',bump=.10,scale=70));bend(pp,lambda x,y:(x,y,.012+.05*max(0,(x+y*.4-.9))**2+.012*math.sin(x*2+y)));U=lambda u,v:((u-.5)*2.1,(.5-v)*2.97)
    hi=bpy.data.materials.new('hi');hi.use_nodes=True;N,L=hi.node_tree.nodes,hi.node_tree.links;t_=N.new('ShaderNodeBsdfTransparent');t_.inputs[0].default_value=(1,.86,.03,1);L.new(t_.outputs[0],N['Material Output'].inputs[0])
    PG=lambda u,v:(u,v);st=[((0.3420,0.6137),0.5130,W(1,10)-2,10),((0.3954,0.7512),0.5293,W(1,13)-2,11),((0.1219,0.3196),0.6551,W(1,16)-3,9)];H_=[]
    for (a,b_),v,t0,n_ in st:x0,y0=U(a,v);x1,_=U(b_,v);H_.append((plane((x0,y0,.036),1,.056,hi),x0,x1,y0,t0,n_))
    P=empty();c_=mat('hl','#FFD400',.3,coat=.6);cyl((0,0,.56),.075,.82,c_,40,bev=.02,par=P);cyl((0,0,.12),.05,.09,mat('plastik','#1B1D22',.35),32,par=P);box((0,0,.045),(.04,.025,.09),mat('nib','#FFE100',.6),.005,par=P)
    area((-2.6,2.2,2.6),(0,0,0),1.1,130,'#FFE0B4');area((3,-1,3.5),(0,0,0),2.5,60,'#CFE0FF')
    def anim(f):
        for o,x0,x1,y0,t0,n_ in H_:u=ez((f-t0)/n_);o.hide_render=u<=0;w=max(.001,(x1-x0)*u);o.scale=(w,1,1);o.location=(x0+w/2,y0,.036)
        pos=(1.6,-1.2,1.2)
        for o,x0,x1,y0,t0,n_ in H_:
            if f>=t0-7:e=ez((f-t0+7)/7);q=(x0+(x1-x0)*ez((f-t0)/n_),y0,.04);pos=lerp(pos,q,e)
        P.location=(pos[0],pos[1],pos[2]+.02);P.rotation_euler=(.85,.30,0)
        a=ez(f/16);x_,y_=U(.49+.06*ez((f-H_[1][4]+8)/14)-.17*ez((f-H_[2][4]+8)/12),.50+.06*ez((f-H_[2][4]+8)/12) if len(H_)>2 else .5);d_=3.1-.45*ez(f/70);p=lerp((-.05,-.9,4.5),(x_,y_-.42*d_,.84*d_),a);t=lerp((0,.45,0),(x_,y_-.03,0),a);look(Vector(p)+hand(f,.004),t,50,4.5,None,-.02+.0004*f)
if SHOT=='P4':
    studio();halo(2.4);cyl((0,0,.09),1.95,.18,wood('mez','#2E150A','#6A3A1E',(.4,2.6,1)),96,bev=.03);torus((0,0,.18),1.92,.012,gold());R0=empty((0,0,.18));khazana(R0)
    BF=ice((0,0,1.36),(2.05,1.55,2.36),3);rg=np.random.default_rng(4);SH_=[]
    for i in range(46):
        c=np.array((rg.uniform(-.95,.95),rg.uniform(-.72,.1) if i%3 else rg.uniform(-.2,.72),rg.uniform(.3,2.5)));sz=rg.uniform(.12,.34);v=rg.normal(size=(9,3));v/=np.linalg.norm(v,axis=1)[:,None];v*=sz*np.array((1,.6,1.1))*rg.uniform(.7,1.1,(9,1))
        import bmesh;bm=bmesh.new();[bm.verts.new(q) for q in v];bmesh.ops.convex_hull(bm,input=bm.verts);me=bpy.data.meshes.new('sh');bm.to_mesh(me);bm.free();o=add(me,mat('tukda','#B9E4FF',.08,trans=.45,ior=1.28,emit=.10),tuple(c));vv=(c-np.array((0,.2,1.2)))*rg.uniform(2.0,4.2);vv[1]-=rg.uniform(.5,3);vv[2]+=rg.uniform(1,3.2);SH_.append((o,c,vv,rg.uniform(-7,7,3)))
    CD=[]
    for n,x,r_ in(('old',-.98,.14),('adh',0,0),('pan',1.0,-.14)):
        e=empty();i=empty((0,0,0),UP,e)
        if n=='old':oldbook(i,.62)
        else:w_=mat('kagaz','#E9DFC8',.8);card(.98,.62,.022,mat(n,rough=.3,coat=.5,img=n+'.png'),w_,w_,(.05,)*4,par=i)
        CD.append((e,x,r_))
    ti=[W(2,4),W(2,5),W(2,7)];area((-3.4,-4.5,5),(0,0,1.4),2.2,430,'#FFE8CC');area((3.6,-3.2,3.2),(0,0,1.4),1.5,240,'#FFB890');area((0,3.6,5.2),(0,0,1.4),2.6,480,'#FF7A50',sy=.8);area((0,-6,.8),(0,0,1.3),2,70,'#FFDCA8');em=embers(140,((-3,-4,0),(3,5,5)),7);bt=W(2,2)+3;sp=sparks(360,(0,-.2,1.4),2,(3,9),'#CFEFFF',.015,-5,14);s2=sparks(280,(0,-.2,1.2),8,(2,6));fl=flash((0,-2,2),'#FFE2B0');gm=mat('hara','#18C060',.2,coat=1,emit=.9);tk=empty();tick(tk,gm,1.25);ok=W(2,13)
    def anim(f):
        k=max(0,f-bt);on=f>=bt;BF.hide_render=on;BF.location=(.02*math.sin(f*2.6)*ez(f/bt),0,1.36);z=k/30
        for o,c,vv,w in SH_:
            o.hide_render=not on or z>1.15
            p=c+vv*z*(1/(1+.5*z));p[2]+=-4.9*z*z;p[2]=max(.06,p[2]);o.location=tuple(p);o.rotation_euler=tuple(w*z);s=1-.8*cl((z-.75)/.4);o.scale=(s,)*3
        sp(z if on else -1);s2((f-bt-2)/30);em(f);fl.energy=1100*math.exp(-k/5)*on;R0.scale=(1+.06*math.exp(-k/5)*math.cos(k*.7)*on,)*3
        for (e,x,r_),t in zip(CD,ti):
            u=bk((f-t+4)/9);e.location=(x,-1.65-3.0*(1-min(1,u)),.62+1.0*(1-min(1,u)));e.rotation_euler=(-.10,0,r_+1.2*(1-u));e.scale=(.90,)*3
            for q in e.children_recursive:q.hide_render=f<t-4
        s=max(.001,bk((f-ok)/9)) if f>ok else .001;tk.scale=(s,)*3;tk.location=(1.0,-.9,2.75);tk.rotation_euler=(0,0,.15*math.sin(f*.1));r=random.Random(f);sh=.08*math.exp(-k/5)*on;d=7.8+.75*ez((f-ti[0]+6)/14);look(Vector((-.45+.009*f,-d,1.8))+Vector((r.uniform(-1,1),0,r.uniform(-1,1)))*sh+hand(f,.012),(0,0,1.75),50,5.6,(0,-.8,1.1))
def scanner(par=None):
    r=empty(par=par);dk=mat('plastik','#1B1D22',.32,coat=.5,bump=.03,scale=90);box((0,0,.17),(1.25,1.65,.34),dk,.09,par=r);box((0,.18,.345),(.98,1.12,.03),mat('kaanch','#06281A',.05,coat=1,emit=0),.02,par=r);gl=card(.92,1.06,.004,mat('kgl','#0A8A4C',.1,coat=1,emit=.45),mat('kgl'),mat('kgl'),(.03,)*4,(0,.18,.364),par=r);box((0,-.62,.35),(.55,.12,.03),mat('led','#35FF7A',emit=12),.01,par=r);return r,gl
def chhaap(par=None,w=.86):
    m=bpy.data.materials.new('fp');m.use_nodes=True;N,L=m.node_tree.nodes,m.node_tree.links;t=N.new('ShaderNodeTexImage');t.image=bpy.data.images.load(T+'fp.png',check_existing=True);t.image.colorspace_settings.name='Non-Color';a=N.new('ShaderNodeBsdfTransparent');e=N.new('ShaderNodeEmission');e.inputs[0].default_value=hx('#7DFFC0');e.inputs[1].default_value=9;x=N.new('ShaderNodeMixShader');L.new(t.outputs[0],x.inputs[0]);L.new(a.outputs[0],x.inputs[1]);L.new(e.outputs[0],x.inputs[2]);L.new(x.outputs[0],N['Material Output'].inputs[0]);return plane((0,0,0),w,w*1.3,m,par=par),e
if SHOT=='P5':
    mez('#2A130A','#643820');sc,gl=scanner();sc.scale=(1.25,)*3;fp,em_=chhaap(sc,.84);dk=mat('plastik');ln=box((0,0,0),(.94,.016,.010),mat('scan','#B8FFD8',emit=45),0,par=sc);g1=gold();t2=empty();gm=mat('hara','#18C060',.2,coat=1,emit=.9);tick(t2,gm,1.0);q=gaddi(None,.95,(-1.35,1.75,.13),(0,0,.35));gaddi(None,.95,(-1.30,1.78,.34),(0,0,.22));b=empty((1.15,1.75,.03),(0,0,-.35));oldbook(b,.9)
    area((-3,2.5,3.6),(0,0,0),1.8,230,'#FFE3BE');area((3,-2.5,4),(0,0,0),2.4,110,'#CFE0FF');area((1,4,2),(0,.6,0),2,80,'#FFC890');fl=flash((0,0,1.0),'#50FF90');pr=W(3,3);ok=pr+22;sp=sparks(260,(0,.2,.6),4,(1.2,4),'#7DFFC0',.010,-2,16)
    def anim(f):
        a=ei((f-pr+6)/8);k=max(0,f-pr-2);on=f>=pr+2;fp.location=(0,.18,.375+1.25*(1-a)+.0);fp.rotation_euler=(.55*(1-a),0,.5*(1-a)+(.10*math.sin(f*.12))*(1-a));em_.inputs[1].default_value=4+9*(on)*math.exp(-k/6)+3*on
        y=.18+.50*math.cos((f-pr)*.42);ln.hide_render=not(pr<=f<ok);ln.location=(0,y,.385);done=f>=ok;kk=max(0,f-ok);s=max(.001,bk(kk/8)) if done else .001;t2.scale=(s,)*3;t2.location=(.95,.1,1.35);t2.rotation_euler=(-.55,0,.1*math.sin(f*.1));fl.energy=(40 if on else 6)+160*math.exp(-kk/5)*done;sp((f-ok)/30)
        r=random.Random(f);sh=.03*math.exp(-k/4)*on;look(Vector((.5-.008*f,-4.4+.2*ez(f/50),4.3-.5*ez(f/50)))+Vector((r.uniform(-1,1),0,r.uniform(-1,1)))*sh+hand(f,.006),(0,.42,.35),50,5.6,(0,.1,.4))
if SHOT=='P6':
    sky(11,205,.16);mt=mat('mitti','#8A6A44',.9,bump=.6,scale=9,var=.25);plane((0,30,0),160,160,mt);gr=[mat('p0','#3C6B26',.6,var=.3,scale=6),mat('p1','#5B9438',.6,var=.3,scale=6)]
    w=mat('deewar','#EFE3C8',.8,bump=.4,scale=20,var=.12);r_=mat('lalpatti','#B5181E',.5,coat=.15,bump=.1,scale=30);kp=mat('khaprail','#A2482A',.8,bump=.6,scale=14,var=.3);lk_=wood('darwaza','#3A2412','#6E4526',(1,1,5),.5,.2)
    box((0,3,1.55),(6.4,4,3.1),w,.04);box((0,1.0,.22),(6.9,2.4,.36),mat('chabutra','#9A8B78',.8,bump=.4,scale=12,var=.2),.03);box((0,.96,.55),(6.42,.06,.5),r_,.01)
    for s in(-1,1):
        o=box((0,3+s*1.75,3.75),(7.4,4.0,.12),kp,.02,(s*-.42,0,0))
        for q in range(25):tube((-3.6+q*.3,3+s*3.55,2.98),(-3.6+q*.3,3+s*.05,4.58),.075,kp)
    for x in(-2.9,-1.0,1.0,2.9):cyl((x,-.05,1.65),.10,2.6,r_,24);box((x,-.05,.46),(.34,.34,.16),r_,.02)
    o=box((0,.42,3.02),(7.3,1.5,.09),kp,.02,(.16,0,0))
    for q in range(25):tube((-3.6+q*.3,-.32,2.96),(-3.6+q*.3,1.1,3.20),.07,kp)
    plane((0,-.62,2.42),2.9,.58,mat('hutb',rough=.4,coat=.3,img='hut.png',emit=.25),UP);box((0,-.57,2.42),(3.02,.06,.68),r_,.01);box((0,.96,1.45),(1.2,.10,2.1),lk_,.02);plane((0,.90,1.45),1.0,1.9,mat('daravaza','#FFB56A',emit=1.8),UP)
    for x in(-2,2):
        box((x,.97,1.75),(1.15,.10,1.15),lk_,.02);plane((x,.91,1.75),.95,.95,mat('andar','#FFC98A',emit=1.3),UP)
        for q in range(5):tube((x-.4+q*.2,.86,1.27),(x-.4+q*.2,.86,2.22),.014,mat('loha','#1b1b1e',.4,.8))
    letterbox(-1.75,-1.9,s=1.1);tree(-6.6,2.5,6.5,2.8,11000);tree(6.6,4,7.5,3.2,11000);tree(-10,12,9,4,9000);tree(11,13,9,4,9000);tree(1,15,10,4.5,9000)
    for i in range(46):x=random.choice((-1,1))*random.uniform(2.6,8);y=random.uniform(-6,0);leaves((x,y,.05),(.35,.35,.14),220,gr[i%2],.05)
    cy=empty((1.55,-2.1,0),(0,0,.35));bk_=mat('kaala','#100C0B',.4);rd=mat('dabba','#B80F16',.24,.05,coat=1)
    for x in(-.52,.52):torus((x,0,.34),.33,.022,bk_,UP,cy);[tube((x,0,.34),(x+.33*math.cos(a*PI/6),0,.34+.33*math.sin(a*PI/6)),.004,mat('steel','#D8D8DC',.18,1),cy) for a in range(12)]
    for p,q in(((-.52,0,.34),(-.12,0,.80)),((-.12,0,.80),(.40,0,.82)),((-.52,0,.34),(-.05,0,.30)),((-.05,0,.30),(.42,0,.76)),((-.05,0,.30),(-.18,0,.94)),((.52,0,.34),(.38,0,1.0))):tube(p,q,.02,rd,cy)
    box((-.18,0,.97),(.26,.12,.06),bk_,.02,par=cy);tube((.38,-.24,1.02),(.38,.24,1.02),.014,mat('steel'),cy);box((-.56,0,.86),(.42,.30,.32),mat('thaila','#A5141B',.7),.05,par=cy)
    area((-6,-9,5),(0,0,2),5,420,'#FFC080')
    def anim(f):look(Vector((-1.6+.016*f,-13.6+2.4*ez(f/60),1.7+.25*ez(f/60)))+hand(f,.015),(0,0,2.55),42,8,(0,0,2))
if SHOT=='P7':
    mez('#2A130A','#643820');g=gold();t=txt('₹20,000','roboto.ttf',.70,.26,g,.018,loc=(0,1.35,1.75),wt=900);G=[]
    for q in range(4):G.append((gaddi(None,.92),[(-.74,.45),(.74,.50),(-.72,.47),(.72,.48)][q],[.12,.12,.33,.33][q],q*3))
    sl=empty();def_=None
    def half2(sd,n=20):
        v=[];jr=np.random.default_rng(9);jg=np.cumsum(jr.normal(0,.016,n+1));jg-=np.linspace(jg[0],jg[-1],n+1);W0,H0=1.75,1.125
        for j in range(n+1):s_=.03+jg[j];xa,xb=(-W0/2,s_) if sd<0 else(s_,W0/2);v+=[(xa+(xb-xa)*i/n,H0*(j/n-.5),0) for i in range(n+1)]
        fq=[(j*(n+1)+i,j*(n+1)+i+1,(j+1)*(n+1)+i+1,(j+1)*(n+1)+i) for j in range(n) for i in range(n)];me=mesh(v,fq);uv=me.uv_layers.new()
        for l in me.loops:x,y,_=me.vertices[l.vertex_index].co;uv.data[l.index].uv=(x/W0+.5,y/H0+.5)
        o=add(me,mat('slip',rough=.7,img='slip.png'),sm=True,par=sl);d=o.modifiers.new('s','SOLIDIFY');d.thickness=.006;o['b']=[c for q in v for c in q[:2]];return o
    HL,HR=half2(-1),half2(1);t0=2;ts=W(3,19)-3;tr=W(3,21);area((-3,2.5,3.6),(0,0,0),1.8,260,'#FFE3BE');area((3,-2.5,4),(0,0,0),2.4,120,'#CFE0FF');area((0,-6,2.6),(0,1,1.6),2,130,'#FFE2B0');area((1,4,2.4),(0,.6,0),2,120,'#FFC890');sp=sparks(260,(0,1.2,1.7),4,(1.5,5));s3=sparks(110,(0,-.7,.7),5,(.8,3),'#F3E8D0',.010,-3,3)
    def anim(f):
        u=cl((f-t0+5)/7);k=max(0,f-t0-2);t.location=(0,1.35-3*(1-u)**2,1.75+2*(1-u)**2);t.rotation_euler=(PI/2-.22+(1-u)*1.0,0,.05*math.sin(f*.08));sp((f-t0-2)/30)
        for o,(x,y),z,d in G:v=cl((f-3-d)/8);h=(1-v)**2;kk=max(0,f-11-d);o.location=(x,y-.6*h,z+3.2*h+.05*math.exp(-kk/3)*abs(math.sin(kk*.8)));o.rotation_euler=(-.8*h,.4*h,.12*math.sin(x*9)+.9*h)
        a=bk((f-ts+3)/9) if f>ts-3 else 0;sl.location=(0,-1.0-2.8*(1-min(1,a)),.62);sl.rotation_euler=(.85,0,0);z_=max(0,f-tr)/30;on=f>=tr
        for o,sg in((HL,-1),(HR,1)):
            o.hide_render=f<ts-3;e_=eo(z_/.4);o.location=(sg*(.55*e_+.3*z_),-1.6*z_*z_,.15*e_);o.rotation_euler=(0,sg*.3*e_,-sg*(.35*e_+.4*z_));bend(o,lambda x,y:(x,y,.12*e_*x*x+.02*math.sin(x*2)))
        s3((f-tr)/30);r=random.Random(f);sh=.05*math.exp(-k/4)*(f>t0+2)+.05*math.exp(-max(0,f-tr)/4)*on;look(Vector((-.3+.006*f,-6.2,3.5))+Vector((r.uniform(-1,1),0,r.uniform(-1,1)))*sh+hand(f,.008),(0,.25,.98),50,5.6,(0,0,.6))
if SHOT=='P8':
    mez('#2A130A','#643820');NP=[]
    for n in('nom0','nom1'):p=paper(1.95,1.3,mat(n,rough=.6,img=n+'.png',bump=.05,scale=80));bend(p,lambda x,y:(x,y,.036+.006*math.sin(x*2)));p.location=(0,-.55,0);p.rotation_euler=(0,0,.03);NP.append(p)
    box((0,-.55,.012),(2.03,1.38,.024),mat('laal','#B51D22',.42,coat=.25),.01,(0,0,.03));P=pen()
    hs=empty((.62,1.55,0));w=mat('ghar','#F0E2C6',.7,bump=.2,scale=30);rf=mat('khaprail','#A2482A',.7,bump=.5,scale=30,var=.3);box((0,0,.45),(1.15,.9,.9),w,.02,par=hs)
    for s in(-1,1):box((0,s*.30,1.10),(1.38,.80,.06),rf,.01,(-s*.62,0,0),hs)
    add(mesh([(-.56,-.45,.88),(-.56,.45,.88),(-.56,0,1.26),(.56,-.45,.88),(.56,.45,.88),(.56,0,1.26)],[(0,1,2),(3,5,4)]),w,par=hs);plane((0,-.456,.34),.28,.60,mat('darwaza','#3A2412',.5),UP,hs)
    for x in(-.36,.36):plane((x,-.457,.52),.24,.26,mat('andar','#FFC98A',emit=6),UP,hs);box((x,-.46,.37),(.30,.05,.03),rf,.004,par=hs)
    G=[gaddi(None,.72) for _ in range(3)];pl=[flash((.62,.8,.5),'#FFB060')];gm=mat('hara','#18C060',.2,coat=1,emit=.9);tk=empty();tick(tk,gm,.85);tn=W(4,2);tw=W(4,4);tj=W(4,5)+2;tm=W(4,10)-4;area((-3,2.5,3.6),(0,0,0),1.8,250,'#FFE3BE');area((3,-2.5,4),(0,0,0),2.4,115,'#CFE0FF');area((-1,5,2.4),(0,.6,0),2,120,'#FFC890');sp=sparks(200,(.62,.9,.8),4,(1,4));tl=letterbox(-.75,1.75,None,.78)
    def anim(f):
        on=f>=tj;NP[0].hide_render=on;NP[1].hide_render=not on;u=ez((f-tw+8)/8);x=-.13+.55*ez((f-tw)/(tj-tw+1));o_=ez((f-tj-2)/12);P.location=(x+.36+1.6*(1-u)+1.9*o_,-.66+.03*math.sin(f*1.3)*(1-o_)-.6*(1-u),.24+.7*(1-u)+.5*o_);P.rotation_euler=(0,.42,PI-.5)
        for q,o in enumerate(G):v=ez((f-tm-q*4)/13);o.location=(-1.9+2.5*v+.03*q,-.0+.72*v,.10+.17*q+.9*math.sin(PI*v)*(1-.2*q)+(0 if v>0 else -3));o.rotation_euler=(0,0,.5*(1-v)+.08*q);[setattr(z,'hide_render',v<=0) for z in o.children]
        k=f-tm-20;s=max(.001,bk(k/9)) if k>0 else .001;tk.scale=(s,)*3;tk.location=(-.05,1.0,1.55);tk.rotation_euler=(-.4,0,.1*math.sin(f*.1));sp(k/30);pl[0].energy=22+80*math.exp(-max(0,k)/6)*(k>0)
        c=ez((f-tj-4)/22);look(Vector(lerp((.25,-3.9,3.5),(.15,-4.9,3.6),c))+hand(f,.007),lerp((.05,-.25,.05),(.05,.45,.35),c),50,5.6,lerp((0,-.6,.05),(.4,.9,.4),c))
if SHOT=='P9':
    studio('#120305');halo(2.6,2000);st=mat('patthar','#B9AE9C',.6,bump=.3,scale=24,var=.12);C0=empty((0,1.4,0));Bx=lambda l,s,m,b=.02,r=(0,0,0):box(l,s,m,b,r,C0)
    for q in range(4):Bx((0,-.35*q+.1,.42-.14*q+.07),(3.7+.22*q,2.2,.14),st)
    Bx((0,.5,1.55),(3.4,1.4,2.1),st);[lathe((x,-.45,.56),[(.20,0),(.20,.08),(.15,.14),(.13,1.75),(.17,1.82),(.21,1.90),(.21,1.98)],st,40,par=C0) for x in(-1.45,-.72,.72,1.45)];Bx((0,-.1,2.70),(3.75,1.7,.32),st);plane((0,-.965,2.70),2.4,.42,mat('courtb',rough=.4,img='court.png',emit=.35),UP,C0)
    add(mesh([(-1.95,-.95,2.86),(1.95,-.95,2.86),(0,-.95,3.55),(-1.95,.7,2.86),(1.95,.7,2.86),(0,.7,3.55)],[(0,1,2),(3,5,4),(0,3,4,1),(1,4,5,2),(2,5,3,0)]),st,par=C0,bev=.02);plane((0,-.22,1.40),.95,1.65,mat('daravaza','#FFB56A',emit=1.2),UP,C0)
    FL=[];cs=mat('case',rough=.7,img='case.png');cb=mat('casb','#B08E5C',.8);wh=mat('kagaz','#E9DFC8',.8)
    for q in range(16):
        sd=-1 if q%2 else 1;e=empty();card(1.15,.80,.03,cs,cb,cb,(.02,)*4,(0,0,.055),par=e);card(1.10,.75,.09,wh,wh,wh,(.0,)*4,par=e);FL.append((e,sd,q//2,q))
    hm=empty();wd_=wood('hattha','#4A2210','#8A4A22',(3,3,1.2),.25,.7);cyl((0,0,0),.24,.62,wd_,48,(0,0,0),.05,hm);[cyl((0,0,x),.255,.05,gold(),48,(0,0,0),.01,hm) for x in(-.2,.2)];tube((0,0,0),(1.7,0,0),.065,wd_,hm);sb_=lathe((0,-1.55,0),[(.50,0),(.50,.10),(.42,.17),(.36,.18)],wd_,64)
    area((-3.5,-4.5,4.5),(0,0,1.2),2.2,430,'#FFE6C8');area((3.8,-3,3),(0,0,1.2),1.4,230,'#FF6040');area((0,4.4,5.4),(0,1,1.6),2.6,420,'#FF5038',sy=.6);em=embers(90,((-3,-3,0),(3,5,4)),5);ht=W(4,17);sp=sparks(180,(0,-1.55,.25),6,(1.5,5));fl=flash((0,-2.2,1.2),'#FF6040')
    def anim(f):
        for e,sd,l,q in FL:t=2+q*3.0;v=cl((f-t)/7);h=(1-v)**2;e.location=(sd*(1.32+.03*math.sin(q*2.3)),-1.15,.07+l*.125+3.4*h);e.rotation_euler=(.3*h,.4*h*sd,sd*-.12+.10*math.sin(q*1.7)+h);[setattr(z,'hide_render',f<t) for z in e.children]
        a=ez((f-ht+16)/9);b=ei((f-ht+5)/5);k=max(0,f-ht);on=f>=ht;an=1.15*a*(1-b)+.10*math.exp(-k/4)*abs(math.sin(k*.6))*on;hm.location=(-.25,-1.55,.50+an*.85);hm.rotation_euler=(0,an*.55,0)
        sp((f-ht)/30);fl.energy=260*math.exp(-k/5)*on;em(f);r=random.Random(f);sh=.08*math.exp(-k/4)*on;look(Vector((-.5+.011*f,-8.9+.006*f,1.95))+Vector((r.uniform(-1,1),0,r.uniform(-1,1)))*sh+hand(f,.01),(0,0,1.85),50,5.6,(0,-.6,1.0))
if SHOT=='Q1':
    studio();halo(2.4);h=empty();q=empty((0,0,0),UP,h);r=empty(par=q);r.scale=(1.42,)*3;b=mat('phbody','#0B0B0E',.18,.6,coat=1);e=mat('phedge','#B9BCC4',.22,1);card(1.14,2.30,.10,b,b,e,(.17,)*4,par=r);a0=card(1.06,2.184,.004,mat('ch0',rough=.12,img='ch0.png',emit=.9),b,b,(.12,)*4,(0,0,.054),par=r);a1=card(1.06,2.184,.004,mat('ch1',rough=.12,img='ch1.png',emit=.9),b,b,(.12,)*4,(0,0,.054),par=r)
    dl=mat('dil','#FF2A4A',.2,coat=1,emit=.6);HT=[]
    for i in range(12):
        N=40;V=[(16*math.sin(t)**3/17,(13*math.cos(t)-5*math.cos(2*t)-2*math.cos(3*t)-math.cos(4*t))/17) for t in np.linspace(0,2*PI,N,endpoint=False)];v=[(x,0,-.0+y) for x,y in V]+[(x*.0,-.42,.0) for x,y in V[:1]]+[(0,.42,0)];o=add(mesh(v,[(j,(j+1)%N,N) for j in range(N)]+[((j+1)%N,j,N+1) for j in range(N)]),dl,sm=True);d=o.modifiers.new('s','SUBSURF');d.levels=d.render_levels=1;HT.append((o,random.choice((-1,1))*random.uniform(.95,1.45),random.uniform(.10,.22),i*5))
    b2=empty((-1.05,-.55,.62),(PI/2-.1,0,.35));oldbook(b2,.62);gaddi(None,.62,(1.05,-.55,.10),(0,0,-.3));gaddi(None,.62,(1.05,-.55,.25),(0,0,-.2));area((-4,-5,5),(0,0,1.8),2.5,430,'#FFE6C8');area((4,-3,3),(0,0,1.8),1.2,240,'#FF9A70');area((0,4,6),(0,0,1.8),3,520,'#FF5038',sy=.8);em=embers(120,((-3,-4,0),(3,5,5)),7);sd=W(5,4);sp=sparks(220,(.2,-.3,2.2),5,(2,5.5),'#8FD0FF',.012)
    def anim(f):
        v=bk((f+4)/13);h.location=(0,0,-1.4+3.35*v);h.rotation_euler=(.03*math.sin(f*.07),0,-.9*(1-v)+.12*math.sin(f*.05));on=f>=sd;a0.hide_render=on;a1.hide_render=not on;k=f-sd;r.scale=(1.42*(1+.05*math.exp(-max(0,k)/4)*math.cos(k*.7)*on),)*3;sp(k/30)
        for o,x,s,d in HT:z=(f-sd-d*.8)/40;o.hide_render=not(0<z<1);o.location=(x+.15*math.sin(f*.12+x*5),-1.0,1.4+2.8*z);o.scale=(s*min(1,z*6)*(1-cl((z-.8)/.2)),)*3;o.rotation_euler=(0,0,.4*math.sin(f*.1+x))
        em(f);look(Vector((-.4+.010*f,-8.1+.005*f,1.9))+hand(f,.012),(0,0,2.0),50,5,(0,0,1.8))
if SHOT=='Q2':
    studio();halo(2.4);g=gold();R_=[];Zs=(3.45,2.15,.85)
    for i,z in enumerate(Zs):
        d=txt(str(i+1),'roboto.ttf',.95,.22,g,.018,loc=(-1.12,0,z),wt=900);o=empty((-.18,0,z));q=empty((0,0,0),UP,o);n='r%d'%(i+1);k_=mat('kinara','#EADFD0',.8);card(1.05,1.05,.14,mat(n,rough=.32,coat=.5,img=n+'.png'),k_,k_,(.10,)*4,par=q);R_.append((d,o,z,i))
    area((-4,-5,5),(0,0,2),2.5,430,'#FFE6C8');area((4,-3,3),(0,0,2),1.2,220,'#FF9A70');area((0,4,6),(0,0,2),3,520,'#FF5038',sy=.8);area((0,-9,3),(0,0,2),2.5,200,'#FFE2B0');em=embers(130,((-3,-4,0),(3,5,5)),9);T_=[1,8,15];S_=[sparks(70,(-.6,-.1,z),20+i,(1,3.4),r=.009) for i,z in enumerate(Zs)]
    def anim(f):
        for (d,o,z,i),t in zip(R_,T_):u=cl((f-t+4)/7);s=max(.001,bk((f-t+3)/8));d.location=(-1.12-3*(1-u)**2,0,z);d.rotation_euler=(PI/2,0,.10*math.sin(f*.06+i));o.scale=(s,)*3;o.rotation_euler=(0,0,.25*math.sin(f*.05+i*1.3)+2.2*(1-eo((f-t)/14)));S_[i]((f-t-2)/30)
        em(f);look(Vector((-.3+.007*f,-8.3+.005*f,2.1))+hand(f,.01),(.12,0,2.0),50,5.6,(0,0,2))
