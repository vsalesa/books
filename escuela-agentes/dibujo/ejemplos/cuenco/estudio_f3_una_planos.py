"""F3: repintar la uña por planos, no por una línea cerrada.
Run: python estudio_f3_una_planos.py original.png CUENCO_MONTAJE_SEPIA.ora PIE_F1_APOYO_CAPA.png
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

t=Image.open("PIE_F5_CURVA_CAPA.png").convert("RGBA")
base.paste(t,(1015,369),t)

t=Image.open("PIE_F5_UNA_CAPA.png").convert("RGBA")
base.paste(t,(1003,370),t)


shadow=Image.open("PIE_F5_PLANO_LARGO_CAPA.png").convert("RGBA")
base.paste(shadow,(1006,345),shadow)
from scipy.interpolate import PchipInterpolator
p=Image.open("PIE_SUELA_PLANTILLA_CAPA.png").convert("RGBA")
base.paste(p,(884,350),p)
A=np.asarray(base)
from scipy.ndimage import gaussian_filter
A=A.astype(float)
def ramp(t):
    t=np.clip(t,0,1); return t*t*(3-2*t)
win=ramp((X-941)/3)*ramp((967-X)/4)*ramp((Y-361)/3)*ramp((382-Y)/3)
win*=ramp((X-(949-.48*(Y-362)))/3)
# Suppress the darkest part of the old line, preserving fine surrounding values.
blur=gaussian_filter(A[...,0],1.45)
lift=np.clip(np.maximum(blur-A[...,0],0)*1.6,0,25)*win
lift+=3.0*win
P=A+lift[...,None]*np.array([1.,.98,.93])
# Local coordinates along the diagonal free edge.
u=(X-951)+.28*(Y-371)
v=(Y-370)-.51*(X-951)
arch=(u/7.6)**2+((v+1.6)/5.5)**2
plate=ramp((1.20-arch)/.56)
dist=v-(2.9-.030*u*u)
edge=np.exp(-.5*((dist)/.70)**2)*ramp((7.3-np.abs(u))/.95)
lateral=np.exp(-.5*((u-5.7)/1.20)**2)*ramp((5.-np.abs(v+1.5))/2.)
def paint(pigment,width,s,side):
    value=win*(pigment*plate+width*edge-s*np.exp(-.5*((dist-1.10)/.85)**2)*ramp((7.2-np.abs(u))/1.40)-side*lateral)
    B=np.uint8(np.clip(np.rint(P+value[...,None]*[1,.98,.91]),0,255))
    changed=np.any(A!=B,axis=-1)
    assert changed.any() and not np.any(changed & (win==0))
    print(int(changed.sum()))
    return Image.fromarray(B)
c49=paint(15,0,0,0)
c50=paint(15,16,11,15)
c51=paint(13,10,6,9)
# Retouch only remnants of the previous arc where it crosses the new plate corner.
g=np.exp(-.5*(((X-959.4)/3.2)**2+((Y-374.1)/3.7)**2))
P=P+np.minimum(14.,1.22*np.maximum(blur-A[...,0],0))[...,None]*g[...,None]*win[...,None]
c52=paint(15,15,8,12)
b=np.asarray(c52)
changed=np.any(b!=A,axis=-1)
box=(941,361,967,382)
x0,y0,x1,y1=box
assert changed.sum()==changed[y0:y1,x0:x1].sum()==405
patch=Image.fromarray(np.dstack((b,changed.astype('uint8')*255))).crop(box)
check=base.copy()
check.paste(patch,box[:2],patch)
assert np.array_equal(np.asarray(check),b)
patch.save("PIE_F3_UNA_CAPA.png")
out=[('ORIGINAL',aligned),('CONTROL',base),('49 · PLANO CLARO',c49),('50 · BORDE Y LATERAL',c50),('51 · BORDE ROTO SUAVE',c51),('52 · SIN ARCO RESIDUAL',c52)]
q=Image.new("RGB",(1643,688),"#f4ede3")
d=ImageDraw.Draw(q)
font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',14)
def detail(im): return im.crop((932,350,979,393)).resize((258,216),Image.Resampling.LANCZOS)
for i,(name,im) in enumerate(out):
    x=8+i*273
    d.text((x,8),name,fill='#38291f',font=font)
    q.paste(detail(im),(x,29))
    if i:
        d.text((x,251),"ORIGINAL ENCIMA · 50 %",fill='#38291f',font=font)
        q.paste(Image.blend(detail(im),detail(aligned),.5),(x,272))
    d.text((x,494),"PIE · ESCALA DEL DOCUMENTO",fill='#38291f',font=font)
    q.paste(im.crop((864,325,1122,437)),(x,515))
    whole=r.copy() if i==0 else im.copy()
    whole.thumbnail((258,56),Image.Resampling.LANCZOS)
    q.paste(whole,(x+(258-whole.width)//2,630))
q.save("PIE_F3_UNA_COTEJO_INTERNO.jpg",quality=89,optimize=True)
