def board3(img,w=1.5,h=.84,c='#3A2414',post=.95):   # khambe par asli patti
    lk=wood('lakdib','#3A2414','#6E4A28',3,.6,(1,1,9));box((0,.045,post+h/2),(w+.08,.05,h+.08),lk,.012);pic((0,.016,post+h/2),w,h,img,rough=.4);[box((sx*w*.32,.085,(post+h)/2),(.075,.05,post+h),lk,.008) for sx in(-1,1)];[cyl((sx*(w/2-.07),.012,post+h/2+sz*(h/2-.07)),.014,.012,mat('keel','#C9CCD0',.25,1),16,(math.pi/2,0,0)) for sx in(-1,1) for sz in(-1,1)]
if SHOT=='s1':
    bahar();kird('G',-.70,-4.35,1.66)
    D=grp(lambda:setattr(txt('DA',.56,.24,paint('laalp','#A60A10')),'location',(0,0,0)));five=txt('+5%',.66,.26,gold(),bev=.02);six=txt('₹600?',.44,.22,paint('harap','#0F8F45'),'baloo.ttf',800);h1=1;h2=W(0,3.80);d1=puff(.62,-3.0,1,60,R=1.1);d2=puff(.62,-3.0,2,60,R=1.1)
    hill=obj(mesh([(.62+r*math.cos(a)*1.25,-3.0+r*math.sin(a)*.4,z) for r,z in((.62,.0),(.48,.07),(.25,.09)) for a in np.linspace(0,2*math.pi,25)[:-1]],[(j*24+i,j*24+(i+1)%24,(j+1)*24+(i+1)%24,(j+1)*24+i) for j in range(2) for i in range(24)]),_m['mitti2x'],smooth=True)
    def anim(f):
        z,k=drop(f,-7,1.9,9);z2,k2=drop(f,-1,2.2,9);u=bk((f-h2)/9) if f>=h2 else 0;lift=.50*u;x=.55;w_=.03*math.exp(-max(0,f-h2)/9)*math.sin((f-h2)*.8)*(f>=h2)
        five.location=(x,-3.0,-.02+z+lift);five.scale=(1,1-.06*k,1);five.rotation_euler=(math.pi/2,0,-.10+w_);D.location=(x,-3.0,0.70+z2+lift);D.rotation_euler=(0,0,-.10-w_);six.location=(x,-3.0,-.50+.51*u);six.rotation_euler=(math.pi/2,0,-.10);hill.scale=(1,1,.001+u);hill.hide_render=u<=0
        d1((f-2)/30);d2((f-h2)/30);r=random.Random(f);sh=.03*math.exp(-max(0,f-2)/5)*(f>=2)+.03*math.exp(-max(0,f-h2)/5)*(f>=h2)
        look(Vector((-.10+.0012*f,-8.55+.70*eo(f/22)+.0030*f,1.22))+hh(f)+Vector((r.uniform(-1,1),0,r.uniform(-1,1)))*sh,Vector((.0,-3.2,1.18+.10*ez((f-h2)/14))),29,None)
if SHOT=='s2':
    bahar(150,-38);kird('B',0,-5.0,1.62);a=grp(lambda:board3('sach',1.10,.62,post=1.72));b=grp(lambda:board3('afw',1.10,.62,post=1.72));t1,t2=W(1,1.30),W(1,2.24);p1,p2=puff(-.78,-3.9,3,50),puff(.78,-3.9,4,50)
    def anim(f):
        for e,x,t,r0 in((a,-.80,t1,.07),(b,.80,t2,-.07)):
            z,k=drop(f,t-6,3.2,6);e.location=(x,-3.9,z);e.rotation_euler=(.10*k*math.sin((f-t)*1.1),.05*k*math.sin((f-t)*.9),r0);e.hide_render=f<t-6
            for o in e.children_recursive:o.hide_render=f<t-6
        p1((f-t1)/30);p2((f-t2)/30);r=random.Random(f);sh=.025*(math.exp(-max(0,f-t1)/4)*(f>=t1)+math.exp(-max(0,f-t2)/4)*(f>=t2));u=ez((f-t1+16)/18)
        look(Vector((.10,-7.75-1.05*u,1.42))+hh(f)+Vector((r.uniform(-1,1),0,r.uniform(-1,1)))*sh,Vector((.0,-4.6,1.22+.32*u)),34,None)
