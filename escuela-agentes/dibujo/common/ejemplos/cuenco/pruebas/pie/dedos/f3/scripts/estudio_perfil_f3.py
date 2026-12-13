"""F3: geometry-only distal curve trials. Reference enters comparison only.
Run: python estudio_perfil_f3.py original.png CUENCO_MONTAJE_SEPIA.ora PIE_F1_APOYO_CAPA.png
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

A=np.asarray(base)
from scipy.ndimage import map_coordinates
def smooth(t):
    t=np.clip(t,0.,1.)
    return t*t*(3.-2.*t)
# x/y knots from the gridded visual comparison, not pixel or trace inputs.
# Move only below F3's existing nail and keep the toe gaps and sole stitches fixed.
x0,y0,x1,y1=941,378,973,395
xr=X[y0:y1,x0:x1]; yr=Y[y0:y1,x0:x1]
control=smooth((xr-941)/5)*smooth((972-xr)/4)*smooth((yr-378)/5)*smooth((394-yr)/4)
tests=[
 ("15 ALARGAR EL APOYO", np.zeros_like(xr,float), 2.8*np.exp(-.5*((xr-955)/9)**2)),
 ("16 REDONDEAR LA ESQUINA", np.zeros_like(xr,float), np.interp(xr,[941,946,952,957,963,967,970,972],[0,0,1.8,2.4,1,-1.7,-2.5,0])),
 ("17 CERRAR LA CURVA LATERAL", np.interp(xr,[941,944,949,957,965,969,972],[0,0,0,0,-1.8,-1.7,0]), np.interp(xr,[941,946,952,957,963,967,970,972],[0,0,1.8,2.4,1,-1.7,-2.5,0])),
 ("18 APOYO ANCHO SIN MUESCA", np.zeros_like(xr,float), np.interp(xr,[941,944,948,952,957,962,966,970,972],[0,0,.4,1.3,1.5,1.35,.8,.2,0])),
]
out=[("ORIGINAL",aligned),("DIBUJO BASE",base)]
results=[]
for name,dx,dy in tests:
    gate=control if not name.startswith("18") else control*smooth((yr-381)/3)
    bx=xr-dx*gate; by=yr-dy*gate
    B=A.copy()
    B[y0:y1,x0:x1]=np.stack([
        map_coordinates(A[...,c], (by,bx), order=1, mode="nearest")
        for c in range(3)
    ],axis=-1)
    changed=np.any(B!=A,axis=-1)
    assert changed.any() and not np.any(changed & ((Y<=378)|(Y>=394)|(X<=941)|(X>=972)))
    out.append((name,Image.fromarray(B))); results.append((B,changed))
    print(name,int(changed.sum()))
q=Image.new('RGB',(1515,768),'#f4ede3')
d=ImageDraw.Draw(q)
font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',14)
def detail(im): return im.crop((913,340,987,400)).resize((234,218),Image.Resampling.LANCZOS)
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
q.save("PIE_F3_PERFIL_COTEJO_INTERNO.jpg",quality=90,optimize=True)
# Keep only test 18 as a geometry candidate; no changes above the nail lock.
B,changed=results[-1]
assert not changed[:382].any()
rgba=np.dstack((B,255*changed.astype(np.uint8)))
tile=Image.fromarray(rgba[y0:y1,x0:x1])
check=base.copy()
check.paste(tile,(x0,y0),tile)
assert np.array_equal(np.asarray(check),B)
tile.save("PIE_F3_PERFIL_CAPA.png")
