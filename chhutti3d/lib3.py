import bpy,math,sys,os,time
from mathutils import Vector
a=dict(x.split('=') for x in sys.argv[1:]);W=int(a.get('w',720));SPP=int(a.get('spp',16));OUT=a.get('out','fb');FR=eval(a.get('fr','range(216)'))
FPS=24;B0=5.42;R=math.radians
bpy.ops.wm.read_factory_settings(use_empty=True);S=bpy.context.scene
S.render.engine='CYCLES';C=S.cycles;C.device='CPU';C.samples=SPP;C.use_adaptive_sampling=True;C.adaptive_threshold=.05
C.use_denoising=True;C.denoiser='OPENIMAGEDENOISE';C.max_bounces=4;C.diffuse_bounces=2;C.glossy_bounces=2;C.transparent_max_bounces=6;C.sample_clamp_indirect=3;C.caustics_reflective=False;C.caustics_refractive=False
S.render.resolution_x=W;S.render.resolution_y=W*16//9;S.render.threads_mode='FIXED';S.render.threads=int(a.get('th',2))
S.view_settings.view_transform='AgX';S.view_settings.look='AgX - Medium High Contrast' 

def ss(t,p,q):
    x=max(0,min(1,(t-p)/(q-p)));return x*x*(3-2*x)
def mat(n,col=(.5,.5,.5),rough=.5,metal=0,em=0):
    m=bpy.data.materials.new(n);m.use_nodes=True;b=m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value=(*col,1);b.inputs['Roughness'].default_value=rough;b.inputs['Metallic'].default_value=metal
    if em:b.inputs['Emission Color'].default_value=(*col,1);b.inputs['Emission Strength'].default_value=em
    return m,b,m.node_tree
def img(nt,p,data=False,ext='CLIP'):
    n=nt.nodes.new('ShaderNodeTexImage');n.image=bpy.data.images.load(os.path.abspath(p),check_existing=False);n.extension=ext
    if data:n.image.colorspace_settings.name='Non-Color'
    return n
def plane(n,w,h,loc,m,rx=90,sub=0):
    bpy.ops.mesh.primitive_plane_add(size=1,location=loc,rotation=(R(rx),0,0));o=bpy.context.object;o.name=n;o.scale=(w,h,1);o.data.materials.append(m);return o
def box(n,sz,loc,m,bev=.012):
    bpy.ops.mesh.primitive_cube_add(size=1,location=loc);o=bpy.context.object;o.name=n;o.scale=sz;bpy.ops.object.transform_apply(location=False,scale=True)
    if bev:x=o.modifiers.new('b','BEVEL');x.width=bev;x.segments=3
    o.data.materials.append(m);return o
def cyl(r,d,loc,m,v=48,r2=None,rot=(0,0,0)):
    bpy.ops.mesh.primitive_cone_add(vertices=v,radius1=r,radius2=r if r2 is None else r2,depth=d,location=loc,rotation=rot);o=bpy.context.object;bpy.ops.object.shade_smooth_by_angle(angle=R(40));o.data.materials.append(m);return o
def nz(nt,scale,det=8,vec=None):
    n=nt.nodes.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=scale;n.inputs['Detail'].default_value=det
    tc=nt.nodes.new('ShaderNodeNewGeometry');nt.links.new(tc.outputs['Position'],n.inputs['Vector']);return n
def ramp(nt,src,stops):
    r=nt.nodes.new('ShaderNodeValToRGB');e=r.color_ramp.elements
    while len(e)<len(stops):e.new(.5)
    for x,(p,c) in zip(e,stops):x.position=p;x.color=(*c,1) if len(c)==3 else c
    nt.links.new(src,r.inputs[0]);return r
def bump(nt,b,src,st,dist=.02):
    n=nt.nodes.new('ShaderNodeBump');n.inputs['Strength'].default_value=st;n.inputs['Distance'].default_value=dist;nt.links.new(src,n.inputs['Height']);nt.links.new(n.outputs[0],b.inputs['Normal'])
def plaster(n,c1,c2,wet=.7):
    m,b,nt=mat(n,rough=wet);x=nz(nt,3,12);c=ramp(nt,x.outputs[0],[(.32,c1),(.62,c2)]);nt.links.new(c.outputs[0],b.inputs['Base Color']);y=nz(nt,28,8);bump(nt,b,y.outputs[0],.35,.02);return m
def light(k,loc,en,col,size,tgt=None,ang=60,blend=.8):
    l=bpy.data.lights.new('l',k);l.energy=en;l.color=col
    if k=='AREA':l.size=size
    else:l.shadow_soft_size=size
    if k=='SPOT':l.spot_size=R(ang);l.spot_blend=blend
    o=bpy.data.objects.new('l',l);S.collection.objects.link(o);o.location=loc
    if tgt:o.rotation_euler=(Vector(tgt)-Vector(loc)).to_track_quat('-Z','Y').to_euler()
    return o,l

import bmesh,random,json
random.seed(7)
def tex(n,p,rough=.6,em=0):
    m,b,nt=mat(n,rough=rough);i=img(nt,p);nt.links.new(i.outputs[0],b.inputs['Base Color'])
    if em:nt.links.new(i.outputs[0],b.inputs['Emission Color']);b.inputs['Emission Strength'].default_value=em
    return m
def mesh(n,vs,fs,m,smooth=False):
    me=bpy.data.meshes.new(n);me.from_pydata(vs,[],fs);o=bpy.data.objects.new(n,me);S.collection.objects.link(o);me.materials.append(m)
    if smooth:me.polygons.foreach_set('use_smooth',[True]*len(me.polygons))
    return o