if SHOT=='s3':
    andar();kird('B',-.50,.30,1.56);e_=.0;g=[]
    chn=mat('zanjeer','#8b8f96',.3,1);disp=empty((.25,1.7,2.72))
    def pn():
        box((0,.06,0),(1.72,.10,1.36),mat('dibba','#15171C',.7),.03);pic((0,.005,.50),1.60,.267,'dah',rough=.4);[tube((sx*.7,.06,.68),(sx*.7,.06,1.1),.010,chn) for sx in(-1,1)]
    e=grp(pn,(.42,1.7,2.66));n63=pic((.42,1.695,2.56),1.10,.685,'d63',emit=.65);n68=pic((.42,1.694,2.56),1.10,.685,'d68',emit=.60);an=grp(lambda:(box((0,.02,0),(1.42,.03,.215),wood('lakdib','#3A2414','#6E4A28'),.006),pic((0,.002,0),1.38,.19,'anu')),(.42,1.63,2.09))
    V=[148.6,148.5,149.1,149.9,150.8,151.9,153.2,154.4,155.5,156.7,157.5];X=[-.12+k*.138 for k in range(12)];ST=[stack(X[k],1.60,1.055,int(round((v-147.2)/.62))+5,.056,.025,k) for k,v in enumerate(V)];t0,t1=W(2,.90),W(2,2.5)
    gl=mat('kaanchn','#DDF2FF',.03,trans=1);tb=lathe((X[11],1.60,1.055),[(.062,0),(.062,.62),(.057,.62),(.057,.012),(.0005,.012)],gl,40);T3=[]
    for n,k,w in(('jan',.35,W(2,1.0)),('nov',9.35,W(2,2.6)),('dis',11.35,W(2,2.9))):
        i=int(k);T3.append((grp(lambda:(box((0,.012,.075),(.41,.012,.230),wood('lakdib','#3A2414','#6E4A28'),.004),pic((0,.004,.075),.40,.221,n)),((.07,.92,1.36)[('jan','nov','dis').index(n)],1.36,1.09),(-.16,0,0)),w))
    tf=W(2,4.25);area((.3,-1.2,2.7),(.3,1.6,1.4),1.6,42,'#FFE6C0')
    def anim(f):
        for k,s in enumerate(ST):
            for q,o in enumerate(s):t=t0+k*4.2+q*.55;z=max(0,1-(f-t)/6)**1.0;zz=o.get('z0');zz=zz if zz is not None else o.location.z;o['z0']=zz;o.hide_render=f<t;o.location.z=zz+.8*(z**1.6)
        for e2,w in T3:s=max(.001,bk((f-w)/8));e2.scale=(s,)*3
        u=cl((f-tf+5)/10);n63.rotation_euler=(math.pi/2+math.pi/2*cl(u*2),0,0);n68.rotation_euler=(math.pi/2-math.pi/2*(1-cl(u*2-1)),0,0);n63.hide_render=u>.5;n68.hide_render=u<=.5;s=max(.001,bk((f-tf-7)/9));an.scale=(s,)*3
        v=ez((f-t0+6)/22);z=ez((f-tf+16)/18);p=lerp((-.10,-3.5,1.62),(.22,-3.2,1.70),v);p=lerp(p,(.25,-3.2,1.85),z);t=lerp((-.05,1.2,1.62),(.24,1.6,1.72),v);t=lerp(t,(.27,1.6,1.92),z);look(Vector(p)+hh(f),Vector(t),34,None)
