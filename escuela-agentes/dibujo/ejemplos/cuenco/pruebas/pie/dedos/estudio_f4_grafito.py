"""F4: trece hipótesis de grafito, presión y papel; sin alterar la forma.
Uso: python estudio_f4_grafito.py original.png CUENCO_MONTAJE_SEPIA.ora PIE_F1_APOYO_CAPA.png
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
variants=[
    paint("86 · FINO UNIFORME",6*small),
    paint("87 · GRUESO UNIFORME",7*coarse),
    paint("88 · SÓLO PRESIÓN",deposition(tooth,pressure,19)*pressure),
    paint("89 · DOS ESCALAS",deposition(.6*tooth+.4*coarse,pressure,24)*pressure),
    paint("90 · CARGA AGRUPADA",deposition(.5*tooth+.5*coarse,pressure,29)*pressure*np.clip(.7+.30*group,.2,1.15)),
    paint("91 · PAPEL ABIERTO",deposition(.61*coarse+.39*tooth,pressure*.73,31)*(.17+.71*pressure)),
    paint("92 · GRANO Y VOLUMEN",deposition(.58*coarse+.42*tooth,pressure,32)*pressure+8*mid-10*g(991,382,7,5,.1)),
    paint("93 · CLARO SOBRIO",deposition(.45*coarse+.55*tooth,pressure,28)*pressure*(1-.57*reflected)+9*mid-8*g(992,381,9,4.4,.15)),
    paint("94 · GRAFITO ORIENTADO",deposition(.57*coarse+.26*tooth+.17*lead,pressure,33)*pressure*(1-.46*reflected)+7*mid-9*g(991,382,7,4.1,.19)),
    paint("95 · PRESIÓN MÁS SUELTA",deposition(.57*coarse+.43*tooth,.82*pressure,37)*pressure*np.clip(.73+.32*group,.35,1.1)*(1-.55*reflected)+8*mid-8*g(992,382,7,4.5,.12)),
]
# Broad groups of tooth, shaped by pressure, not Gaussian noise everywhere.
chips=(np.clip(.65*coarse+.34*tooth+.27*group-.24,0,1.52))
chips=gaussian_filter(chips,.32)
large=(gaussian_filter(chips,2.4)-chips)
broken=np.clip(.59+.34*group,0,1.15)
last=[
    paint("96 · DIENTE DEL PAPEL",large*65*pressure+7*mid-10*g(991,382,7,5,.16)),
    paint("97 · PRESIÓN Y RESERVAS",large*72*pressure*broken*(1-.64*reflected)+8*mid-11*g(991,382,7,4.7,.16)),
    paint("98 · GRAFITO MÁS OSCURO",large*76*pressure*(.74+.28*broken)*(1-.41*reflected)+6*mid-16*g(991,382,8,5.5,.11)),
]
out=[("ORIGINAL",aligned),("CONTROL",base),*variants,*last]
q=Image.new("RGB",(1224,1434),"#f4ede3"); d=ImageDraw.Draw(q)
font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',12)
def detail(im): return im.crop((962,348,1011,398)).resize((138,137),Image.Resampling.LANCZOS)
for i,(name,im) in enumerate(out):
    x=4+(i%6)*204;y=(i//6)*478
    d.text((x+3,y+3),name,fill='#38291f',font=font)
    q.paste(detail(im),(x+31,y+23))
    if i:
        d.text((x+9,y+167),"ORIGINAL ENCIMA · 50 %",fill='#38291f',font=font)
        q.paste(Image.blend(detail(im),detail(aligned),.5),(x+31,y+184))
    d.text((x+9,y+324),"PIE · ESCALA DEL DOCUMENTO",fill='#38291f',font=font)
    q.paste(im.crop((902,335,1104,435)),(x,y+338))
    whole=(r if i==0 else im).copy()
    whole.thumbnail((202,37),Image.Resampling.LANCZOS)
    q.paste(whole,(x+(202-whole.width)//2,y+439))
q.save("PIE_F4_GRAFITO_COTEJO_INTERNO.jpg",quality=89,optimize=True)
