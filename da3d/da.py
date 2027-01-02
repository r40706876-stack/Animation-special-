"""DA 5% reel: har seen poori 3D jagah me, kirdaar 2D (sprite) usi roshni me khade."""
import re,sys,math,random,json,os
SHOT=sys.argv[1];SRC=open('set3d.py').read()
head=SRC[:SRC.index("INFO={}; anim=None")]
exec(head);INFO={};anim=None;expo=0;depth_out=lambda*a:None
M=json.load(open('meta.json'));L_=M['L'];CU=json.load(open('cuts.json'));F0=CU[SHOT][0]
W=lambda i,s:int(round((L_[i]['s']+s)*30))-F0      # line i ke andar s second -> is shot ka frame
def block(n,rep=()):
    i=SRC.index(f"if SET=='{n}':");m=re.search(r"\n(?=\S)",SRC[i:]);b=SRC[i:i+m.start()]
    for a,c in rep:
        assert a in b,a;b=b.replace(a,c)
    return b
def use(n,rep=()):g=globals();g['SET']=n;exec(block(n,rep),g)
cl=lambda x,a=0,b=1:max(a,min(b,x))
ez=lambda x:(lambda x:x*x*(3-2*x))(cl(x))
eo=lambda x:1-(1-cl(x))**3
def bk(x):x=cl(x);return 1+2.7*(x-1)**3+1.7*(x-1)**2
def lerp(a,b,u):return tuple(p+(q-p)*u for p,q in zip(a,b))
def hh(f,k=1):t=f/30;return Vector((.012*math.sin(t*2.1)+.006*math.sin(t*5.3+1),0,.010*math.sin(t*2.7+2)+.004*math.sin(t*6.1)))*k
def drop(f,t0,h=2.4,n=7):   # girkar jhatka: (upar kitna, dabaav)
    u=(f-t0)/n
    if u<1:return h*(1-max(0,u)**2),0
    k=f-t0-n;return .10*h*.35*abs(math.sin(k*.42))*math.exp(-k*.22),math.exp(-k*.35)
def empty(loc=(0,0,0),rot=(0,0,0)):o=bpy.data.objects.new('e',None);C.objects.link(o);o.location=loc;o.rotation_euler=rot;return o
def grp(fn,loc=(0,0,0),rot=(0,0,0)):   # fn me bani sab cheez ek khaali ke neeche
    b=set(bpy.data.objects);fn();e=empty()
    for o in set(bpy.data.objects)-b-{e}:
        if o.parent is None:o.parent=e
    e.location=loc;e.rotation_euler=rot;return e
# ---- asli aasmaan
def hdri(rot=0,st=1.0,sun=4.2,el=34,az=-38,col='#FFE2B4',bg=None):
    w=bpy.data.worlds.new('w');S.world=w;w.use_nodes=True;N,L=w.node_tree.nodes,w.node_tree.links;t=N.new('ShaderNodeTexEnvironment');t.image=bpy.data.images.load(TEX+'/puresky.hdr');tc=N.new('ShaderNodeTexCoord');mp=N.new('ShaderNodeMapping');mp.inputs['Rotation'].default_value=(0,0,math.radians(rot));L.new(tc.outputs['Generated'],mp.inputs[0]);L.new(mp.outputs[0],t.inputs[0]);L.new(t.outputs[0],N['Background'].inputs[0]);N['Background'].inputs[1].default_value=st
    if sun:
        l=bpy.data.lights.new('s','SUN');l.energy=sun;l.angle=.014;l.color=hx(col)[:3];o=bpy.data.objects.new('s',l);C.objects.link(o);a,e=math.radians(az),math.radians(el);d=Vector((-math.sin(a)*math.cos(e),math.cos(a)*math.cos(e),-math.sin(e)));o.rotation_euler=d.to_track_quat('-Z','Y').to_euler()   # az: camera ke peeche-daayein(+)/baayein(-)
