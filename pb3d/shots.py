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
if SHOT=='H':
    studio();P=empty((0,14,0));P.scale=(.72,)*3;dakghar(P,.6);area((-9,3,9),(0,14,3),5,1500,'#FFB070');area((9,4,7),(0,14,2),4,800,'#FF6A50')
    o=empty((0,0,1.75));o.rotation_euler=(0,0,0);oi=empty((0,0,0),UP,o);oldbook(oi,1.5);n=empty((0,0,1.75));ni=empty((0,0,0),UP,n);nb,hg=book(ni,s=1.14)
    area((-3.2,-4.5,5),(0,0,1.7),2.2,330,'#FFE2C4');area((3.6,-2.5,3.2),(0,0,1.6),1.4,210,'#FF8A70');area((0,3.4,5.5),(0,0,1.6),2.4,420,'#FF5A3C',sy=.7);area((0,-6,.6),(0,0,1.6),2,45,'#FFD9B0')
    sp=sparks(420,(0,0,1.75),2,(3,9),r=.017);sp2=sparks(160,(0,-.2,1.75),9,(1.5,5),'#FF5A20',.013);em=embers(150,((-3,-4,0),(3,6,5)));ring=torus((0,0,1.75),1,.012,mat('ring','#FFC060',emit=30),UP);ring2=torus((0,0,.012),1,.02,mat('ring'));fl=flash((0,-1.2,1.9));f0,f1=52,92
    yaw=lambda f:2*PI*3*ez((f-f0)/(f1-f0));sw=next(f for f in range(200) if yaw(f)>=2.5*PI)
    def anim(f):
        j=wd(0,6);jolt=math.exp(-max(0,f-j)/5)*(f>=j);y=yaw(f);s=1+.10*math.sin(PI*cl((f-f0)/(f1-f0)))
        o.rotation_euler=(.05*math.sin(f*.07),.10*math.sin(f*.05+.4)+.10*jolt*math.sin(f*2.2),-.42+.62*ez(f/46)+y);o.location=(0,0,1.75+.05*math.sin(f*.09)+.0*jolt);o.scale=(s,)*3
        v=f>=sw
        for q in o.children_recursive:q.hide_render=v
        for q in n.children_recursive:q.hide_render=not v
        k=(f-sw)/30;pk=1+.16*math.exp(-max(0,k)*5)*math.cos(k*14);n.scale=(pk*(1.0+.0),)*3;n.location=(0,0,1.75+.04*math.sin(f*.09));n.rotation_euler=(.04*math.sin(f*.07),.03*math.sin(f*.06),y-3*2*PI+(-.12*cl((f-f1)/14)))
        sp(k);sp2(k-.02);em(f);fl.energy=1500*math.exp(-max(0,k)*6)*(k>=0)+500*jolt
        for r_,z in((ring,1.75),(ring2,.012)):r_.hide_render=not(0<=k<.55);q=.4+9*eo(max(0,k)/.6);r_.scale=(q,q,q*(1-cl(k/.55))+.01)
        d=8.7-1.6*eo(f/16)-.35*ez(f/50)-.45*jolt+.35*ez((f-sw)/20);h=hand(f,.02)+Vector((random.Random(f).uniform(-1,1),0,random.Random(f+9).uniform(-1,1)))*.05*math.exp(-max(0,k)*7)*(k>=0)
        look(Vector((.5*math.sin(f*.02),-d,1.55))+h,(0,0,1.80),50,4.5,(0,0,1.75),.02*math.sin(f*.05))
