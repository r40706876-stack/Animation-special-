def board3(img,w=1.5,h=.84,c='#3A2414',post=.95):   # khambe par asli patti
    lk=wood('lakdib','#3A2414','#6E4A28',3,.6,(1,1,9));box((0,.045,post+h/2),(w+.08,.05,h+.08),lk,.012);pic((0,.016,post+h/2),w,h,img,rough=.4);[box((sx*w*.32,.085,(post+h)/2),(.075,.05,post+h),lk,.008) for sx in(-1,1)];[cyl((sx*(w/2-.07),.012,post+h/2+sz*(h/2-.07)),.014,.012,mat('keel','#C9CCD0',.25,1),16,(math.pi/2,0,0)) for sx in(-1,1) for sz in(-1,1)]

def rupay(s,size,m,d=.07,bev=.006):return txt(s,size,d,m,'baloo.ttf',800,bev)
def patta(n,w,h,frame='#3A2414'):return grp(lambda:(box((0,.03,-h*.5-.03),(.05,.03,.14),wood('lakdib',frame,'#6E4A28'),.004),box((0,.012,0),(w+.03,.022,h+.03),wood('lakdib',frame,'#6E4A28'),.006),pic((0,-.001,0),w,h,n,rough=.45)))
def hide(e,v):
    for o in e.children_recursive:o.hide_render=v
def chadha(st,f,t,gap=.5,h=.7):
    for q,o in enumerate(st):zz=o.get('z0');zz=zz if zz is not None else o.location.z;o['z0']=zz;u=max(0,1-(f-t-q*gap)/6);o.hide_render=f<t+q*gap;o.location.z=zz+h*u**1.6
if SHOT=='h1':   # taraazu: kaam dono taraf barabar, paisa ek hi taraf
    bahar();YB=-3.5;br=mat('peetal','#C99A3E',.25,1,bump=.04,scale=60);wd=wood('trewood','#3E2210','#7A4A24',3,.3,(1,1,8));gd=gold();Z0=2.06;AR=.92
    lathe((0,YB+.25,0),[(.34,0),(.34,.06),(.20,.12),(.09,.18),(.065,.30),(.055,Z0),(.085,Z0+.04),(.05,Z0+.14),(.0005,Z0+.18)],br,48);beam=grp(lambda:(tube((-AR-.03,0,0),(AR+.03,0,0),.032,br),cyl((0,-.02,0),.085,.10,br,40,(math.pi/2,0,0),.01),[lathe((s*AR,0,-.03),[(.0005,-.05),(.04,0),(.0005,.05)],br,24) for s in(-1,1)]),(0,YB+.16,Z0))
    def bag():
        r=mat('thailah','#B3151B',.8,bump=.45,scale=70,var=.12);box((0,.10,.30),(.56,.30,.60),r,.09);box((0,.10,.60),(.34,.16,.10),r,.05);torus((0,.10,.58),.13,.018,mat('rassi','#D9C08A',.9,bump=.5,scale=90));pic((0,-.056,.44),.40,.206,'daak',rough=.7)
    def pan():
        lathe((0,0,0),[(.0005,-.05),(.30,-.045),(.47,-.005),(.49,.02),(.46,.012),(.0005,.0)],br,56);[tube((.45*math.cos(a),.45*math.sin(a),.01),(0,.05,.92),.007,br) for a in(.5,2.64,4.71+1.57)];bag()
    PL=grp(pan);PR=grp(pan);nl=rupay('+₹2,340',.27,paint('harap','#0F8F45'),.11,.012);nr=rupay('₹0',.37,paint('laalp','#C20D14'),.10,.012);e1,e2=empty(),empty();nl.location=(-.60,-4.15,.05);nr.location=(1.0,-4.15,.05)
    CO=[stack(x,y,0,8,.050,.013,k) for k,(x,y) in enumerate(((-.36,-.12),(-.25,-.24),(.26,-.22),(.37,-.10)))]
    for st in CO:
        for o in st:o.parent=PL
    tm,tz=W(0,2.72),W(0,4.55);dd=puff(1.0,-4.2,5,40,R=.7);d0=puff(-.6,-4.2,6,50,R=.8)
    def anim(f):
        k=eo(f/9);jh=math.exp(-max(0,f-6)/12)*math.sin(max(0,f-6)*.42);a=.05+.05*k+.035*jh;m=f-tm-5;a+=(.06*eo(m/8)+.03*math.exp(-m/11)*math.sin(m*.45)) if m>0 else 0
        beam.rotation_euler=(0,-a,0);dz=AR*math.sin(a);dx=AR*math.cos(a);sw=.03*math.sin(f*.13);PL.location=(-dx,YB,Z0-.97-dz);PR.location=(dx,YB,Z0-.97+dz);PL.rotation_euler=(0,sw*.5,0);PR.rotation_euler=(0,-sw*.5,0)
        for q,st in enumerate(CO):chadha(st,f,tm-3+q*3,.9,1.1)
        s=1+.16*math.exp(-max(0,f-tm-4)/5)*(f>=tm+4);nl.scale=(s,)*3;u=max(0,f-tz);s2=1+.30*math.exp(-u/5)*(f>=tz);nr.scale=(s2,)*3;nr.rotation_euler=(math.pi/2,.10*math.exp(-u/7)*math.sin(u*1.2)*(f>=tz),0)
        r=random.Random(f);sh=.02*math.exp(-max(0,f-tz)/4)*(f>=tz)+.02*math.exp(-f/4);dd((f-tz-1)/30);d0((f-5)/30);zz,_k=drop(f,-3,1.2,8);nl.location.z=.035+zz;zz,_k=drop(f,-6,1.2,8);nr.location.z=.035+zz
        look(Vector((0,-8.85+.50*eo(f/26)+.0022*f,1.42))+hh(f)+Vector((r.uniform(-1,1),0,r.uniform(-1,1)))*sh,Vector((.05,-3.3,1.34)),29,None)