# ---- asli zameen: mitti, dher saari kankar, sookhi ghaas
def dirt(n='mitti2x',c1='#7E5A38',c2='#BE9160',c3='#D9B486'):
    m=bpy.data.materials.new(n);m.use_nodes=True;N,L=m.node_tree.nodes,m.node_tree.links;p=N['Principled BSDF'];p.inputs['Roughness'].default_value=.95;tc=N.new('ShaderNodeTexCoord')
    def noise(s,d=10,r=.62):q=N.new('ShaderNodeTexNoise');q.inputs['Scale'].default_value=s;q.inputs['Detail'].default_value=d;q.inputs['Roughness'].default_value=r;L.new(tc.outputs['Object'],q.inputs['Vector']);return q
    a,b,c=noise(.55),noise(6),noise(60,6,.7);mx=N.new('ShaderNodeMath');mx.operation='MULTIPLY_ADD';L.new(b.outputs[0],mx.inputs[0]);mx.inputs[1].default_value=.55;m2=N.new('ShaderNodeMath');m2.operation='MULTIPLY';L.new(a.outputs[0],m2.inputs[0]);m2.inputs[1].default_value=.45;L.new(m2.outputs[0],mx.inputs[2]);r=N.new('ShaderNodeValToRGB');e=r.color_ramp.elements;e[0].position=.36;e[1].position=.62;e[0].color=hx(c1);e[1].color=hx(c3);x=e.new(.49);x.color=hx(c2);L.new(mx.outputs[0],r.inputs[0])
    hs=N.new('ShaderNodeMixRGB');hs.blend_type='MULTIPLY';hs.inputs[0].default_value=.55;L.new(r.outputs[0],hs.inputs[1]);r2=N.new('ShaderNodeValToRGB');r2.color_ramp.elements[0].position=.38;r2.color_ramp.elements[1].position=.60;r2.color_ramp.elements[0].color=(.45,.42,.40,1);L.new(c.outputs[0],r2.inputs[0]);L.new(r2.outputs[0],hs.inputs[2]);L.new(hs.outputs[0],p.inputs['Base Color'])
    b1=N.new('ShaderNodeBump');b1.inputs['Strength'].default_value=.55;b1.inputs['Distance'].default_value=.05;L.new(b.outputs[0],b1.inputs['Height']);b2=N.new('ShaderNodeBump');b2.inputs['Strength'].default_value=.7;b2.inputs['Distance'].default_value=.012;L.new(c.outputs[0],b2.inputs['Height']);L.new(b1.outputs[0],b2.inputs['Normal']);L.new(b2.outputs[0],p.inputs['Normal']);_m[n]=m;return m