if SHOT=='B1':
    studio();b,hg=book(s=1);b.location=(0,1.9,3.22);b.rotation_euler=(PI/2-.12,0,.1);b.scale=(1.42,)*3;g=gold()
    halo(2.4);a=txt('1 अप्रैल','baloo.ttf',.80,.22,g,.018,loc=(0,0,1.92));c=txt('2027','roboto.ttf',1.12,.30,g,.022,loc=(0,0,.62),wt=900)
    area((-4,-5,5),(0,0,1.2),2.5,480,'#FFE6C8');area((4,-3,3),(0,0,1.2),1.2,300,'#FF9A70');area((0,5,6),(0,0,1.4),3,520,'#FF5038',sy=.8);area((0,-9,1.6),(0,0,1.4),2.5,230,'#FFE2B0');area((0,-3,7),(0,0,1),4,250,'#FFF0D8',sy=.6);em=embers(130,((-3,-4,0),(3,5,5)),7)
    sa=sparks(170,(0,-.1,1.4),4,(1.5,5));sb=sparks(260,(0,-.1,.1),5,(2,6.5));t1,t2=2,17
    def anim(f):
        for o,t0,z in((a,t1,1.92),(c,t2,.62)):
            u=cl((f-t0)/7);k=(f-t0-7)/30;o.location=(0,(1-u)**2*-4.5,z+(1-u)**2*2.2+.05*math.exp(-max(0,k)*8)*math.sin(k*40)*(k>0));o.rotation_euler=(PI/2+(1-u)*1.1,0,(1-u)*.5);o.hide_render=f<t0
        sa((f-t1-7)/30);sb((f-t2-7)/30);em(f);b.rotation_euler=(PI/2-.12+.03*math.sin(f*.06),0,.16-.004*f);sh=.05*(math.exp(-max(0,f-t1-7)/3)*(f>=t1+7)+1.4*math.exp(-max(0,f-t2-7)/3.5)*(f>=t2+7));r=random.Random(f)
        look(Vector((-1.1+.045*f,-8.3+.02*f,1.0+.012*f))+Vector((r.uniform(-1,1),0,r.uniform(-1,1)))*sh+hand(f,.01),(0,0,1.95),50,4.5,(0,.4,1.4))
if SHOT=='B2':
    studio('#120203');b,hg=book(s=1);b.location=(0,0,.05);area((-2.6,1.6,.9),(0,0,0),.7,70,'#FFE8CC',sy=2.2);area((2.4,1.8,1.6),(0,0,0),1.2,60,'#FF9A78');area((0,3.2,2.0),(0,0,0),3,110,'#FFF1DE',sy=.5);area((0,-2.5,3.5),(0,0,0),2,40,'#FFDDC0');em=embers(60,((-1.6,-1.4,.0),(1.6,2.4,1.2)),4,r=.0035);sw_=area((-3,-.6,.5),(0,0,0),.22,14,'#FFFFFF',sy=1.6)
    def anim(f):
        u=f/75;e=ez(u);b.rotation_euler=(0,0,-.10+.16*u);x=-.62+1.25*e
        sw_.location=(-3+6.2*e,-1.2,.7);sw_.rotation_euler=(Vector((x*.4,0,.0))-sw_.location).to_track_quat('-Z','Y').to_euler();em(f)
        p=Vector((x*.75+.12,-1.18+.10*math.sin(u*3),.62+.55*ei(u)))+hand(f,.003);look(p-Vector((0,.9*ei(u),-.5*ei(u))),(x*(1-.7*ei(u)),.02,.07),50,2.0,(x*(1-.7*ei(u)),-.02,.07),.05*(1-u))
def mez(c1='#2E150A',c2='#6A3A1E'):
    world('#1A1410',.6);box((0,0,-.1),(14,12,.2),wood('mez',c1,c2,(.35,2.6,1)),.02)
def pen(par=None,c='#12131A'):
    e=empty(par=par);m=mat('pen'+c,c,.18,coat=1);s=mat('steel','#D8D8DC',.18,1);cyl((0,0,0),.045,1.0,m,32,(0,PI/2,0),.01,e);cyl((.52,0,0),.046,.06,s,32,(0,PI/2,0),.004,e);lathe((.55,0,0),[(.044,0),(.03,.1),(.01,.17),(.004,.2)],s,24,(0,PI/2,0),e);box((-.33,0,.052),(.34,.018,.012),s,.004,(0,0,0),e);return e
def coins(x,y,n,par=None):
    for q in range(n):r=random.Random(q+x);cyl((x+r.uniform(-.02,.02),y+r.uniform(-.02,.02),.012+q*.022),.13,.02,mat('sikka','#D9A441',.25,1),40,(0,0,0),.004)