if SHOT=='s1':   # golu akela: teen kaam ek ke baad ek aa girte hain
    andar([("    for k in range(9): box((.35+","    for k in range(0): box((.35+"),("    cyl((.95,1.62,1.075)","    cyl((9.95,1.62,1.075)"),("tube((1.12,1.6,1.06),(1.12","tube((9.12,1.6,1.06),(9.12"),("cyl((1.12,1.6,1.21)","cyl((9.12,1.6,1.21)")]);kird('G',.0,2.20,1.60,.46);TT=[W(1,.20),W(1,1.52),W(1,2.92)];X=[-.62,0,.62];E=[]
    def k1():[box((0,.16,.055+q*.055),(.34-.01*q,.22,.05),mat('rj%d'%q,['#17457A','#8E1118','#1F7A4C'][q],.6,bump=.2,scale=60),.004,(0,0,.08*q)) for q in range(3)];cyl((.0,.15,.27),.035,.13,wood('mohr','#5B3418','#94602F'),24,bev=.01);cyl((0,.15,.205),.05,.03,mat('mohk','#1B1B1B',.4),32,bev=.004)
    def k2():[box((-.02+.02*math.sin(q*2),.16,.012+q*.014),(.30,.19,.011),mat('lf%d'%(q%4),['#FFF8E6','#E9B9A0','#DCE9F5','#F2DFAF'][q%4],.85),.001,(0,0,.12*math.sin(q*1.9))) for q in range(24)]
    def k3():r=mat('thailah','#B3151B',.8,bump=.45,scale=70,var=.12);box((0,.20,.17),(.38,.24,.34),r,.07);box((0,.20,.35),(.22,.12,.07),r,.03);torus((0,.20,.335),.085,.012,mat('rassi','#D9C08A',.9))
    for x,fn,n in zip(X,(k1,k2,k3),('k1','k2','k3')):E.append(grp(lambda:(fn(),pic((0,-.02,.095),.53,.2226,n,rough=.5),box((0,-.008,.095),(.555,.018,.245),wood('lakdib','#3A2414','#6E4A28'),.005)),(x,1.50,1.058)))
    DS=[puff(x,1.45,6+i,18,'#D9C9A8',.2) for i,x in enumerate(X)];area((.0,-1.0,2.7),(0,1.7,1.4),1.5,30,'#FFE9C8')
    def anim(f):
        sh=0;r=random.Random(f)
        for e,t,d in zip(E,TT,DS):z,k=drop(f,t-4,1.0,5);e.location.z=1.058+z;e.rotation_euler=(0,.05*k*math.sin((f-t)*1.1),0);hide(e,f<t-4);d((f-t-1)/30);sh+=.010*math.exp(-max(0,f-t)/4)*(f>=t)
        u=ez(f/100);look(Vector(lerp((-.18,-2.15,1.80),(.05,-1.72,1.74),u))+hh(f,.6)+Vector((r.uniform(-1,1),0,r.uniform(-1,1)))*sh,Vector((0,1.7,1.52)),32,None)
