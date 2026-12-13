"""F1: study the plane of the toe with the sole already corrected. Reference enters comparison only.
Run: python estudio_giro_f1.py original.png CUENCO_MONTAJE_SEPIA.ora PIE_F1_APOYO_CAPA.png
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
A=np.asarray(base).astype(float)
def fade(t):
    t=np.clip(t,0,1)
    return t*t*(3-2*t)
# A broad continuous roll starts at the halftone and reaches the free edge.
# The pad recedes under the neighbor; the mask must stop before that seam.
domains=(X>=896)&(X<918)&(Y>=349)&(Y<375)
support=fade((A[...,0]-165)/30)*fade((918-X)/3.3)*fade((Y-348)/4)
support[332:351,904:932]*=1-np.asarray(nail)[...,3]/255
support*=domains
support[365:408,884:994]*=1-np.asarray(sole)[...,3]/255
distance=(Y-351)-.57*(X-905)
gradient=-21*fade((distance+3)/18)*g(902,368,11,13,0)*support
# Move the terminator toward the center left and keep reflected light limited
# to a small interior area rather than outlining the silhouette.
wrap=(-30*fade((distance+7)/16)*g(902,363,13,9,.25)+5*g(907,368,3.8,2.4,-.14))*support
variations=[
 ('1 GIRO AMPLIO HACIA ABAJO',gradient),
 ('2 SOMBRA Y REFLEJO INTERIOR',wrap),
]
out=[('ORIGINAL',aligned),('APOYO Y UNA FIJOS',base)]
results=[]


for name,delta in variations:
    B=np.uint8(np.clip(np.rint(A+delta[...,None]),0,255))
    changed=np.any(B!=A,axis=2)
    assert changed.any() and not np.any(changed & ~(support>0))
    assert not np.any(changed & (~domains))
    out.append((name,Image.fromarray(B))); results.append((B,changed))
    print(name,int(changed.sum()))
q=Image.new('RGB',(1008,768),'#f4ede3')
d=ImageDraw.Draw(q)
font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',14)
def detail(im): return im.crop((887,328,944,381)).resize((234,218),Image.Resampling.LANCZOS)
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
q.save("PIE_F1_GIRO_COTEJO_INTERNO.jpg",quality=90,optimize=True)
B,changed=results[-1]
rgba=np.dstack((B,255*changed.astype(np.uint8)))
rect=(896,349,918,375)
x0,y0,x1,y1=rect
tile=Image.fromarray(rgba[y0:y1,x0:x1])
comp=base.copy()
comp.paste(tile,(x0,y0),tile)
assert np.array_equal(np.asarray(comp),B)
tile.save("PIE_F1_GIRO_CAPA.png")