def kalendar(x,y,r=0,s=1):
    e=empty((x,y,0),(0,0,r));e.scale=(s,)*3;card(.9,1.0,.02,mat('cal',rough=.6,img='cal.png'),mat('kagaz','#E9DFC8',.8),mat('kagaz'),(0,)*4,(0,0,.52),(PI/2-.28,0,0),e);box((0,.2,.40),(.9,.02,.95),mat('kagaz'),.004,(.35,0,0),e);[torus((-.35+q*.1,-.0+.13,1.0),.035,.006,mat('steel','#D8D8DC',.18,1),(0,PI/2,0),e) for q in range(8)];return e
if SHOT=='B3':
    mez();b,hg=book(s=1);k=kalendar(.62,1.95,-.22,1.25);coins(-.95,1.35,7);coins(-.70,1.18,3);P=pen();P.location=(.2,-1.35,.047);P.rotation_euler=(0,0,.35);R_=card(2.3,.26,.012,mat('ruler',rough=.22,img='ruler.png'),mat('steel','#D8D8DC',.18,1),mat('steel'),(.01,)*4)
    e=empty((-.75,2.15,0));letterbox(0,0,e,1.05)
    area((-3,2.5,3.6),(0,0,0),1.6,190,'#FFE3BE');area((3,-2.5,4),(0,0,0),2.4,90,'#CFE0FF');area((1,4,2),(0,.6,0),2,70,'#FFC890');o=wd(1,13)-125
    def anim(f):
        u=bk(f/9);b.location=(0,0,.045+.9*(1-cl(f/7))**2);b.rotation_euler=(0,(1-u)*.5,-.03);R_.location=(4*(1-eo((f-6)/13)),-.60,.012);v=ez((f-o)/22);hg.rotation_euler=(-v*(PI-.10),0,0)
        look(Vector((.35-.5*f/59,-4.7+.25*v,5.0-.2*f/59))+hand(f,.008),(0,.28+.18*v,.1),50,5.6,(0,0,.05))
