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


EXP={"P5":.8,"N1":.35,"INT":.75,"D1":.55,"D2":1.25,"D3":1.1,"D4":1.0}[SHOT]
def fr(i,k):return int(round(L_[i]['w'][k][1]*30))
F0=json.load(open('cuts.json')).get(SHOT,0);W=lambda i,k:fr(i,k)-F0
def gaddi(par=None,s=1,loc=(0,0,0),rot=(0,0,0)):   # note ki gaddi 1.5 x .68 x .2
    r=empty(loc,rot,par);r.scale=(s,)*3;sd=mat('nside',rough=.8,img='noteside.png');nt=mat('note',rough=.65,img='note.png',bump=.08,scale=60);card(1.5,.68,.20,nt,nt,sd,(0,)*4,par=r)
    for q in range(3):card(1.5,.68,.006,nt,nt,sd,(0,)*4,(random.uniform(-.015,.015),random.uniform(-.012,.012),.105+q*.007),(0,0,random.uniform(-.012,.012)),r)
    box((0,0,0),(.26,.70,.225),mat('patti','#F2E9D2',.7),.004,par=r);return r
def scanner(par=None):
    r=empty(par=par);dk=mat('plastik','#1B1D22',.32,coat=.5,bump=.03,scale=90);box((0,0,.17),(1.25,1.65,.34),dk,.09,par=r);box((0,.18,.345),(.98,1.12,.03),mat('kaanch','#06281A',.05,coat=1,emit=0),.02,par=r);gl=card(.92,1.06,.004,mat('kgl','#0A8A4C',.1,coat=1,emit=.45),mat('kgl'),mat('kgl'),(.03,)*4,(0,.18,.364),par=r);box((0,-.62,.35),(.55,.12,.03),mat('led','#35FF7A',emit=12),.01,par=r);return r,gl
def chhaap(par=None,w=.86):
    m=bpy.data.materials.new('fp');m.use_nodes=True;N,L=m.node_tree.nodes,m.node_tree.links;t=N.new('ShaderNodeTexImage');t.image=bpy.data.images.load(T+'fp.png',check_existing=True);t.image.colorspace_settings.name='Non-Color';a=N.new('ShaderNodeBsdfTransparent');e=N.new('ShaderNodeEmission');e.inputs[0].default_value=hx('#7DFFC0');e.inputs[1].default_value=9;x=N.new('ShaderNodeMixShader');L.new(t.outputs[0],x.inputs[0]);L.new(a.outputs[0],x.inputs[1]);L.new(e.outputs[0],x.inputs[2]);L.new(x.outputs[0],N['Material Output'].inputs[0]);return plane((0,0,0),w,w*1.3,m,par=par),e

def kata(par,m,s=1):
    for a in(PI/4,-PI/4):box((0,0,0),(.13*s,.12*s,.95*s),m,.025,(0,a,0),par)
def chowki(par):   # chhota gaon ka dakghar, 1.5 chauda
    w=mat('deewar','#EFE3C8',.8,bump=.3,scale=20,var=.10);r_=mat('lalpatti','#B5181E',.45,coat=.2,bump=.08,scale=30);kp=mat('khaprail','#A2482A',.75,bump=.6,scale=20,var=.3);e=empty(par=par);box((0,0,.06),(1.7,1.35,.12),mat('chabutra','#A99A86',.8,bump=.3,scale=14,var=.2),.02,par=e);box((0,.1,.52),(1.45,.95,.85),w,.02,par=e);box((0,.1,.20),(1.47,.97,.16),r_,.005,par=e)
    for s in(-1,1):
        box((0,.1+s*.33,1.10),(1.72,.86,.05),kp,.01,(-s*.55,0,0),e)
        for q in range(13):tube((-.84+q*.14,.1+s*.70,.90),(-.84+q*.14,.1+s*.02,1.33),.028,kp,e)
    add(mesh([(-.72,-.37,.94),(-.72,.57,.94),(-.72,.1,1.24),(.72,-.37,.94),(.72,.57,.94),(.72,.1,1.24)],[(0,1,2),(3,5,4)]),w,par=e)
    box((0,-.38,.44),(.34,.03,.64),wood('darwaza','#3A2412','#6E4526',(1,1,5),.5,.2),.01,par=e);plane((0,-.398,.44),.27,.56,mat('daravaza','#FFB56A',emit=2.2),UP,e)
    for x in(-.48,.48):plane((x,-.379,.55),.26,.28,mat('andar','#FFC98A',emit=2.0),UP,e);box((x,-.39,.39),(.32,.05,.03),r_,.004,par=e)
    box((0,-.47,.90),(1.10,.04,.24),r_,.008,par=e);plane((0,-.494,.90),1.06,.20,mat('hutb',rough=.4,coat=.3,img='hut.png',emit=.35),UP,e);return e
