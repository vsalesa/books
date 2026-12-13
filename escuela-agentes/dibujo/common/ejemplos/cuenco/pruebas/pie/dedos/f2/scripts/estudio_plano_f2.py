"""F1: study the distal plane of the second toe. Reference enters comparison only.
Run: python estudio_plano_f2.py original.png CUENCO_MONTAJE_SEPIA.ora PIE_F1_APOYO_CAPA.png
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
A=np.asarray(base).astype(float)
from scipy.ndimage import distance_transform_edt
def fade(t):
    t=np.clip(t,0,1)
    return t*t*(3-2*t)
# Trace only the candidate's existing support constraints.
left=np.interp(Y,[352,358,363,368,374,379,382],[925,921,919,920,922,928,939])
right=np.interp(Y,[352,358,365,371,377,382],[952,950,947,943,942,940])
inside=(X>left)&(X<right)&(Y>=352)&(Y<382)&(A[...,0]>161)
nm=Image.new("L",base.size); nd=ImageDraw.Draw(nm)
nd.polygon([(920,362),(923,358),(930,357),(936,359),(938,363),(936,368),(932,370),(924,367)],fill=255)
lock=np.asarray(nm)>0
safe=inside&~lock
union=np.zeros(Y.shape,bool)
union[338:366,916:933]=np.asarray(join)[...,3]>0
safe &= ~union
# Tone follows the geometry and reaches the toe's antialiased edge;
# any fade near the protected nail is soft and only decreases the delta.
ramp=fade((A[...,0]-162)/21)*fade((Y-351)/5)*safe
end=(Y-366)-.40*(X-932)
under=-27*fade(end/11)*ramp
side=-25*g(928.3,372.5,8,7.8,.47)*ramp
by_plane=(-32*fade((end+2)/11)+7*g(936,373.5,4.2,3.8,.2))*ramp
soft=fade(distance_transform_edt(~(lock|union))/2.4)
turn=(-34*fade((end+4)/14)-5*g(927,373,6,6,.2)+5*g(938,375,4,3.2,.3))*ramp*soft
# Separate the estimated skin coverage at the existing boundary from
# the gradient. This avoids preserving a second bright rim inside the pad.
sole_lock=np.zeros(Y.shape,bool)
sole_lock[365:408,884:994]=np.asarray(sole)[...,3]>0
skin=fade((A[...,0]-144)/46)
mask11=(Y>=352)&(Y<=382)&(X>=919)&(X<=949)&~(union|lock|sole_lock)
mask11=mask11&(X>left-1)&(X<right+1)
diff11=-33*g(929,373.7,7.8,8.5,.42)*skin*mask11*soft*fade((Y-351)/5)
safe |= mask11
variations=[
 ('7 SOMBRA DEBAJO DE LA UNA',under),
 ('8 VOLUMEN DEL LATERAL',side),
 ('9 CAMBIO DE PLANO Y REFLEJO',by_plane),
 ('10 GIRO CON TRANSICION SUAVE',turn),
 ('11 GIRO SIN RIBETE INTERIOR',diff11),
]
out=[('ORIGINAL',aligned),('APOYO Y UNA FIJOS',base)]
results=[]


for name,delta in variations:
    B=np.uint8(np.clip(np.rint(A+delta[...,None]),0,255))
    changed=np.any(B!=A,axis=2)
    assert changed.any() and not np.any(changed & ~safe)
    assert not np.any(changed & lock)
    out.append((name,Image.fromarray(B))); results.append((B,changed))
    print(name,int(changed.sum()))
q=Image.new('RGB',(1762,768),'#f4ede3')
d=ImageDraw.Draw(q)
font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',14)
def detail(im): return im.crop((897,335,971,395)).resize((234,218),Image.Resampling.LANCZOS)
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
q.save("PIE_F2_PLANO_COTEJO_INTERNO.jpg",quality=90,optimize=True)
B,changed=results[-1]
rgba=np.dstack((B,255*changed.astype(np.uint8)))
rect=(919,352,950,383)
x0,y0,x1,y1=rect
tile=Image.fromarray(rgba[y0:y1,x0:x1])
comp=base.copy()
comp.paste(tile,(x0,y0),tile)
assert np.array_equal(np.asarray(comp),B)
tile.save("PIE_F2_PLANO_CAPA.png")
