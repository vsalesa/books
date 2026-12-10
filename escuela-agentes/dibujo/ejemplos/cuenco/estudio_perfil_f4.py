"""F4: distal shape trials on fixed nail. Reference enters comparison only.
Run: python estudio_perfil_f4.py original.png CUENCO_MONTAJE_SEPIA.ora PIE_F1_APOYO_CAPA.png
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
A=np.asarray(base)
from scipy.ndimage import map_coordinates
def ease(t):
    t=np.clip(t,0.,1.)
    return t*t*(3.-2.*t)
# F4 guides from the visible bend at left, toe pad and gap at F5.
# Immutable region includes the nail/lower outline of the nail and sole stitches.
x0,y0,x1,y1=974,380,1008,400
xr=X[y0:y1,x0:x1]; yr=Y[y0:y1,x0:x1]
block=ease((xr-975)/3)*ease((1007-xr)/4)*ease((yr-380)/4)*ease((399-yr)/3)
nail_guard=ease((yr-np.interp(xr,[974,977,982,988,992,998,1007],[382,383,385,387,385,381,380]))/3)
block*=nail_guard
center=np.exp(-.5*((xr-987)/7)**2)
right=np.exp(-.5*((xr-1001)/4.2)**2)
left=np.exp(-.5*((xr-979)/3.3)**2)
tests=[
 ("22 DESCENSO CENTRAL",0*center,2.4*center),
 ("23 GIRO DERECHO", -2.35*right,0*center),
 ("24 APOYO ANCHO", -1.65*right,1.9*center+.7*left-.5*right),
 ("25 ALMOHADILLA AISLADA", -.7*right, np.interp(xr,[975,978,982,986,991,996,1001,1006],[0,.25,.85,1.3,1.45,1.25,.5,0])),
]
out=[("ORIGINAL",aligned),("DIBUJO BASE",base)]
results=[]
for name,dx,dy in tests:
 gate=block if not name.startswith("25") else block*ease((yr-387.2)/2.6)
 bx=xr-dx*gate; by=yr-dy*gate
 B=A.copy()
 B[y0:y1,x0:x1]=np.stack([map_coordinates(A[...,c], (by,bx), order=1, mode='nearest') for c in range(3)],axis=-1)
 changed=np.any(B!=A,axis=-1)
 assert changed.any() and not np.any(changed & ((Y<=380)|(Y>=399)|(X<=975)|(X>=1007)))
 assert not changed[y0:y1,x0:x1][nail_guard==0].any()
 out.append((name,Image.fromarray(B)));results.append((B,changed))
 print(name,int(changed.sum()))
q=Image.new('RGB',(1515,768),'#f4ede3')
d=ImageDraw.Draw(q)
font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',14)
def detail(im): return im.crop((956,351,1037,414)).resize((234,218),Image.Resampling.LANCZOS)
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
q.save("PIE_F4_PERFIL_COTEJO_INTERNO.jpg",quality=90,optimize=True)
B,changed=results[-1]
assert not changed[:388].any()
rgba=np.dstack((B,255*changed.astype(np.uint8)))
tile=Image.fromarray(rgba[y0:y1,x0:x1])
comp=base.copy()
comp.paste(tile,(x0,y0),tile)
assert np.array_equal(np.asarray(comp),B)
tile.save("PIE_F4_PERFIL_CAPA.png")