if SHOT=='C':
    mez('#3B2012','#8A5630');b,hg=book(s=1);dk=mat('plastik','#1B1D22',.35,coat=.4,bump=.03,scale=90);gy=mat('plastik2','#C9CCD2',.4)
    m=empty((.15,2.35,0));box((0,.06,1.55),(2.75,.12,1.78),dk,.03,par=m);sc=plane((0,-.006,1.57),2.6,1.62,mat('mon',rough=.25,img='mon.png',emit=1.5),UP,m);so=plane((0,-.007,1.57),2.6,1.62,mat('monoff',rough=.08,coat=1,img='monoff.png',emit=.3),UP,m);box((0,.12,.45),(.32,.08,.8),dk,.02,par=m);box((0,.1,.03),(1.1,.6,.05),dk,.02,par=m)
    box((1.75,1.0,.05),(.9,2.2,.06),dk,.02);[box((1.42+q*.165,.25+w*.17,.095),(.14,.14,.04),gy,.015) for q in range(5) for w in range(10)]
    g=empty();h_=empty(par=g);box((0,0,.0),(.30,.52,.20),dk,.05,par=h_);box((0,-.262,-.01),(.24,.03,.12),mat('lal_sheesha','#5A0508',.05,coat=1),.01,par=h_);box((0,.24,-.42),(.17,.20,.80),dk,.05,(.28,0,0),h_);led=box((0,-.05,.105),(.07,.10,.02),mat('led','#35FF7A',emit=18),.005,par=h_);ledr=box((0,-.05,.104),(.07,.10,.02),mat('ledr','#FF2A2A',emit=6),.005,par=h_)
    bx,by=-.78,-.317;ln=box((0,0,0),(.42,.006,.003),mat('laser','#FF1010',emit=60),0);tm=bpy.data.materials.new('fan');tm.use_nodes=True;N,L=tm.node_tree.nodes,tm.node_tree.links;t_=N.new('ShaderNodeBsdfTransparent');e_=N.new('ShaderNodeEmission');e_.inputs[0].default_value=hx('#FF1818');e_.inputs[1].default_value=2.2;mx=N.new('ShaderNodeMixShader');mx.inputs[0].default_value=.13;L.new(t_.outputs[0],mx.inputs[1]);L.new(e_.outputs[0],mx.inputs[2]);L.new(mx.outputs[0],N['Material Output'].inputs[0]);fan=add(mesh([(0,0,1),(-.21,0,0),(.21,0,0)],[(0,1,2)]),tm)
    area((-3,.5,3.6),(0,0,0),1.5,170,'#FFE3BE');area((3,-2.5,3.5),(0,0,0),2.4,80,'#CFE0FF');area((-.5,4.5,3),(0,1,0),2.5,90,'#FFC890');fl=flash((bx,by-.2,.6),'#50FF90');s0,s1=wd(2,6)-6,wd(2,8);mo=s1+6;hs=Vector((bx+.10,by+.62,.80))
    def anim(f):
        u=cl(f/15);b.location=(0,0,.045+1.15*math.sin(PI*u)*(1-.15*u)+.05*abs(math.sin((f-15)*.5))*math.exp(-max(0,f-15)/4)*(f>15));b.rotation_euler=(.35*math.sin(PI*u),PI*ez(u),.02)
        d=ez((f-24)/20);up=ez((f-mo-2)/16);g.location=hs+Vector((1.1*(1-d)+2.6*up,.8*(1-d)-.6*up,1.6*(1-d)+1.9*up));h_.rotation_euler=(.78,0,.0)
        on=s0<=f<s1;y=by+.055*math.sin((f-s0)*.55);tip=g.location+Vector((0,-.19,-.19))
        for q in(ln,fan):q.hide_render=not on
        ln.location=(bx,y,.073);fan.data.vertices[0].co=tip;fan.data.vertices[1].co=(bx-.21,y,.073);fan.data.vertices[2].co=(bx+.21,y,.073);fan.data.update()
        ok=f>=s1;led.hide_render=not ok;ledr.hide_render=ok;fl.energy=45*math.exp(-max(0,f-s1)/5)*ok+(3 if on else 0);fl.color=hx('#50FF90' if ok else '#FF2020')[:3];so.hide_render=f>=mo+6
        a=ez((f-8)/30);c=ez((f-mo)/26);p=lerp(lerp((.25,-4.4,4.4),(-.50,-2.0,1.75),a),(-.35,-5.6,2.55),c);t=lerp(lerp((0,.1,.1),(bx+.10,by+.18,.10),a),(.1,1.2,.95),c);look(Vector(p)+hand(f,.004),t,50,3.2 if c<.4 else 5,lerp((bx,by,.07),(.15,2.3,1.5),c) if a>.5 else (0,0,.1))
if SHOT=='D':
    mez('#241009','#54301A');A4=(2.1,2.97);op=mat('order',rough=.75,img='order.png',bump=.10,scale=70);pp=paper(*A4,op);bend(pp,lambda x,y:(x,y,.012+.05*max(0,(x+y*.4-.9))**2+.012*math.sin(x*2+y)));U=lambda u,v:((u-.5)*2.1,(v-.5)*2.97)
    hi=bpy.data.materials.new('hi');hi.use_nodes=True;N,L=hi.node_tree.nodes,hi.node_tree.links;t_=N.new('ShaderNodeBsdfTransparent');t_.inputs[0].default_value=(1,.86,.03,1);L.new(t_.outputs[0],N['Material Output'].inputs[0])
    st=[((.408,.722),.6755,30,17),((.366,.503),.4125,62,16)];H_=[]
    for (a,b_),v,t0,n_ in st:x0,y0=U(a,v);x1,_=U(b_,v);o=plane((x0,y0,.032),1,.062,hi);H_.append((o,x0,x1,y0,t0,n_))
    P=empty();c_=mat('hl','#FFD400',.3,coat=.6);cyl((0,0,.62),.085,.9,c_,40,bev=.02,par=P);cyl((0,0,.14),.06,.10,mat('plastik','#1B1D22',.35),32,par=P);box((0,0,.055),(.05,.03,.11),mat('nib','#FFE100',.6),.005,par=P)
    q=simple(s=.9);q.location=(-1.35,-1.75,.03);q.rotation_euler=(0,0,.5);area((-2.6,2.2,2.6),(0,0,0),1.1,130,'#FFE0B4');area((3,-1,3.5),(0,0,0),2.5,55,'#CFE0FF')
    def anim(f):
        pos=None
        for o,x0,x1,y0,t0,n_ in H_:
            u=ez((f-t0)/n_);o.hide_render=u<=0;w=max(.001,(x1-x0)*u);o.scale=(w,1,1);o.location=(x0+w/2,y0,.034)
            if t0-9<=f<=t0+n_+10:e=eo((t0-f)/9) if f<t0 else ez((f-t0-n_)/10);pos=(x0+w+.02+e*.5,y0-e*.7,.04+e*1.0)
        P.location=pos or (3,-3,3);P.rotation_euler=(.35,.5,0)
        a=ez(f/26);b_=ez((f-46)/20);x1,y1=U(.55,.665);x2,y2=U(.45,.41);p=lerp(lerp((.0,-1.5,3.3),(x1-.08,y1-1.6,2.75),a),(x2+.05,y2-.85,1.12),b_);t=lerp(lerp((0,.78,0),(x1-.08,y1-.05,0),a),(x2,y2,0),b_);look(Vector(p)+hand(f,.004),t,50,3.2,None,-.03+.05*f/98)