if SHOT=='s4':
    andar([("    for k in range(9): box((.35+","    for k in range(0): box((.35+")]);kird('B',.10,2.22,1.62,.46);br=mat('peetal','#C99A3E',.25,1,bump=.04,scale=60);wd=wood('trewood','#3E2210','#7A4A24',3,.3,(1,8,1));tx,ty,tz=.10,1.55,1.055
    box((tx,ty,tz+.010),(.86,.40,.02),wd,.004);[box((tx,ty+s*.20,tz+.05),(.88,.022,.10),wd,.005) for s in(-1,1)];[box((tx+s*.43,ty,tz+.05),(.022,.40,.10),wd,.005) for s in(-1,1)];box((tx,ty-.216,tz+.055),(.60,.010,.135),br,.004);pic((tx,ty-.2225,tz+.055),.575,.1265,'tray',rough=.3)
    tg=grp(lambda:(box((0,.03,-.03),(.05,.03,.26),wood('lakdib','#3A2414','#6E4A28'),.004),box((0,.012,.13),(.74,.02,.255),mat('laaltag','#7A0E12',.5),.008),pic((0,.0,.13),.72,.2496,'nahi',rough=.35)),(tx,ty+.02,tz+.02));th=W(3,1.62);d=puff(tx,ty,6,24,'#D9C9A8',.25)
    def anim(f):
        z,k=drop(f,th-5,.9,5);tg.location=(tx,ty+.02,tz+.02+z);tg.rotation_euler=(-.10+.10*k*math.sin((f-th)*1.2),0,.02);[setattr(o,'hide_render',f<th-5) for o in tg.children_recursive];d((f-th)/30)
        u=ez(f/34);p=lerp((-.10,-1.35,1.95),(.06,-.78,1.86),u);look(Vector(p)+hh(f,.7),Vector(lerp((.08,1.7,1.52),(.10,1.7,1.46),u)),32,4.5);cam.dof.focus_distance=(Vector((tx,ty+.2,1.3))-Vector(p)).length
