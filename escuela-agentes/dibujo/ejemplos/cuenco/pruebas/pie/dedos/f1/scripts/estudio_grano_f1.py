"""F1: isolate graphite grain on the form shadow. Reference enters comparison only.
Run: python estudio_grano_f1.py original.png CUENCO_MONTAJE_SEPIA.ora PIE_F1_APOYO_CAPA.png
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
A=np.asarray(base).astype(float)
from scipy.ndimage import gaussian_filter
rng=np.random.default_rng(216)
noise=rng.normal(size=Y.shape)
fine=gaussian_filter(noise,(.48,.55))
streaks=gaussian_filter(noise,(1.18,.45))
cluster=gaussian_filter(noise,(1.1,1.35))
# Stagger graphite marks, following the transition to the shadow; no pattern
# is traced from the original and the brightest skin and nail stay untouched.
weight=np.zeros(Y.shape)
weight[349:375,896:918]=np.asarray(patch)[...,3]/255
weight*=g(905,362.5,7.2,7.3,.48)*np.clip((205-A[...,0])/30,0,1)
weight*=np.clip((Y-350)/4,0,1)
weight[332:351,904:932]*=1-np.asarray(nail)[...,3]/255
assert not np.any(weight[332:351,904:932])
grain=weight*(8.4*fine+22*cluster+np.minimum(fine,0)*5.0)
directional=weight*(14*streaks+12*cluster-7*np.maximum(0,-fine))
variations=[
 ('9 GRANO POR ISLAS',grain),
 ('10 GRAFITO ORIENTADO',directional),
]
out=[('ORIGINAL',aligned),('PLANO DE UNA FIJO',base)]


for name,delta in variations:
    B=np.uint8(np.clip(np.rint(A+delta[...,None]),0,255))
    changed=np.any(B!=A,axis=2)
    assert changed.any() and not np.any(changed & ~(weight>0))
    assert not np.any(changed & (Y<=350))
    out.append((name,Image.fromarray(B)))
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
q.save("PIE_F1_GRANO_COTEJO_INTERNO.jpg",quality=90,optimize=True)