if SHOT=='E':
    studio('#140408');mz=wood('mez','#2E150A','#6A3A1E',(.4,2.6,1));cyl((0,0,.10),2.3,.2,mz,96,bev=.03);torus((0,0,.2),2.25,.012,gold())
    ol=empty();oi=empty((0,0,.58),UP,ol);oldbook(oi,.80);nn=empty();ni=empty((0,0,.36),UP,nn);nb,hg=book(ni,s=.78)
    So=[simple(s=.80,new=False) for _ in range(13)];Sn=[simple(s=.78) for _ in range(13)];gm=mat('hara','#18C060',.2,coat=1,emit=.9);t1=empty();tick(t1,gm,1.0);t2=empty();tick(t2,gm,1.0)
    ky=area((-3,-4.5,4.5),(0,0,.9),2.2,300,'#FFE6C8');rd=area((3.2,-2.2,3),(0,0,1),1.4,300,'#FF2018');gr_=area((3.2,-2.2,3),(0,0,1),1.4,0,'#60FFA0');area((0,3.4,4.5),(0,0,1),2.6,320,'#FF7050',sy=.6);halo(2.0);em=embers(70,((-3,-3,0),(3,5,4)),5);nh=wd(4,5);st=wd(4,6)-3;dn=wd(4,10);sp=sparks(220,(0,-.3,1.2),6,(2,5.5),'#70FFB0',.012);th=.045*.8
    def anim(f):
        no=f>=nh;k=(f-nh)/30;ph=ez((f-st)/20);fall=1.18*ei((f-10)/26);lean=fall if not no else 1.18*math.exp(-k*7)*math.cos(k*16)
        c=ez((f-st-8)/(dn-st+16));no_=int(round(11-6*c));nn_=int(round(3+7*c));zo=.2+(11-6*c)*th*ph;zn=.2+(3+7*c)*th
        hop=.22*abs(math.sin(PI*cl((f-dn)/11)));ol.location=(-.80*ph,0,zo+hop);ol.rotation_euler=(-lean,0,.18*ph+.05*math.sin(f*.05));sc_=1.45-.45*ph;ol.scale=(sc_,)*3
        nx=eo((f-st-4)/16);nn.location=(.52+3.6*(1-nx),-.05,zn+hop*(f>dn+3));nn.rotation_euler=(-.05,0,-.20);
        for q in nn.children_recursive:q.hide_render=nx<=0
        for i,s in enumerate(So):s.location=(-.80*ph,.05,.2+th*(i+.5));s.rotation_euler=(0,0,.10*math.sin(i*2.1)+.15);[setattr(x,'hide_render',i>=no_ or ph<.6) for x in s.children]
        for i,s in enumerate(Sn):s.location=(.52+3.6*(1-nx),.0,.2+th*(i+.5));s.rotation_euler=(0,0,.05*math.sin(i*1.7)-.2);[setattr(x,'hide_render',i>=nn_ or nx<=0) for x in s.children]
        for t,x,d in((t1,-.80,0),(t2,.52,4)):
            u=bk((f-dn-d)/10) if f>dn+d else 0;t.scale=(max(.001,u),)*3;t.location=(x,-.35,(1.98 if d==0 else 1.72)+.03*math.sin(f*.1));t.rotation_euler=(0,0,.25*math.sin(f*.08))
        rd.data.energy=0 if no else 420*(.75+.25*math.sin(f*.45));gr_.data.energy=(520*math.exp(-k*2)+110) if no else 0;ky.data.energy=300 if no else 170;sp(k);em(f)
        r=random.Random(f);sh=.05*math.exp(-max(0,k)*7)*no;d=5.6+1.25*ph-.5*ez(f/40)*(1-ph);look(Vector((-.4+.006*f,-d,1.35+.25*ph))+Vector((r.uniform(-1,1),0,r.uniform(-1,1)))*sh+hand(f,.01),(.12*ph,0,1.0-.02*ph),50,4.5,(0,0,1))