if SHOT=='s5':
    hdri(150,.95,4.3,32,-40);expo=.12;far=mat('khetm','#6F8F3C',.95,bump=.5,scale=1.2,var=.4);obj(mesh([(-900,-60,-.03),(900,-60,-.03),(900,1500,-.03),(-900,1500,-.03)],[(0,1,2,3)]),far)
    dr=dirt('kinara');obj(mesh([(-3.1,-14,-.012),(3.1,-14,-.012),(3.1,120,-.012),(-3.1,120,-.012)],[(0,1,2,3)]),dr)
    m=bpy.data.materials.new('dambar');m.use_nodes=True;N,L=m.node_tree.nodes,m.node_tree.links;p=N['Principled BSDF'];tc=N.new('ShaderNodeTexCoord');mp=N.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(.45,)*3;L.new(tc.outputs['Object'],mp.inputs[0])
    for fn,sock,cs in(('asphalt.jpg','Base Color',0),('asphalt_r.jpg','Roughness',1)):
        i=N.new('ShaderNodeTexImage');i.image=bpy.data.images.load(f'{TEX}/{fn}');L.new(mp.outputs[0],i.inputs[0])
        if cs:i.image.colorspace_settings.name='Non-Color'
        L.new(i.outputs[0],p.inputs[sock])
        if not cs:b=N.new('ShaderNodeBump');b.inputs['Strength'].default_value=.5;b.inputs['Distance'].default_value=.01;L.new(i.outputs[0],b.inputs['Height']);L.new(b.outputs[0],p.inputs['Normal'])
    n=220;V=[];rg=np.random.default_rng(3);ed=np.cumsum(rg.normal(0,.03,(n+1,2)),0);ed-=np.linspace(0,1,n+1)[:,None]*ed[-1];ed=np.clip(ed,-.12,.12)+rg.normal(0,.012,(n+1,2))
    for i in range(n+1):y=-14+i*.6;V+=[(-1.55+ed[i,0],y,.0),(1.55+ed[i,1],y,.0)]
    obj(mesh(V,[(2*i,2*i+1,2*i+3,2*i+2) for i in range(n)]),m);[box((0,-10+k*3.2,.003),(.10,1.5,.004),mat('safedp','#D9D4C4',.8,bump=.6,scale=40,var=.3),0) for k in range(38)]
    pebbles(5200,(-3.2,3.2),(-7,17),seed=5,avoid=lambda x,y:abs(x)<1.45);tufts(2600,(-8,8),(-5,34),lambda x,y:abs(x)<2.15+.3*math.sin(y*1.9),6,.24)
    for i in range(9):
        for sx in(-1,1):tree(sx*(5.6+.9*math.sin(i*2.3+sx)),2+i*6.6+sx*1.5,6.4+math.sin(i*1.7),2.5,6500)
    for i in range(16):
        for sx in(-1,1):leaves((sx*(3.9+.5*math.sin(i*3)),i*3.1+sx,.35),.6,620,mat('jhaadi%d'%(i%2),['#3E7A2C','#6A9A3C'][i%2],.6,var=.3),.075,.8)
    for i in range(18):x=-90+i*10.5;leaves((x,95+8*math.sin(i*2.1),3.2),5.5+1.4*math.sin(i*1.9),1500,mat('door','#58783F',.8,var=.2),.6,.7)
    kh=mat('khamba','#8C8A84',.9,bump=.4,scale=20,var=.2)
    for i in range(6):y=5+i*13;tube((4.4,y,0),(4.4,y,7.2),.10,kh);tube((3.6,y,6.8),(5.2,y,6.8),.05,kh);[tube((4.4+q,y,6.9),(4.4+q,y+13,6.9),.010,mat('taar','#1b1b1b',.5)) for q in(-.7,0,.7)]
    # meel ke patthar
    def meel(img,x,y,s=1.0,ry=0):
        w,h=.98,1.274;n=20;P=[(-w/2,0),(w/2,0)]+[(w/2*math.cos(a),h-w*.30+w*.30*math.sin(a)) for a in np.linspace(0,math.pi,n)];d=.24;k=len(P);v=[(a,-d/2,b) for a,b in P]+[(a,d/2,b) for a,b in P];me=mesh(v,[tuple(range(k)),tuple(range(2*k-1,k-1,-1))]+[(i,(i+1)%k,k+(i+1)%k,k+i)[::-1] for i in range(k)]);uv=me.uv_layers.new()
        for pg in me.polygons:
            pg.material_index=0 if pg.index==0 else 1
            for li in pg.loop_indices:a=me.vertices[me.loops[li].vertex_index].co;uv.data[li].uv=(a.x/w+.5,a.z/h)
        me.materials.append(imgmat(img,.75));o=obj(me,mat('pattharp','#E6DFC9',.9,bump=.6,scale=18,var=.2));o.scale=(s,)*3;b=box((0,0,.05),(1.25,.45,.14),mat('chabutra','#9A958A',.9,bump=.7,scale=14,var=.25),.02);e=empty((x,y,0),(0,0,ry));o.parent=e;b.parent=e;return e
    meel('p1',-1.42,3.1,1.12,.20);meel('p2',1.42,8.0,1.12,-.20);meel('p3',-1.42,12.9,1.12,.20)
    # aakhir me dakghar
    b4=set(bpy.data.objects);w=mat('chuna','#E9CF98',.9,bump=.5,scale=16,var=.2);red=mat('geru','#8E2219',.85,bump=.5,scale=16,var=.3);box((0,2,1.9),(7,3.4,3.8),w,.03);box((0,.27,.45),(7.02,.06,.9),red,.01);box((0,1.6,3.95),(7.5,4.6,.2),mat('safed','#E9E1CE',.85,var=.1),.03);box((0,.2,3.35),(4.4,.08,.95),red,.02);pic((0,.15,3.35),4.2,.88,'naam');box((0,.27,1.2),(1.3,.08,2.3),wood('darwaza','#1F5C56','#2F7D74',3,.5,(8,1,1)),.02);[box((x,.27,1.6),(1.2,.08,1.2),mat('kaanch','#20333B',.08,coat=1),.01) for x in(-2.3,2.3)];dabba(1.9,-.6,1.2);e=empty()
    for o in set(bpy.data.objects)-b4-{e}:
        if o.parent is None:o.parent=e
    e.location=(0,24,0);kird('G',-.60,-1.2,1.55);kird('B',.62,-1.05,1.66);w0,w1,w2,w3=W(5,-.12),W(5,.10),W(5,1.72),W(5,2.98)
    def anim(f):
        a=ez((f-w0+4)/26);b=ez((f-w2+8)/28);c=ez((f-w3+8)/28);y=-4.7+.002*f+4.0*a+4.9*b+4.9*c;x=.10*a-.20*b+.20*c;tx=-.80*a+1.60*b-1.60*c;e2=min(1,a)
        look(Vector((x,y,1.42-.05*a))+hh(f,1.6),Vector((tx,y+3.5,1.20-.10*a)),27,None)
        for who,i,j,o in KD:o.hide_render=(o.location.y-y)<.45
