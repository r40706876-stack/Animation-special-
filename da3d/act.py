"""2D Golu/Bhaiya (locked design, gds_life/gfx.py) -> sprite + normal map, har frame. Sirf local chalta hai."""
import sys,json,math,os
sys.path.insert(0,'/home/claude/postal-wala-core/gds_life')
import numpy as np,cv2,cairocffi as cairo
from PIL import Image
import gfx
from gfx import *
from gfx import eye,mouth
_eye0=gfx.eye
def _eye(c,x,y,e,ink):
    if e['closed']>=1 and not e['smile']>.5:
        ell(c,x,y,15.5,13.5);fill(c,e.get('lidc','#F6C49A'));c.fill();c.move_to(x-14,y+1);c.curve_to(x-6,y+8,x+6,y+8,x+14,y+1);stroke(c,ink,4.2);return
    _eye0(c,x,y,e,ink)
gfx.eye=_eye
H_=os.path.dirname(os.path.abspath(__file__))+'/';M=json.load(open(H_+'meta.json'));L=M['L'];ENV=M['env']+[0]*60;SH=json.load(open(H_+'cuts.json'))
K=1.75;PX,PY=805,945
SK=dict(G=(G_SKIN,G_SHIRT),B=(B_SKIN,B_SHIRT))
R=dict(l=[(105,259),(93,308),(88,352)],r=[(235,259),(247,308),(252,352)])
P=dict(rest=R,up=dict(l=R['l'],r=[(235,259),(290,235),(322,180)]),   # daayein upar ishara
 upl=dict(l=[(105,259),(50,235),(18,180)],r=R['r']),
 stop=dict(l=[(105,259),(84,306),(112,340)],r=[(235,259),(282,262),(292,196)]),
 wow=dict(l=[(105,259),(48,246),(24,186)],r=[(235,259),(292,246),(316,186)]),
 shrug=dict(l=[(105,259),(62,300),(20,276)],r=[(235,259),(278,300),(320,276)]),
 chin=dict(l=[(105,259),(92,312),(150,330)],r=[(235,259),(258,308),(196,252)]),
 tell=dict(l=[(105,259),(84,306),(118,336)],r=[(235,259),(276,292),(306,240)]),
 down=dict(l=[(105,259),(70,300),(50,346)],r=[(235,259),(270,300),(290,346)]),
 pt=dict(l=R['l'],r=[(235,259),(292,262),(346,240)]),ptl=dict(l=[(105,259),(48,262),(-6,240)],r=R['r']))
