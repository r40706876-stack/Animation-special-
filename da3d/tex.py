import sys,runpy
sys.argv=['tex0.py','baloo.ttf','tex'];exec(open('tex0.py').read())
def T(n,wh,bg,lines,border=None,bw=10,rad=20,line=None):
    im=Image.new('RGB',wh,bg);d=ImageDraw.Draw(im);W,H=wh
    if border:d.rounded_rectangle((16,16,W-16,H-16),rad,outline=border,width=bw)
    for t,s,c,y in lines:d.text((W/2,y),t,font=f(s),fill=c,anchor='mm')
    im.save(f'{O}/{n}.png')
T('sach',(1000,560),'#17803F',[('सच',400,'#FFFFFF',285)],'#DFF5E3',14)
T('afw',(1000,560),'#C4161C',[('अफ़वाह',262,'#FFFFFF',290)],'#FFE1DC',14)
for n in(63,68):T(f'd{n}',(900,560),'#15171C',[(f'{n}%',430,'#FFD35A' if n==63 else '#58F08A',290)])
T('dah',(1800,300),'#8E1118',[('महँगाई भत्ता (DA)',190,'#FFE9B8',155)],'#F7D06A')
T('anu',(1800,250),'#FFF6DC',[('अनुमान, आदेश नहीं',165,'#8E1118',128)],'#8E1118')
T('jan',(760,420),'#FFF6DC',[('जनवरी',170,'#30232B',120),('148.6',210,'#8E1118',300)],'#8E1118')
T('nov',(760,420),'#FFF6DC',[('नवंबर',170,'#30232B',120),('157.5',210,'#17803F',300)],'#17803F')
T('dis',(760,420),'#FFF6DC',[('दिसंबर',165,'#30232B',120),('?',250,'#C4161C',300)],'#C4161C')
T('tray',(1500,330),'#D9A441',[('DA 68% का आदेश',185,'#2B1606',170)],'#6B4210')
T('nahi',(1500,520),'#C4161C',[('अभी आया नहीं',225,'#FFFFFF',265)],'#FFE1DC',16)
def patthar(n,top,lines):
    im=Image.new('RGB',(1000,1300),'#F4F0E4');d=ImageDraw.Draw(im);d.rectangle((0,0,1000,470),fill='#F2B31B')
    for t,s,c,y in top+lines:d.text((500,y),t,font=f(s),fill=c,anchor='mm')
    im.save(f'{O}/{n}.png')
patthar('p1',[('1',330,'#1A1512',320)],[('29 जनवरी',215,'#C4161C',640),('आखिरी आँकड़ा',150,'#1A1512',860)])
patthar('p2',[('2',330,'#1A1512',320)],[('सरकार की',215,'#C4161C',640),('मंज़ूरी',215,'#C4161C',870)])
patthar('p3',[('3',330,'#1A1512',320)],[('डाक विभाग',195,'#C4161C',640),('का आदेश',215,'#C4161C',870)])
def cal(n,m,y,dd,sub,c):
    im=Image.new('RGB',(1000,1320),'#FBF7EC');d=ImageDraw.Draw(im);d.rectangle((0,0,1000,300),fill=c);d.text((500,160),f'{m} {y}',font=f(165),fill='#FFFFFF',anchor='mm');d.text((500,640),dd,font=f(520),fill='#1A1512',anchor='mm');d.rectangle((0,1010,1000,1320),fill='#FFE9A8');d.text((500,1172),sub,font=f(190),fill=c,anchor='mm');im.save(f'{O}/{n}.png')
cal('c1','अप्रैल','2026','29','आदेश आया','#B3151B');cal('c2','जनवरी','2026','1','से लागू','#17803F')
T('t12',(1100,420),'#FFF6DC',[('TRCA',130,'#8A6A3A',95),('₹12,000',240,'#1A1512',265)],'#8E1118',12)
T('t10',(1100,420),'#FFF6DC',[('TRCA',130,'#8A6A3A',95),('₹10,000',240,'#1A1512',265)],'#8E1118',12)
# ---- phone screen
import json
RB=lambda d,b,r,c:d.rounded_rectangle(b,r,fill=c)
def ph(head,sub,col):
    im=Image.new('RGB',(720,1480),'#ECE3D6');d=ImageDraw.Draw(im);d.rectangle((0,0,720,215),fill=col);d.text((60,42),'9:41',font=f(34),fill='#FFFFFF',anchor='lm');d.ellipse((34,84,140,190),fill='#F7D06A');d.text((87,140),'G' if col!='#FFFFFF' else '',font=f(70),fill='#8E1118',anchor='mm');d.text((165,115),head,font=f(52),fill='#FFFFFF',anchor='lm');d.text((165,172),sub,font=f(34,500),fill='#D6F0E2',anchor='lm');return im,d