if SHOT=='F':
    mez('#2A130A','#643820');cf=mat('cif',rough=.7,img='cif.png',bump=.06,scale=80);af=mat('aof',rough=.7,img='aof.png',bump=.06,scale=80);A_=paper(1.4,1.98,af);X=paper(1.4,1.98,cf);Y=paper(1.4,1.98,af);P=pen();k=kalendar(-.85,2.0,.2,.8);q=simple(s=.72);q.location=(.55,1.85,.03);q.rotation_euler=(0,0,-.12)
    area((-3,2.5,3.6),(0,0,0),2.2,420,'#FFE3BE');area((3,-2.5,4),(0,0,0),2.4,170,'#CFE0FF');t0=wd(5,7)-2;t1=wd(5,8)+1;t2=wd(5,9)+1;d1=sparks(60,(-.74,-.1,.05),3,(.6,2),'#FFE0A0',.005,-2,8);d2=sparks(60,(.74,-.1,.05),4,(.6,2),'#FFE0A0',.005,-2,8)
    def land(o,x,t,f,r):
        o.hide_render=f<t-8;u=cl((f-t+8)/8);h=(1-u)**2;k=max(0,f-t);w=.10*math.exp(-k/5)*abs(math.cos(k*.45))
        o.location=(x,-.1-1.2*h,.012+3.0*h);o.rotation_euler=(-.9*h,.25*h,r+.5*h);bend(o,lambda a,b:(a,b,(w+.5*h)*(a*a*.9+b*b*.35)+.012*max(0,a+b-1.2)**2))
    def anim(f):
        u=cl((f-t0)/12);e=ei(u);A_.location=(0+3.5*e,-.1+1.2*e,.012+2.4*e);A_.rotation_euler=(.2*e,1.3*e,.03+.8*e);s=1.32;A_.scale=(s,)*3;bend(A_,lambda a,b:(a,b,.9*e*a*a+.014*max(0,a+b-1.2)**2));A_.hide_render=u>=1
        pu=ez(f/18);wx=ez((f-t0+6)/12);P.location=(.45+.35*math.sin(f*.35)*pu*(1-wx)+2.2*wx,.10-.012*f*(1-wx),.10+.7*(1-pu)+.8*wx);P.rotation_euler=(0,.35,PI-.9)
        land(X,-.74,t1,f,.05);land(Y,.74,t2,f,-.05);d1((f-t1)/30);d2((f-t2)/30)
        z=ez((f-t0)/18);r=random.Random(f);sh=.03*sum(math.exp(-(f-t)/3.) for t in(t1,t2) if f>=t);look(Vector((.12*math.sin(f*.03),-2.9-1.75*z,4.6+1.75*z-.004*f))+Vector((r.uniform(-1,1),0,r.uniform(-1,1)))*sh+hand(f,.006),(0,.12+.05*z,0),50,5.6,(0,-.1,0))