if SHOT=='s6':
    andar([("pic((-1.55,2.955,1.86),.52,.70,'cal',rough=.7)","pass"),("X,Z=.55,2.12; box(","X,Z=30,2.12; box(")]);kird('B',.10,.55,1.50);nl=mat('keel','#C9CCD0',.25,1);cy=2.88
    def cal3(n):box((0,.02,-.01),(.98,.03,1.28),mat('gattac','#8a7350',.9),.006);pic((0,.002,0),.95,1.254,n,rough=.6);[tube((-.42+q*.105,-.004,.60),(-.42+q*.105,-.004,.68),.008,nl) for q in range(9)];box((0,.0,.655),(.95,.02,.02),mat('laalrod','#8E1118',.4),.004);[tube((s*.35,.0,.67),(0,.0,.90),.005,nl) for s in(-1,1)];cyl((0,0,.90),.018,.05,nl,16,(math.pi/2,0,0))
    c1=grp(lambda:cal3('c1'),(-.62,cy,2.42));c2=grp(lambda:cal3('c2'),(.78,cy,2.42));t1,t2=W(6,.28),W(6,2.45);ar=mat('teer','#E3A516',.35,coat=.6);AR=[]
    for k in range(20):
        a=k/19;x=lambda u:-.55+1.26*u;z=lambda u:3.16+.32*math.sin(math.pi*u);u0,u1=a*.92,(a+1/19)*.92;AR.append((tube((x(u0),cy-.06,z(u0)),(x(u1),cy-.06,z(u1)),.020,ar),a))
    tip=lathe((.72,cy-.06,3.17),[(.07,0),(.0005,.15)],ar,24,(0,math.pi*.82,0));area((.1,-1.2,3.0),(.1,2.9,2.3),1.6,48,'#FFE6C0')
    def anim(f):
        for e,t in((c1,t1),(c2,t2)):
            k=max(0,f-t);z,_=drop(f,t-6,1.6,6);e.location.z=2.42+(z if f<t else 0);e.rotation_euler=(0,.09*math.exp(-k/11)*math.cos(k*.42)*(f>=t),0);[setattr(o,'hide_render',f<t-6) for o in e.children_recursive]
        for o,a in AR:o.hide_render=f<t2-2+a*9-8
        tip.hide_render=f<t2+1
        u=ez(f/60);v=ez((f-t2+10)/16);p=lerp((-.30,-2.5,1.75),(.0,-2.35,1.85),u);p=lerp(p,(.08,-2.55,1.9),v);look(Vector(p)+hh(f),Vector(lerp((-.15,2,1.95),(.08,2,2.0),max(u*.5,v))),35,None)