if SHOT=='N1':
    sky(8,205,.13);dakghar();letterbox(-3.9,-4.3,s=1.15)
    box((0,-4.2,-.02),(40,3.2,.16),mat('footpath','#B9B0A2',.8,bump=.35,scale=14,var=.15),.01);box((0,-14,-.12),(80,16.5,.2),mat('sadak','#2B2B2E',.30,bump=.35,scale=40,var=.2,coat=.5),0);box((0,30,-.1),(120,60,.1),mat('zameen','#6E6248',.9,var=.3,scale=3),0)
    for i in range(34):box((-17+i*1.03,-5.86,.03),(1.0,.18,.2),mat('kala_p','#1c1c1e',.7) if i%2 else mat('safed_p','#E9E6DC',.7),.01)
    for x,y,h,r in((-8.6,2,6.5,2.6),(8.8,1,7,2.8),(-12,8,9,3.6),(12.5,9,9,3.6),(3,13,10,4)):tree(x,y,h,r,8000)
    for s in(-1,1):leaves((s*7.4,-1.3,.6),(1.2,.5,.6),2600,mat('p1','#4C8432',.5,var=.3,scale=6),.06)
    g=gold();a=txt('4','roboto.ttf',3.1,.62,g,.05,loc=(0,0,0),wt=900);b=txt('बदलाव','baloo.ttf',1.32,.42,g,.03,loc=(0,0,0));pa,pb_=empty(),empty();a.parent=pa;b.parent=pb_
    area((-6,-13,6),(0,-6,2.4),4,700,'#FFD9A0');area((6,-12,4),(0,-6,2.4),3,300,'#FF9A60');area((0,-15,2.4),(0,-6,2),3.5,260,'#FFF0D0');sp=sparks(420,(0,-6.6,2.2),2,(4,11),r=.03);s2=sparks(260,(0,-6.6,.3),7,(3,8),r=.025);fl=flash((0,-8.5,2.5),'#FFC070');fl.shadow_soft_size=.6;t1,t2=4,15;em=embers(150,((-5,-11,0),(5,-3,6)),5,r=.012)
    def anim(f):
        for p,t,z in((pa,t1,3.05),(pb_,t2,.98)):
            u=cl((f-t+5)/6) if t>6 else cl((f+2)/6);k=max(0,f-t-1);p.location=(0,-6.4-4.5*(1-u)**2,z+5*(1-u)**2+.10*math.exp(-k/4)*abs(math.sin(k*.8))*(k>0));p.rotation_euler=(-.7*(1-u),0,.5*(1-u)+.07*math.sin(f*.05));[setattr(q,'hide_render',f<t-5) for q in p.children]
        sp((f-t1-1)/30);s2((f-t2-1)/30);fl.energy=2600*math.exp(-max(0,f-t1)/4)*(f>=t1)+1800*math.exp(-max(0,f-t2)/4)*(f>=t2);em(f);r=random.Random(f);sh=.12*math.exp(-max(0,f-t1)/4)*(f>=t1)+.10*math.exp(-max(0,f-t2)/4)*(f>=t2)
        d=18.6-1.3*eo(f/18)-.5*ez(f/106);look(Vector((.9*math.sin(f*.018-.3),-d,2.1))+Vector((r.uniform(-1,1),0,r.uniform(-1,1)))*sh+hand(f,.02),(0,-2,3.35),42,6,(0,-6.4,2.5),.01*math.sin(f*.05))
