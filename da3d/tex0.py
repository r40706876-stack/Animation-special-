"""Hindi likhai wale textures (Blender devanagari theek nahi jodta, isliye PIL + RAQM)."""
import sys,os
from PIL import Image,ImageDraw,ImageFont
F=sys.argv[1]; O=sys.argv[2]; os.makedirs(O,exist_ok=True)
def f(s,w=800):
    x=ImageFont.truetype(F,s,layout_engine=ImageFont.Layout.RAQM); x.set_variation_by_axes([w]); return x
def board(n,wh,bg,lines,border=None):
    im=Image.new('RGB',wh,bg); d=ImageDraw.Draw(im); W,H=wh
    if border: d.rounded_rectangle((14,14,W-14,H-14),20,outline=border,width=9)
    for t,s,c,y in lines: d.text((W/2,y),t,font=f(s),fill=c,anchor='mm')
    im.save(f'{O}/{n}.png')
board('naam',(1600,340),'#A3151B',[('शाखा डाकघर',190,'#FFF3D0',150),('BRANCH POST OFFICE',62,'#F7D06A',275)],'#F7D06A')
board('patr',(300,360),'#B3151B',[('डाक',150,'#FFF3D0',130),('POST',70,'#F7D06A',270)])
board('cal',(420,560),'#FBF7EC',[('दिसंबर',90,'#B3151B',75),('2026',70,'#30232B',165),('31',230,'#30232B',360)])
board('mts',(1000,340),'#17457A',[('MTS',190,'#FFFFFF',130),('पहला महीना',90,'#FFE08A',270)],'#FFE08A')
for n,a in((1,'आज'),(10,'10 साल'),(20,'20 साल'),(30,'30 साल')): board(f'm{n}',(640,300),'#FFF6DC',[(a,150,'#8E1118',150)],'#8E1118')
board('ant',(900,360),'#C4161C',[('सीढ़ी ख़त्म',170,'#FFFFFF',180)],'#FFFFFF')

for k in range(1,6): board(f'y{k}',(640,360),'#FFF6DC',[(str(k),230,'#C4161C',120),('साल',130,'#30232B',275)],'#C4161C')
board('ghar',(900,260),'#8A4B2B',[('मेरा घर',170,'#FFF3D0',130)],'#F7D06A')

# 'b1'..: PA reel
for k in range(1,9): board(f'b{k}',(640,240),'#0E6B33' if k<6 else '#B01218',[(f'{k} साल',160,'#FFFDF0',118)],'#FFE9A8')
board('pa',(700,320),'#17457A',[('PA',230,'#FFE08A',155)],'#FFE08A')
board('dg',(1800,280),'#A3151B',[('डाकघर',190,'#FFF3D0',140)],'#F7D06A')
for n,a,c in (('A','पहली लाइन','#17803F'),('B','दूसरी लाइन','#C77A12'),('C','सबसे आख़िर','#C4161C')):
    im=Image.new('RGB',(2400,340),c); d=ImageDraw.Draw(im); d.rectangle((10,10,2390,330),outline='#FFF1CC',width=12); d.ellipse((60,30,340,310),fill='#FFFDF5'); d.text((200,165),n,font=f(230),fill=c,anchor='mm'); d.text((410,170),a,font=f(170),fill='#FFFFFF',anchor='lm'); im.save(f'{O}/k{n}.png')

board('n96',(840,760),'#17457A',[('96',430,'#FFE08A',285),('96 में से',150,'#FFFFFF',620)],'#FFE08A')
board('n38',(840,414),'#17457A',[('38',270,'#FFE08A',150),('94 में से',100,'#FFFFFF',335)],'#FFE08A')
board('natija',(1100,210),'#8E1118',[('MTS रिज़ल्ट 2026',130,'#FFE08A',104)],'#FFE08A')

board('gdsmts',(1460,210),'#8E1118',[('GDS से MTS रिज़ल्ट 2026',122,'#FFE08A',104)],'#FFE08A')