def bub(d,b,name,lines,me=0,k=1.):
    x0,y0,x1,y1=b;RB(d,b,26,'#D7F8C6' if me else '#FFFFFF');y=y0+36
    if name:d.text((x0+26,y),name,font=f(34),fill='#C2571A',anchor='lm');y+=54
    for t,s,c in lines:d.text((x0+26,y+s*.2),t,font=f(s),fill=c,anchor='lm');y+=int(s*1.25)
def thumb(d,im,x,y,w,h):
    RB(d,(x,y,x+w,y+h),20,'#A3151B');d.text((x+w/2,y+h*.27),'DA 5%',font=f(int(h*.30)),fill='#FFE08A',anchor='mm');d.text((x+w/2,y+h*.60),'कितना सच?',font=f(int(h*.22)),fill='#FFFFFF',anchor='mm');cx,cy=x+w/2,y+h*.84;d.text((cx,cy),'PostalEdge',font=f(int(h*.12)),fill='#FFFFFF',anchor='mm')
for k in range(3):   # 0 afwaah, 1 video ja rahi, 2 pahunch gayi
    im,d=ph('GDS साथी ग्रुप','256 सदस्य','#0B6B57');bub(d,(28,250,620,440),'रमेश',[('DA 5% बढ़ गया!!',62,'#1A1512')]);bub(d,(28,470,560,650),'सुनील',[('पक्का? आदेश है?',54,'#1A1512')])
    if k:
        o=0 if k==2 else 60;RB(d,(120,690+o,692,1240+o),26,'#D7F8C6');thumb(d,im,140,710+o,532,400);d.text((150,1165+o),'सच यहाँ देखो',font=f(56),fill='#1A1512',anchor='lm')
        if k==2:d.text((670,1210),'✓✓' if 0 else '',font=f(40),fill='#2B8AE0',anchor='rm');[d.line([(596+q,1196),(610+q,1212),(640+q,1176)],fill='#2B8AE0',width=7) for q in(0,22)]
    RB(d,(24,1375,590,1455),40,'#FFFFFF');d.text((60,1415),'संदेश',font=f(40,500),fill='#8a8a8a',anchor='lm');d.ellipse((612,1372,696,1456),fill='#0B9B74');d.polygon([(640,1392),(676,1414),(640,1436)],fill='#FFFFFF');im.save(f'{O}/s8_{k}.png')
typ='मेरी TRCA ₹12,000'
for k in range(8):   # 0..5 likhna, 6 bheja, 7 jawab
    im=Image.new('RGB',(720,1480),'#FFFFFF');d=ImageDraw.Draw(im);d.text((60,42),'9:41',font=f(34),fill='#111',anchor='lm');d.text((360,125),'कमेंट',font=f(60),fill='#111111',anchor='mm');d.line((0,185,720,185),fill='#dddddd',width=3)
    def cm(y,n,t,c,lc='#111111',s=58):d.ellipse((34,y,130,y+96),fill=c);d.text((82,y+50),n[0],font=f(54),fill='#FFFFFF',anchor='mm');d.text((155,y+22),n,font=f(38),fill='#666666',anchor='lm');d.text((155,y+82),t,font=f(s),fill=lc,anchor='lm')
    if k>=6:cm(240,'आप',typ,'#2F6FAE')
    if k>=7:
        RB(d,(110,400,690,640),26,'#E7F6EA');d.ellipse((132,424,212,504),fill='#A3151B');d.text((172,466),'P',font=f(50),fill='#FFFFFF',anchor='mm');d.text((232,464),'postal_edge',font=f(42),fill='#444444',anchor='lm');d.text((140,535),'DA 68% हुआ तो',font=f(46),fill='#444444',anchor='lm');d.text((140,596),'+₹600 महीना',font=f(74),fill='#17803F',anchor='lm')
    RB(d,(24,1355,596,1455),50,'#EFEFEF');n_=min(len(typ),[0,4,8,11,14,len(typ)][k]) if k<6 else 0;s_=typ[:n_];d.text((56,1405),s_ or 'अपनी TRCA लिखो…',font=f(52 if s_ else 46),fill='#111111' if s_ else '#9a9a9a',anchor='lm');RB(d,(612,1355,700,1455),44,'#2F6FAE');d.polygon([(640,1380),(682,1405),(640,1430)],fill='#FFFFFF');im.save(f'{O}/s9_{k}.png')
def patti(n,c,top,num):
    im=Image.new('RGB',(1000,1400),'#FFF6DC');d=ImageDraw.Draw(im);d.rectangle((0,0,1000,360),fill=c);d.text((500,195),top,font=f(185),fill='#FFFFFF',anchor='mm');d.text((500,520),'DA',font=f(210),fill='#3d1a06',anchor='mm');d.text((500,790),num,font=f(318),fill=c,anchor='mm');d.text((500,1040),'हर महीने',font=f(165),fill='#3d1a06',anchor='mm');im.save(f'{O}/{n}.png')
patti('hk1','#A30F15','अभी 63%','₹7,560');patti('hk2','#0E6B32','68% हुआ तो','₹8,160')
T('pakka',(900,400),'#C4161C',[('पक्का?',270,'#FFFFFF',205)],'#FFE1DC',16)
