from math import sin,cos,pi
def common():
    g=globals();g['cr']=plaster('cream',(.50,.38,.22),(.80,.70,.50));g['rd']=plaster('red2',(.22,.02,.018),(.40,.045,.035),.45);g['wh']=plaster('whit',(.62,.58,.50),(.86,.83,.75));g['wd']=woodm('wd',(.09,.036,.014),(.26,.12,.048),(2.4,2.4,.25),'X',.45,.3);g['wdh']=woodm('wdh',(.14,.06,.022),(.36,.18,.075),(.25,2.2,2.2),'Y',.38,.45);g['st']=plaster('stn',(.24,.18,.13),(.45,.37,.30),.9);g['lm']=leafmat('lm',(.035,.12,.02),(.12,.30,.05));g['clay']=plaster('clay',(.34,.11,.045),(.52,.20,.09),.8);g['mg']=mat('mg',(.95,.36,.02),.7)[0];g['mg2']=mat('mg2',(.98,.62,.05),.7)[0];g['green']=mat('grn',(.02,.16,.08),.3)[0]
def ground(c1,c2,wet=(.05,.45),sc=1.3,th=(.44,.60)):
    m,b,nt=mat('ground');n=nz(nt,sc,4);r=ramp(nt,n.outputs[0],[(th[0],(wet[0],)*3),(th[1],(wet[1],)*3)]);nt.links.new(r.outputs[0],b.inputs['Roughness']);n2=nz(nt,7,12);c=ramp(nt,n2.outputs[0],[(.3,c1),(.7,c2)]);nt.links.new(c.outputs[0],b.inputs['Base Color']);bump(nt,b,n2.outputs[0],.14,.012);plane('g',160,160,(0,40,0),m,0);return m
def skyw(stops,st):
    w=world((.5,.6,.8),1);nt=w.node_tree;bg=nt.nodes['Background'];tc=nt.nodes.new('ShaderNodeTexCoord');sp=nt.nodes.new('ShaderNodeSeparateXYZ');nt.links.new(tc.outputs['Generated'],sp.inputs[0]);c=ramp(nt,sp.outputs[2],stops);n=nt.nodes.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=2.6;n.inputs['Detail'].default_value=7;mp=nt.nodes.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(1,1,3.4);nt.links.new(tc.outputs['Generated'],mp.inputs[0]);nt.links.new(mp.outputs[0],n.inputs['Vector']);cl=ramp(nt,n.outputs[0],[(.50,(0,0,0)),(.72,(.8,.8,.8))]);mx=nt.nodes.new('ShaderNodeMix');mx.data_type='RGBA';nt.links.new(cl.outputs[0],mx.inputs['Factor']);nt.links.new(c.outputs[0],mx.inputs[6]);mx.inputs[7].default_value=(1,.94,.86,1);nt.links.new(mx.outputs[2],bg.inputs[0]);bg.inputs[1].default_value=st
def sun(d,e,c,an=1.2):
    l=bpy.data.lights.new('sun','SUN');l.energy=e;l.color=c;l.angle=R(an);o=bpy.data.objects.new('sun',l);S.collection.objects.link(o);o.rotation_euler=Vector(d).to_track_quat('-Z','Y').to_euler()
def pot(x,y,r):
    cyl(r*.72,r*1.7,(x,y,r*.85),clay,32,r2=r);cyl(r*1.08,.035,(x,y,r*1.7),clay,32);leaves([((x,y,r*3.1),r*1.4,r*1.4,r*1.5)],700,.038,lm)
    for k in range(8):ball(.024,(x+random.uniform(-r,r),y-r*1.1,r*2.6+random.uniform(0,r*1.4)),mg if k%2 else mg2)
def tree(x,y,h,r,n=2600,s=.12):tube((x,y,0),(x+.1,y,h),.10*h/3,wd);leaves([((x,y,h+r*.4),r,r,r*.75),((x+r*.6,y,h),r*.6,r*.6,r*.5),((x-r*.6,y,h),r*.6,r*.6,r*.5)],n,s,lm)
def palm(x,y,h):
    for i in range(9):tube((x+.05*sin(i*.5),y,h*i/9),(x+.05*sin(i*.5+.5),y,h*(i+1)/9),.10-.004*i,wd)
    v=[];f=[]
    for k in range(13):
        an=k/13*2*pi
        for q in range(26):
            t=q/25;rr=1.55*t;z=h+.55*sin(t*2.6)-.95*t*t;c=(x+cos(an)*rr,y+sin(an)*rr,z)
            for sd in(-1,1):
                L=.34*sin(pi*min(1,t+.12))+.04;px,py=-sin(an)*sd,cos(an)*sd;i=len(v);v+=[c,(c[0]+cos(an)*.03,c[1]+sin(an)*.03,c[2]+.005),(c[0]+px*L+cos(an)*.10,c[1]+py*L+sin(an)*.10,c[2]-.16)];f.append((i,i+1,i+2))
    mesh('pl',v,f,lm)
    for k in range(5):ball(.10,(x+.14*cos(k*1.3),y+.14*sin(k*1.3),h-.12),green)
def back(y,x0,x1,n,seed=1,hmax=5.5):
    r_=random.Random(seed);cs=[plaster('bk%d_%d'%(seed,k),tuple(q*.7 for q in c),c) for k,c in enumerate(((.62,.46,.30),(.52,.56,.54),(.66,.36,.22),(.70,.62,.46)))];wn=mat('bw%d'%seed,(.03,.04,.05),.2)[0];x=x0
    while x<x1:
        w_=r_.uniform(1.6,3.2);h=r_.uniform(2.4,hmax);yy=y+r_.uniform(0,2);box('bh',(w_,2,h),(x+w_/2,yy,h/2),r_.choice(cs),.02);box('bt',(w_+.12,2.1,.12),(x+w_/2,yy,h),r_.choice(cs),0)
        for q in range(int(w_/.8)):
            for z in range(int(h/1.4)):box('w',(.36,.04,.55),(x+.45+q*.8,yy-1.0,.9+z*1.35),wn,0)
        x+=w_+r_.uniform(-.1,.7)
    for k in range(n):x=r_.uniform(x0,x1);tree(x,y-1.6-r_.uniform(0,1.5),r_.uniform(1.6,2.4),r_.uniform(1.0,1.6),1300,.15)
def lamp(x,y,z):tube((x,y,z+1.1),(x,y,z+.05),.006,iron);cyl(.15,.11,(x,y,z),mat('shd%f'%x,(.02,.13,.07),.2)[0],40,r2=.05);ball(.038,(x,y,z-.045),mat('blb%f'%x,(1,.70,.36),em=30)[0]);light('POINT',(x,y-.05,z-.14),14,(1,.72,.42),.06)
def go(fov,p0,p1,q0,q1):
    cam=camera(fov);L=lambda A_,B_,u:tuple(i+(j-i)*u for i,j in zip(A_,B_));fn=lambda u:(L(p0,p1,u),L(q0,q1,u));plates(cam,fn,N,FRS);aux(cam,fn,N,FRS)
