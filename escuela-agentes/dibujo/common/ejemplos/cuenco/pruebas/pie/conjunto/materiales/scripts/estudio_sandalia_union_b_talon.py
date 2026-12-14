"""Local edge-turn and heel planes on the 755 study; no source pixels."""
from pathlib import Path
import sys
import numpy as np
from PIL import Image,ImageDraw,ImageFont
from scipy.ndimage import distance_transform_edt
src=Path(sys.argv[1])
argv=sys.argv
try:
    sys.argv=list(argv[1:])
    p=src.read_text()
    h={}
    exec(compile(p[:p.index('\nbest=int')],str(src),'exec'),h)
finally:
    sys.argv=argv
g=h['g']; raw=g['g']
ref=h['ref']; base=h['base']; pre=h['V'][755]
A,B,C,D=[h[x] for x in ('A','B','C','D')]
rgb=np.asarray(pre,dtype=float); X,Y,wall,shelf,top,v=[g[k] for k in ('X','Y','wall','shelf','top','v')]
smooth=raw['smooth']
def clipwin(x,a,b,soft):
    return smooth((x-a)/soft)*smooth((b-x)/soft)
def pulse(r,s):
    return np.exp(-.5*(r/s)**2)
def crop(i,b):
    return i.crop((b[0]-876,b[1]-175,b[2]-876,b[3]-175))
zones=[('B · Solape / Overlap',(1078,279,1184,349)),
       ('Talón / Heel',(1188,298,1300,360))]
if '--inspect' in sys.argv:
    pic=Image.new('RGB',(840,550),'white')
    for j,im in enumerate((ref,base,pre)):
        pic.paste(im.resize((280,167)),(j*280,0))
        for k,(_,box) in enumerate(zones):
            c=crop(im,box)
            pic.paste(c.resize((265,round(c.height*265/c.width))),(j*280,177+k*182))
    pic.save('inspection.png')
    raise SystemExit
# The lower edge is measured on the study's B mask. Its turned material
# surface belongs inside the contour, not in the middle of the strap.
full=raw['g']['B'] if 'g' in raw else raw['B']
by=np.max(np.where(full>.45,Y,-1000),axis=0)
d=by[None,:]-Y
under=B*clipwin(X,1098,1178,9)
a_dist=distance_transform_edt(A<=.1)
over=B*clipwin(X,1090,1149,11)*np.exp(-a_dist/7.2)
turn=-under*(16+5*pulse(X-1153,12))*pulse(d-(1.4+1.2*pulse(X-1141,13)),2.0)
face=under*(11*pulse(X-1131,12)+9*pulse(X-1164,8))*pulse(d-7.3,3.8)
join=-over*(19+8*pulse(d-5,3.5))
# C/D and A are excluded. Favour the heel's upper-facing units where
# they end rather than outlining the full wall like a cord.
heel=clipwin(X,1182,1285,13)
depth=top-Y
upper=shelf*heel*((12+12*pulse(X-1240,14))*pulse(depth-3.1,2.1)-19*pulse(X-1264,12)*pulse(depth-4.1,4.2))
offset=.20+.105*pulse(X-1233,18)-.065*pulse(X-1262,10)
upper_wall=wall*heel*(-(11+11*pulse(X-1260,14))*pulse(v-offset,.105))
packs=np.zeros_like(Y)
for a,b,lo,w,amp in [(1189,1207,.44,.17,12),(1208,1227,.56,.14,-8),(1225,1244,.50,.18,21),(1240,1261,.62,.16,-11),(1260,1278,.43,.20,15)]:
    path=lo+.013*(X-(a+b)/2)
    packs+=clipwin(X,a,b,5)*amp*pulse(v-path,w)
heel_wall=wall*heel*packs
variants={757:(1,0,0,0),758:(.9,1,0,0),759:(0,0,1.15,0),760:(0,0,.85,1.08),761:(.96,1.05,1,1.12),762:(1.27,1.38,1.23,1.38)}
V={}
for n,(t,j,l,k) in variants.items():
    val=t*(turn+face)+j*join+l*(upper+upper_wall)+k*heel_wall
    result=np.uint8(np.clip(np.rint(rgb+val[...,None]*np.array([1.028,1,.947])),0,255))
    changed=np.any(result!=rgb,axis=-1)
    assert not np.any(changed & ~((B>0)|((shelf>0)|(wall>0))&(heel>0)))
    assert not np.any(changed & ((A>0)|(C>0)|(D>0)))
    V[n]=Image.fromarray(result)
    print(n,int(changed.sum()),[int((changed&(q>0)).sum()) for q in (B,shelf,wall)],
      [round(float(np.median(result[q>.7]@np.array([.213,.715,.072]))),1) for q in (shelf,wall,raw['A'],raw['B'],D)])
best=int(sys.argv[11]) if len(sys.argv)>11 else 761
im=V[best]
red=Image.composite(Image.new('RGB',base.size,'#d32130'),pre,Image.fromarray(np.uint8(np.any(np.asarray(im)!=rgb,axis=-1))*255))
font=lambda n:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',n)
bg='#f4ede3'
def add(panel,img,label,x,y,w,h,near=False):
    rt=min(w/img.width,h/img.height)
    p=img.resize((round(img.width*rt),round(img.height*rt)),Image.Resampling.NEAREST if near else Image.Resampling.BICUBIC)
    panel.paste(p,(x+(w-p.width)//2,y))
    ImageDraw.Draw(panel).text((x+10,y-23),label,font=font(17),fill='#38291f')
P='PIE_SANDALIA_UNION_B_TALON_'
tiles=[('Original',ref),('690',base),('755',pre)]+[(str(k),v) for k,v in V.items()]+[('Superposición / Overlay 50 %',Image.blend(ref,im,.5))]
p=Image.new('RGB',(1260,((len(tiles)+2)//3)*270),bg)
for k,(tag,i) in enumerate(tiles):
    add(p,i,tag,(k%3)*420,(k//3)*270+30,420,236)
p.save(P+'COTEJO.jpg',quality=92,optimize=True)
m=Image.new('RGB',(880,390),bg)
for row,(name,box) in enumerate(zones):
    ImageDraw.Draw(m).text((12,row*195+4),name,font=font(16),fill='#38291f')
    for k,(tag,i) in enumerate([('Original',ref),('755',pre),(str(best),im),('Rojo / Changes',red)]):
        add(m,crop(i,box),tag,k*220,row*195+51,220,133,i is red)
m.save(P+'MICRORRECORTES.png',optimize=True)
red.save(P+'CAMBIOS.png',optimize=True)
