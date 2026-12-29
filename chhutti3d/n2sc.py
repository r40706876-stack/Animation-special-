exec(open('lib3.py').read())
M=a['m'];N=int(a.get('n',9));FRS=eval(a.get('f','range(N)'));random.seed(4)
def woodm(n,c1,c2,sc=(.25,2.2,2.2),ax='Y',rough=.45,coat=.3):
    m,b,nt=mat(n,rough=rough);x=nt.nodes.new('ShaderNodeTexWave');tc=nt.nodes.new('ShaderNodeNewGeometry');mp=nt.nodes.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=sc;nt.links.new(tc.outputs['Position'],mp.inputs[0]);nt.links.new(mp.outputs[0],x.inputs['Vector']);x.bands_direction=ax;x.inputs['Scale'].default_value=2.2;x.inputs['Distortion'].default_value=7;x.inputs['Detail'].default_value=5
    c=ramp(nt,x.outputs[1],[(.1,c1),(1,c2)]);nt.links.new(c.outputs[0],b.inputs['Base Color']);bump(nt,b,x.outputs[1],.22,.008);b.inputs['Coat Weight'].default_value=coat;b.inputs['Coat Roughness'].default_value=.25;return m
def world(col,st):
    w=bpy.data.worlds.new('w');S.world=w;w.use_nodes=True;b=w.node_tree.nodes['Background'];b.inputs[0].default_value=(*col,1);b.inputs[1].default_value=st;return w
def parcel(p,loc,sz,rot=0):
    """cardboard box with printed face, tape, dented edges"""
    kr=plaster('krf',(.30,.17,.075),(.44,.27,.13),.8);tp=mat('tape',(.62,.45,.24),.25)[0];w,d,h=sz;x,y,z=loc
    o=[box('pb',(w,d,h),(0,0,h/2),kr,.012),plane('pf',w*.985,h*.975,(0,-d/2-.0015,h/2),tex('pfm',p,.75),90),box('tp',(w*.12,d*1.004,.003),(0,0,h+.001),tp,0),box('sl',(.004,d*.98,.002),(0,0,h+.0025),mat('dk',(.10,.05,.02),.9)[0],0)]
    e=bpy.data.objects.new('P',None);S.collection.objects.link(e)
    for q in o:q.parent=e
    e.location=loc;e.rotation_euler=(0,0,R(rot));return e