if SHOT=='s2':   # bada board: ? palatkar CDA
    andar();kird('B',-.50,.30,1.56);chn=mat('zanjeer','#8b8f96',.3,1)
    def pn():box((0,.06,0),(1.72,.10,1.36),mat('dibba','#15171C',.7),.03);pic((0,.005,.50),1.60,.267,'dah2',rough=.4);[tube((sx*.7,.06,.68),(sx*.7,.06,1.1),.010,chn) for sx in(-1,1)]
    e=grp(pn,(.42,1.7,2.66));nq=pic((.42,1.695,2.56),1.30,.809,'q1',emit=.65);nc=pic((.42,1.694,2.56),1.30,.809,'q2',emit=.62);tf=W(2,2.0);tp_=W(2,1.25);ST=[stack(-.02+k*.15,1.60,1.055,5+k*2,.056,.0125,k) for k in range(7)];area((.3,-1.2,2.7),(.3,1.6,1.4),1.6,42,'#FFE6C0')
    def anim(f):
        for k,s in enumerate(ST):chadha(s,f,tp_-4+k*3.5,.55,.8)
        u=cl((f-tf+5)/10);nq.rotation_euler=(math.pi/2+math.pi/2*cl(u*2),0,0);nc.rotation_euler=(math.pi/2-math.pi/2*(1-cl(u*2-1)),0,0);nq.hide_render=u>.5;nc.hide_render=u<=.5;q=1+.10*math.sin(f*.35)*(f<tf-5);nq.scale=(q,q,1)
        v=ez(f/40);z=ez((f-tf+10)/18);p=lerp((-.10,-3.5,1.62),(.18,-3.25,1.72),v);p=lerp(p,(.27,-2.95,1.95),z);t=lerp((-.02,1.4,1.72),(.20,1.6,1.82),v);t=lerp(t,(.30,1.6,2.05),z);look(Vector(p)+hh(f),Vector(t),34,None)
if SHOT=='s3':   # mez par hisaab
    bahar(150,-38);table(0,-4.55,1.62,.70,.80);kird('G',0,-3.75,1.84);T0=.80;gd=gold();P=[]
    for sx,img,s,n,wp,w in((-1,'r1','₹45 रोज़',3,W(3,.08),W(3,1.95)),(1,'r2','₹90 रोज़',6,W(3,3.14),W(3,3.72))):
        x=sx*.385;pl=patta(img,.60,.229);pl.location=(x*1.05,-4.36,T0+.25);pl.rotation_euler=(-.06,0,0);g=[stack(x-.10+(k%3)*.10+(.04 if k>2 else 0),-4.60-(.10 if k>2 else 0),T0,13,.042,.0115,k+n) for k in range(n)];t=rupay(s,.145,paint('harap','#0F8F45') if sx>0 else paint('laalp','#A60A10'),.045,.005);t.location=(x,-4.86,T0+.012);t.rotation_euler=(math.pi/2-.18,0,0);P.append((pl,g,t,wp,w))
    tm=W(3,4.50);tn=W(3,5.02);mh=patta('mah',.50,.118);mh.location=(0,-4.78,T0+.30);big=rupay('₹2,340',.225,gd,.09,.008);big.rotation_euler=(math.pi/2-.10,0,0);d=puff(0,-4.85,8,40,'#D9B98A',.35)
    def anim(f):
        for pl,g,t,wp,w in P:
            s=max(.001,bk((f-wp)/8)*(1-ez((f-tm+6)/6)));pl.scale=(s,)*3;hide(pl,s<.01)
            for k,st in enumerate(g):chadha(st,f,w-4+k*1.6,.5)
            s=max(.001,bk((f-w)/8)*(1-ez((f-tn+6)/6)));t.scale=(s,)*3;t.hide_render=s<.01
        s=max(.001,bk((f-tm)/8));mh.scale=(s,)*3;hide(mh,f<tm);z,k=drop(f,tn-3,1.1,6);big.location=(0,-4.90,T0+.008+z);big.hide_render=f<tn-3;d((f-tn-3)/30);r=random.Random(f);sh=.016*math.exp(-max(0,f-tn-3)/4)*(f>=tn+3)
        u=ez(f/90);v=ez((f-tm)/16);p=lerp((-.08,-7.30,1.55),(.03,-6.95,1.52),u);p=lerp(p,(0,-6.65,1.46),v);look(Vector(p)+hh(f,.8)+Vector((r.uniform(-1,1),0,r.uniform(-1,1)))*sh,Vector((0,-4.4,1.20-.03*v)),30,9);cam.dof.focus_distance=(Vector((0,-4.6,1.0))-Vector(p)).length
