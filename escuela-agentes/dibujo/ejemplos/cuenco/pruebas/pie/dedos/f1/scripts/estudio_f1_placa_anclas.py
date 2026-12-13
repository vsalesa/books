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
p=Image.open("PIE_PLANOS_DORSALES_CAPA.png").convert("RGBA")
base.paste(p,(939,324),p)
A=np.asarray(base)
p=Image.open("PIE_F4_PLACA_CAPA.png").convert("RGBA")
base.paste(p,(973,370),p)
A=np.asarray(base)
# Keep the selected dry graphite layer active as the control.
p=Image.open("PIE_GRAFITO_PAPEL_CAPA.png").convert("RGBA")
base.paste(p,(890,319),p)
A=np.asarray(base)
p=Image.open("PIE_MICRODETALLE_CAPA.png").convert("RGBA")
base.paste(p,(896,324),p)
A=np.asarray(base)
# Cotejo aprox.: el extremo izquierdo visible del borde está cerca de
# (904,341); el giro hacia el contacto con F2 está cerca de (918,347).
# La curvatura se construye dentro del estudio. No se calcan píxeles.
stations=np.array([902,906,911,917,923,928,931])
k_top=PchipInterpolator(stations,[339.5,337.4,336.6,334.8,334.1,334.7,336.7])(np.clip(X,902,931))
k_bottom=PchipInterpolator(stations,[340.9,342.5,344.1,347.1,345.0,341.3,338.0])(np.clip(X,902,931))
zone=smooth((X-901.2)/2.5)*smooth((932-X)/2.9)
gate=zone*smooth((Y-330)/2.6)*smooth((352-Y)/2.4)
lum=A.astype(float) @ np.array([.2126,.7152,.0722])
def test(name,centre,deep,face):
    top=k_top-centre*g(916,337,10,15,-.05)
    bottom=k_bottom
    sigma=1.48 if face==0 else .83
    hull=smooth((Y-top)/sigma)*smooth((bottom-Y)/sigma)*gate
    depth=np.clip((Y-top)/np.maximum(1,bottom-top),0,1)
    # Start with the study tone but replace its triangular white patch by
    # a taper between a wider central face and the left/right returns.
    underlying=gaussian_filter(lum,3.8)
    plate=underlying+5.0+9.0*g(913,339.8,8.4,3.9,.09)-7.1*depth*depth
    delta=(plate-lum)*.82*hull
    if face:
        edge=(Y-bottom)
        added=5.1*np.exp(-.5*((edge+.55)/.76)**2)-deep*np.exp(-.5*((edge-1.0)/1.07)**2)
        delta+=added*gate*smooth((X-903)/2.8)*smooth((927-X)/5)
    b=np.uint8(np.clip(np.round(A+delta[...,None]*[1,.98,.92]),0,255))
    assert np.array_equal(b[gate==0],A[gate==0])
    print(name,int(np.any(b!=A,axis=-1).sum()))
    return (name,Image.fromarray(b))
variants=[test('147 · ancho entre dos anclas',0,0,0),test('148 · plano y borde libre',0,5.7,1),test('149 · plano algo más ancho',1.8,7.3,1)]
out=[('ORIGINAL',aligned),('CONTROL · ESTUDIO 143',base),*variants]
q=Image.new("RGB",(1220,610),"#f4ede3"); d=ImageDraw.Draw(q)
font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',14)
def detail(im):return im.crop((884,315,945,365)).resize((234,186),Image.Resampling.LANCZOS)
for i,(name,im) in enumerate(out):
    x=4+i*244
    d.text((x+3,3),name,fill='#38291f',font=font)
    q.paste(detail(im),(x,24))
    if i:
        d.text((x+3,220),'Original encima · 50 %',fill='#38291f',font=font)
        q.paste(Image.blend(detail(im),detail(aligned),.5),(x,240))
    q.paste(im.crop((870,329,1108,411)),(x,440))
    whole=(r if i==0 else im).copy()
    whole.thumbnail((236,68),Image.Resampling.LANCZOS)
    q.paste(whole,(x+(238-whole.width)//2,538))
q.save("PIE_F1_PLACA_ANCLAS_COTEJO_INTERNO.jpg",quality=89,optimize=True)
