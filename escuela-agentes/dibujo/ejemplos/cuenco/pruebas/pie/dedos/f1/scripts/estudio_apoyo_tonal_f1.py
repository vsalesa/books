"""F1: isolate real support vs perceived lift. Reference enters comparison only.
Run: python estudio_apoyo_tonal_f1.py original.png CUENCO_MONTAJE_SEPIA.ora PIE_F1_APOYO_CAPA.png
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
A=np.asarray(base).astype(float)
# Geometry, nail and adjacent toe locked. A is fixed for all variants.
# Mask uses the known extent of our pad, never a color or contour from the reference.
pad=(Y>=350)&(X>=901)&(X<=916)&(Y<np.interp(X,[901,903,906,910,916],[356,364,369,372,371]))
floor=(X>=895)&(X<=914)&(Y>=np.interp(X,[895,900,903,906,910,914],[362,363,366,370,373,373]))&(Y<=381)
assert not np.any(pad&floor)
variations=[
 ('4 SOMBRA PROYECTADA',-15*g(904,374,4.6,2.4,.31)*floor),
 ('5 VUELTA DEL LATERAL',-31*g(905,364,4.7,7,.37)*pad),
 ('6 CONTACTO EXTERIOR BREVE',-17*g(907,371,2.2,1.04,.38)*floor),
]
out=[('ORIGINAL',aligned),('APOYO SIN TONO',base)]

for name,delta in variations:
    B=np.uint8(np.clip(np.rint(A+delta[...,None]),0,255))
    changed=np.any(B!=A,axis=2)
    assert changed.any() and not np.any(changed & ~(pad|floor))
    assert not np.any(changed & (X>=917)) and not np.any(changed & (Y<350))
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
q.save("PIE_F1_APOYO_TONAL_COTEJO.jpg",quality=90,optimize=True)