if SHOT=='s4':   # ABPM -> BPM ka kaam
    andar([("    for k in range(9): box((.35+","    for k in range(0): box((.35+"),("    cyl((.95,1.62,1.075)","    cyl((9.95,1.62,1.075)"),("tube((1.12,1.6,1.06),(1.12","tube((9.12,1.6,1.06),(9.12"),("cyl((1.12,1.6,1.21)","cyl((9.12,1.6,1.21)")]);kird('G',-.22,2.20,1.60,.46);kird('B',.62,2.28,1.66,.46);nl=mat('dibba','#15171C',.6);na=grp(lambda:(box((0,.02,0),(.86,.03,.25),wood('lakdib','#3A2414','#6E4A28'),.006),pic((0,.003,0),.83,.2324,'abp',rough=.35)),(-.22,1.47,1.38));nb=grp(lambda:(box((0,.02,0),(.86,.03,.25),wood('lakdib','#3A2414','#6E4A28'),.006),pic((0,.003,0),.83,.2324,'bpk',rough=.35)),(-.22,1.47,1.38))
    tf=W(4,1.50);t1=W(5,.04);t2=W(5,1.46);a=rupay('₹75 रोज़',.17,gold(),.07,.007);b=rupay('₹1,950 तक',.17,paint('harap','#0F8F45'),.07,.007);d1=puff(.0,1.3,4,24,'#D9B98A',.22);d2=puff(.0,1.3,5,24,'#D9B98A',.22);ST=[stack(.50+k*.125,1.62,1.055,8+k*3,.052,.0125,k) for k in range(4)];area((.0,-1.0,2.7),(0,1.7,1.4),1.5,30,'#FFE9C8')
    def anim(f):
        u=cl((f-tf+4)/9);na.rotation_euler=(math.pi/2*cl(u*2),0,0);nb.rotation_euler=(-math.pi/2*(1-cl(u*2-1)),0,0);hide(na,u>.5);hide(nb,u<=.5)
        v=ez((f-t1+8)/9);na.location.z=nb.location.z=1.375
        for k,s in enumerate(ST):chadha(s,f,t1-2+k*3,.5)
        z,_=drop(f,t1-3,.9,6);out=ez((f-t2+6)/6);a.location=(.0-.0*out,1.28,1.062+z);a.scale=(max(.001,1-out),)*3;a.hide_render=f<t1-3 or out>.98;z,_=drop(f,t2-2,.9,6);b.location=(.0,1.28,1.062+z);b.hide_render=f<t2-2;d1((f-t1-3)/30);d2((f-t2-4)/30)
        r=random.Random(f);sh=.010*(math.exp(-max(0,f-t1-3)/4)*(f>=t1+3)+math.exp(-max(0,f-t2-4)/4)*(f>=t2+4));u=ez(f/120);look(Vector(lerp((.42,-1.75,1.86),(.14,-1.35,1.78),u))+hh(f,.6)+Vector((r.uniform(-1,1),0,r.uniform(-1,1)))*sh,Vector((.13,1.7,1.52)),32,None)