if SHOT=='s7':
    bahar(150,-38);table(0,-4.55,1.62,.70,.80);kird('G',0,-3.75,1.84);T0=.80;gd=gold();P=[]
    for sx,img,s,n,w in((-1,'t12','+₹600',6,W(7,2.80)),(1,'t10','+₹500',5,W(7,4.36))):
        x=sx*.375;pl=grp(lambda:(box((0,.03,-.03),(.05,.03,.26),wood('lakdib','#3A2414','#6E4A28'),.004),box((0,.012,.13),(.58,.018,.24),wood('lakdib','#3A2414','#6E4A28'),.006),pic((0,.001,.13),.565,.2157,img)),(x*1.1,-4.36,T0+.115),(-.06,0,0));g=[]
        for k in range(n):g.append(stack(x-.235+(k%3)*.10+(0 if k<3 else .0)+(.04 if k>2 else 0)+.13*0,-4.60-(.10 if k>2 else 0),T0,15,.042,.0115,k+n))
        t=txt(s,.125,.045,paint('harap','#0F8F45'),'baloo.ttf',800,.005);t.location=(x+.10*0,-4.86,T0+.012);t.rotation_euler=(math.pi/2-.18,0,0);P.append((pl,g,t,w,W(7,1.0) if sx<0 else W(7,3.65)))
    DT=grp(lambda:setattr(txt('68%',.27,.09,gd,bev=.007),'location',(0,0,0)),(0,-4.72,T0));tq=W(7,1.0)
    def anim(f):
        z,k=drop(f,-3,.9,6);v=1-ez((f-tq+3)/7);DT.location=(0,-4.72,T0+.004+z);DT.scale=(max(.001,v),)*3;DT.rotation_euler=(0,0,.10+3.0*(1-v));[setattr(o,'hide_render',v<=.01) for o in DT.children]
        for pl,g,t,w,wp in P:
            s=max(.001,bk((f-wp)/8));pl.scale=(s,)*3
            for k,st in enumerate(g):
                for q,o in enumerate(st):tt=w-4+k*1.3+q*.5;zz=o.get('z0');zz=zz if zz is not None else o.location.z;o['z0']=zz;u=max(0,1-(f-tt)/6);o.hide_render=f<tt;o.location.z=zz+.7*u**1.6
            s=max(.001,bk((f-w)/8));t.scale=(s,)*3
        u=ez(f/70);p=lerp((-.08,-7.30,1.55),(.04,-6.85,1.50),u);look(Vector(p)+hh(f,.8),Vector((0,-4.4,1.22-.03*u)),30,9);cam.dof.focus_distance=(Vector((0,-4.6,1.0))-Vector(p)).length
if SHOT in('s8','s9'):
    bahar(150,-38);table(0,-4.55,1.62,.70,.80);T0=.80;px,py=-.0,-4.72;bd=mat('phb','#0C0C10',.2,.5,coat=1);ed=mat('phe','#B9BCC4',.22,1);n=3 if SHOT=='s8' else 8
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
    if SHOT=='s8':kird('B',.42,-2.9,1.62);cut=[W(8,1.60),W(8,2.05)]
    else:kird('G',-.52,-2.5,1.58);kird('B',.56,-2.45,1.66);cut=[W(9,.15)+q*6 for q in range(5)]+[W(9,1.30),W(9,1.95)]
    def anim(f):
        q=sum(f>=c for c in cut);q=min(q,n-1)
        for i,o in enumerate(SC_):o.hide_render=i!=q
        j=.006*math.exp(-max(0,f-cut[-1])/5)*math.sin((f-cut[-1])*1.2)*(f>=cut[-1]);PH.rotation_euler=(-.20,j*4,0);u=ez(f/60)
        if SHOT=='s8':p=lerp((.03,-5.72,1.15),(.03,-5.52,1.11),u);t=(.02,-4.7,1.075)
        else:p=lerp((-.03,-5.72,1.15),(.03,-5.54,1.12),u);t=(.02,-4.7,1.085)
        look(Vector(p)+hh(f,.35),Vector(t),44,5.6);cam.dof.focus_distance=(Vector((px,py,1.0))-Vector(p)).length
