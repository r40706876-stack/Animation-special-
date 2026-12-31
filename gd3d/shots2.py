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

EXP={"S1":.78,"S2":.5,"S3":1.15,"S4":.6,"S5":.85,"S6":.55}[SHOT]
def fr(i,k):return int(round(L_[i]['w'][k][1]*30))
C0=json.load(open('cuts.json'));F0=C0[SHOT]          # is shot ka pehla frame (poori film me)
W=lambda i,k:fr(i,k)-F0
def phone(par=None,s=1):
    r=empty(par=par);r.scale=(s,)*3;b=mat('phbody','#0B0B0E',.18,.6,coat=1);e=mat('phedge','#B9BCC4',.22,1)
    card(1.14,2.30,.10,b,b,e,(.17,)*4,par=r);a=card(1.06,2.184,.004,mat('ph0',rough=.12,img='ph0.png',emit=1.0),b,b,(.12,)*4,(0,0,.054),par=r);c=card(1.06,2.184,.004,mat('ph1',rough=.12,img='ph1.png',emit=1.0),b,b,(.12,)*4,(0,0,.054),par=r);return r,a,c
if SHOT=='S1':
    studio();P=empty((0,14,0));P.scale=(.72,)*3;dakghar(P,.6);area((-9,3,9),(0,14,3),5,1500,'#FFB070');area((9,4,7),(0,14,2),4,800,'#FF6A50')
    h=empty((0,0,1.95));pp=empty((0,0,0),UP,h);A0=paper(2.1,2.97,mat('form0',rough=.7,img='form0.png',bump=.10,scale=70),pp);A1=paper(2.1,2.97,mat('form1',rough=.6,img='form1.png',bump=.10,scale=70),pp)
    def half(sd,n=26):
        v=[];jr=np.random.default_rng(8);jg=np.cumsum(jr.normal(0,.022,n+1));jg-=np.linspace(jg[0],jg[-1],n+1);jg+=jr.normal(0,.012,n+1);W0,H0=2.1,2.97
        for j in range(n+1):
            s_=.05+jg[j];xa,xb=(-W0/2,s_) if sd<0 else(s_,W0/2);v+=[(xa+(xb-xa)*i/n,H0*(j/n-.5),0) for i in range(n+1)]
        f=[(j*(n+1)+i,j*(n+1)+i+1,(j+1)*(n+1)+i+1,(j+1)*(n+1)+i) for j in range(n) for i in range(n)];me=mesh(v,f);uv=me.uv_layers.new()
        for l in me.loops:x,y,_=me.vertices[l.vertex_index].co;uv.data[l.index].uv=(x/W0+.5,y/H0+.5)
        o=add(me,mat('form1'),sm=True,par=pp);d=o.modifiers.new('s','SOLIDIFY');d.thickness=.006;o['b']=[c for q in v for c in q[:2]];return o
    HL,HR=half(-1),half(1)
    st=empty();wd_=wood('hattha','#5A2A12','#9A5A2A',(3,3,1.2),.25,.7);g=gold();red=mat('rabar','#B00D16',.5);lathe((0,0,0),[(.16,.42),(.20,.5),(.17,.62),(.12,.85),(.13,1.05),(.24,1.28),(.30,1.5),(.27,1.72),(.14,1.86),(.001,1.9)],wd_,par=st);lathe((0,0,0),[(.21,.38),(.23,.41),(.21,.46)],g,par=st);box((0,0,.30),(1.75,.95,.2),wd_,.04,par=st);box((0,0,.13),(1.68,.88,.14),mat('stbase','#1a1412',.5),.02,par=st);box((0,0,.03),(1.62,.82,.07),red,.01,par=st)
    area((-3.2,-4.5,5),(0,0,1.9),2.2,420,'#FFE2C4');area((3.6,-3.5,3.2),(0,0,1.8),1.6,230,'#FFB090');area((0,3.4,5.8),(0,0,1.9),2.4,420,'#FF5A3C',sy=.7);area((0,-6,.6),(0,0,1.8),2,50,'#FFD9B0');em=embers(150,((-3,-4,0),(3,6,5)));sp=sparks(300,(0,-.15,1.85),2,(2,7),'#FF3A20',.014);fl=flash((0,-1.6,2.0),'#FF6040');hit=13;rip=W(0,10)-1;s3_=sparks(140,(0,-.1,2.2),8,(1,4),'#F3E8D0',.012,-3,3)
    def anim(f):
        k=max(0,f-hit);on=f>=hit;w=.06*math.exp(-k/7)*math.cos(k*.75)*on;br=.02*math.sin(f*.09)
        A0.hide_render=on;rp=f>=rip;A1.hide_render=not on or rp;HL.hide_render=HR.hide_render=not rp;z_=max(0,f-rip)/30;s3_((f-rip)/30)
        for A,sg in((HL,-1),(HR,1)):
            e_=eo(z_/.5);A.location=(sg*(.62*e_+.25*z_),-3.4*z_*z_*.9,.25*e_);A.rotation_euler=(0,sg*.35*e_,-sg*(.30*e_+.35*z_));bend(A,lambda x,y:(x,y,.10*e_*(x*x*1.2+.15*math.sin(y*2+f*.12))+.05*math.sin(x*1.3)))
        for A in(A0,A1):bend(A,lambda x,y:(x,y,.05*math.sin(x*1.3+f*.05)+(br+w)*(y*y*.5)+.10*max(0,y-1.0)**2-.06*w*x))
        push=.35*math.exp(-k/5)*math.cos(k*.5)*on;h.location=(0,push,1.95+.03*math.sin(f*.08));h.rotation_euler=(-.10*math.exp(-k/6)*math.cos(k*.45)*on,0,.10*math.sin(f*.045+.6)*(1-on)+.05*on)
        # muhar
        a=1;b=ez((f+2)/8);c=ei((f-(hit-6))/6);o=ez((f-hit-5)/14)
        p=lerp(lerp(lerp((3.4,-3.2,-.6),(1.15,-2.1,2.05),a),(.75,-2.9,2.75),b),(0,-.08,1.86),c);r_=lerp(lerp((PI/2+.9,0,.9),(PI/2+.35,.15,.55),a),(PI/2,-.244,0),c)
        p=lerp(p,(3.6,-3.4,.2),o);r_=lerp(r_,(PI/2+.8,.2,1.0),o);st.location=p;st.rotation_euler=r_
        fl.energy=700*math.exp(-k/4)*on;sp(k/30 if on else -1);em(f);r=random.Random(f);sh=.07*math.exp(-k/4)*on+.04*math.exp(-max(0,f-rip)/4)*(f>=rip)
        d=8.5-.9*eo(f/18)-.25*ez(f/60)-.35*math.exp(-k/6)*on;look(Vector((.35*math.sin(f*.02),-d,1.95))+Vector((r.uniform(-1,1),0,r.uniform(-1,1)))*sh+hand(f,.012),(0,0,2.12),50,4.5,(0,0,1.95),.015*math.sin(f*.05))