if SHOT=='s6':   # do haalat: akela / ABPM bhi
    bahar(150,-38);kird('B',-.14,-5.0,1.44);A_=grp(lambda:board3('akela',1.08,.605,post=1.98));B_=grp(lambda:board3('saath',1.08,.605,post=1.98));ta,tb=W(7,.30),W(7,2.0);pa_=grp(lambda:(box((0,.03,0),(1.02,.03,.35),wood('lakdib','#3A2414','#6E4A28'),.008),pic((0,.012,0),.99,.3267,'milega',rough=.4)));pb=grp(lambda:(box((0,.03,0),(1.02,.03,.35),wood('lakdib','#3A2414','#6E4A28'),.008),pic((0,.012,0),.99,.3267,'chh',rough=.4)));pc=grp(lambda:(box((0,.03,0),(1.02,.03,.35),wood('lakdib','#3A2414','#6E4A28'),.008),pic((0,.012,0),.99,.3267,'kha',rough=.4)));p1,p2=puff(-.78,-3.9,3,50),puff(.78,-3.9,4,50)
    TL=[(pa_,-.80,1.77,W(7,1.50),.05),(pb,.80,1.77,W(7,3.86),-.05),(pc,.80,1.39,W(7,4.66),-.05)]
    def anim(f):
        sh=0
        for e,x,t,r0 in((A_,-.80,ta,.05),(B_,.80,tb,-.05)):
            z,k=drop(f,t-6,3.2,6);e.location=(x,-3.9,z);e.rotation_euler=(.08*k*math.sin((f-t)*1.1),.04*k*math.sin((f-t)*.9),r0);hide(e,f<t-6);sh+=.022*math.exp(-max(0,f-t)/4)*(f>=t)
        for e,x,z0,t,r0 in TL:s=max(.001,bk((f-t)/8));e.location=(x,-3.96,z0);e.scale=(s,)*3;e.rotation_euler=(0,.06*math.exp(-max(0,f-t)/7)*math.sin((f-t)*.7),r0);hide(e,f<t)
        p1((f-ta)/30);p2((f-tb)/30);r=random.Random(f);u=ez(f/120);look(Vector(lerp((.14,-8.95,1.46),(-.04,-8.55,1.50),u))+hh(f)+Vector((r.uniform(-1,1),0,r.uniform(-1,1)))*sh,Vector((.0,-4.4,1.50)),33,None)
if SHOT=='s7':   # rate chart deewar par
    andar([("pic((-1.55,2.955,1.86),.52,.70,'cal',rough=.7)","pass"),("X,Z=.55,2.12; box(","X,Z=30,2.12; box(")]);kird('B',-.34,1.10,1.46);nl=mat('keel','#C9CCD0',.25,1);e=grp(lambda:(box((0,.03,0),(1.72,.05,2.06),wood('lakdib','#3A2414','#6E4A28'),.014),pic((0,.002,0),1.63,1.956,'rate',rough=.5),[cyl((sx*.80,.0,sz*.97),.018,.02,nl,16,(math.pi/2,0,0)) for sx in(-1,1) for sz in(-1,1)]),(.10,2.86,2.36));area((.1,-1.0,3.0),(.1,2.9,2.3),1.8,52,'#FFF0D8')
    def anim(f):
        z,k=drop(f,-5,1.5,7);e.location.z=2.36+z;e.rotation_euler=(0,.04*k*math.sin(f*.9),0);u=ez(f/70);look(Vector(lerp((-.04,-1.75,1.92),(.08,-1.35,2.02),u))+hh(f,.6),Vector((.09,2.6,2.02)),35,None)
