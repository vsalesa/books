"""F4: grafito por trazos cortos con presión variable y reservas.
Uso: python estudio_f4_trazos.py original.png CUENCO_MONTAJE_SEPIA.ora PIE_F1_APOYO_CAPA.png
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
p=Image.open("PIE_F3_UNA_CAPA.png").convert("RGBA")
base.paste(p,(941,361),p)
A=np.asarray(base)
p=Image.open("PIE_CORREA_LENGUETA_CAPA.png").convert("RGBA")
base.paste(p,(1043,355),p)
A=np.asarray(base)
from scipy.ndimage import gaussian_filter
def smooth(v):
    v=np.clip(v,0,1); return v*v*(3-2*v)
left=PchipInterpolator([348,358,368,378,390],[982,978,975,971,976])(np.clip(Y,348,390))
right=PchipInterpolator([348,358,368,378,390],[1008,1006,1002,999,999])(np.clip(Y,348,390))
outline=PchipInterpolator([972,977,982,988,994,999],[386,390,392,392,390,385])(np.clip(X,972,999))
nail=((X-981.4)/6.7)**2+((Y-377.8)/6.9)**2
mask=(smooth((X-left-1.6)/3.3)*smooth((right-X-1.4)/3.7)*
      smooth((Y-351)/5.5)*smooth((outline-1.1-Y)/3.3)*smooth((nail-1)/.65))
rng=np.random.default_rng(864023)
def field(sy,sx):
    n=gaussian_filter(rng.normal(size=A.shape[:2]),(sy,sx))
    return np.clip(n/(n.std()+1e-8),-2.7,2.7)
small=field(.46,.51)
tooth=field(.83,1.05)
group=field(2.6,3.8)
coarse=field(1.48,1.72)
lead=field(1.00,1.6)
# Local representation of load and bare paper. Higher pressure fills more
# grain; an interrupted light touch leaves gaps instead of adding white noise.
pressure=np.clip(.18+.64*g(990,380,7.7,8.0,-.17)+.25*g(978,371,5.7,11,.24),0,1)
mid=g(988,366,8.7,9.3,-.48)
reflected=g(990,360,7.6,7.2,-.37)
def deposition(f, load, scale=1):
    grains=np.power(np.clip(.26+.32*f+.53*load,0,1.35),1.25)
    mean=gaussian_filter(grains,3)
    return (mean-grains)*scale
def paint(name,d):
    B=np.uint8(np.clip(np.rint(A+(mask*d)[...,None]*[1,.98,.91]),0,255))
    changed=np.any(A!=B,axis=-1)
    assert changed.any() and not np.any(changed & ((mask==0)|(nail<=1)))
    print(name,int(changed.sum()))
    return (name,Image.fromarray(B))
def marks(seed,count,base_angle,cross,weight):
    random=np.random.default_rng(seed)
    cover=np.zeros_like(Y,dtype=float)
    for i in range(count):
        x=random.uniform(975,999);y=random.uniform(355,390)
        a=base_angle+random.normal(0,.23)+.018*(y-368)+.021*(x-987)
        if cross and i%3==0: a+=cross
        ln=random.uniform(1.0,4.1)
        w=random.uniform(.36,.8)
        i0=max(0,int(y)-7);i1=min(base.height,int(y)+8)
        j0=max(0,int(x)-7);j1=min(base.width,int(x)+8)
        loc=np.s_[i0:i1,j0:j1]
        xx=X[loc]-x;yy=Y[loc]-y
        t=np.cos(a)*xx+np.sin(a)*yy;v=np.cos(a)*yy-np.sin(a)*xx
        arc=v-.057*t*t
        p=.42+random.random()*.55
        stroke=np.exp(-.5*(arc/w)**2)*smooth(1-np.abs(t)/ln)*p
        stroke*=np.clip(.77+.21*tooth[loc],.22,1.14)*pressure[loc]*(1-.65*reflected[loc])
        cover[loc]+=stroke
    return -weight*(1-np.exp(-cover/1.35))
v0=marks(128,97,-.45,0,29)
v1=marks(128,128,-.45,1.35,29)
v2=marks(128,128,-.45,1.35,22)
variants=[
 paint("99 · TRAZO CURVO",v0+7*mid-4*g(990,382,7,5,.12)),
 paint("100 · DOS SENTIDOS",v1+7*mid-4*g(990,382,7,5,.12)),
 paint("101 · CRUCE Y PAPEL",v2+9*mid-6*g(990,382,7,5,.12)),
]
out=[("ORIGINAL",aligned),("CONTROL",base),*variants]
q=Image.new("RGB",(1220,659),"#f4ede3"); d=ImageDraw.Draw(q)
font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',14)
def detail(im):return im.crop((962,348,1011,398)).resize((195,200),Image.Resampling.LANCZOS)
for i,(name,im) in enumerate(out):
    x=4+i*244
    d.text((x+3,3),name,fill='#38291f',font=font)
    q.paste(detail(im),(x+18,24))
    if i:
        d.text((x+18,235),"ORIGINAL ENCIMA · 50 %",fill='#38291f',font=font)
        q.paste(Image.blend(detail(im),detail(aligned),.5),(x+18,258))
    d.text((x+7,474),"PIE · ESCALA DEL DOCUMENTO",fill='#38291f',font=font)
    q.paste(im.crop((870,329,1108,437)),(x,498))
    whole=(r if i==0 else im).copy()
    whole.thumbnail((236,44),Image.Resampling.LANCZOS)
    q.paste(whole,(x+(238-whole.width)//2,612))
q.save("PIE_F4_TRAZOS_COTEJO_INTERNO.jpg",quality=89,optimize=True)
