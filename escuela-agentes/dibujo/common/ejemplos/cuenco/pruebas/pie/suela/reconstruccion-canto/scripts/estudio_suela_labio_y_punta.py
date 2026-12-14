"""Upper lip mask and an independent planar toe study."""
from pathlib import Path
import sys
import numpy as np
from PIL import Image,ImageDraw,ImageFilter,ImageFont
from scipy.ndimage import map_coordinates
argv=sys.argv
p=Path(argv[1]); src=p.read_text(); h={}
try:
    sys.argv=list(argv[1:13])
    exec(compile(src[:src.index('\nbest=int')],str(p),'exec'),h)
finally: sys.argv=argv
g,raw=h['g'],h['raw'];ref=h['ref'];pre=h['V'][779];base=h['pre']
D=h['D']; X,Y,wall,top,v=[g[k] for k in ('X','Y','wall','top','v')]
A,B,C=[h[k] for k in ('A','B','C')]
rgb=np.asarray(pre,dtype=float); lum=np.array([.213,.715,.072])
dep=top-Y
def ramp(t):
    t=np.clip(t,0,1);return t*t*(3-2*t)
def field(poly,feather,mask):
    m=Image.new('L',base.size)
    ImageDraw.Draw(m).polygon([(x-876,y-175) for x,y in poly],fill=255)
    return np.asarray(m.filter(ImageFilter.GaussianBlur(feather)),float)*mask/255
def along(x,a,b,s=5):return ramp((x-a)/s)*ramp((b-x)/s)
# -3 px peaks around x1243 and x1258 are on the upper lip; the
# +4 peak at 1228 is lateral and deliberately excluded.
leather=np.maximum.reduce((raw['A'],raw['B'],C,D))
lip=(dep>0)&(dep<5.4)&(leather==0)
lip=lip*along(X,1231,1268,4)*ramp(dep/.85)*ramp((5.4-dep)/1.4)
def read(z,y,x):
    return map_coordinates(z,[y-175,x-876],order=1,mode='nearest')
L=rgb@lum
floor0=read(L,top-5.8,X)
# Replace bright excess above the neighbouring matte value, preserving
# dark sewing holes. A faint lit end stops before the next contact.
replacement=lip*np.maximum(0,L-floor0-2)
end=field([(1249,333),(1254,330),(1260,329),(1259,331),(1253,334)],.70,lip)
# Separately, at the tip, shape broad asymmetric faces drawn on the
# platform and sidewall, not matched linear bands. Keep weave intact.
shelf=g['shelf']*(leather==0)
topface=field([(906,410),(916,410),(928,407),(938,407),(948,408),(948,413),(932,421),(920,419),(912,417)],1.9,shelf)
turn=field([(902,414),(914,417),(927,417),(937,416),(945,413),(955,411),(960,411),(956,415),(947,422),(935,426),(923,425),(910,424)],1.8,wall*(leather==0))
toe=16*topface-14*turn
V={}
for n,(aa,bb,cc) in {787:(.75,0,0),788:(1.12,0,0),789:(1.02,1,0),790:(0,0,1.10),791:(1.02,1,1.10),792:(1.24,.80,1.48)}.items():
    change=-aa*replacement+bb*21*end+cc*toe
    out=np.uint8(np.clip(np.rint(rgb+change[...,None]*np.array([1.028,1,.947])),0,255)); ch=np.any(out!=rgb,axis=-1)
    assert not np.any(ch&(leather>0))
    assert not np.any(ch&~((lip>0)|(topface>0)|(turn>0)))
    V[n]=Image.fromarray(out)
    print(n,int(ch.sum()),[int((ch&(q>0)).sum()) for q in (lip,topface+turn)],
          [round(float(np.median(out[q>.7]@lum)),1) for q in (shelf,wall,raw['A'],raw['B'],D)])
for xx in (1228,1243,1258):
    zz=top[0,xx-876]
    print('guard',xx,'mask +4/-3:',[round(float(read(lip,np.array([zz-d]),np.array([xx]))[0]),2) for d in (-4,3)])
best=int(sys.argv[13]) if len(sys.argv)>13 else 791
im=V[best]
red=Image.composite(Image.new('RGB',base.size,'#d32130'),pre,Image.fromarray(np.uint8(np.any(np.asarray(im)!=rgb,axis=-1))*255))
font=lambda n:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',n)
bg='#f4ede3'
def add(panel,img,label,x,y,w,h,near=False):
    rt=min(w/img.width,h/img.height)
    p=img.resize((round(img.width*rt),round(img.height*rt)),Image.Resampling.NEAREST if near else Image.Resampling.BICUBIC)
    panel.paste(p,(x+(w-p.width)//2,y))
    ImageDraw.Draw(panel).text((x+10,y-23),label,font=font(17),fill='#38291f')
def crop(img,b):return img.crop((b[0]-876,b[1]-175,b[2]-876,b[3]-175))
P='PIE_SANDALIA_LABIO_Y_PUNTA_'
tiles=[('Original',ref),('761',base),('779',pre)]+[(str(k),v) for k,v in V.items()]+[('Superposición / Overlay 50 %',Image.blend(ref,im,.5))]
z=Image.new('RGB',(1260,((len(tiles)+2)//3)*270),bg)
for k,(tag,i) in enumerate(tiles):add(z,i,tag,(k%3)*420,(k//3)*270+30,420,236)
z.save(P+'COTEJO.jpg',quality=92,optimize=True)
m=Image.new('RGB',(880,390),bg)
for row,(name,box) in enumerate([('Labio del talón / Heel lip',(1213,307,1297,359)),('Planos de punta / Toe planes',(894,394,975,434))]):
    ImageDraw.Draw(m).text((12,row*195+4),name,font=font(16),fill='#38291f')
    for k,(tag,i) in enumerate([('Original',ref),('779',pre),(str(best),im),('Rojo / Changes',red)]):
        add(m,crop(i,box),tag,k*220,row*195+51,220,133,i is red)
m.save(P+'MICRORRECORTES.png',optimize=True); red.save(P+'CAMBIOS.png',optimize=True)