if SHOT=='S2':
    studio();halo(2.6);g=gold();t=txt('2027','roboto.ttf',1.12,.30,g,.022,loc=(0,1.2,3.9),wt=900);h=empty();q=empty((0,0,0),UP,h);ph,a0,a1=phone(q,1.22);gm=mat('hara','#18C060',.2,coat=1,emit=.9);tk=empty();tick(tk,gm,1.15)
    area((-4,-5,5),(0,0,1.8),2.5,430,'#FFE6C8');area((4,-3,3),(0,0,1.8),1.2,260,'#FF9A70');area((0,4,6),(0,0,1.8),3,520,'#FF5038',sy=.8);area((0,-9,3),(0,0,2.6),2.5,200,'#FFE2B0');em=embers(130,((-3,-4,0),(3,5,5)),7);sp=sparks(260,(0,.4,.2),4,(2,6));s2=sparks(220,(0,-.2,2.0),5,(2,5.5),'#70FFB0',.012);ring=torus((0,0,.012),1,.02,mat('ring','#FFC060',emit=30));t0,ok=W(1,2)-8,W(1,4)+4
    def anim(f):
        u=cl((f+3)/8);t.location=(0,1.2-(1-u)**2*4,3.92+(1-u)**2*1.6);t.rotation_euler=(PI/2+(1-u)*1.0,0,.06*math.sin(f*.05))
        v=bk((f-t0)/16) if f>t0 else 0;h.location=(0,0,-1.6+3.3*v);h.rotation_euler=(.03*math.sin(f*.07),0,2*PI*(1-eo((f-t0)/24))*-1+.16*math.sin((f-t0)*.05)-.08)
        on=f>=ok;a0.hide_render=on;a1.hide_render=not on;k=(f-ok)/30;s=max(.001,bk((f-ok-1)/9)) if on else .001;tk.scale=(s,)*3;tk.location=(.80,-.45,2.75);tk.rotation_euler=(0,0,.15*math.sin(f*.1));s2(k);sp((f-t0-2)/30);em(f)
        z=(f-t0)/30;ring.hide_render=not(0<=z<.5);r=.4+8*eo(max(0,z)/.55);ring.scale=(r,r,1-cl(z/.5)+.01)
        look(Vector((-.5+.012*f,-8.0+.006*f,1.7))+hand(f,.012),(0,0,2.25),50,4.5,(0,0,1.7))
