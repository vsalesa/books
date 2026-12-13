"""F7: reconstrucción del borde inferior alto de la tira, con pintura propia.
Run: python estudio_borde_correa.py original.png CUENCO_MONTAJE_SEPIA.ora PIE_F1_APOYO_CAPA.png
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
from scipy.ndimage import map_coordinates
A=np.asarray(base)
l,t,rgt,b=973,260,1060,325
y,x=np.mgrid[t:b,l:rgt]
xs=[973,980,990,1000,1010,1020,1030,1040,1050,1059]
def line(values):
    return PchipInterpolator(xs,values)(x)
upper=line([296,292,287,282,279,276,275,275,279,286])
lower=line([320,314,307,303,300,300,301,305,314,322])
def make(low,high):
    du=line(high);dd=line(low)
    u=upper-du;v=lower+dd
    p=np.clip((y-u)/(v-u),0,1)
    sy=upper+.55+p*(lower-upper-1.10)
    window=np.clip((x-l)/8,0,1)*np.clip((rgt-x)/9,0,1)
    w=window*np.clip((y-u+.1)/1.7,0,1)*np.clip((v-y+.1)/1.7,0,1)
    # Skip any exterior pixels above the opaque foot and out of the study.
    w*=np.clip((A[t:b,l:rgt,0]-135)/48.,0,1)*(np.abs(du)+np.abs(dd)>.05)
    paint=np.stack([map_coordinates(A[...,c].astype(float),(sy,x),order=1) for c in range(3)],axis=-1)
    B=A.copy()
    B[t:b,l:rgt]=np.uint8(np.clip(np.rint(A[t:b,l:rgt]*(1-w[...,None])+paint*w[...,None]),0,255))
    changed=np.any(A!=B,axis=-1)
    assert changed.any() and not np.any(changed[t:b,l:rgt] & (w==0)) and changed.sum()==changed[t:b,l:rgt].sum()
    print(int(changed.sum()))
    return Image.fromarray(B)
from scipy.ndimage import gaussian_filter
control=make([0,1,3,5,6,6,5,4,2,0],[0,0,1,3,5,6,6,5,2,0])
reference_width=np.asarray(control).astype(float)
xk=[980,988,998,1008,1018,1028,1038,1047,1057]
boundary=PchipInterpolator(xk,[315,313,310,305.8,305.2,307,311,316.5,322.5])(np.clip(X,980,1057))
d=Y-boundary
def ramp(t):
    t=np.clip(t,0,1); return t*t*(3-2*t)
gate=ramp((X-981)/8)*ramp((1056-X)/11)*ramp((d+6)/3)
gate*= (X>=980)&(X<1057)&(Y>=296)&(Y<329)
# Take two face samples from own painted leather; no background or original.
u=np.minimum(boundary-5.8,lower[0,np.clip(X-l,0,rgt-l-1)]-2)
leather=np.stack([map_coordinates(reference_width[...,c],(u,X),order=1) for c in range(3)],axis=-1)
leather=gaussian_filter(leather,(0,.85,0))
def paint(radius,turn,short_shadow):
    edge_d=d-turn*ramp((X-994)/7)*ramp((1044-X)/7)
    a=gate*ramp((radius-edge_d)/(2*radius))
    # Limit soft shadow to existing clear skin; never paint on toes.
    behind=gate*ramp((edge_d+.7)/1.9)*np.exp(-.5*((edge_d-1.0)/1.45)**2)*(reference_width[...,0]>185)
    pigment=leather-3*ramp((edge_d+2)/2)[...,None]
    values=reference_width*(1-a[...,None])+pigment*a[...,None]
    values-=short_shadow*behind[...,None]*np.array([1.,.98,.91])
    B=np.uint8(np.clip(np.rint(values),0,255))
    changed=np.any(B!=reference_width,axis=-1)
    assert changed.any() and not np.any(changed & (gate==0))
    print(int(changed.sum()))
    return Image.fromarray(B)
c27=paint(.9,0,0)
c28=paint(2.2,-1.2,0)
c29=paint(1.7,-.45,22)
out=[("ORIGINAL",aligned),("CONTROL · PRUEBA 26",control),("27 · CURVA NÍTIDA",c27),("28 · CURVA SUAVE",c28),("29 · TRANSICIÓN CORTA",c29)]
q=Image.new("RGB",(1370,688),"#f4ede3")
d=ImageDraw.Draw(q)
font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',14)
def detail(im): return im.crop((974,277,1071,337)).resize((258,216),Image.Resampling.LANCZOS)
for i,(name,im) in enumerate(out):
    x=8+i*273
    d.text((x,8),name,fill='#38291f',font=font)
    q.paste(detail(im),(x,29))
    if i:
        d.text((x,251),"ORIGINAL ENCIMA · 50 %",fill='#38291f',font=font)
        q.paste(Image.blend(detail(im),detail(aligned),.5),(x,272))
    d.text((x,494),"PIE · ESCALA DEL DOCUMENTO",fill='#38291f',font=font)
    q.paste(im.crop((872,283,1130,395)),(x,515))
    whole=r.copy() if i==0 else im.copy()
    whole.thumbnail((258,56),Image.Resampling.LANCZOS)
    q.paste(whole,(x+(258-whole.width)//2,630))
q.save("PIE_CORREA_BORDE_COTEJO_INTERNO.jpg",quality=89,optimize=True)