def cl(x,a=0,b=1):return max(a,min(b,x))
def ez(x):x=cl(x);return x*x*(3-2*x)
# (shot,who): [(t_line-local film time, pose, expr)]
S=lambda i:L[i]['s']
A={('s9','G'):[(0,'wow',dict(smile=-.4,brow_sad=.7,brow_up=.3)),(S(10)+1.6,'shrug',dict(smile=-.5,brow_sad=.9)),(S(11)+.1,'chin',dict(turn=.4,gaze=(.5,-.6),smile=-.1,brow_sad=.4)),(S(11)+4.9,'wow',dict(smile=1,brow_up=1.1,gaze=(.5,-.6),turn=.3))],
 ('s9','B'):[(0,'rest',dict(turn=-.5,gaze=(-.8,.1),smile=.1,brow_sad=.3)),(S(11)+.0,'ptl',dict(turn=-.4,gaze=(-.7,-.6),smile=.1)),(S(11)+2.0,'stop',dict(smile=-.1,brow_sad=.2)),(S(11)+3.4,'up',dict(turn=.3,gaze=(.4,-.7),smile=.4)),(S(11)+4.9,'tell',dict(smile=.9,brow_up=.6))],
 ('s1','G'):[(0,'rest',dict(smile=.3,brow_up=.3)),(S(1)+.25,'ptl',dict(turn=-.5,gaze=(-.8,.5),smile=.1,brow_up=.6)),(S(1)+1.5,'wow',dict(smile=-.1,brow_up=1.1)),(S(1)+2.9,'shrug',dict(smile=-.4,brow_sad=.7,turn=.3,gaze=(.6,.5)))],
 ('s2','B'):[(0,'tell',dict(smile=.5)),(S(2)+1.1,'pt',dict(smile=.5,turn=.6,gaze=(.8,-.4))),(S(2)+2.0,'up',dict(smile=.9,turn=.6,gaze=(.7,-.9),brow_up=.8))],
 ('s3','G'):[(0,'chin',dict(smile=.2,gaze=(-.5,.6),turn=-.3)),(S(3)+1.95,'upl',dict(smile=.4,turn=-.5,gaze=(-.8,.4),brow_up=.5)),(S(3)+3.7,'up',dict(smile=.9,turn=.5,gaze=(.8,.4),brow_up=.9)),(S(3)+5.0,'wow',dict(smile=1,gaze=(0,.6),brow_up=1.3))],
 ('s4','G'):[(0,'tell',dict(smile=.3,turn=.5,gaze=(.8,0))),(S(4)+1.55,'ptl',dict(smile=.3,turn=.3,gaze=(.6,0),brow_up=.6)),(S(5)+.05,'wow',dict(smile=1,brow_up=1.2,gaze=(0,.5)))],
 ('s4','B'):[(0,'chin',dict(smile=.3,turn=-.5,gaze=(-.8,.1))),(S(5)-.1,'up',dict(smile=.7,turn=-.2,gaze=(-.3,0),brow_up=.5)),(S(5)+1.4,'tell',dict(smile=.9,turn=-.3,gaze=(-.5,.3),brow_up=.6))],
 ('s5','B'):[(0,'tell',dict(smile=.3,turn=-.3,gaze=(-.5,.3))),(S(6)+2.1,'ptl',dict(smile=.8,turn=-.4,gaze=(-.7,.2)))],
 ('s6','B'):[(0,'ptl',dict(turn=-.5,gaze=(-.7,-.8),smile=.5)),(S(7)+1.5,'upl',dict(turn=-.4,gaze=(-.6,-.7),smile=.8,brow_up=.5)),(S(7)+2.0,'pt',dict(turn=.5,gaze=(.7,-.7),smile=.1)),(S(7)+3.1,'stop',dict(smile=.1,brow_up=.4)),(S(7)+3.86,'up',dict(turn=.4,gaze=(.6,-.6),smile=.6,brow_up=.6))],
 ('s7','B'):[(0,'up',dict(turn=.4,gaze=(.6,-.7),smile=.5)),(S(8)+.95,'tell',dict(smile=.9,brow_up=.6))],
 ('s8','G'):[(0,'upl',dict(smile=.9,turn=-.5,gaze=(-.9,-.2),brow_up=.5)),(S(9)+2.0,'tell',dict(smile=.8)),(S(9)+3.0,'wow',dict(smile=1,brow_up=.8))],
 ('s8','B'):[(0,'tell',dict(smile=.6)),(S(9)+1.0,'ptl',dict(smile=.7,turn=-.5,gaze=(-.8,-.1))),(S(9)+2.9,'stop',dict(smile=1))]}
def state(k,t):
    a=A[k];i=max(0,max([j for j,x in enumerate(a) if x[0]<=t] or [0]));p=P[a[i][1]];e=dict(turn=0,gaze=(0,0),smile=.3,brow_up=0,brow_sad=0);e.update(a[i][2])
    if i:
        u=(t-a[i][0])/.24;v=ez(u)+.10*math.sin(cl(u,0,2)*math.pi)*(u<2);q=P[a[i-1][1]];f=dict(turn=0,gaze=(0,0),smile=.3,brow_up=0,brow_sad=0);f.update(a[i-1][2]);mx=lambda x,y:x+(y-x)*v
        p={s:[(mx(q[s][j][0],p[s][j][0]),mx(q[s][j][1],p[s][j][1])) for j in range(3)] for s in'lr'};w=ez(u);m2=lambda x,y:x+(y-x)*w
        e={n:(tuple(m2(x,y) for x,y in zip(f[n],e[n])) if n=='gaze' else m2(f[n],e[n])) for n in e}
    return p,e
