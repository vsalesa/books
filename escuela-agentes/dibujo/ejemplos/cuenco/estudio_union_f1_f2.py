"""F1: study the meeting of the first and second toes. Reference enters comparison only.
Run: python estudio_union_f1_f2.py original.png CUENCO_MONTAJE_SEPIA.ora PIE_F1_APOYO_CAPA.png
"""
from io import BytesIO
from pathlib import Path
from zipfile import ZipFile
from PIL import Image, ImageDraw, ImageFont
import numpy as np
import sys
ref, ora, layer = map(Path,sys.argv[1:4])
with ZipFile(ora) as z:
    master=Image.open(BytesIO(z.read('mergedimage.png'))).convert('RGB')
base=master.copy()
p=Image.open(layer).convert('RGBA')
base.paste(p,(886,314),p)
r=Image.open(ref).convert('RGB')
sx,sy=r.width/base.width,r.height/base.height
c0,c1=complex(879,383),complex(1290,330)
r0,r1=complex(882*sx,387*sy),complex(1277*sx,344*sy)
z=(r1-r0)/(c1-c0);off=r0-z*c0+z*complex(3,-4)
aligned=r.transform(base.size,Image.Transform.AFFINE,(z.real,-z.imag,off.real,z.imag,z.real,off.imag),resample=Image.Resampling.BICUBIC)
Y,X=np.mgrid[:base.height,:base.width]
def g(x,y,sx,sy,s):
    u=X-x;v=Y-y
    return np.exp(-.5*((u/sx)**2+((v-u*s)/sy)**2))
# Study one variable at a time on the same baseline (candidate 10).
patch=Image.open("PIE_F1_GRADIENTE_CAPA.png").convert("RGBA")
base.paste(patch,(896,349),patch)
nail=Image.open("PIE_F1_UNA_CAPA.png").convert("RGBA")
base.paste(nail,(904,332),nail)
sole=Image.open("PIE_F1_SUELA_CAPA.png").convert("RGBA")
base.paste(sole,(884,365),sole)
turn=Image.open("PIE_F1_GIRO_CAPA.png").convert("RGBA")
base.paste(turn,(896,349),turn)
A=np.asarray(base).astype(float)
from scipy.ndimage import gaussian_filter, distance_transform_edt
def fade(t):
    t=np.clip(t,0,1)
    return t*t*(3-2*t)
seam=np.interp(Y,[338,342,350,358,362,366],[930.5,928.3,923.9,920.4,918.0,917.1])
d=X-seam
s=(X>=916)&(X<=932)&(Y>=338)&(Y<=365)
# Leave both nail plates and the position of the seam undisturbed.
lock=np.zeros(Y.shape,bool)
lock[332:351,904:932]=np.asarray(nail)[...,3]>0
lock|=((X>=921)&(Y>=356))
safe=s&~lock
upper=fade((Y-338)/4)*fade((355-Y)/4)*np.exp(-.5*(d/1.6)**2)
blur=gaussian_filter(A,(1.05,1.05,0))
subdue=.77*(blur-A)*upper[...,None]
# Model the F2 side as a broad plane. It gains depth toward the
# underside, without running a second dark line up the entire join.
form=-26*g(925,350.5,4.7,7,-.35)*fade(d/1.5)
# A smaller lower shadow, separated from the soft plane of the toe.
contact=-10*g(918.9,361.8,1.7,2.1,-.35)*fade((d+1.6)/1.9)
# Widen the receiving side just below the hinge. Taper before the nail
# and guard against the rectangular endpoint of the original hard mask.
soft=fade(distance_transform_edt(safe)/3.2)
side=-28*np.exp(-.5*((d-3.1)/3.5)**2)*fade(d/1.6)*g(926,351,7.5,9.3,-.25)
variations=[
 ('3 ATENUAR LA UNION ALTA',subdue*safe[...,None]),
 ('4 DAR VOLUMEN AL SEGUNDO',form[...,None]*safe[...,None]),
 ('5 VOLUMEN Y CONTACTO BREVE',(subdue+(form+contact)[...,None])*safe[...,None]),
 ('6 SOMBRA QUE SE PIERDE',(subdue+side[...,None])*soft[...,None]),

]
out=[('ORIGINAL',aligned),('APOYO Y UNA FIJOS',base)]
results=[]


for name,delta in variations:
    B=np.uint8(np.clip(np.rint(A+delta),0,255))
    changed=np.any(B!=A,axis=2)
    assert changed.any() and not np.any(changed & ~safe)
    assert not np.any(changed & lock)
    out.append((name,Image.fromarray(B))); results.append((B,changed))
    print(name,int(changed.sum()))
q=Image.new('RGB',(1511,768),'#f4ede3')
d=ImageDraw.Draw(q)
font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',14)
def detail(im): return im.crop((896,325,952,385)).resize((234,218),Image.Resampling.LANCZOS)
for i,(name,im) in enumerate(out):
    x=9+i*251
    d.text((x,8),name,fill='#38291f',font=font)
    q.paste(detail(im),(x,31))
    if i:
        d.text((x,257),"ORIGINAL ENCIMA · 50 %",fill='#38291f',font=font)
        q.paste(Image.blend(detail(im),detail(aligned),.5),(x,280))
    d.text((x,506),"PIE · ESCALA DEL DOCUMENTO",fill='#38291f',font=font)
    q.paste(im.crop((870,305,1094,432)),(x,527))
    d.text((x,656),"ESCENA",fill='#38291f',font=font)
    whole=r.copy() if i==0 else im.copy()
    whole.thumbnail((234,91),Image.Resampling.LANCZOS)
    q.paste(whole,(x,675+(91-whole.height)//2))
q.save("PIE_F1_F2_UNION_COTEJO_INTERNO.jpg",quality=90,optimize=True)
B,changed=results[-1]
rgba=np.dstack((B,255*changed.astype(np.uint8)))
rect=(916,338,933,366)
x0,y0,x1,y1=rect
tile=Image.fromarray(rgba[y0:y1,x0:x1])
comp=base.copy()
comp.paste(tile,(x0,y0),tile)
assert np.array_equal(np.asarray(comp),B)
tile.save("PIE_F1_F2_UNION_CAPA.png")