def pebbles(n,xr,yr,smin=.006,smax=.035,seed=1,avoid=None):
    rg=np.random.default_rng(seed);ico=[(-1,1.6,0),(1,1.6,0),(-1,-1.6,0),(1,-1.6,0),(0,-1,1.6),(0,1,1.6),(0,-1,-1.6),(0,1,-1.6),(1.6,0,-1),(1.6,0,1),(-1.6,0,-1),(-1.6,0,1)];V0=np.array(ico)/1.9;FC=np.array([(0,11,5),(0,5,1),(0,1,7),(0,7,10),(0,10,11),(1,5,9),(5,11,4),(11,10,2),(10,7,6),(7,1,8),(3,9,4),(3,4,2),(3,2,6),(3,6,8),(3,8,9),(4,9,5),(2,4,11),(6,2,10),(8,6,7),(9,8,1)])
    for g,col in enumerate(('#8F7355','#B79C7C','#6E5B48')):
        P=np.stack([rg.uniform(*xr,n//3),rg.uniform(*yr,n//3)],1)
        if avoid:P=np.array([q for q in P if not avoid(*q)])
        k=len(P);s=smin+(smax-smin)*rg.random(k)**5;V=V0[None]*rg.uniform(.6,1.3,(k,12,1))*np.stack([s,s*rg.uniform(.6,1,k),s*rg.uniform(.35,.7,k)],1)[:,None];a=rg.uniform(0,6.28,k);ca,sa=np.cos(a)[:,None],np.sin(a)[:,None];X=V[...,0]*ca-V[...,1]*sa+P[:,:1];Y=V[...,0]*sa+V[...,1]*ca+P[:,1:];Z=V[...,2]+(s*.18)[:,None]
        me=bpy.data.meshes.new('p');me.from_pydata(np.stack([X,Y,Z],2).reshape(-1,3).tolist(),[],(FC[None]+np.arange(k)[:,None,None]*12).reshape(-1,3).tolist());obj(me,mat('kan%d'%g,col,.9,bump=.3,scale=60,var=.2),smooth=True)
def tufts(n,xr,yr,avoid=None,seed=4,h=.16,cols=('#5E8A30','#86A045','#B7A65A')):   # ghaas ke gucche
    r=random.Random(seed);G=[([],[]) for _ in cols];c=0
    while c<n:
        x,y=r.uniform(*xr),r.uniform(*yr)
        if avoid and avoid(x,y):continue
        c+=1;hh_=h*r.uniform(.5,1.5);g=r.choices(range(len(cols)),[5,3,1.6])[0]
        for q in range(r.randint(7,13)):
            V,F=G[g];a=r.uniform(0,6.28);d=r.uniform(0,.06);b=r.uniform(.2,.75)*hh_;w=.0055;k=len(V);bx,by=x+d*math.cos(a),y+d*math.sin(a);H_=hh_*r.uniform(.6,1.1);dx,dy=math.cos(a),math.sin(a);px,py=-dy*w,dx*w
            V+=[(bx-px,by-py,0),(bx+px,by+py,0),(bx+dx*b*.35+px*.8,by+dy*b*.35+py*.8,H_*.6),(bx+dx*b*.35-px*.8,by+dy*b*.35-py*.8,H_*.6),(bx+dx*b,by+dy*b,H_)];F+=[(k,k+1,k+2,k+3),(k+3,k+2,k+4)]
    for (V,F),col in zip(G,cols):obj(mesh(V,F),mat('gh'+col,col,.6,var=.25,scale=5))
# ---- 2D kirdaar 3D jagah me
KD=[]
def lmat(n,em):
    m=bpy.data.materials.new(n);m.use_nodes=True;Nn,Ll=m.node_tree.nodes,m.node_tree.links;b=Nn['Principled BSDF'];i=Nn.new('ShaderNodeTexImage');Ll.new(i.outputs[0],b.inputs['Base Color']);Ll.new(i.outputs['Alpha'],b.inputs['Alpha']);Ll.new(i.outputs[0],b.inputs['Emission Color']);b.inputs['Emission Strength'].default_value=em;b.inputs['Roughness'].default_value=.6;b.inputs['Specular IOR Level'].default_value=.25;j=Nn.new('ShaderNodeTexImage');nm=Nn.new('ShaderNodeNormalMap');nm.inputs['Strength'].default_value=.8;Ll.new(j.outputs[0],nm.inputs['Color']);Ll.new(nm.outputs[0],b.inputs['Normal']);return m,i,j
def simg(node,path,data=False):
    old=node.image;im=bpy.data.images.load(os.path.abspath(path));node.image=im
    if data:im.colorspace_settings.name='Non-Color'
    if old:bpy.data.images.remove(old)
def uvp(w,h,m,loc=(0,0,0),rot=(0,0,0)):
    me=mesh([(-w/2,0,0),(w/2,0,0),(w/2,0,h),(-w/2,0,h)],[(0,1,2,3)]);uv=me.uv_layers.new()
    for k,c in enumerate([(0,0),(1,0),(1,1),(0,1)]):uv.data[k].uv=c
    return obj(me,m,loc,rot)
def kird(who,x,y,h=1.7,z=0,em=.05):u=h/465;m,i,j=lmat('kd'+who,em);o=uvp(460*u,540*u,m,(x,y,z-.004));KD.append((who,i,j,o));return o
def kd(f):
    for who,i,j,o in KD:
        if o.hide_render:continue
        simg(i,f'sp/{SHOT}_{who}_{f:04d}.webp');simg(j,f'sp/{SHOT}_{who}_{f:04d}_n.webp',True)
# ---- 3D akshar
def txt(s,size,depth,m,font='roboto.ttf',wt=900,bev=.014):
    from PIL import Image,ImageDraw,ImageFont
    import cv2
    ft=ImageFont.truetype(font,360,layout_engine=ImageFont.Layout.RAQM)
    try:ft.set_variation_by_axes([wt] if 'baloo' in font else [wt,100])
    except Exception:pass
    bb=ft.getbbox(s);w,h=bb[2]-bb[0]+40,bb[3]-bb[1]+40;im=Image.new('L',(w,h),0);ImageDraw.Draw(im).text((20-bb[0],20-bb[1]),s,font=ft,fill=255);a=cv2.GaussianBlur(np.array(im),(0,0),1.2);a=(a>127).astype(np.uint8);cs,_=cv2.findContours(a,cv2.RETR_CCOMP,cv2.CHAIN_APPROX_NONE);k=size/(h-40);cu=bpy.data.curves.new('t','CURVE');cu.dimensions='2D';cu.fill_mode='BOTH';cu.extrude=depth/2;cu.bevel_depth=bev;cu.bevel_resolution=3
    for c in cs:
        c=c[:,0].astype(float)
        if len(c)<14:continue
        g=np.exp(-.5*(np.arange(-6,7)/2.6)**2);g/=g.sum();c=np.stack([np.convolve(np.r_[c[-6:,q],c[:,q],c[:6,q]],g,'valid') for q in(0,1)],1);c=cv2.approxPolyDP(c.astype(np.float32)[:,None],.45,True)[:,0];sp=cu.splines.new('POLY');sp.points.add(len(c)-1);sp.use_cyclic_u=True
        for p,(x,y) in zip(sp.points,c):p.co=((x-w/2)*k,(h-20-y)*k,0,1)
    o=bpy.data.objects.new('t',cu);C.objects.link(o);cu.materials.append(m);o.rotation_euler=(math.pi/2,0,0);return o
gold=lambda:mat('sona','#F2A72C',.20,1,bump=.04,scale=30)
paint=lambda n,c:mat(n,c,.32,0,coat=.6,bump=.05,scale=40)
def puff(x,y,seed=1,n=46,col='#C9A679',R=1.0):   # zameen se udti dhool ke dhele
    rg=np.random.default_rng(seed);O=[]
    for k in range(n):
        me=mesh([tuple(v) for v in np.array([(-1,-1,-1),(1,-1,-1),(0,1,-1),(0,0,1)])*rg.uniform(.6,1.3,(4,3))],[(0,1,2),(0,1,3),(1,2,3),(0,2,3)]);o=obj(me,mat('dhool',col,.95));a=rg.uniform(0,6.28);O.append((o,a,rg.uniform(.6,2.4)*R,rg.uniform(1.2,3.6)*R,rg.uniform(.006,.030)*R,rg.uniform(2,9,3)))
    def up(t):
        for o,a,v,w,s,r in O:
            z=w*t-4.9*t*t;o.hide_render=t<0 or z<-.02
            if not o.hide_render:o.location=(x+v*math.cos(a)*t,y+v*math.sin(a)*t*.6,max(.01,z));o.scale=(s,)*3;o.rotation_euler=tuple(r*t)
    up(-1);return up
WALL=[("mat('chuna','#F3E2B8',.9,bump=.25,scale=22,var=.10)","mat('chuna','#E9CF98',.9,bump=.55,scale=16,var=.22)"),("mat('geru','#9C2A20',.85,bump=.2,scale=22,var=.15)","mat('geru','#8E2219',.85,bump=.5,scale=16,var=.32)"),("mat('safed','#F6F1E4',.8,bump=.1,scale=30)","mat('safed','#E9E1CE',.85,bump=.35,scale=18,var=.14)")]
def bahar(rot=150,az=-38,sun=4.2,el=34,st=.95):
    global expo
    use('bahar',WALL+[("sky(30,215,.115); expo=-.05","pass"),("g=mat('mitti','#B98B5A',.95,bump=.7,scale=9,var=.3)","g=dirt()"),("grass(26000,","0 and grass(26000,")]);hdri(rot,st,sun,el,az);expo=.12
    pebbles(5200,(-4.5,4.5),(-9,-.6),seed=2);tufts(1500,(-9,9),(-6,14),lambda x,y:(-4.7<x<4.7 and y>-.5) or abs(x+.25*math.sin(y*2))<1.95+.3*math.sin(x*5+y*3));tufts(130,(-2.6,2.6),(-6.5,-.6),lambda x,y:abs(x)<1.2,9,.10)
    for i in range(9):x=-30+i*7.4;tree(x,24+4*math.sin(i*2.3),6.5+math.sin(i*1.7),2.6,2600)
def andar(rep=()):
    global expo
    use('andar',[("flat('#BFD6EA',.35); expo=.15","flat('#BFD6EA',.45)")]+list(rep));expo=.28
def cloth(n,c):return mat(n,c,.9,bump=.4,scale=120,var=.1)
def table(x,y,w=1.7,d=.8,h=.78):
    wd=wood('mezl','#4A2A14','#8E5A2C',2.4,.38,(1,9,1));box((x,y,h-.025),(w,d,.05),wd,.012);[box((x+sx*(w/2-.07),y+sy*(d/2-.07),(h-.05)/2),(.07,.07,h-.05),wd,.008) for sx in(-1,1) for sy in(-1,1)];box((x,y-d/2+.06,h-.10),(w-.14,.03,.10),wd,.006)
def coinm():return mat('sikka','#D7A64A',.28,1,bump=.05,scale=90)
def stack(x,y,z,n,r=.045,th=.0085,sd=0):
    rr=random.Random(sd);O=[]
    for q in range(n):o=cyl((x+rr.uniform(-.003,.003),y+rr.uniform(-.003,.003),z+th*(q+.5)),r,th*.94,coinm(),40,bev=.0016);O.append(o)
    return O
exec(open('seen.py').read())
R=S.render;R.engine='CYCLES';Y=S.cycles;Y.device='CPU';Y.samples=SPP;Y.use_adaptive_sampling=True;Y.adaptive_threshold=.035;Y.use_denoising=True;Y.denoiser='OPENIMAGEDENOISE';Y.max_bounces=6;Y.diffuse_bounces=3;Y.glossy_bounces=3;Y.transmission_bounces=6;Y.transparent_max_bounces=10;Y.sample_clamp_indirect=5;Y.caustics_reflective=False;Y.caustics_refractive=False
R.resolution_x=SC;R.resolution_y=SC*16//9;R.use_persistent_data=True;R.image_settings.file_format='JPEG';R.image_settings.quality=95;S.view_settings.view_transform='AgX';S.view_settings.look='AgX - High Contrast';S.view_settings.exposure=expo
import time
for f in range(A,B,STEP):
    t=time.time();anim(f);kd(f);R.filepath=os.path.abspath(f'{OUT}/{SHOT}_{f:04d}.jpg');bpy.context.view_layer.update();bpy.ops.render.render(write_still=True);print(SHOT,f,round(time.time()-t,1),'s',flush=True)