def tube(p,q,r,m):
    p,q=Vector(p),Vector(q);o=cyl(r,(q-p).length,(p+q)/2,m,14);o.rotation_euler=(q-p).to_track_quat('Z','Y').to_euler();return o
def torus(R_,r,loc,m,rot=(R(90),0,0)):
    bpy.ops.mesh.primitive_torus_add(major_radius=R_,minor_radius=r,location=loc,rotation=rot,major_segments=56,minor_segments=10);o=bpy.context.object;bpy.ops.object.shade_smooth();o.data.materials.append(m);return o
def ball(r,loc,m,sc=(1,1,1)):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=r,location=loc,segments=20,ring_count=12);o=bpy.context.object;o.scale=sc;bpy.ops.object.shade_smooth();o.data.materials.append(m);return o
def leaves(blobs,num,size,m):
    vs=[];fs=[]
    for k in range(num):
        c,rx,ry,rz=random.choice(blobs);v=Vector((random.gauss(0,1),random.gauss(0,1),random.gauss(0,1))).normalized()*random.uniform(.72,1.03);p=Vector((c[0]+v.x*rx,c[1]+v.y*ry,c[2]+v.z*rz))
        a=Vector((random.gauss(0,1),random.gauss(0,1),random.gauss(0,.6))).normalized();b=a.cross(v+Vector((.01,.02,.3))).normalized();s=size*random.uniform(.6,1.3);i=len(vs);vs+=[p-a*s,p+b*s*.42,p+a*s,p-b*s*.42];fs.append((i,i+1,i+2,i+3))
    return mesh('lv',vs,fs,m)
def leafmat(n,c1,c2):
    m,b,nt=mat(n,rough=.55);x=nz(nt,5,4);c=ramp(nt,x.outputs[0],[(.3,c1),(.7,c2)]);nt.links.new(c.outputs[0],b.inputs['Base Color'])
    t=nt.nodes.new('ShaderNodeBsdfTranslucent');nt.links.new(c.outputs[0],t.inputs[0]);mx=nt.nodes.new('ShaderNodeMixShader');mx.inputs[0].default_value=.35;out=[q for q in nt.nodes if q.type=='OUTPUT_MATERIAL'][0];nt.links.new(b.outputs[0],mx.inputs[1]);nt.links.new(t.outputs[0],mx.inputs[2]);nt.links.new(mx.outputs[0],out.inputs[0]);return m
def plates(cam,camfn,N,fr):
    os.makedirs(OUT,exist_ok=True);H=S.render.resolution_y
    def cs(u):
        l,t=camfn(u);cam.location=l;cam.rotation_euler=(Vector(t)-Vector(l)).to_track_quat('-Z','Y').to_euler();bpy.context.view_layer.update()
    S.render.image_settings.file_format='PNG'
    for k in fr:
        cs(k/(N-1));p=f'{OUT}/p{k}';P=cam.calc_matrix_camera(bpy.context.evaluated_depsgraph_get(),x=W,y=H)@cam.matrix_world.inverted();json.dump([list(r) for r in P],open(p+'.json','w'))
        S.render.filepath=os.path.abspath(p+'.png');T=time.time();bpy.ops.render.render(write_still=True);print('PLATE',OUT,k,round(time.time()-T),flush=True)
def aux(cam,camfn,N,fr,wetmat='ground'):
    C.use_denoising=False;C.samples=1;C.use_adaptive_sampling=False;S.view_settings.view_transform='Raw';S.view_settings.look='None';S.render.film_transparent=False
    wn=S.world.node_tree;o=[q for q in wn.nodes if q.type=='OUTPUT_WORLD'][0];g=wn.nodes.new('ShaderNodeBackground');g.inputs[0].default_value=(60,0,0,1);wn.links.new(g.outputs[0],o.inputs[0])
    for m in list(bpy.data.materials):
        if not m.node_tree:continue
        nt=m.node_tree;cd_=nt.nodes.new('ShaderNodeCameraData');em=nt.nodes.new('ShaderNodeEmission');cb=nt.nodes.new('ShaderNodeCombineColor');nt.links.new(cd_.outputs['View Z Depth'],cb.inputs[0])
        if m.name==wetmat:
            r=[x for x in nt.nodes if x.type=='VALTORGB'][0];nt.links.new(r.outputs[0],cb.inputs[1]);cb.inputs[2].default_value=1
        nt.links.new(cb.outputs[0],em.inputs[0]);out=[x for x in nt.nodes if x.type=='OUTPUT_MATERIAL'][0];nt.links.new(em.outputs[0],out.inputs[0])
    S.render.image_settings.file_format='OPEN_EXR';S.render.image_settings.color_depth='32'
    for k in fr:
        l,t=camfn(k/(N-1));cam.location=l;cam.rotation_euler=(Vector(t)-Vector(l)).to_track_quat('-Z','Y').to_euler();S.render.filepath=os.path.abspath(f'{OUT}/a{k}.exr');bpy.ops.render.render(write_still=True)
    print('DONE',OUT,flush=True)
def camera(fov):
    cd=bpy.data.cameras.new('c');cam=bpy.data.objects.new('c',cd);S.collection.objects.link(cam);S.camera=cam;cd.sensor_fit='VERTICAL';cd.sensor_height=36;cd.lens=18/math.tan(R(fov)/2);return cam