iron=mat('iron',(.05,.05,.055),.35,1)[0];steel=mat('steel',(.70,.71,.73),.24,1)[0];brass=mat('brass',(.75,.48,.16),.2,1)[0]
paper=mat('wh',(.84,.80,.70),.75)[0];kraft=mat('kr',(.60,.40,.20),.8)[0];red=mat('red',(.55,.02,.02),.4)[0]
if M in('K','KP'):
    world((.62,.72,.9),.32);cam=camera(45);SC=(.40,.30)
    fn=lambda u:((.36-.36*u,-1.55-1.05*u,1.42+.10*u),(.20-.18*u,.55+.3*u,1.27+.22*u))
    if M=='K':
        cr=plaster('cream',(.50,.38,.22),(.80,.70,.50));rd=plaster('red2',(.22,.02,.018),(.40,.045,.035),.45);wd=woodm('ground',(.10,.042,.016),(.32,.155,.065),rough=.33,coat=.6);wd2=woodm('wd2',(.075,.03,.012),(.20,.09,.035),(2.2,2.2,.25),'X')
        box('top',(4.6,.86,.07),(0,.30,.915),wd,.018);box('fr',(4.5,.70,.90),(0,.34,.44),wd2,.004)
        for x in(-1.6,-.8,0,.8,1.6):
            for sx,sz,dx,dz in((.70,.05,0,.33),(.70,.05,0,-.33),(.05,.70,-.34,0),(.05,.70,.34,0)):box('pn',(sx,.03,sz),(x+dx,-.02,.44+dz),wd,.006)
        box('wl',(7,.2,3.6),(0,2.75,1.8),cr,0);box('wr',(7,.02,1.25),(0,2.64,.62),rd,0);box('rail',(7,.05,.06),(0,2.62,1.27),wd2,.006);box('fl',(7,6,.05),(0,0,-.02),plaster('fl',(.16,.12,.09),(.30,.24,.19),.35),0)
        plane('cb',1.05,.20,(0.02,-.045,.66),tex('cbm','tx/b_cnt.png',.45),90)
        # sorting case with letters
        cs=mat('case',(.17,.075,.03),.5)[0]
        for bx in(-1.55,1.42):
            for i in range(4):box('v',(.03,.36,1.45),(bx+(i-1.5)*.36,2.45,1.95),cs,.004)
            for j in range(5):box('h',(1.12,.36,.03),(bx,2.45,1.24+j*.355),cs,.004)
            cl=[paper,kraft,paper,mat('p3',(.70,.62,.44),.8)[0],red,mat('bl',(.10,.22,.45),.7)[0]]
            for i in range(3):
                for j in range(4):
                    x_=bx+(i-1.5)*.36+.03
                    for q in range(random.randint(4,10)):
                        w_=random.uniform(.010,.028);h_=random.uniform(.16,.28)
                        if x_+w_>bx+(i-.5)*.36-.03:break
                        o=box('l',(w_,.26,h_),(x_+w_/2,2.43+random.uniform(-.03,.03),1.26+j*.355+h_/2),random.choice(cl),0);o.rotation_euler[1]=R(random.gauss(3,3));x_+=w_+.006
        # two hanging enamel boards
        for x,p in((-.45,'b_old'),(.47,'b_new')):
            box('bb',(.82,.035,.425),(x,2.50,2.36),iron,.008);plane('bf',.80,.405,(x,2.479,2.36),tex('m'+p,f'tx/{p}.png',.4),90)
            for s in(-.32,.32):tube((x+s,2.52,2.57),(x+s*.6,2.60,2.86),.006,iron)
        # window grille with daylight at the back, calendar notice
        box('wb',(.50,.05,.60),(0.02,2.62,1.72),cs,.01);plane('wn',.42,.52,(0.02,2.588,1.72),tex('ntc','tx/b_rate.png',.7),90)
        # scale
        x,y=SC;enm=mat('enm',(.055,.20,.30),.3)[0];cyl(.035,.05,(x,y,1.02),iron,24)
        box('sb',(.56,.44,.09),(x,y,.995),enm,.022);box('sp',(.60,.46,.022),(x,y,1.068),steel,.008);box('dp',(.24,.012,.062),(x-.10,y-.226,.997),mat('dp',(.008,.008,.01),.12)[0],.004)
        for k,c in enumerate(((.02,.5,.1),(.8,.35,.02))):ball(.011,(x+.10+k*.045,y-.224,.997),mat('kn%d'%k,c,.3,em=1.5)[0])
        # counter clutter: ledger, stamp pad, rubber stamp, letters, pen stand, bell
        for k in range(9):o=box('e',(.27,.19,.008),(-.62+random.gauss(0,.008),.10+random.gauss(0,.006),.955+k*.0085),paper if k%3 else kraft,.002);o.rotation_euler[2]=R(14+random.gauss(0,4))
        cyl(.05,.012,(-.30,-.02,.957),brass,32);cyl(.012,.05,(-.30,-.02,.985),brass,16);ball(.022,(-.30,-.02,1.02),mat('hw',(.17,.05,.02),.22)[0])
        cyl(.035,.09,(.94,.16,.995),mat('ps',(.12,.20,.42),.3)[0],28)
        for k,c in enumerate(((.02,.03,.3),(.5,.02,.02),(.02,.02,.02))):tube((.94+.01*k-.01,.16,.97),(.92+.03*k,.15+.02*k,1.13),.005,mat('pn%d'%k,c,.3)[0])
        # brass pendant lamps
        for x_ in(-.95,.95):
            tube((x_,1.1,3.6),(x_,1.1,2.62),.006,iron);cyl(.17,.12,(x_,1.1,2.60),mat('shd',(.02,.13,.07),.2)[0],40,r2=.05);ball(.04,(x_,1.1,2.55),mat('blb',(1,.70,.36),em=30)[0]);light('POINT',(x_,1.1,2.45),16,(1,.72,.42),.06)
        light('AREA',(-2.6,-1.6,2.7),95,(1,.80,.56),1.0,(0,.6,1.1));light('AREA',(2.4,-2.6,2.0),22,(.62,.78,1),1.6,(0,.6,1.1));light('SPOT',(0,.6,3.4),130,(1,.86,.62),.2,(0,2.5,2.2),75)
        plates(cam,fn,N,FRS);aux(cam,fn,N,FRS)
    else:   # the parcel alone, frame by frame, with its shadow on the counter and scale
        x,y=SC;sm_=mat('shc',(.5,.4,.3),.6)[0]
        for o in(box('sp',(.60,.46,.022),(x,y,1.068),sm_,.008),box('top',(4.6,.86,.07),(0,.30,.915),sm_,.018)):o.is_shadow_catcher=True
        pc=parcel('tx/pc20.png',(x,y,1.08),(.43,.34,.31),-7);light('AREA',(-2.6,-1.6,2.7),95,(1,.80,.56),1.0,(0,.6,1.1));light('AREA',(2.4,-2.6,2.0),22,(.62,.78,1),1.6,(0,.6,1.1));light('POINT',(-.95,1.1,2.45),16,(1,.72,.42),.06);light('POINT',(.95,1.1,2.45),16,(1,.72,.42),.06)
        S.render.film_transparent=True;S.render.image_settings.color_mode='RGBA';os.makedirs(OUT,exist_ok=True);S.render.use_border=True;S.render.border_min_x,S.render.border_max_x,S.render.border_min_y,S.render.border_max_y=.2,1,.15,.95
        import n2t
        for f_ in FRS:
            t=f_/24;l,q=fn(n2t.uK(t));cam.location=l;cam.rotation_euler=(Vector(q)-Vector(l)).to_track_quat('-Z','Y').to_euler();dz,ry,sq=n2t.drop(t);pc.location[2]=1.08+dz;pc.rotation_euler=(R(ry*.6),R(ry),R(-7));pc.scale=(1+sq*.5,1+sq*.5,1-sq);S.render.filepath=os.path.abspath(f'{OUT}/k{f_:03d}.png');bpy.ops.render.render(write_still=True)
        print('KP_DONE',flush=True)