if SHOT=='INT':
    world('#2A1C14',.5);w=mat('dee2','#F0E4CC',.7,bump=.15,scale=18,var=.06);r_=mat('lalpatti','#A5141B',.35,coat=.4,bump=.04,scale=30);wd_=wood('kaath','#5A3018','#9A5E34',(1,5,1),.3,.5);gl=mat('kaanch2','#9FC4CC',.04,trans=.85,ior=1.2);k=mat('dhatu','#C9C2B4',.25,1)
    # farsh ki tile
    for i in range(-5,6):
        for j in range(-5,8):box((i*.9,j*.9-3,-.02),(.885,.885,.04),mat('tile1','#D9C9AC',.16,coat=.7,var=.08,scale=4) if (i+j)%2 else mat('tile2','#B98D72',.16,coat=.7,var=.08,scale=4),.006)
    box((0,4.6,3),(12,.2,6.4),w,.0);[box((s*4.3,1.0,3),(.2,8,6.4),w,.0) for s in(-1,1)];box((0,4.45,.7),(12,.08,1.4),r_,.01);box((0,1,6.2),(12,9,.1),mat('chhat','#EFE7D8',.8),0)
    box((0,2.35,.62),(7.6,.75,1.24),r_,.03);box((0,2.30,1.28),(7.8,.95,.09),wd_,.02);box((0,1.95,.10),(7.62,.05,.2),mat('kala_p','#1c1c1e',.5),.005)
    for x in(-2.5,0,2.5):box((x,1.965,.68),(2.2,.03,.80),mat('cream','#F3E6C6',.5),.01);box((x,1.945,.68),(2.0,.02,.62),r_,.008)
    for x in(-3.75,-1.25,1.25,3.75):box((x,2.3,2.15),(.10,.10,1.7),k,.01)
    for x,n in((-2.5,'w1'),(0,'w2'),(2.5,'w3')):box((x,2.3,2.02),(2.36,.02,1.35),gl,0);box((x,2.3,3.05),(2.5,.14,.56),wd_,.02);plane((x,2.22,3.05),2.1,.46,mat(n,rough=.4,img=n+'.png',emit=.5),UP)
    box((0,2.3,3.42),(7.8,.3,.12),r_,.02);box((0,2.2,3.95),(6.2,.12,.98),r_,.02);plane((0,2.13,3.95),6.0,.90,mat('sgn',rough=.35,coat=.4,img='sign.png',emit=.5),UP)
    for i in range(10):   # khaane
        for j in range(4):
            x=-3.6+i*.8;z=1.6+j*.62;box((x,4.35,z),(.76,.3,.58),wd_,.01);box((x,4.19,z),(.66,.02,.48),mat('andh','#2A170C',.9),0)
            for q in range(random.randint(1,4)):box((x-.2+q*.14,4.15,z-.06),(.09,.2,.34),mat('ptr%d'%(q%3),['#F4EBD6','#D9C08E','#C9DCEB'][q%3],.8),.003,(0,random.uniform(-.1,.1),0))
    random.seed(8)
    for i in range(9):sx,sy,sz=[random.uniform(.28,.6) for _ in range(3)];box((random.choice((-3.55,3.55))+random.uniform(-.2,.2),random.uniform(.6,1.5),sz/2+(.5 if i>5 else 0)),(sx,sy,sz),mat('gatta%d'%(i%2),['#B98A54','#A57642'][i%2],.85,bump=.2,scale=20),.01,(0,0,random.uniform(-.3,.3)))
    letterbox(-3.35,-.2,s=1.25)
    for x in(-2.4,0,2.4):box((x,1.2,6.05),(1.7,.28,.08),mat('tube','#FFF4E0',emit=14),.02)
    for x in(-2.4,0,2.4):area((x,.4,5.9),(x,1.6,0),1.8,150,'#FFEFD6')
    area((0,-7,4.5),(0,1.5,1.5),4,260,'#FFE8CC');area((0,3.9,5.6),(0,4.3,2),3,90,'#FFDDB0',sy=.4)
    def anim(f):look((0,-8.6,2.25),(0,2,2.55),34,2.4,(0,-3.2,1.2))
