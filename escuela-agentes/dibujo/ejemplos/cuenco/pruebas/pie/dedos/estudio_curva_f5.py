"""F5: alternative outer curves without moving the nail or leather. Reference enters comparison only.
Run: python estudio_curva_f5.py original.png CUENCO_MONTAJE_SEPIA.ora PIE_F1_APOYO_CAPA.png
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
join=Image.open("PIE_F1_F2_UNION_CAPA.png").convert("RGBA")
base.paste(join,(916,338),join)

plane=Image.open("PIE_F2_PLANO_CAPA.png").convert("RGBA")
base.paste(plane,(919,352),plane)


profile=Image.open("PIE_F3_PERFIL_CAPA.png").convert("RGBA")
base.paste(profile,(941,378),profile)

t=Image.open("PIE_F3_GIRO_CAPA.png").convert("RGBA")
base.paste(t,(940,373),t)

t=Image.open("PIE_F4_PERFIL_CAPA.png").convert("RGBA")
base.paste(t,(974,380),t)

t=Image.open("PIE_F4_F5_CONTACTO_CAPA.png").convert("RGBA")
base.paste(t,(969,387),t)
A=np.asarray(base)
from scipy.ndimage import map_coordinates
def ease(t):
    t=np.clip(t,0.,1.); return t*t*(3.-2.*t)
# Bound the right side of the toe before the leather strap. The nail occupies
# the central-left region; preserve a margin including interpolation samples.
x0,y0,x1,y1=1015,369,1048,399
xx=X[y0:y1,x0:x1]; yy=Y[y0:y1,x0:x1]
safe=ease((xx-1018)/8)*ease((1047-xx)/4)*ease((yy-369)/7)*ease((398-yy)/4)
strap_margin=1045-.33*np.maximum(0,382-yy)
safe*=ease((strap_margin-xx)/3)
roll=np.exp(-.5*((xx-1035)/8)**2-.5*((yy-385)/7)**2)
floor=np.exp(-.5*((xx-1028)/9)**2-.5*((yy-392)/4.3)**2)
out=[("ORIGINAL",aligned),("DIBUJO BASE",base)]
results=[]
for name,dx,dy in [
 ("29 EXTENSION LATERAL",4.4*roll,0*floor),
 ("30 BASE MAS BAJA",0*roll,2.7*floor),
 ("31 CURVA OBLICUA",3.9*roll,1.8*floor+.7*roll),
]:
 bx=xx-dx*safe; by=yy-dy*safe
 B=A.copy()
 B[y0:y1,x0:x1]=np.stack([map_coordinates(A[...,c], (by,bx), order=1, mode='nearest') for c in range(3)],axis=-1)
 changed=np.any(B!=A,axis=-1)
 assert changed.any() and not np.any(changed & ((X<=1018)|(X>=1047)|(Y<=369)|(Y>=398)))
 assert not changed[y0:y1,x0:x1][safe==0].any()
 out.append((name,Image.fromarray(B)));results.append((B,changed))
 print(name,int(changed.sum()))
q=Image.new('RGB',(1264,768),'#f4ede3')
d=ImageDraw.Draw(q)
font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',14)
def detail(im): return im.crop((982,349,1058,410)).resize((234,218),Image.Resampling.LANCZOS)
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
q.save("PIE_F5_CURVA_COTEJO_INTERNO.jpg",quality=90,optimize=True)
B,changed=results[-1]
rgba=np.dstack((B,255*changed.astype(np.uint8)))
tile=Image.fromarray(rgba[y0:y1,x0:x1])
comp=base.copy()
comp.paste(tile,(x0,y0),tile)
assert np.array_equal(np.asarray(comp),B)
tile.save("PIE_F5_CURVA_CAPA.png")
