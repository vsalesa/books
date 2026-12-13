"""F1: compare tonal gradients around the turn. Reference enters comparison only.
Run: python estudio_gradiente_f1.py original.png CUENCO_MONTAJE_SEPIA.ora PIE_F1_APOYO_CAPA.png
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
# Soft amplitude envelope follows the sketched toe, not the reference pixels.
# Signed distances are expressed in candidate-document pixels.
def fade(t):
    t=np.clip(t,0,1)
    return t*t*(3-2*t)
outer_x=np.interp(Y,[350,354,359,364,366,369,372],[901,901.5,902.1,904.3,906.2,909.4,915])
bottom_y=np.interp(X,[901,902,904,907,910,916],[356,360,365,369,372,371])
bound=fade((X-outer_x)/3)*fade((bottom_y-Y)/2.5)*fade((917-X)/3.2)*fade((Y-348)/4)
# 7 reshapes the boundary falloff, 8 moves the darkest value into the turn,
# 9 tests whether the 'raised' impression is helped by rolling the light off.
# Estimate visible skin fraction from our flat copy's tonal separation.
# Let the shadow reach the existing silhouette without retaining a light band.
coverage=fade((A[...,0]-165)/36)*fade((918-X)/3.3)*fade((Y-348)/4)
region=(X>=896)&(X<=917)&(Y>=349)&(Y<=374)
variations=[
 ('7 SOMBRA DE BORDE SUAVE',-29*g(906.0,363.7,5.2,7.2,.37)*bound),
 ('8 GRADIENTE POR EL GIRO',-42*g(909.1,360.5,6.1,5.8,.66)*bound),
 ('9 LUZ ALTA Y MEDIO TONO',(-28*g(908.1,360,6.5,6.3,.25)+8*g(912.5,352.1,5.5,3.8,.3))*bound),
 ('10 SOMBRA SIN RIBETE',-36*g(903.7,365.5,9,7.7,.45)*coverage*region),
]
out=[('ORIGINAL',aligned),('APOYO SIN TONO',base)]
results=[]

for name,delta in variations:
    B=np.uint8(np.clip(np.rint(A+delta[...,None]),0,255))
    changed=np.any(B!=A,axis=2)
    assert changed.any() and not np.any(changed & ~((bound>0)|region))
    assert not np.any(changed & (X>917)) and not np.any(changed & (Y<=348))
    out.append((name,Image.fromarray(B))); results.append((B,changed))
    print(name,int(changed.sum()))
q=Image.new('RGB',(1511,665),'#f4ede3')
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
q.save("PIE_F1_GRADIENTE_COTEJO_INTERNO.jpg",quality=90,optimize=True)
# Preserve only candidate 10 as a reversible patch, not a master change.
B,changed=results[-1]
rgba=np.dstack((B,255*changed.astype(np.uint8)))
rect=(896,349,918,375)
x0,y0,x1,y1=rect
assert np.count_nonzero(changed[y0:y1,x0:x1])==np.count_nonzero(changed)
patch=Image.fromarray(rgba[y0:y1,x0:x1])
check=base.copy()
check.paste(patch,(x0,y0),patch)
assert np.array_equal(np.asarray(check),B)
patch.save("PIE_F1_GRADIENTE_CAPA.png")
