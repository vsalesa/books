"""Grafito en la media tinta de los dorsos, sobre la capa 106.
Uso: python estudio_reservas_dorsales.py original.png CUENCO_MONTAJE_SEPIA.ora PIE_F1_APOYO_CAPA.png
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
with ZipFile(ora) as z:
    alpha=np.asarray(Image.open(BytesIO(z.read('data/layer0.png'))).convert("RGBA"))[...,3]/255
assert alpha.shape==A.shape[:2]
lim=smooth((X-939)/8)*smooth((1004-X)/7)*smooth((Y-324)/9)*smooth((376-Y)/7)
p3=((X-951)/10)**2+((Y-370)/9.6)**2
p4=((X-981.4)/9.3)**2+((Y-377.8)/10.2)**2
mask=lim*smooth((alpha-.92)/.07)*smooth((p3-1)/.4)*smooth((p4-1)/.4)
def longturn(cx,leans,mid_y,spread):
    dy=Y-mid_y
    return np.exp(-.5*((X-cx-leans*dy)/spread)**2-.5*(dy/23)**2)
l3=longturn(961,-.37,351,7.8)
l4=longturn(987,-.35,353,7.4)
s3=longturn(974,-.37,353,6.8)
s4=longturn(1000,-.35,354,7.2)
p=Image.open("PIE_PLANOS_DORSALES_CAPA.png").convert("RGBA")
base.paste(p,(939,324),p)
A=np.asarray(base)
# Shift graphite toward the middle values, not the clear ridges or deep seams.
band=np.clip(.68*longturn(967,-.37,352,6.1)+.72*longturn(994,-.35,355,5.6),0,1)
bright=np.clip(.75*l3+.86*l4,0,1)
gate=mask*band*(1-.83*bright)
holes=smooth((.62*tooth+.38*small-.05)/1.44)
clusters=np.clip(.68+.33*group,.24,1.15)
def dry(density, gap, mix, pressure_scale):
    deposit=(1-gap*holes)
    detail=mix*np.clip((coarse-.05)/1.22,0,1)+(1-mix)*np.clip((lead+.07)/1.38,0,1)
    stroke=gate*density*pressure_scale*deposit*(.44+.56*detail)
    # Any lighter flecks are untouched control pixels, not white paint.
    assert np.min(stroke)>=0
    return -stroke
variants=[
 paint("108 · GRANO FINO",dry(28,.82,.22,1)),
 paint("109 · DOS ESCALAS",dry(32,.97,.55,clusters)),
 paint("110 · PAPEL MÁS ABIERTO",dry(32,.99,.67,clusters*(.74+.26*np.clip(pressure,0,1)))),
]
out=[("ORIGINAL",aligned),("CONTROL · CAPA 106",base),*variants]
q=Image.new("RGB",(1220,659),"#f4ede3"); d=ImageDraw.Draw(q)
font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',14)
def detail(im):return im.crop((931,321,1013,398)).resize((195,200),Image.Resampling.LANCZOS)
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
q.save("PIE_RESERVAS_DORSALES_COTEJO_INTERNO.jpg",quality=89,optimize=True)