if SHOT=='D1':
    mez('#2E4A22','#3F6B2E');_m.pop('mez',None);world('#6FAFE0',.55);ms=mat('ghaas','#4E7A34',.85,bump=.7,scale=16,var=.3);box((0,1.0,-.06),(14,12,.2),ms,.02);H_=[];XS=((-.95,-.35),(1.0,.95),(-.80,2.45));cam.shift_y=-.16
    for (x,y),rz in zip(XS,(.22,-.25,.20)):e=empty((x,y,.04),(0,0,rz));chowki(e);H_.append(e)
    rd=mat('kachcha','#B08A5C',.9,bump=.5,scale=14,var=.2)
    def sadak(p,q):
        p,q=Vector(p),Vector(q);d=q-p;box(tuple((p+q)/2),(d.length,.34,.02),rd,.005,(0,0,math.atan2(d.y,d.x)))
    sadak((-.9,-1.15,.05),(1.0,.10,.05));sadak((1.0,.10,.055),(-.75,1.62,.055));sadak((-.9,-1.15,.042),(-1.6,-4.5,.042))
    gr=[mat('p0','#2F5D22',.5,var=.3,scale=6),mat('p1','#4C8432',.5,var=.3,scale=6)]
    for i in range(18):x,y=random.choice((-1,1))*random.uniform(2.1,4.2),random.uniform(-.8,6.5);h=random.uniform(.35,.8);tube((x,y,0),(x,y,h),.04,mat('chhaal','#5A4230',.9));leaves((x,y,h+.22),(.34,.34,.30),700,gr[i%2],.05)
    pb0=empty();pi_=empty((0,0,0),UP,pb0);oldbook(pi_,.62);gm=mat('hara','#18C060',.2,coat=1,emit=.9);lm=mat('laalx','#E01020',.25,coat=1,emit=.8);KX=[]
    for (x,y) in XS[1:]:e=empty((x,y-.72,1.15));kata(e,lm,.72);KX.append(e)
    TK=[]
    for (x,y) in XS:e=empty();tick(e,gm,.62);TK.append((e,x,y))
    wire=mat('taar','#58FFA0',emit=14);AR=[]
    for (p,q) in((0,1),(1,2),(0,2)):
        pts=[]
        for i in range(25):u=i/24;x=XS[p][0]+(XS[q][0]-XS[p][0])*u;y=XS[p][1]+(XS[q][1]-XS[p][1])*u;pts.append((x,y-.1,1.35+.62*math.sin(PI*u)))
        AR.append([tube(pts[i],pts[i+1],.022,wire) for i in range(24)])
    area((-4,-4,5),(0,.4,.4),2.6,420,'#FFE6C0');area((4,-3,4),(0,.4,.4),2.5,190,'#CFE0FF');area((0,5,4),(0,1,.6),3,260,'#FFC890');g2_=[gaddi(None,.42) for _ in range(3)];sp=sparks(220,(0,.6,1.6),4,(1.5,5),'#7DFFC0',.012,-2,16);t1,t2,tn,te=W(2,6),W(2,7),W(2,13),W(2,16)
    def hop(a,b,u,h=.9):return tuple(p+(q-p)*u for p,q in zip(a,b))[:2]+(a[2]+(b[2]-a[2])*u+h*math.sin(PI*u),)
    def anim(f):
        A0=(-.80,-1.40,.50);B0=(.55,-.20,.55);C0=(1.0,-.12,.50);D0=(-.72,1.40,.52)
        if f<t1+14:p=A0
        elif f<t1+26:p=hop(A0,B0,ez((f-t1-14)/12),.5)
        elif f<t1+40:p=hop(B0,A0,eo((f-t1-26)/14),.35)
        elif f<tn+5:p=A0
        elif f<tn+21:p=hop(A0,C0,ez((f-tn-5)/16),.9)
        elif f<te+6:p=C0
        elif f<te+22:p=hop(C0,D0,ez((f-te-6)/16),.9)
        else:p=D0
        pb0.location=(p[0],p[1],p[2]+.03*math.sin(f*.15));pb0.rotation_euler=(-.15,0,.12*math.sin(f*.08));sc=max(.01,bk((f+5)/10));pb0.scale=(sc,)*3
        for i,e in enumerate(KX):u=bk((f-t2+2-i*3)/8)*(1-ez((f-tn+1)/5));e.scale=(max(.001,u*(1+.18*math.exp(-max(0,f-t1-26)/5)*(f>t1+25)*(i==0))),)*3;e.rotation_euler=(0,0,.15*math.sin(f*.1+i))
        for j,ar in enumerate(AR):
            n=int(24*ez((f-tn-1-j*3)/12))
            for i,o in enumerate(ar):o.hide_render=i>=n
        for i,(e,x,y) in enumerate(TK):u=bk((f-tn-7-i*4)/9) if f>tn+7+i*4 else .001;e.scale=(max(.001,u),)*3;e.location=(x+.05,y-.75,1.45);e.rotation_euler=(0,0,.12*math.sin(f*.1+i))
        for i,o in enumerate(g2_):v=ez((f-te-20-i*3)/9);o.location=(.05+.03*i,1.30,.12+.10*i+.9*(1-v)*(v>0));[setattr(z,'hide_render',v<=0) for z in o.children]
        sp((f-tn-3)/30);look(Vector((-.25+.003*f,-7.6+.006*f,5.2))+hand(f,.006),(.02,.75,.45),48,8,(0,.4,.6))