if M in('D1','D2','DP'):
    D2=M!='D1';cam=camera(49);DX=.46
    fn=lambda u:((-.26+.26*u,-2.75+.24*u,1.42),(.02+.06*u,1.0,1.42+.02*u))
    if M=='DP':
        pc=parcel('tx/pc10.png',(0,0,0),(.40,.30,.31),-6);pc.location=(-.3,.9,1.0);light('AREA',(-2.6,-1.6,3.2),130,(1,.80,.56),1.0,(0,.6,1.1));world((.62,.72,.9),.7);S.render.film_transparent=True;S.render.image_settings.color_mode='RGBA';plates(cam,fn,3,[1])
    else:
        w=world((.5,.6,.8),1);nt=w.node_tree;bg=nt.nodes['Background'];tc=nt.nodes.new('ShaderNodeTexCoord');sp=nt.nodes.new('ShaderNodeSeparateXYZ');nt.links.new(tc.outputs['Generated'],sp.inputs[0])
        c=ramp(nt,sp.outputs[2],[(0,(1,.70,.45)),(.14,(.85,.66,.56)),(.4,(.34,.50,.80)),(.9,(.12,.28,.66))] if D2 else [(0,(.80,.86,.92)),(.2,(.52,.70,.92)),(.8,(.13,.33,.74))]);nt.links.new(c.outputs[0],bg.inputs[0]);bg.inputs[1].default_value=.62 if D2 else .72
        l=bpy.data.lights.new('sun','SUN');l.energy=5.6 if D2 else 5.0;l.color=(1,.66,.36) if D2 else (1,.92,.80);l.angle=R(1.4);o=bpy.data.objects.new('sun',l);S.collection.objects.link(o);o.rotation_euler=Vector((.78,.80,-.46) if D2 else (-.50,.62,-.95)).to_track_quat('-Z','Y').to_euler()
        m,b,nt=mat('ground',rough=.95);n=nz(nt,2.2,12);c=ramp(nt,n.outputs[0],[(.3,(.20,.12,.065)),(.7,(.42,.28,.16))]);nt.links.new(c.outputs[0],b.inputs['Base Color']);r_=nz(nt,40,6);bump(nt,b,r_.outputs[0],.8,.03);plane('g',40,40,(0,5,0),m,0)
        rs_=random.Random(2);st=plaster('stn',(.24,.18,.13),(.45,.37,.30),.9)
        for k in range(90):ball(rs_.uniform(.008,.03),(rs_.uniform(-1.8,1.8),rs_.uniform(-1.8,1.4),.004),st,(1,rs_.uniform(.7,1.3),.6))
        blue=plaster('blue',(.13,.34,.42),(.27,.53,.60));ochre=plaster('ochre',(.34,.13,.05),(.50,.22,.09),.8);wd=woodm('wd',(.09,.036,.014),(.26,.12,.048),(2.4,2.4,.25),'X',.5,.2);wdg=woodm('wdg',(.02,.09,.055),(.05,.20,.12),(2.4,2.4,.25),'X',.5,.25)
        # wall with door hole and window
        def wl(x0,x1,z0,z1,m=blue,y=2.1):box('w',(x1-x0,.24,z1-z0),((x0+x1)/2,y,(z0+z1)/2),m,0)
        wl(-3,DX-.46,.0,2.9);wl(DX+.46,3,0,2.9);wl(DX-.46,DX+.46,2.22,2.9)
        for x0,x1 in((-3,DX-.46),(DX+.46,3)):box('dd',(x1-x0,.02,.62),((x0+x1)/2,1.975,.31),ochre,.004)
        # alpona border dots on the plinth line
        wm=mat('wm',(.85,.80,.70),.8)[0]
        for k in range(-20,21):
            x=k*.14
            if abs(x-DX)>.55:o=cyl(.022,.006,(x,1.962,.70),wm,14);o.rotation_euler=(R(90),0,0);o=box('tr',(.045,.006,.045),(x+.07,1.962,.70),wm,0);o.rotation_euler=(0,R(45),0)
        box('st',(1.5,.62,.17),(DX,1.70,.085),st,.02);box('st2',(1.2,.30,.09),(DX,1.28,.045),st,.02)
        for sx,sz,dx,dz in((1.02,.09,0,2.24),(.09,2.10,-.47,1.22),(.09,2.10,.47,1.22)):box('df',(sx,.16,sz),(DX+dx,1.96,dz),wd,.012)
        def leaf(hx,ang,sg):
            e=bpy.data.objects.new('L',None);S.collection.objects.link(e);o=[box('lf',(.425,.045,2.0),(sg*.2125,0,1.18),wdg,.008)]
            for z,h_ in((.60,.62),(1.32,.62),(1.90,.34)):o.append(box('p',(.27,.02,h_),(sg*.2125,-.030,z),wdg,.014))
            o.append(box('hd',(.03,.03,.14),(sg*.375,-.055,1.18),brass,.008))
            for q in o:q.parent=e
            e.location=(hx,1.98,0);e.rotation_euler[2]=R(ang)
        leaf(DX-.43,-98 if D2 else 0,1);leaf(DX+.43,98 if D2 else 0,-1)
        if D2:
            box('in',(3.4,.1,2.9),(DX,4.2,1.4),plaster('inw',(.52,.30,.13),(.74,.48,.24)),0);box('inf',(3,2.4,.05),(DX,3.2,.15),st,0);light('POINT',(DX+.3,3.0,2.1),75,(1,.66,.34),.15);cyl(.10,.22,(DX+.28,3.9,.30),brass,32,r2=.17);cyl(.17,.12,(DX+.28,3.9,.47),brass,32,r2=.08);box('sh',(.9,.25,.04),(DX,4.0,1.55),wd,.005)
            for k in range(5):cyl(.055,.13,(DX-.34+k*.17,3.98,1.64),steel if k%2 else brass,20)
        else:
            tube((DX-.09,1.90,1.30),(DX+.09,1.90,1.30),.010,iron);box('lk',(.095,.045,.105),(DX,1.875,1.19),brass,.014);torus(.032,.008,(DX,1.875,1.262),steel);box('kh',(.012,.01,.03),(DX,1.850,1.185),iron,0)
        # slate on the wall
        box('sl',(.92,.03,.70),(-.50,1.965,1.93),wd,.012);plane('slate',.86,.64,(-.50,1.9475,1.93),plaster('slt',(.018,.024,.022),(.040,.050,.045),.75),90)
        plane('np',.27,.125,(DX+.66,1.972,1.78),tex('npm','tx/b_np.png',.4),90)
        # toran: mango leaves and marigold
        lm=leafmat('lm',(.035,.12,.02),(.12,.30,.05));mg=mat('mg',(.95,.36,.02),.7)[0];mg2=mat('mg2',(.98,.62,.05),.7)[0]
        for k in range(15):
            x=DX-.50+k/14*1.0;z=2.17-.07*math.sin(k/14*math.pi*3)**2;ball(.030,(x,1.85,z),mg if k%2 else mg2)
            o=mesh('lf',[(0,0,0),(.028,-.012,-.07),(0,0,-.17),(-.028,-.012,-.07)],[(0,1,2,3)],lm);o.location=(x,1.86,z-.02)
        # eaves of clay tiles
        tile,b,nt=mat('tile',rough=.75);x=nz(nt,2.4,10);c=ramp(nt,x.outputs[0],[(.30,(.13,.035,.018)),(.5,(.42,.12,.05)),(.72,(.56,.21,.09))]);nt.links.new(c.outputs[0],b.inputs['Base Color'])
        NX,ROW=360,12;vs=[];fs=[]
        for j in range(ROW):
            for q in(0,1):
                f=(j+q*1.08)/ROW;y=1.35+2.6*f;z=2.66+1.2*f+(.055 if q==0 else 0)
                for i in range(NX+1):vs.append((-3.2+6.4*i/NX,y,z+.042*abs(math.sin(i/NX*math.pi*32))**.8))
            b_=j*2*(NX+1)
            for i in range(NX):fs.append((b_+i,b_+i+1,b_+NX+1+i+1,b_+NX+1+i))
        mesh('roof',vs,fs,tile,True).modifiers.new('s','SOLIDIFY').thickness=.02;tube((-3.2,1.40,2.64),(3.2,1.40,2.64),.045,wd)
        for k in range(-6,7):tube((k*.5,1.36,2.66),(k*.5,2.2,3.0),.028,wd)
        # tulsi, pots, broom, slippers, tree and leaves
        cl_=plaster('clay',(.34,.11,.045),(.52,.20,.09),.8);sq=plaster('sq',(.70,.62,.50),(.86,.80,.68),.8)
        box('t1',(.40,.40,.10),(1.18,.95,.05),sq,.012);box('t2',(.30,.30,.46),(1.18,.95,.33),sq,.012);box('t3',(.38,.38,.07),(1.18,.95,.58),ochre,.012);leaves([((1.18,.95,.86),.20,.20,.26)],1500,.030,lm)
        for x,y,r in((-1.10,1.62,.13),(-.82,1.70,.10)):
            cyl(r*.72,r*1.7,(x,y,r*.85),cl_,32,r2=r);cyl(r*1.08,.035,(x,y,r*1.7),cl_,32);leaves([((x,y,r*1.7+r*1.4),r*1.5,r*1.5,r*1.5)],700,.038,lm)
            for k in range(9):ball(.024,(x+rs_.uniform(-r,r),y-r*1.15,r*2.4+rs_.uniform(0,r*1.4)),mg if k%2 else mg2)
        for s in(0,.13):o=box('cp',(.085,.23,.022),(DX-.42+s,1.42,.185 if 0 else .012),mat('cp%f'%s,(.05,.12,.30),.6)[0],.01);o.rotation_euler[2]=R(8)
        leaves([((-2.15,-.2,3.15),.7,.5,.45),((-1.62,-.6,3.0),.26,.3,.22)],1500,.070,lm);tube((-2.6,1,0),(-2.0,.2,3.0),.12,wd)
        leaves([((-3,9,3.4),2.4,1.6,1.8),((3.2,10,3.6),2.6,1.6,2.0)],5000,.16,lm)
        plates(cam,fn,N,FRS);aux(cam,fn,N,FRS)