if SHOT=='s5':
    bahar(150,-38);table(0,-4.55,1.62,.70,.80);T0=.80;px,py=-.0,-4.72;bd=mat('phb','#0C0C10',.2,.5,coat=1);ed=mat('phe','#B9BCC4',.22,1);n=3
    def rrect(w,h,r,k=10):return [(cx+r*math.cos(a),cy+r*math.sin(a)) for cx,cy,a0 in((w/2-r,-h/2+r,-math.pi/2),(w/2-r,h/2-r,0),(-w/2+r,h/2-r,math.pi/2),(-w/2+r,-h/2+r,math.pi)) for a in np.linspace(a0,a0+math.pi/2,k)]
    PH=empty((px,py,T0+.196),(-.20,0,0));P=rrect(.186,.380,.024);k=len(P);b=obj(mesh([(x,-.0065,z) for x,z in P]+[(x,.0065,z) for x,z in P],[tuple(range(k)),tuple(range(2*k-1,k-1,-1))]+[(i,k+i,k+(i+1)%k,(i+1)%k) for i in range(k)]),bd,bev=.0015);b.parent=PH;SC_=[]
    for q in range(n):
        P2=rrect(.176,.3618,.019);me=mesh([(x,-.0070,z) for x,z in P2],[tuple(range(len(P2)))]);uv=me.uv_layers.new()
        for l in me.loops:v=me.vertices[l.vertex_index].co;uv.data[l.index].uv=(v.x/.176+.5,v.z/.3618+.5)
        mm=imgmat(f'{SHOT}_{q}',.12,1.0);mm.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=(0,0,0,1);[mm.node_tree.links.remove(l) for l in list(mm.node_tree.links) if l.to_socket.name=='Base Color'];o=obj(me,mm);o.parent=PH;SC_.append(o)
    # chai, pen, lifafe, phone ka sahara
    box((px,py+.10,T0+.05),(.16,.09,.10),wood('sahara','#5B3418','#94602F'),.008);gl=mat('kaanchg','#F2FAFF',.02,trans=1);lathe((.27,-4.62,T0),[(.030,0),(.036,.02),(.043,.115),(.041,.115),(.034,.022),(.0005,.012)],gl,48);lathe((.27,-4.62,T0+.013),[(.0335,0),(.040,.080),(.0005,.080)],mat('chai','#A5602C',.25),40)
    for q in range(5):box((-.30+.004*q,-4.66,T0+.004+q*.006),(.22,.14,.005),mat('lif%d'%(q%3),['#E9D6A6','#F2E8D2','#D9B98A'][q%3],.85,bump=.2,scale=60),.001,(0,0,.2+.05*math.sin(q*3)))
    tube((-.36,-4.79,T0+.012),(-.24,-4.86,T0+.012),.006,mat('kalam','#16306F',.2,coat=1))
    if 1:kird('B',.42,-2.9,1.62);cut=[W(6,2.16),W(6,2.9)]
    else:kird('G',-.52,-2.5,1.58);kird('B',.56,-2.45,1.66);cut=[W(9,.15)+q*6 for q in range(5)]+[W(9,1.30),W(9,1.95)]
    def anim(f):
        q=sum(f>=c for c in cut);q=min(q,n-1)
        for i,o in enumerate(SC_):o.hide_render=i!=q
        j=.006*math.exp(-max(0,f-cut[-1])/5)*math.sin((f-cut[-1])*1.2)*(f>=cut[-1]);PH.rotation_euler=(-.20,j*4,0);u=ez(f/60)
        if 1:p=lerp((.03,-5.72,1.15),(.03,-5.52,1.11),u);t=(.02,-4.7,1.075)
        else:p=lerp((-.03,-5.72,1.15),(.03,-5.54,1.12),u);t=(.02,-4.7,1.085)
        look(Vector(p)+hh(f,.35),Vector(t),44,5.6);cam.dof.focus_distance=(Vector((px,py,1.0))-Vector(p)).length