if SHOT=='D2':
    mez('#2A130A','#643820');sl=paper(2.3,1.48,mat('slip',rough=.7,img='slip.png',bump=.05,scale=80));bend(sl,lambda x,y:(x,y,.02+.006*math.sin(x*2)));sl.location=(-.1,-.1,0);sl.rotation_euler=(0,0,.05);P=pen();lm=mat('laalx','#E01020',.25,coat=1,emit=.8);X=empty();kata(X,lm,1.5);X.rotation_mode='XYZ';coins(1.55,.75,6);b=empty((-1.75,.9,.03),(0,0,.4));oldbook(b,.75);blot=[box((0,0,0),(1,.022,.006),mat('syahi','#14389C',.5),0) for _ in range(3)]
    area((-3,2.5,3.6),(0,0,0),1.8,260,'#FFE3BE');area((3,-2.5,4),(0,0,0),2.4,120,'#CFE0FF');tx=W(3,5)
    def anim(f):
        y=[.28,.04,-.19];i=min(2,int(max(0,f-6)/12));u=cl(((f-6)%12)/10) if f>6 else 0;px=.02+.85*u
        for q,o in enumerate(blot):v=cl((f-6-q*12)/10);w=max(.001,.80*v);o.scale=(w,1,1);o.location=(-.02+w/2,y[q]-.055+.0,.032);o.rotation_euler=(0,0,.05);o.hide_render=v<=0
        o_=ez((f-tx+4)/8);P.location=(px+.40+2*o_,y[i]-.10+.03*math.sin(f*1.6),.26+.8*o_);P.rotation_euler=(0,.42,PI-.5)
        a=cl((f-tx+5)/6);k=max(0,f-tx-1);X.location=(0,-.25-.6*(1-a),.30+2.4*(1-a)**2);X.rotation_euler=(-PI/2+.0,0,.1);X.scale=((1+.1*math.exp(-k/4)*(k>0)),)*3;[setattr(z,'hide_render',f<tx-5) for z in X.children]
        r=random.Random(f);sh=.04*math.exp(-k/4)*(f>tx);look(Vector((.3-.006*f,-3.3,3.6))+Vector((r.uniform(-1,1),0,r.uniform(-1,1)))*sh+hand(f,.006),(-.05,.0,0),38,5.6,(0,-.1,0));cam.shift_y=-.13