def sprite(sh,who,t):
    pose,ex=state((sh,who),t);sd=dict(G=.3,B=1.1)[who];ln=[l for l in L if l['s']-.02<=t<=l['s']+l['d']];talk=bool(ln and ln[0]['who']==who);en=ENV[int(t*30)] if talk else 0;en=(en+ENV[min(len(ENV)-1,int(t*30)+1)])/2 if talk else 0
    e=E(**ex);op=cl(en*5.2);e['open']=op if talk else 0;e['smile']=max(-.6,e['smile']-.25*op)
    if e['brow_sad']<0:pass
    bl=(t+sd)%2.6
    if bl<.13:e['closed']=1
    br=math.sin((t+sd)*2.4);tilt=1.3*math.sin((t+sd)*1.3)+(2.6*math.sin(t*6.8)*min(1,en*7) if talk else 0)
    lift=0
    hop=lambda q,h:h*math.sin(cl(q/.34)*math.pi) if q>0 else 0
    if sh=='s3':lift=hop(t-S(3)-5.1,24)
    if sh=='s4' and who=='G':lift=hop(t-S(5)-.15,20)
    if sh=='s8' and who=='G':lift=hop(t-S(9)-3.1,18)
    s=cairo.ImageSurface(cairo.FORMAT_ARGB32,PX,PY);c=cairo.Context(s);c.set_line_join(cairo.LINE_JOIN_ROUND);c.set_line_cap(cairo.LINE_CAP_ROUND);c.scale(K,K);c.translate(60,540-498);sk,sl=SK[who]
    pn=dict(G='#405B88',B='#AD8A60')[who];sh_=dict(G='#F6F2E8',B='#462C29')[who]
    for q in(-1,1):limb(c,[(170+25*q,373-lift),(170+33*q,425-lift*.8),(170+35*q,480-lift*.6)],36,pn);rr(c,170+35*q-25,474-lift*.6,50,21,10);outline_fill(c,sh_,INK,3)
    c.translate(0,-lift);c.translate(170,400);c.rotate(math.radians(.8*math.sin((t+sd)*1.7)+1.5*(1.2*math.sin(t*3.4)*min(1,en*5))));c.translate(-170,-400+1.4*br)
    if who=='G':golu_torso(c);mail_bag(c,72,345,54,68);golu_neck(c)
    else:bhaiya_torso(c);rr(c,214,345,56,70,10);outline_fill(c,'#825037',INK,3);c.move_to(217,366);c.line_to(267,366);stroke(c,'#B98255',3);rr(c,150,211,38,43,10);outline_fill(c,B_SKIN,INK,3)
    c.save();c.translate(170,228);c.rotate(math.radians(tilt));c.translate(-170,-228);(golu_head if who=='G' else bhaiya_head)(c,e);c.restore()
    for nm in'lr':
        pts=[(a+br*.8*(i>0),b+br*1.4*(i>0)+(2*math.sin(t*18+i)*min(1,en*6) if talk and i==2 else 0)) for i,(a,b) in enumerate(pose[nm])];arm(c,pts,skin=sk,sleeve=sl);hx,hy=pts[-1];ex_,ey=pts[1];an=math.atan2(hy-ey,hx-ex_);point=(nm=='r' and A[(sh,who)][0] and False)
        for q in(-1,0,1):
            a_=an+q*.34;r_=20 if q==0 else 17;p0=(hx+6*math.cos(a_),hy+6*math.sin(a_));p1=(hx+r_*math.cos(a_),hy+r_*math.sin(a_));c.move_to(*p0);c.line_to(*p1);stroke(c,INK,8.5);c.move_to(*p0);c.line_to(*p1);stroke(c,sk,5)
    s.flush();return np.frombuffer(bytes(s.get_data()),np.uint8).reshape(PY,PX,4)
def normal(a):
    al=(a[...,3]>120).astype(np.uint8);d=cv2.distanceTransform(al,cv2.DIST_L2,5);R_=60;h=np.sqrt(np.clip(1-(1-np.minimum(d/R_,1))**2,0,1))*R_*.8;h=cv2.GaussianBlur(h,(0,0),4)
    gx=cv2.Sobel(h,cv2.CV_32F,1,0,ksize=3)/8;gy=cv2.Sobel(h,cv2.CV_32F,0,1,ksize=3)/8;n=np.dstack([-gx,gy,np.ones_like(gx)*1.1]);n/=np.linalg.norm(n,axis=2,keepdims=True);return ((n*.5+.5)*255).astype(np.uint8)
def save(sh,who,f):   # f = film ka frame
    a=sprite(sh,who,f/30);al=a[...,3:4].astype(np.float32);rgb_=np.where(al>0,a[...,:3]*255./np.maximum(al,1),0).clip(0,255)
    m=(a[...,3]<250).astype(np.uint8);fill_=cv2.inpaint(rgb_.astype(np.uint8)[::4,::4],((a[::4,::4,3]<250)).astype(np.uint8),5,cv2.INPAINT_TELEA) if False else None
    o=np.dstack([rgb_[...,::-1],al]).astype(np.uint8);loc=f-SH[sh][0];n=f'{H_}sp/{sh}_{who}_{loc:04d}';Image.fromarray(o).save(n+'.webp',quality=92,method=3,exact=True);Image.fromarray(cv2.resize(normal(a),(402,472))).save(n+'_n.webp',quality=90,method=3)
if __name__=='__main__':
    from multiprocessing import Pool
    J=[(s,w,f) for (s,w) in A for f in range(SH[s][0],SH[s][1])]
    if len(sys.argv)>1:J=[j for j in J if (j[2]-SH[j[0]][0]) in map(int,sys.argv[2:])] if sys.argv[1]=='f' else [j for j in J if j[0]==sys.argv[1]]
    with Pool(2) as p:p.starmap(save,J,chunksize=8)
    print(len(J))