if SHOT=='s8':
    flat('#BFD6EA',.5);expo=.45;w=mat('deew','#A9C7C4',.9,bump=.25,scale=20,var=.07);wd=wood('lakdi','#5B3418','#94602F',2.2,.38);fl=wood('farshl','#6A4426','#A3743F',2.0,.3,(1,8,1));tk=mat('takhta','#EFE7D2',.6);iron=mat('loha','#2A2624',.4,.8)
    for i in range(40):box((-3.2+i*.16,0,-.02),(.1585,7,.04),fl,.003)
    for a in((0,2.05,1.6,6.4,.1,3.2),(2.55,0,1.6,.1,7,3.2)):box(a[:3],a[3:],w,0)
    for y0,y1,z0,z1 in((-3.5,-.5,0,3.2),(1.4,2.1,0,3.2),(-.5,1.4,0,1.0),(-.5,1.4,2.5,3.2)):box((-2.25,(y0+y1)/2,(z0+z1)/2),(.1,y1-y0,z1-z0),w,0)
    [box((-2.22,.45,z),(.1,2.0,.06),wd) for z in(1.0,1.75,2.5)];[box((-2.22,y,1.75),(.07,.05,1.5),wd) for y in(-.5,.13,.76,1.4)];box((0,0,3.2),(6.4,7,.1),mat('chhat','#F2EEE4',.9))
    l=bpy.data.lights.new('s','SUN');l.energy=5;l.angle=.014;l.color=hx('#FFDFA8')[:3];o=bpy.data.objects.new('s',l);C.objects.link(o);o.rotation_euler=(Vector((1,.45,-.60))).to_track_quat('-Z','Y').to_euler();area((-1.9,.3,1.9),(1,.6,1),1.4,48,'#E6F0FF');area((.2,-2.6,2.8),(0,1.6,1.2),2.2,95,'#FFEBD0')
    table(.05,1.45,1.9,.75,.82);T0=.82;bk_=mat('kaalap','#17181C',.35,.2);SCW,SCH=1.44,.81
    box((.05,1.55,T0+.012),(.42,.26,.022),bk_,.008);box((.05,1.60,T0+.14),(.07,.04,.26),bk_,.01);box((.05,1.55,T0+.64),(SCW+.05,.05,SCH+.05),bk_,.012)
    mm=bpy.data.materials.new('scr');mm.use_nodes=True;pn=mm.node_tree.nodes['Principled BSDF'];im=mm.node_tree.nodes.new('ShaderNodeTexImage');pn.inputs['Base Color'].default_value=(0,0,0,1);pn.inputs['Roughness'].default_value=.18;mm.node_tree.links.new(im.outputs[0],pn.inputs['Emission Color']);pn.inputs['Emission Strength'].default_value=1.15;uvp(SCW,SCH,mm,(.05,1.522,T0+.64-SCH/2))
    box((.0,1.24,T0+.010),(.46,.15,.018),bk_,.005);[box((-.205+a*.0315,1.19+b*.034,T0+.022),(.026,.028,.010),mat('key','#2C2E35',.5),.003) for a in range(14) for b in range(4)];box((.32,1.23,T0+.014),(.06,.10,.026),bk_,.012)
    for q,(c,h) in enumerate((('#8E1118',.045),('#17457A',.038),('#1F7A4C',.05),('#C98A1E',.036))):z=T0+sum((.045,.038,.05,.036)[:q])+h/2;box((-.74,1.45,z),(.30,.22,h),mat('kit'+c,c,.55,bump=.1,scale=50),.004,(0,0,.1*math.sin(q*2.2)));box((-.74+.004,1.45-.004,z),(.294,.214,h-.010),tk,.001,(0,0,.1*math.sin(q*2.2)))
    lathe((.82,1.36,T0),[(.034,0),(.040,.01),(.040,.095),(.036,.095),(.036,.012),(.0005,.012)],mat('mag','#B3151B',.25,coat=.8),40);box((1.55,1.93,2.05),(1.3,.22,.035),wd,.006)
    for q in range(12):h=.24+.05*math.sin(q*2.7);box((1.02+q*.062,1.92,2.07+h/2),(.050,.16,h),mat('sk%d'%(q%5),['#8E1118','#17457A','#1F7A4C','#C98A1E','#5B3A7A'][q%5],.6),.004)
    lathe((1.98,1.90,2.07),[(.05,0),(.075,.11),(.08,.12)],mat('gamla','#B4562F',.85,bump=.3));leaves((1.98,1.90,2.32),.17,420,mat('pauda','#4C8C33',.5,var=.3),.05,1)
    kird('G',-.80,.55,1.50);kird('B',.86,.55,1.60);box((.05,1.975,2.62),(.78,.04,.78),wd,.012);pic((.05,1.952,2.62),.70,.70,'logo',rough=.4)
    def anim(f):
        simg(im,f'cls/{1+(f//2)%90:03d}.jpg');u=ez(f/110);p=lerp((.0,-3.0,1.62),(.03,-2.65,1.58),u);look(Vector(p)+hh(f,.7),Vector((.03,1.3,1.44)),28.5,None)

