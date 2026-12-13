"""F1: isolate nail plate, distal edge, and outline hypotheses. Reference enters comparison only.
Run: python estudio_una_f1.py original.png CUENCO_MONTAJE_SEPIA.ora PIE_F1_APOYO_CAPA.png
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
# Draw at 6x, then sample back to the actual document scale.
from scipy.ndimage import gaussian_filter
S=6
box=(904,332,932,351)
x0,y0,x1,y1=box
w,h=x1-x0,y1-y0
def mask(points,width=None):
    tile=Image.new("L",(w*S,h*S))
    d=ImageDraw.Draw(tile)
    px=[((a-x0)*S,(b-y0)*S) for a,b in points]
    if width is None:
        d.polygon(px,fill=255)
    else:
        d.line(px,fill=255,width=round(width*S),joint="curve")
    out=np.zeros(Y.shape)
    out[y0:y1,x0:x1]=np.asarray(tile.resize((w,h),Image.Resampling.LANCZOS))/255
    return out
old=[(909.6,342.1),(913.5,342.3),(918.5,344.6),(920.0,347.2),(921.4,349.7)]
upper=[(909.6,342.1),(915.4,339.7),(924.9,335.5),(930.1,337.1)]
old_smooth=gaussian_filter(A,(1.13,1.13,0))
subdue=(old_smooth-A)*np.maximum(mask(old,1.8),.6*mask(upper,1.35))[...,None]*.95
p=[(910.2,341.3),(914.7,339.6),(920.9,337.2),(925.3,336.7),
   (927.9,338.0),(926.6,341.0),(923.9,344.4),(921.2,346.7),
   (918.7,344.9),(915.1,342.8)]
plane=mask(p)*(4+15*g(918,340,6,2.4,-.36))
distal=mask([(911,341.6),(914.9,342.1),(917.1,343.16),(919.3,345.0),(920.6,346.4)],.92)
glint=mask([(912.6,341.0),(915.5,340.1),(918.3,339.05),(921.0,338.3)],1.0)
light_taper=glint*6.5-distal*(3.0+7*g(917,344,4.0,2.7,.35))
variations=[
 ('6 ATENUAR EL TRAZO',subdue),
 ('7 CONSTRUIR EL PLANO',subdue+plane[...,None]),
 ('8 CANTO LIBRE QUE SE PIERDE',subdue+(plane+light_taper)[...,None]),
]
out=[('ORIGINAL',aligned),('GRADIENTE BASE',base)]
results=[]


for name,delta in variations:
    B=np.uint8(np.clip(np.rint(A+delta),0,255))
    changed=np.any(B!=A,axis=2)
    assert changed.any() and not np.any(changed & ~((X>=x0)&(X<x1)&(Y>=y0)&(Y<y1)))
    assert np.array_equal(B[351:],A[351:])
    out.append((name,Image.fromarray(B))); results.append((B,changed))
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
q.save("PIE_F1_UNA_COTEJO_INTERNO.jpg",quality=90,optimize=True)
# The candidate is reproduced by applying only this transparent patch.
B,changed=results[-1]
rgba=np.dstack((B,255*changed.astype(np.uint8)))
tile=Image.fromarray(rgba[y0:y1,x0:x1])
comp=base.copy()
comp.paste(tile,(x0,y0),tile)
assert np.array_equal(np.asarray(comp),B)
tile.save("PIE_F1_UNA_CAPA.png")
