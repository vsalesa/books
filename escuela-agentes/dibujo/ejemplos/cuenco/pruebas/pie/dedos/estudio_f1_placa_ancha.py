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
# The observed edge bows from the left turn to the fingertip. The key
# construction is two surfaces, not a closed oval or a white flare.
kr=gaussian_filter(A.astype(float) @ np.array([.2126,.7152,.0722]),3.4)
def poly(pts,sigma):
    p=Image.new('L',base.size)
    ImageDraw.Draw(p).polygon(pts,fill=255)
    return gaussian_filter(np.asarray(p,dtype=float)/255,sigma)
limit=poly([(902,338),(911,334),(923,331),(933,332),(932,339),(926,346),(920,351),(907,347),(899,344)],1.0)
gate=(limit>.005)*smooth((Y-330)/3)*smooth((352-Y)/3)
def paint(name,kind):
    if kind==0:
        body=poly([(903,340),(909,336),(924,333),(929,335),(931,338),(925,345),(919,349),(910,345)],.87)
        target=kr+2.7*g(917,338.7,8,2.4,-.17)
        delta=(target-(A.astype(float) @ np.array([.2126,.7152,.0722])))*body*.73
    else:
        body=poly([(903,339),(908,336),(919,334),(926,333),(931,335),(930,338),(925,344),(918,348),(912,345),(906,344)],.72)
        sn=PchipInterpolator([901,906,911,917,923,930],[341.1,341.7,343.6,346.7,347.4,341.4])(np.clip(X,901,930))
        v0=Y-sn
        envelope=smooth((X-902.4)/2.4)*smooth((928-X)/4)
        delta=(kr-(A.astype(float) @ np.array([.2126,.7152,.0722])))*body*.62
        delta+=3.8*body*g(917,340,9,3.8,-.25)
        delta-=8.8*np.exp(-.5*((v0-1.1)/1.44)**2)*envelope
        delta+=7.0*np.exp(-.5*((v0+.63)/.72)**2)*envelope
        if kind==2:
            delta+=5*g(925,336,4.2,2.4,.15)*body
            delta-=5.9*g(922,347,5.1,2.75,-.10)*envelope
    b=np.uint8(np.clip(np.round(A+(gate*delta)[...,None]*[1,.98,.92]),0,255))
    assert np.array_equal(b[gate==0],A[gate==0])
    print(name,int(np.any(b!=A,axis=-1).sum()))
    return (name,Image.fromarray(b))
variants=[paint('144 · quitar blanco plano',0),paint('145 · borde libre curvo',1),paint('146 · borde y giro externo',2)]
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
q.save("PIE_F1_PLACA_ANCHA_COTEJO_INTERNO.jpg",quality=89,optimize=True)