if SHOT=='s9':   # gaadi aayi: laane ka paisa band, baantne ka hak bacha
    bahar(150,-38);kird('G',-.62,-5.1,1.36);kird('B',.56,-5.0,1.46);YV=-1.75
    def van():
        r=mat('gaadil','#B3151B',.25,.1,coat=.8);k=mat('kaalag','#16161A',.5);gl=mat('sheesha','#22384A',.06,.2,coat=1);cr=mat('chamak','#C9CCD0',.2,1)
        box((.42,0,.98),(1.75,1.02,1.12),r,.08);box((-.82,0,.78),(.80,1.0,.72),r,.10);box((-.70,0,1.22),(.62,.94,.52),r,.12);box((-.985,0,1.25),(.10,.80,.36),gl,.03,(0,-.22,0));box((-.74,-.475,1.25),(.38,.02,.32),gl,.02);pic((.42,-.513,1.02),1.50,.63,'dakgadi',rough=.35);box((.02,0,.40),(2.5,.96,.10),k,.02);cyl((-1.235,-.32,.72),.075,.04,mat('batti','#FFF3C8',.2,emit=1.5),24,(0,math.pi/2,0));cyl((-1.235,.32,.72),.075,.04,mat('batti','#FFF3C8',.2,emit=1.5),24,(0,math.pi/2,0));box((-1.24,0,.47),(.06,.98,.12),cr,.02)
    V=grp(van);W_=[]
    for x in(-.78,.86):
        for y in(-.50,.50):W_.append(grp(lambda:(cyl((0,0,0),.30,.20,mat('tyrev','#15130F',.85,bump=.3,scale=60),40,(math.pi/2,0,0),.03),cyl((0,-.09,0),.16,.05,mat('chamak','#C9CCD0',.2,1),24,(math.pi/2,0,0)),[box((.10*math.cos(a),-.118,.10*math.sin(a)),(.09,.012,.028),mat('kaalag','#16161A',.5),.003,(0,-a,0)) for a in(0,1.257,2.513,3.77,5.03)]),(x,y,.30)))
    for w in W_:w.parent=V
    pl=lambda n:grp(lambda:(box((0,.03,0),(1.02,.03,.35),wood('lakdib','#3A2414','#6E4A28'),.008),pic((0,.012,0),.99,.3267,n,rough=.4)))
    A_=grp(lambda:board3('lana',1.02,.571,post=2.02));B_=grp(lambda:board3('baant',1.02,.571,post=2.02));pb,ph=pl('band'),pl('hak');t0=W(10,.50);ta,tb=W(11,.16),W(11,3.52);tc,td=W(11,2.92),W(11,4.90);p1,p2=puff(-.80,-3.9,3,46),puff(.80,-3.9,4,46);dv=puff(.2,-2.4,8,60,R=.9)
    def anim(f):
        u=(f-t0+10)/34;e=1-(1-cl(u))**3;x=7.2-7.0*e;V.location=(x,YV,0);V.rotation_euler=(0,.022*math.exp(-max(0,f-t0-22)/8)*math.sin((f-t0-22)*.6)*(f>=t0+22),0);[w.rotation_euler.__setitem__(1,(x-7.2)/.30) for w in W_];dv((f-t0-18)/30);sh=0
        for e_,x0,t,r0 in((A_,-.80,ta,.04),(B_,.80,tb,-.04)):
            z,k=drop(f,t-6,3.2,6);e_.location=(x0,-3.9,z);e_.rotation_euler=(.08*k*math.sin((f-t)*1.1),.04*k*math.sin((f-t)*.9),r0);hide(e_,f<t-6);sh+=.02*math.exp(-max(0,f-t)/4)*(f>=t)
        if f>=tc:A_.rotation_euler=(0,0,.04);A_.rotation_euler[1]=.10*(1-math.exp(-(f-tc)/6)*math.cos((f-tc)*.5))
        for e_,x0,t,q in((pb,-.80,tc,1),(ph,.80,td,0)):v=cl((f-t)/5);s=max(.001,(2.2-1.2*v*v) if q else bk((f-t)/8));e_.location=(x0,-3.97,1.78);e_.scale=(s,)*3;e_.rotation_euler=(0,(.14 if q else .05*math.exp(-max(0,f-t)/7)*math.sin((f-t)*.7)),.04 if q else -.04);hide(e_,f<t);sh+=.018*math.exp(-max(0,f-t-5)/4)*(f>=t+5)*q
        p1((f-ta)/30);p2((f-tb)/30);r=random.Random(f);v=ez((f-ta+20)/30);p=lerp((.05,-9.0,1.35),(.10,-8.75,1.48),v);look(Vector(p)+hh(f)+Vector((r.uniform(-1,1),0,r.uniform(-1,1)))*sh,Vector(lerp((.0,-4.4,1.30),(.0,-4.4,1.50),v)),33,None)
