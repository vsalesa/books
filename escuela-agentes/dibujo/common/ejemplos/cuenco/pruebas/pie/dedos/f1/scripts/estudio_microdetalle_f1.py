"""F1: isolate grain and nail-plane tests. Reference enters comparison only.
Run: python estudio_microdetalle_f1.py original.png CUENCO_MONTAJE_SEPIA.ora PIE_F1_APOYO_CAPA.png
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
A=np.asarray(base).astype(float)
from scipy.ndimage import gaussian_filter
rng=np.random.default_rng(216)
noise=rng.normal(size=Y.shape)
fine=gaussian_filter(noise,(.43,.48))
cluster=gaussian_filter(noise,(1.25,1.9))
# Anchor pigment to the local form shadow, not all skin or the background.
weight=np.zeros(Y.shape)
weight[349:375,896:918]=np.asarray(patch)[...,3]/255
weight*=g(905,363,6.6,6,.45)*np.clip((204-A[...,0])/30,0,1)
uniform=weight*(7.5*fine)
grain=weight*(4.4*fine+17*cluster+np.minimum(fine,0)*3)
# Soft inner plate and short, broken rim. No extra closed contour.
nailbox=(X>=907)&(X<=930)&(Y>=334)&(Y<=349)
nail=(9*g(919,341,4.8,1.95,-.30)-4*g(922,344,3,1.2,-.4))*nailbox
variations=[
 ('1 GRANO FINO HOMOGENEO',uniform),
 ('2 GRANO POR GRUPOS',grain),
 ('3 PLANO DE LA UNA',nail),
]
out=[('ORIGINAL',aligned),('GRADIENTE BASE',base)]


for name,delta in variations:
    B=np.uint8(np.clip(np.rint(A+delta[...,None]),0,255))
    changed=np.any(B!=A,axis=2)
    assert changed.any() and not np.any(changed & ~((weight>0)|nailbox))
    assert not np.any(changed & ((weight==0) if not name.startswith("3") else ~nailbox))
    out.append((name,Image.fromarray(B)))
    print(name,int(changed.sum()))
q=Image.new('RGB',(1260,665),'#f4ede3')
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
    d.text((x,510),"ESCENA · MISMA ESCALA",fill='#38291f',font=font)
    whole=r.copy() if i==0 else im.copy()
    whole.thumbnail((234,123),Image.Resampling.LANCZOS)
    q.paste(whole,(x,536+(123-whole.height)//2))
q.save("PIE_F1_MICRODETALLE_COTEJO_INTERNO.jpg",quality=90,optimize=True)