if SHOT=='D3':
    mez('#3B2012','#8A5630');dk=mat('plastik','#1B1D22',.35,coat=.4,bump=.03,scale=90);al=mat('alu','#C4C7CE',.28,1);S_=[]
    box((0,-.35,.05),(2.9,1.9,.09),al,.04)
    for w in range(5):
        for q in range(13):box((-1.2+q*.2,-.05-.0+w*.17-.15,.10),(.17,.145,.03),mat('key','#2A2D35',.45),.012)
    box((0,-.95,.097),(.9,.5,.01),mat('pad','#AEB2BA',.3,.8),.004);sc=empty((0,.62,.08),(-.22,0,0));box((0,.04,.98),(2.95,.07,1.92),al,.04,par=sc)
    for q in range(3):S_.append(plane((0,-.002-.001*q,.98),2.78,1.7375,mat('net%d'%q,rough=.25,img='net%d.png'%q,emit=1.15),UP,sc))
    lathe((1.95,.1,0),[(.16,0),(.17,.42),(.155,.42),(.15,.05)],mat('mug','#B5181E',.2,coat=1),64);b=empty((-2.05,-.3,.03),(0,0,.3));oldbook(b,.8);gm=mat('hara','#18C060',.2,coat=1,emit=.9);tk=empty();tick(tk,gm,1.0);sp=sparks(200,(1.1,.3,1.6),4,(1.2,4),'#7DFFC0',.012,-2,16)
    area((-3.5,-1.5,4),(0,0,.5),1.8,220,'#FFE3BE');area((3,-3,3.8),(0,0,.5),2.4,110,'#CFE0FF');area((-.5,4,3),(0,.6,0),2.5,120,'#FFC890');t1,t2=W(4,11),W(4,15)
    def anim(f):
        st=0 if f<t1 else 1 if f<t2 else 2
        for q,o in enumerate(S_):o.hide_render=q!=st
        k=f-t2;s=max(.001,bk(k/8)) if k>0 else .001;tk.scale=(s,)*3;tk.location=(.95,-.25,1.72);tk.rotation_euler=(-.2,0,.12*math.sin(f*.1));sp(k/30);u=ez(f/50);look(Vector((-.7+.9*u,-5.6+.7*u,2.7-.2*u))+hand(f,.006),(.10,.25,.92),34,5.6,(0,.5,1));cam.shift_y=-.13