if M in('C','CB'):
    cam=camera(50);fn=lambda u:((.16-.30*u,-3.05+.30*u,1.40),(.02-.03*u,1.0,1.60))
    def lights():
        light('AREA',(-2.8,-2.0,3.4),150,(1,.80,.56),1.1,(0,.9,1.2));light('AREA',(2.6,-2.8,2.2),34,(.62,.78,1),1.6,(0,.9,1.1));light('SPOT',(0,-.2,3.9),120,(1,.88,.66),.2,(0,1.8,2.4),80)
    world((.62,.72,.9),.34)
    if M=='CB':
        st=mat('st',(.62,.02,.02),.28,.2)[0];wh=mat('w2',(.86,.84,.78),.35)[0]
        box('bm',(1.40,.055,.13),(0,.70,1.5),st,.012);box('bf',(1.02,.012,.108),(0,.668,1.5),mat('bf',(.015,.017,.02),.3)[0],.003)
        for s in(-1,1):
            box('sl',(.10,.13,.20),(s*.735,.70,1.5),steel,.014);cyl(.018,.03,(s*.735,.625,1.5),brass,20,rot=(R(90),0,0))
            for k in range(3):box('w',(.035,.058,.131),(s*(.545+k*.06),.70,1.5),wh,.002)
        lights();S.render.film_transparent=True;S.render.image_settings.color_mode='RGBA';plates(cam,fn,3,[1])
    else:
        cr=plaster('cream',(.50,.38,.22),(.80,.70,.50));rd=plaster('red2',(.22,.02,.018),(.40,.045,.035),.45);wd=woodm('wd',(.09,.036,.014),(.26,.12,.048),(2.4,2.4,.25),'X',.45,.3)
        m,b,nt=mat('ground');n=nz(nt,1.3,4);r=ramp(nt,n.outputs[0],[(.44,(.05,)*3),(.60,(.45,)*3)]);nt.links.new(r.outputs[0],b.inputs['Roughness']);n2=nz(nt,7,12);c=ramp(nt,n2.outputs[0],[(.3,(.075,.050,.036)),(.7,(.20,.14,.10))]);nt.links.new(c.outputs[0],b.inputs['Base Color']);bump(nt,b,n2.outputs[0],.25,.02);plane('g',30,30,(0,5,0),m,0)
        box('wl',(8,.2,4.6),(0,1.95,2.3),cr,0);box('wr',(8,.02,1.05),(0,1.84,.52),rd,0);box('rl',(8,.05,.06),(0,1.82,1.07),wd,.006);box('plinth',(8,.35,.14),(0,1.70,.07),plaster('pl',(.20,.16,.13),(.36,.30,.25),.4),.02)
        box('yb',(1.16,.05,.44),(0,1.80,2.70),wd,.014);plane('yf',1.08,.36,(0,1.772,2.70),plaster('slt',(.018,.024,.022),(.040,.050,.045),.75),90)
        for s in(-1,1):
            box('rail',(.06,.06,2.62),(s*.735,.76,1.31),steel,.008);box('base',(.22,.24,.06),(s*.735,.74,.03),iron,.01);ball(.045,(s*.735,.76,2.66),brass)
            cyl(.080,.06,(.70,1.79,2.70+s*.095),iron,32,rot=(R(90),0,0));ball(.062,(.70,1.76,2.70+s*.095),mat('lm%d'%s,(.30,.02,.02) if s>0 else (.02,.22,.07),.12)[0])
        box('top',(1.62,.07,.07),(0,.76,2.60),steel,.01);box('rb',(.155,.02,1.79),(-.735+.115,.735,1.48),wd,.004);plane('rp',.135,1.76,(-.735+.115,.7245,1.48),tex('rpm','tx/ruler.png',.6),90)
        lm=leafmat('lm',(.035,.12,.02),(.12,.30,.05));cl_=plaster('clay',(.34,.11,.045),(.52,.20,.09),.8);mg=mat('mg',(.95,.36,.02),.7)[0]
        for x,y,r_ in((-1.02,1.32,.13),(1.05,1.25,.12)):
            cyl(r_*.72,r_*1.7,(x,y,r_*.85),cl_,32,r2=r_);cyl(r_*1.08,.035,(x,y,r_*1.7),cl_,32);leaves([((x,y,r_*3.1),r_*1.4,r_*1.4,r_*1.5)],700,.038,lm)
            for k in range(8):ball(.024,(x+random.uniform(-r_,r_),y-r_*1.1,r_*2.6+random.uniform(0,r_*1.4)),mg)
        plane('p1',.62,.40,(-1.02,1.842,1.62),tex('p1','tx/w_bank.png',.8),90);plane('p2',.60,.26,(1.05,1.842,1.62),tex('p2','tx/w_school.png',.8),90)
        for s in(-.62,.62):tube((s,1.4,4.4),(s,1.4,3.52),.006,iron);cyl(.15,.11,(s,1.4,3.50),mat('shd%f'%s,(.02,.13,.07),.2)[0],40,r2=.05);ball(.038,(s,1.4,3.455),mat('blb%f'%s,(1,.70,.36),em=30)[0]);light('POINT',(s,1.35,3.36),14,(1,.72,.42),.06)
        lights();plates(cam,fn,N,FRS);aux(cam,fn,N,FRS)
