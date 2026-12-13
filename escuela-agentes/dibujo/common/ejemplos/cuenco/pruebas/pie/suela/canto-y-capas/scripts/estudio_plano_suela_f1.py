"""F1: study the plane under the toe without changing its shape. Reference enters comparison only.
Run: python estudio_plano_suela_f1.py original.png CUENCO_MONTAJE_SEPIA.ora PIE_F1_APOYO_CAPA.png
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
def fade(t):
    t=np.clip(t,0,1)
    return t*t*(3-2*t)
xs=[882,892,901,907,915,923,931,944,958,973,988,1004]
# Independently follow our finger pads and the existing lower seam.
pad=np.interp(X,xs,[366,369,367,371,374,379,382,385,390,392,396,395])
seam=np.interp(X,xs,[374,381,389,392,396,399,401,404,406,407,406,406])
f=(Y-pad)/np.maximum(seam-pad,1)
scope=fade((X-884)/13)*fade((994-X)/26)*fade((Y-pad)/2)*fade((seam-1-Y)/4)
band=f*(1+.11*np.sin((X-885)/12)+.07*np.sin((X-885)/5.7))
# Lift the visible top of the footbed without moving the seam or toes.
continuous=scope*34*np.exp(-.5*((band-.56)/.24)**2)
# Treat the leather as an upper plane + tight toe contact, not a traced rim.
# Ends and lengths are irregular to avoid a band of even contrast.
local=scope*(39*np.exp(-.5*((band-.64)/.30)**2)
              -22*np.exp(-.5*((f-.12)/.12)**2)*(.72+.28*np.cos((X-908)/7)))
gauss_f=np.exp(-.5*((f-.66)/.42)**2)
variations=[
 ('11 PLANO SUPERIOR CONTINUO',continuous),
 ('12 PLANO Y CONTACTO LOCAL',local),
 ('13 MEDIA TINTA DE LA SUELA',fade((X-884)/16)*fade((994-X)/26)*fade((Y-pad)/3)*fade((seam-1-Y)/1.8)*
     (25*(.72+.2*gauss_f+.08*np.cos(X/10))-12*np.exp(-.5*((f-.11)/.13)**2))),

]
out=[('ORIGINAL',aligned),('PLANTILLA ANTERIOR',base)]
results=[]


for name,delta in variations:
    B=np.uint8(np.clip(np.rint(A+delta[...,None]),0,255))
    changed=np.any(B!=A,axis=2)
    assert changed.any() and not np.any(changed & ~((X>884)&(X<994)&(Y>pad)&(Y<seam-1)))
    assert not np.any(changed & ((Y<=pad)|(Y>=seam-1)))
    out.append((name,Image.fromarray(B))); results.append((B,changed))
    print(name,int(changed.sum()))
q=Image.new('RGB',(1260,768),'#f4ede3')
d=ImageDraw.Draw(q)
font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',14)
def detail(im): return im.crop((875,343,968,415)).resize((234,218),Image.Resampling.LANCZOS)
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
q.save("PIE_F1_SUELA_COTEJO_INTERNO.jpg",quality=90,optimize=True)
# Compact selection: same rendering as the full internal comparison.
selection=Image.new("RGB",(753,768),"#f4ede3")
for ix,jx in enumerate((0,1,4)):
    selection.paste(q.crop((251*jx,0,251*(jx+1),768)),(251*ix,0))
selection.save("PIE_F1_SUELA_SELECCION.jpg",quality=90,optimize=True)
B,changed=results[-1]
rgba=np.dstack((B,255*changed.astype(np.uint8)))
x0,y0,x1,y1=884,365,994,408
tile=Image.fromarray(rgba[y0:y1,x0:x1])
comp=base.copy()
comp.paste(tile,(x0,y0),tile)
assert np.array_equal(np.asarray(comp),B)
tile.save("PIE_F1_SUELA_CAPA.png")