board('hara',(1060,240),'#2E9A57',[],'#DFF5E3')
board('laal',(1060,240),'#D8322A',[],'#FFE1DC')

board('pariksha',(1500,250),'#1F5A44',[('GDS से MTS परीक्षा',150,'#FFFFFF',122)],'#1F5A44')
for _n,_v,_z,_c,_b in(('u5','पुराना',300,'#C4161C','#F6E3B4'),('u10','नया',430,'#17803F','#FFFDF5')): board(_n,(960,2040),_b,[(_v,_z,_c,230),('नियम',300,_c,640)],_c)

# daakghar vs bank
board('bank',(1500,300),'#17324F',[('बैंक',210,'#FFFFFF',150)],'#8FB4D6')
board('dakg',(1500,300),'#A3151B',[('डाकघर',210,'#FFF3D0',150)],'#F7D06A')
board('gaddi',(420,150),'#FFF9E3',[('1 लाख',122,'#8E1118',80)])
board('bima',(900,300),'#17457A',[('बीमा',130,'#FFE08A',92),('₹5 लाख तक',120,'#FFFFFF',215)],'#FFE08A')
board('baaki',(900,300),'#5A6470',[('बाकी',130,'#FFFFFF',92),('₹5 लाख',120,'#FFD0C8',215)],'#C9D0D8')
board('sarkar',(1900,300),'#A3151B',[('गारंटी: भारत सरकार',190,'#FFF3D0',152)],'#F7D06A')

# GDS rating reel: kaam se point
board('spost',(1200,800),'#FFF6DC',[('स्पीड पोस्ट',215,'#B3151B',330),('गाँव से शहर',100,'#30232B',560)],'#B3151B')
board('pbook',(800,1080),'#A3151B',[('डाकघर',150,'#FFF3D0',250),('पासबुक',210,'#FFE08A',520)],'#F7D06A')
board('bimaS',(900,420),'#1E66B8',[('बीमा',330,'#FFFFFF',210)])
board('plus1',(300,300),'#F0B93C',[('+1',210,'#5A2E08',150)])
board('rup',(420,300),'#FFF9E3',[('₹500',165,'#1D5C32',150)])

board('patr',(1000,1240),'#FFFDF2',[('डाक विभाग',120,'#A3151B',130),('19 नवंबर 2026 का पत्र',62,'#5A4A3C',250),('GDS रेटिंग',150,'#1D2433',420),('का ढाँचा',120,'#1D2433',570),('सर्कलों से राय माँगी गई',62,'#5A4A3C',1130)])
board('prast',(900,330),'#F4F6FF',[('प्रस्ताव',235,'#1B3FA0',165)],'#1B3FA0')
im=Image.new('RGB',(840,370),'#B9C9A0'); d=ImageDraw.Draw(im); d.rectangle((14,14,826,356),outline='#4E6B3E',width=8); d.ellipse((300,65,540,305),fill='#D8E2C4',outline='#6E8B58',width=6); d.text((420,190),'₹500',font=f(110),fill='#33522A',anchor='mm'); d.text((110,70),'₹500',font=f(56),fill='#33522A',anchor='mm'); d.text((730,300),'₹500',font=f(56),fill='#33522A',anchor='mm'); [d.line((40+k*14,330,60+k*14,230),fill='#9DB283',width=3) for k in range(16)]; im.save(f'{O}/note.png')
im=Image.new('RGB',(1600,1040),'#C4242B'); d=ImageDraw.Draw(im); d.rectangle((26,26,1574,1014),outline='#F3C65A',width=10); d.text((800,730),'Happy New Year',font=f(178),fill='#FFE08A',anchor='mm'); d.text((800,900),'2027',font=f(130),fill='#FFFFFF',anchor='mm'); im.save(f'{O}/env.png')
board('zero',(1300,550),'#C4101A',[('पैसा: ₹0',290,'#FFFFFF',285)],'#FFE08A')