if SHOT=='s10':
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
if SHOT=='h1':
    TW,TP=json.load(open('hook.json'))
    andar();wd=wood('lakdib','#3A2414','#6E4A28');gd=gold();HK=[]
    def pt(n):box((0,.02,.47),(.665,.03,.925),wd,.010);pic((0,.002,.47),.635,.889,n,rough=.5)
    a=grp(lambda:pt('hk1'),(-.348,1.66,1.056),(0,0,.04));b=grp(lambda:pt('hk2'),(.348,1.66,1.056),(0,0,-.04))
    for sx in(-1,1):HK.append([stack(sx*.352+(k-1.5)*.118,1.44+.03*(k%2),1.055,11,.053,.0125,k+5*sx) for k in range(4)])
    ex=stack(.352+.06,1.30,1.055,9,.053,.0125,40);pl=txt('+₹600',.118,.045,paint('harap','#0F8F45'),'baloo.ttf',800,.006);pl.rotation_euler=(math.pi/2-.12,0,-.04)
    tg=grp(lambda:(box((0,.01,0),(.50,.02,.222),mat('laaltag','#7A0E12',.5),.008),pic((0,-.002,0),.485,.2156,'pakka',rough=.35)),(.36,1.60,1.30));tw=TW;tp=TP;area((0,-1.4,2.9),(0,1.6,1.4),1.6,34,'#FFE9C8');d=puff(.35,1.3,4,26,'#D9B98A',.25)
    def anim(f):
        for k,st in enumerate(HK[0]+HK[1]):
            for q,o in enumerate(st):t=-40;zz=o.get('z0');zz=zz if zz is not None else o.location.z;o['z0']=zz;u=max(0,1-(f-t)/6);o.hide_render=f<t;o.location.z=zz+.7*u**1.6
        for q,o in enumerate(ex):t=tw-3+q*.8;zz=o.get('z0');zz=zz if zz is not None else o.location.z;o['z0']=zz;u=max(0,1-(f-t)/6);o.hide_render=f<t;o.location.z=zz+.8*u**1.6
        z,k=drop(f,tw,.8,6);pl.location=(.33,1.16,1.060+z);pl.hide_render=f<tw;d((f-tw-6)/30)
        u=cl((f-tp)/5);tg.scale=(max(.001,2.4-1.4*u*u),)*3;tg.location=(.37,1.60-.45*(1-u),1.275);tg.rotation_euler=(0,.16,0);[setattr(o,'hide_render',f<tp) for o in tg.children_recursive]
        r=random.Random(f);sh=.012*(math.exp(-max(0,f-tp-5)/4)*(f>=tp+5)+math.exp(-max(0,f-tw-6)/4)*(f>=tw+6));u=eo(f/80);za,ka=drop(f,-5,.5,7);zb,kb=drop(f,-2,.6,7);a.location.z=1.056+za;b.location.z=1.056+zb;a.rotation_euler=(0,.03*ka*math.sin(f*1.1),.04);b.rotation_euler=(0,.03*kb*math.sin(f*1.1),-.04)
        look(Vector((.02,-.98+.16*u,1.55))+hh(f,.5)+Vector((r.uniform(-1,1),0,r.uniform(-1,1)))*sh,Vector((.0,1.5,1.50)),31.5,5.6);cam.dof.focus_distance=2.35