if SHOT=='S3':
    mez('#241009','#54301A');A4=(2.1,2.97);pp=paper(*A4,mat('letter',rough=.75,img='letter.png',bump=.10,scale=70));bend(pp,lambda x,y:(x,y,.012+.05*max(0,(x+y*.4-.9))**2+.012*math.sin(x*2+y)));U=lambda u,v:((u-.5)*2.1,(.5-v)*2.97)
    hi=bpy.data.materials.new('hi');hi.use_nodes=True;N,L=hi.node_tree.nodes,hi.node_tree.links;t_=N.new('ShaderNodeBsdfTransparent');t_.inputs[0].default_value=(1,.86,.03,1);L.new(t_.outputs[0],N['Material Output'].inputs[0])
    j1,j2=W(2,0),W(2,4);st=[((.179,.505),.459,W(1,7)-4,8),((.466,.869),.477,W(1,7)+6,9),((.729,.868),.579,j1+1,12),((.209,.449),.5948,j2,14)];H_=[]
    for (a,b_),v,t0,n_ in st:x0,y0=U(a,v);x1,_=U(b_,v);H_.append((plane((x0,y0,.036),1,.047,hi),x0,x1,y0,t0,n_))
    P=empty();c_=mat('hl','#FFD400',.3,coat=.6);cyl((0,0,.56),.075,.82,c_,40,bev=.02,par=P);cyl((0,0,.12),.05,.09,mat('plastik','#1B1D22',.35),32,par=P);box((0,0,.045),(.04,.025,.09),mat('nib','#FFE100',.6),.005,par=P)
    area((-2.6,2.2,2.6),(0,0,0),1.1,130,'#FFE0B4');area((3,-1,3.5),(0,0,0),2.5,60,'#CFE0FF')
    def anim(f):
        for o,x0,x1,y0,t0,n_ in H_:u=ez((f-t0)/n_);o.hide_render=u<=0;w=max(.001,(x1-x0)*u);o.scale=(w,1,1);o.location=(x0+w/2,y0,.036)
        # kalam: agle nishaan tak sarakta hai
        pos=(1.6,-1.2,1.2)
        for o,x0,x1,y0,t0,n_ in H_:
            if f>=t0-8:e=ez((f-t0+8)/8);q=(x0+(x1-x0)*ez((f-t0)/n_),y0,.04);pos=lerp(pos,q,e)
        e=ez((f-H_[-1][4]-H_[-1][5]-4)/12);P.location=(pos[0]+e*.9,pos[1]-e*.5,pos[2]+e*.9+.02);P.rotation_euler=(.85,.30,0)
        a=ez(f/20);b_=ez((f-j1+9)/14);c_2=ez((f-j2+7)/12);u=.40+.24*ez((f-st[1][2]+5)/12);u=u+(.68-u)*b_;u=u+(.40-u)*c_2;v=.47+.115*b_;x_,y_=U(u,v);d_=2.75-.35*b_
        p=lerp((-.05,-.9,4.3),(x_+.02,y_-.42*d_,.84*d_),a);t=lerp((0,.35,0),(x_,y_-.03,0),a);look(Vector(p)+hand(f,.004),t,50,4.5,None,-.02+.0004*f)
if SHOT=='S4':
    studio('#140408');halo(2.0);mz=wood('mez','#2E150A','#6A3A1E',(.4,2.6,1));cyl((0,0,.10),2.6,.2,mz,96,bev=.03);torus((0,0,.2),2.55,.012,gold());k_=mat('kinara','#EADFD0',.8);fb=mat('fback','#7A1015',.5);F_=[]
    for q,n in((-1,'f1'),(1,'f2')):
        e=empty();i=empty((0,0,.92),UP,e);card(1.34,1.75,.02,mat(n,rough=.38,coat=.4,bump=.12,scale=90,img=n+'.png'),fb,fb,(.05,)*4,(0,0,.13),par=i);card(1.28,1.69,.22,k_,k_,k_,(.02,)*4,par=i);card(1.34,1.75,.02,fb,fb,fb,(.05,)*4,(0,0,-.13),par=i);F_.append((q,e))
    g=gold();eq=empty();box((0,0,.16),(.62,.16,.17),g,.03,par=eq);box((0,0,-.16),(.62,.16,.17),g,.03,par=eq);area((-3.5,-4.5,4.5),(0,0,1),2.2,400,'#FFE6C8');area((3.8,-3,3),(0,0,1),1.4,190,'#FFB890');area((0,3.4,4.8),(0,0,1),2.6,360,'#FF7050',sy=.6);area((0,-9,2),(0,0,1.8),2,150,'#FFE2B0');em=embers(80,((-3,-3,0),(3,5,4)),5);sp=sparks(240,(0,-.3,2.55),6,(2,6));t=W(2,11)
    def anim(f):
        for q,e in F_:u=bk((f+4)/13);e.location=(q*(.78+3.2*(1-u)),0,.2);e.rotation_euler=(0,0,-q*.10+q*1.2*(1-cl((f+4)/12))+.02*math.sin(f*.06))
        v=cl((f-t+6)/7);k=max(0,f-t-1);eq.location=(0,-.1,2.62+3.2*(1-v)**2+.09*math.exp(-k/5)*math.sin(k*.9)*(k>0));eq.rotation_euler=(0,0,2.6*(1-v)+.12*math.sin(f*.07));eq.hide_render=f<t-6;eq.scale=(1.25,)*3
        sp((f-t-1)/30);em(f);r=random.Random(f);sh=.05*math.exp(-k/4)*(f>t);look(Vector((-.5+.011*f,-8.4+.012*f,1.75))+Vector((r.uniform(-1,1),0,r.uniform(-1,1)))*sh+hand(f,.01),(0,0,1.62),50,5,(0,0,1))