if SHOT=='G':
    sky(12,G_ROT if 'G_ROT' in globals() else 205,.16);EXP=-.1;dakghar();letterbox(-3.9,-4.3,s=1.15)
    box((0,-4.2,-.02),(40,3.2,.16),mat('footpath','#B9B0A2',.8,bump=.35,scale=14,var=.15),.01);box((0,-14,-.12),(80,16.5,.2),mat('sadak','#2B2B2E',.55,bump=.5,scale=40,var=.2,coat=.15),0);box((0,30,-.1),(120,60,.1),mat('zameen','#6E6248',.9,var=.3,scale=3),0)
    for i in range(34):box((-17+i*1.03,-5.86,.03),(1.0,.18,.2),mat('kala_p','#1c1c1e',.7) if i%2 else mat('safed_p','#E9E6DC',.7),.01)
    for x,y,h,r in((-8.6,2,6.5,2.6),(8.8,1,7,2.8),(-12,8,9,3.6),(12.5,9,9,3.6),(3,13,10,4)):tree(x,y,h,r,8000)
    for s in(-1,1):leaves((s*7.4,-1.3,.6),(1.2,.5,.6),2600,mat('p1','#4C8432',.5,var=.3,scale=6),.06)
    area((-7,-11,5),(0,0,3),5,500,'#FFC080');rg=random.Random(4);K=[]
    for i in range(17):K.append((simple(s=0.8 if i%3 else 1.0,new=True),i*4.4-6,rg.uniform(-2.6,2.6),rg.uniform(1.0,4.6),[rg.uniform(-2.2,2.2) for _ in range(3)],rg.uniform(0,6)))
    cz=lambda f:(.6*math.sin(f*.015),-17.5+3.2*ez(f/110),2.2+1.6*ez(f/110))
    def anim(f):
        c=cz(f)
        for o,t0,x,z,w,ph in K:
            u=(f-t0)/58;v=0<=u<1;[setattr(q,'hide_render',not v) for q in o.children]
            if v:y=-1.2+(c[1]+1.2)*(u**1.25);o.location=(x*ez(u)*1.0+.7*math.sin(ph+u*5)*u*(1-u)*2,y,1.6+(z-1.6)*ez(u)+.8*math.sin(PI*u));o.rotation_euler=(PI/2+.5*math.sin(ph+u*w[0]*4),.6*math.sin(ph*2+u*w[1]*4),.7*math.sin(ph*3+u*w[2]*4))
        look(Vector(c)+hand(f,.02),(0,0,3.35-.25*ez(f/110)),42,7,(0,-3,3))
if SHOT=='K':
    studio();g=gold();a=txt('Postal','roboto.ttf',.84,.24,g,.018,loc=(0,.5,2.72),wt=900);c=txt('Edge','roboto.ttf',1.0,.26,g,.018,loc=(0,.5,1.72),wt=900);n=empty((0,-.35,.72));ni=empty((0,0,0),UP,n);book(ni,s=.98);em=embers(170,((-3,-4,0),(3,5,5)),11);sp=sparks(260,(0,.2,1.8),12,(2,6))
    halo(2.6,3200);area((0,-10,2),(0,0,2),2.5,230,'#FFE2B0');area((-3.6,-5,5),(0,0,1.6),2.4,430,'#FFE6C8');area((4,-3,3),(0,0,1.4),1.3,260,'#FF9A70');area((0,4,6),(0,0,1.6),3,520,'#FF5038',sy=.8);area((0,-3,7),(0,0,1),4,230,'#FFF0D8',sy=.6);area((0,-6,.5),(0,0,1),2.5,50,'#FFDCA8')
    def anim(f):
        for o,t0,z in((a,0,2.72),(c,5,1.72)):u=cl((f-t0+4)/9);o.location=(0,.5-5*(1-u)**2,z);o.rotation_euler=(PI/2+(1-u)*.9,0,.10*math.sin(f*.04))
        n.rotation_euler=(.03*math.sin(f*.07),0,-2*PI*(1-eo(f/30))+.22*math.sin((f-30)*.045)*(f>30));n.location=(0,-.35,.72+.03*math.sin(f*.08));em(f);sp((f-6)/30);look(Vector((.5*math.sin(f*.018),-7.9+.004*f,1.75))+hand(f,.012),(0,0,1.72),50,5,(0,0,1.6))
