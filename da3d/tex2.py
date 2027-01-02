import sys
sys.argv=['tex0.py','baloo.ttf','tex'];exec(open('tex.py').read().split("T('sach'")[0])
RB=lambda d,b,r,c:d.rounded_rectangle(b,r,fill=c)
T('bwo',(1100,560),'#17803F',[('पास वाला',215,'#FFFFFF',170),('BPM',290,'#FFE08A',395)],'#DFF5E3',14)
T('btu',(1100,560),'#C4161C',[('तू',400,'#FFFFFF',250)],'#FFE1DC',14)
T('daak',(700,360),'#FFF6DC',[('डाक',270,'#8E1118',185)],'#8E1118',14)
for n,a in(('k1','काउंटर'),('k2','डाक बाँटना'),('k3','डाक लाना')):T(n,(1000,420),'#FFF6DC',[(a,190 if n!='k1' else 240,'#8E1118',215)],'#8E1118',16)
T('dah2',(1800,300),'#8E1118',[('एक्स्ट्रा काम = अलग पैसा',150,'#FFE9B8',155)],'#F7D06A')
T('q1',(900,560),'#15171C',[('?',470,'#FFD35A',290)])
T('q2',(900,560),'#15171C',[('CDA',330,'#58F08A',190),('Combined Duty',112,'#FFFFFF',385),('Allowance',112,'#FFFFFF',485)])
T('r1',(1100,420),'#FFF6DC',[('एक काम',200,'#1A1512',130),('बाँटना या लाना',130,'#8E1118',305)],'#8E1118',12)
T('r2',(1100,420),'#FFF6DC',[('दोनों काम',200,'#1A1512',130),('बाँटना + लाना',130,'#17803F',305)],'#17803F',12)
T('mah',(1400,330),'#8E1118',[('महीने में',230,'#FFE9B8',170)],'#F7D06A',12)
T('abp',(1500,420),'#17457A',[('ABPM',330,'#FFFFFF',220)],'#FFE08A',14)
T('bpk',(1500,420),'#17803F',[('BPM का काम',225,'#FFFFFF',215)],'#FFE08A',14)
T('roz',(900,330),'#FFF6DC',[('रोज़',230,'#8E1118',170)],'#8E1118',12)
T('akela',(1000,560),'#17803F',[('BO में',170,'#DFF5E3',135),('अकेला BPM',178,'#FFFFFF',355)],'#DFF5E3',14)
T('milega',(1000,330),'#FFFFFF',[('मिलेगा',260,'#17803F',170)],'#17803F',16)
T('saath',(1000,560),'#B5660A',[('BO में',170,'#FFF1CC',135),('ABPM भी है',180,'#FFFFFF',355)],'#FFF1CC',14)
T('chh',(1000,330),'#FFFFFF',[('वो छुट्टी पर',190,'#17803F',170)],'#17803F',16)
T('kha',(1000,330),'#FFFFFF',[('या पद खाली',170,'#17803F',170)],'#17803F',16)
# rate chart
im=Image.new('RGB',(1300,1560),'#FFF6DC');d=ImageDraw.Draw(im);d.rectangle((0,0,1300,270),fill='#8E1118');d.text((650,142),'CDA का रेट',font=f(190),fill='#FFE9B8',anchor='mm')
for x,t in((330,'काम'),(760,'रोज़'),(1075,'महीना तक')):d.text((x,335),t,font=f(76),fill='#8A6A3A',anchor='mm')
for k,(a,b,r,m,c) in enumerate((('BPM','बाँटा या लाया','₹45','₹1,170','#1A1512'),('BPM','बाँटा + लाया','₹90','₹2,340','#17803F'),('ABPM','BPM का काम','₹75','₹1,950','#1A1512'),('ABPM','दूसरे ABPM का','₹45','₹1,170','#1A1512'))):
    y=400+k*285;d.rounded_rectangle((36,y,1264,y+262),26,fill='#FFFFFF' if k!=1 else '#DDF5E3',outline='#D9C18A' if k!=1 else '#17803F',width=6);d.text((75,y+82),a,font=f(120),fill='#8E1118',anchor='lm');d.text((75,y+190),b,font=f(84),fill='#1A1512',anchor='lm');d.text((760,y+138),r,font=f(128),fill=c,anchor='mm');d.text((1075,y+138),m,font=f(104),fill=c,anchor='mm')
im.save(f'{O}/rate.png')
def ph():
    im=Image.new('RGB',(720,1480),'#ECE3D6');d=ImageDraw.Draw(im);d.rectangle((0,0,720,215),fill='#0B6B57');d.text((60,42),'9:41',font=f(34),fill='#FFFFFF',anchor='lm');d.ellipse((34,84,140,190),fill='#F7D06A');d.text((87,140),'G',font=f(70),fill='#8E1118',anchor='mm');d.text((165,115),'GDS साथी ग्रुप',font=f(52),fill='#FFFFFF',anchor='lm');d.text((165,172),'256 सदस्य',font=f(34,500),fill='#D6F0E2',anchor='lm');return im,d
def bub(d,b,name,t,s):RB(d,b,26,'#FFFFFF');d.text((b[0]+26,b[1]+38),name,font=f(34),fill='#C2571A',anchor='lm');d.text((b[0]+26,b[1]+110),t,font=f(s),fill='#1A1512',anchor='lm')
for k in range(3):
    im,d=ph();bub(d,(28,250,640,420),'BPM साथी','आज भी BO में अकेला',56);bub(d,(28,445,600,615),'BPM साथी','डाक भी मैं ही बाँटूँ',56)
    if k:
        o=0 if k==2 else 60;RB(d,(120,660+o,692,1210+o),26,'#D7F8C6');x,y,w,h=140,680+o,532,400;RB(d,(x,y,x+w,y+h),20,'#A3151B');d.text((x+w/2,y+85),'अकेला BPM?',font=f(92),fill='#FFFFFF',anchor='mm');d.text((x+w/2,y+215),'₹2,340',font=f(150),fill='#FFE08A',anchor='mm');d.text((x+w/2,y+340),'PostalEdge',font=f(46),fill='#FFFFFF',anchor='mm');d.text((150,1135+o),'भाई, ये तेरे लिए है',font=f(54),fill='#1A1512',anchor='lm')
        if k==2:[d.line([(596+q,1170),(610+q,1186),(640+q,1150)],fill='#2B8AE0',width=7) for q in(0,22)]
    RB(d,(24,1375,590,1455),40,'#FFFFFF');d.text((60,1415),'संदेश',font=f(40,500),fill='#8a8a8a',anchor='lm');d.ellipse((612,1372,696,1456),fill='#0B9B74');d.polygon([(640,1392),(676,1414),(640,1436)],fill='#FFFFFF');im.save(f'{O}/s5_{k}.png')

T('lana',(1000,560),'#FFF6DC',[('डाक लाना',185,'#1A1512',160),('₹45 रोज़',210,'#8E1118',385)],'#8E1118',14)
T('baant',(1000,560),'#FFF6DC',[('डाक बाँटना',165,'#1A1512',160),('₹45 रोज़',210,'#17803F',385)],'#17803F',14)
T('band',(1000,330),'#C4161C',[('बंद',270,'#FFFFFF',170)],'#FFE1DC',16)
T('hak',(1000,330),'#17803F',[('तेरा हक',225,'#FFFFFF',170)],'#DFF5E3',16)
T('dakgadi',(1000,420),'#B3151B',[('डाक',250,'#FFF3D0',175),('गाड़ी वाली बीट',105,'#F7D06A',345)],'#F7D06A',10)