if SHOT=='S5':
    mez('#3B2012','#8A5630');dk=mat('plastik','#1B1D22',.35,coat=.4,bump=.03,scale=90);m=empty((0,2.0,0));box((0,.06,1.62),(3.12,.12,1.86),dk,.03,par=m);sm=mat('cls',rough=.3,img='cls/0001.jpg',emit=1.25);sc=plane((0,-.006,1.64),2.98,1.676,sm,UP,m);im_=[n for n in sm.node_tree.nodes if n.type=='TEX_IMAGE'][0].image;box((0,.12,.45),(.34,.08,.8),dk,.02,par=m);box((0,.1,.03),(1.2,.6,.05),dk,.02,par=m)
    kb=empty((0,.35,.0),(0,0,0));box((0,0,.04),(2.1,.72,.06),dk,.02,par=kb)
    for w in range(4):
        for q in range(12):box((-.93+q*.169,-.25+w*.165,.085),(.142,.14,.035),mat('key','#2A2D35',.45),.012,par=kb)
    q=simple(s=.62);q.location=(-1.05,-.62,.03);q.rotation_euler=(0,0,.25);P=pen();P.location=(.75,-.62,.05);P.rotation_euler=(0,0,-.4);lathe((1.45,1.15,0),[(.16,0),(.17,.42),(.155,.42),(.15,.05)],mat('mug','#B5181E',.2,coat=1),64);letterbox(-1.5,1.35,None,.62)
    area((-3.5,.5,3.6),(0,.6,0),1.6,190,'#FFE3BE');area((3,-2.5,3.8),(0,.5,0),2.4,90,'#CFE0FF');area((-.5,5,3),(0,1,0),2.5,120,'#FFC890');n_=len(os.listdir(T+'cls'))
    def anim(f):
        im_.filepath=T+'cls/%04d.jpg'%min(n_,f+1);im_.reload();a=ez(f/70);look(Vector((-.45+.75*a,-6.3+.35*a,2.55))+hand(f,.008),(0,1.5,1.22),50,5.6,(0,1.95,1.6))
if SHOT=='S6':
    studio();halo(2.4);g=gold();R_=[]
    for i,z in enumerate((3.45,2.15,.85)):
        d=txt(str(i+1),'roboto.ttf',.95,.22,g,.018,loc=(-1.12,0,z),wt=900);o=empty((-.18,0,z));q=empty((0,0,0),UP,o)
        if i==0:ph,a0,a1=phone(q,.50);a0.hide_render=True
        if i==1:card(1.34,1.75,.24,mat('f1',rough=.38,coat=.4,img='f1.png'),mat('fback','#7A1015',.5),mat('kinara','#EADFD0',.8),(.05,)*4,par=q).scale=(.64,)*3
        if i==2:x=simple(q,.52)
        R_.append((d,o,z,i))
    area((-4,-5,5),(0,0,2),2.5,430,'#FFE6C8');area((4,-3,3),(0,0,2),1.2,220,'#FF9A70');area((0,4,6),(0,0,2),3,520,'#FF5038',sy=.8);area((0,-9,3),(0,0,2),2.5,200,'#FFE2B0');em=embers(130,((-3,-4,0),(3,5,5)),9);T_=[1,12,23];S_=[sparks(70,(-.6,-.1,z),20+i,(1,3.4),r=.009) for i,z in enumerate((3.45,2.15,.85))]
    def anim(f):
        for (d,o,z,i),t in zip(R_,T_):
            u=cl((f-t+4)/8);s=max(.001,bk((f-t+3)/9));d.location=(-1.12-3*(1-u)**2,0,z);d.rotation_euler=(PI/2,0,.10*math.sin(f*.06+i));o.scale=(s,)*3;o.rotation_euler=(0,0,.30*math.sin(f*.05+i*1.3)+2.5*(1-eo((f-t)/16)));S_[i]((f-t-2)/30)
        em(f);look(Vector((-.3+.007*f,-8.3+.005*f,2.1))+hand(f,.01),(.12,0,2.0),50,5.6,(0,0,2))