if SHOT=='D4':
    world('#03101C',1);plane((0,0,0),80,80,mat('farsh','#06192A',.10,coat=1,bump=.02,scale=3));n=60;v=[(30*math.sin(a),6+18*math.cos(a)*.9,z) for z in(0,24) for a in np.linspace(-1.5,1.5,n)];add(mesh(v,[(i,i+1,n+i+1,n+i) for i in range(n-1)]),mat('parda2','#0A2A44',.85),sm=True);halo(2.2,2300,'#2FA8FF',600);K_=[]
    for q,(n_,x) in enumerate((('c1',-.93),('c2',.93))):
        e=empty((x,0,0));card(1.7,1.9,.05,mat(n_,rough=.55,img=n_+'.png'),mat('kagaz','#E9DFC8',.8),mat('kagaz'),(.03,)*4,(0,0,1.02),(PI/2-.12,0,0),e);box((0,.16,.95),(1.7,.03,1.86),mat('gatta','#8E1318',.6),.01,(.10,0,0),e);[torus((-.68+i*.17,.04,1.97),.06,.011,mat('steel','#D8D8DC',.18,1),(0,PI/2,0),e) for i in range(9)];K_.append((e,x,q))
    area((-3.4,-4.5,5),(0,0,1.0),2.2,430,'#EAF6FF');area((3.6,-3.2,3.2),(0,0,1.0),1.5,220,'#7CC8FF');area((0,3.6,5.2),(0,0,1.4),2.6,520,'#6FD0FF',sy=.8);em=embers(150,((-3,-4,0),(3,5,4)),3,'#DFF4FF',.009,9);T_=[W(5,15),W(5,20)];P_=[sparks(170,(x,-.3,.3),30+q,(1.5,6),'#BFEAFF',.014,-3,14) for q,x in enumerate((-.93,.93))]
    def anim(f):
        sh=0
        for e,x,q in K_:t=T_[q];u=cl((f-t+5)/6);k=max(0,f-t-1);e.location=(x,-2.5*(1-u)**2,3.5*(1-u)**2+.06*math.exp(-k/3)*abs(math.sin(k*.9))*(k>0));e.rotation_euler=(.5*(1-u),0,-.16*(x/1.15)+.6*(1-u)+.03*math.sin(f*.08+q));[setattr(z,'hide_render',f<t-5) for z in e.children];P_[q]((f-t-1)/30);sh+=.05*math.exp(-k/4)*(f>t)
        em(f);r=random.Random(f);look(Vector((-.2+.008*f,-6.6,1.5))+Vector((r.uniform(-1,1),0,r.uniform(-1,1)))*sh+hand(f,.01),(0,0,.98),37,5.6,(0,0,1));cam.shift_y=-.13

if SHOT=='P5':
    mez('#2A130A','#643820');sc,gl=scanner();sc.scale=(1.25,)*3;fp,em_=chhaap(sc,.84);dk=mat('plastik');ln=box((0,0,0),(.94,.016,.010),mat('scan','#B8FFD8',emit=45),0,par=sc);g1=gold();t2=empty();gm=mat('hara','#18C060',.2,coat=1,emit=.9);tick(t2,gm,1.0);q=gaddi(None,.95,(-1.35,1.75,.13),(0,0,.35));gaddi(None,.95,(-1.30,1.78,.34),(0,0,.22));b=empty((1.15,1.75,.03),(0,0,-.35));oldbook(b,.9)
    area((-3,2.5,3.6),(0,0,0),1.8,230,'#FFE3BE');area((3,-2.5,4),(0,0,0),2.4,110,'#CFE0FF');area((1,4,2),(0,.6,0),2,80,'#FFC890');fl=flash((0,0,1.0),'#50FF90');pr=8;ok=pr+22;sp=sparks(260,(0,.2,.6),4,(1.2,4),'#7DFFC0',.010,-2,16)
    def anim(f):
        a=ei((f-pr+6)/8);k=max(0,f-pr-2);on=f>=pr+2;fp.location=(0,.18,.375+1.25*(1-a)+.0);fp.rotation_euler=(.55*(1-a),0,.5*(1-a)+(.10*math.sin(f*.12))*(1-a));em_.inputs[1].default_value=4+9*(on)*math.exp(-k/6)+3*on
        y=.18+.50*math.cos((f-pr)*.42);ln.hide_render=not(pr<=f<ok);ln.location=(0,y,.385);done=f>=ok;kk=max(0,f-ok);s=max(.001,bk(kk/8)) if done else .001;t2.scale=(s,)*3;t2.location=(.95,.1,1.35);t2.rotation_euler=(-.55,0,.1*math.sin(f*.1));fl.energy=(40 if on else 6)+160*math.exp(-kk/5)*done;sp((f-ok)/30)
        r=random.Random(f);sh=.03*math.exp(-k/4)*on;look(Vector((.5-.008*f,-4.4+.2*ez(f/50),4.3-.5*ez(f/50)))+Vector((r.uniform(-1,1),0,r.uniform(-1,1)))*sh+hand(f,.006),(0,.42,.35),50,5.6,(0,.1,.4));cam.shift_y=-.16
