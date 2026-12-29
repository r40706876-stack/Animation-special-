from PIL import Image,ImageDraw,ImageFont
import sys,os
os.makedirs('tx',exist_ok=True)
def F(s):
    f=ImageFont.truetype('baloo.ttf',s);f.set_variation_by_axes([800]);return f
def fit(d,t,w,s):
    while d.textlength(t,font=F(s))>w:s-=4
    return F(s)
MR=(134,18,20);Y=(255,226,90);CR=(255,248,230)
# pot labels: painted on the clay, transparent around
for n,t,c in(('mts','MTS',(12,92,48)),('gds','GDS',(168,16,18))):
    im=Image.new('RGBA',(1024,1024),(255,250,236,0));d=ImageDraw.Draw(im);d.rounded_rectangle((132,356,892,700),70,fill=(255,250,236,255),outline=c+(255,),width=22);d.text((512,540),t,font=fit(d,t,680,330),fill=c+(255,),anchor='mm')
    for y in(250,806):
        for x in range(60,1024,82):d.ellipse((x-17,y-17,x+17,y+17),fill=(255,244,214,255))
        d.line((0,y-46,1024,y-46),fill=(255,244,214,255),width=9);d.line((0,y+46,1024,y+46),fill=(255,244,214,255),width=9)
    im.save(f'tx/pot_{n}.png')
# leave tile
for n,c in(('g',(168,16,18)),('m',(12,92,48))):
    im=Image.new('RGB',(400,400),(255,250,236));d=ImageDraw.Draw(im);d.rectangle((0,0,400,120),fill=c);d.text((200,66),'छुट्टी',font=fit(d,'छुट्टी',300,92),fill=(255,255,255),anchor='mm');d.text((200,256),'1',font=F(230),fill=c,anchor='mm');d.text((200,362),'दिन',font=F(70),fill=(60,40,30),anchor='mm');im.save(f'tx/tile_{n}.png')
# generic bank-note look (not a real note)
im=Image.new('RGB',(900,420),(196,214,170));d=ImageDraw.Draw(im)
for i in range(0,900,14):d.line((i,0,i-120,420),fill=(182,204,156),width=3)
d.rectangle((14,14,885,405),outline=(52,104,58),width=10);d.ellipse((330,90,570,330),outline=(52,104,58),width=10,fill=(214,228,190));d.text((450,214),'₹',font=F(210),fill=(36,86,46),anchor='mm')
for x in(150,750):d.text((x,214),'₹',font=F(150),fill=(52,104,58),anchor='mm')
im.save('tx/note.png')
im=Image.new('RGB',(900,420),(236,230,214));d=ImageDraw.Draw(im);d.rectangle((14,14,885,405),outline=(168,16,18),width=12);d.text((450,220),'₹0',font=F(330),fill=(168,16,18),anchor='mm');im.save('tx/zero.png')
def sign(n,t,sub,sz=(1640,400),bg=MR):
    im=Image.new('RGB',sz,bg);d=ImageDraw.Draw(im);w,h=sz;d.rectangle((14,14,w-15,h-15),outline=(250,214,140),width=10);d.text((w/2,h*(.40 if sub else .54)),t,font=fit(d,t,w*.9,int(h*.56)),fill=Y,anchor='mm')
    if sub:d.text((w/2,h*.79),sub,font=fit(d,sub,w*.86,int(h*.24)),fill=CR,anchor='mm')
    im.save(f'tx/{n}.png')
sign('s_dak','डाकघर','भारतीय डाक');sign('s_ret','सेवानिवृत्ति समारोह','MTS साथी की विदाई');sign('s_saal','साल की पेड छुट्टी','')
for n,t in(('d31','31'),('d1','1')):
    im=Image.new('RGB',(600,700),(255,252,242));d=ImageDraw.Draw(im);d.rectangle((0,0,600,190),fill=(178,24,20) if t=='31' else (12,92,48));m='दिसंबर' if t=='31' else 'जनवरी';d.text((300,104),m,font=fit(d,m,500,150),fill=(255,250,236),anchor='mm');d.text((300,430),t,font=F(400),fill=(40,24,18),anchor='mm');d.rectangle((6,6,593,693),outline=(90,40,20),width=8);im.save(f'tx/{n}.png')
print('TEX')
sign('b_gds','GDS','',(820,170),(168,16,18));sign('b_mts','MTS','',(820,170),(12,92,48))
