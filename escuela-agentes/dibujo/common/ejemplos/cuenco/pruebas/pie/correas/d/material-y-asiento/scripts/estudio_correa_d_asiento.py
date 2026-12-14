"""Hand-shaped short value groups in D and its separate support."""
from pathlib import Path
import sys
import numpy as np
from PIL import Image,ImageDraw,ImageFilter,ImageFont
from scipy.ndimage import distance_transform_edt
argv=sys.argv
p=Path(argv[1]); src=p.read_text(); h={}
try:
    sys.argv=list(argv[1:12])
    exec(compile(src[:src.index('\nbest=int')],str(p),'exec'),h)
finally:
    sys.argv=argv
g=h['g']; raw=h['raw']; A,B,C,D=[h[x] for x in ('A','B','C','D')]
ref=h['ref']; base=h['base']; pre=h['V'][761]
rgb=np.asarray(pre,dtype=float); X,Y,wall,shelf,top=[g[k] for k in ('X','Y','wall','shelf','top')]
D=D*(np.maximum.reduce((raw['A'],raw['B'],C))==0)
def crop(i,b):return i.crop((b[0]-876,b[1]-175,b[2]-876,b[3]-175))
def pulse(t,s):return np.exp(-.5*(t/s)**2)
def paint(poly,r,gate):
    m=Image.new('L',base.size)
    ImageDraw.Draw(m).polygon([(x-876,y-175) for x,y in poly],fill=255)
    return np.asarray(m.filter(ImageFilter.GaussianBlur(r)),float)*gate/255
# Short planes are drawn separately, based on a dark turn near the
# tendon and narrow light over the lower bend, not a lengthwise stripe.
matte=paint([(1278,257),(1285,264),(1287,275),(1283,283),(1279,282),(1274,274),(1274,265)],2.5,D)
vertical=paint([(1289,275),(1291,282),(1290,294),(1287,304),(1281,311),(1277,310),(1282,301),(1283,288)],2.0,D)
turn=paint([(1280,287),(1281,300),(1275,308),(1272,315),(1264,320),(1256,323),(1248,323),(1255,319),(1262,311),(1272,300)],1.9,D)
breaks=paint([(1269,307),(1273,311),(1269,316),(1263,316),(1258,321),(1253,320),(1259,316),(1263,311)],1.3,D)
pocket=paint([(1279,277),(1283,280),(1282,286),(1277,288),(1276,283)],1.3,D)
# Shadow stays within the platform and immediately adjacent to the
# real leather footprint. Do not follow the sidewall or outline.
d=distance_transform_edt(D<=.25)
shelf=shelf*(D==0)*(C==0)*(B==0)*(A==0)
seat=shelf*pulse(d-2.0,2.1)*pulse(X-1258,14)*pulse(Y-(321-.40*(X-1258)),4.2)
bounce=paint([(1239,330),(1252,327),(1265,323),(1274,320),(1269,325),(1257,331),(1244,334)],1.8,shelf)
cases={775:(1,0,0,0),776:(.64,1.15,0,0),777:(0,0,1.15,0),
       778:(.8,1,1.1,0),779:(.84,1.05,1.12,1),780:(1.36,1.38,1.20,.9)}
V={}
for n,(m,t,s,b) in cases.items():
    field=m*(-21*matte-17*pocket)+t*(-16*vertical+20*turn-14*breaks)-s*39*seat+b*10*bounce
    out=np.uint8(np.clip(np.rint(rgb+field[...,None]*np.array([1.028,1,.947])),0,255)); ch=np.any(out!=rgb,axis=-1)
    assert not np.any(ch&~((D>0)|(shelf>0)))
    assert not np.any(ch&((A>0)|(B>0)|(C>0)|(wall>0)))
    V[n]=Image.fromarray(out)
    print(n,int(ch.sum()),[int((ch&(q>0)).sum()) for q in (D,shelf)],
     [round(float(np.median(out[q>.7]@np.array([.213,.715,.072]))),1) for q in (shelf,wall,raw['A'],raw['B'],D)])
best=int(sys.argv[12]) if len(sys.argv)>12 else 779
im=V[best]
red=Image.composite(Image.new('RGB',base.size,'#d32130'),pre,Image.fromarray(np.uint8(np.any(np.asarray(im)!=rgb,axis=-1))*255))
font=lambda n:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',n)
bg='#f4ede3'
def add(panel,img,label,x,y,w,h,near=False):
    rt=min(w/img.width,h/img.height)
    p=img.resize((round(img.width*rt),round(img.height*rt)),Image.Resampling.NEAREST if near else Image.Resampling.BICUBIC)
    panel.paste(p,(x+(w-p.width)//2,y))
    ImageDraw.Draw(panel).text((x+10,y-23),label,font=font(17),fill='#38291f')
P='PIE_CORREA_D_ASIENTO_'
tiles=[('Original',ref),('690',base),('761',pre)]+[(str(k),v) for k,v in V.items()]+[('Superposición / Overlay 50 %',Image.blend(ref,im,.5))]
z=Image.new('RGB',(1260,((len(tiles)+2)//3)*270),bg)
for k,(tag,i) in enumerate(tiles):add(z,i,tag,(k%3)*420,(k//3)*270+30,420,236)
z.save(P+'COTEJO.jpg',quality=92,optimize=True)
m=Image.new('RGB',(880,390),bg)
for row,(name,box) in enumerate([('D · Giro / Turn',(1243,248,1301,329)),('D · Asiento / Seat',(1227,305,1299,355))]):
    ImageDraw.Draw(m).text((12,row*195+4),name,font=font(16),fill='#38291f')
    for k,(tag,i) in enumerate([('Original',ref),('761',pre),(str(best),im),('Rojo / Changes',red)]):
        add(m,crop(i,box),tag,k*220,row*195+51,220,133,i is red)
m.save(P+'MICRORRECORTES.png',optimize=True)
red.save(P+'CAMBIOS.png',optimize=True)
