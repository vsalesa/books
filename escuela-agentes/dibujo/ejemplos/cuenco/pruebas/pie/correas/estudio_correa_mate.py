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
p=Image.open('PIE_CORREA_CONTINUIDAD_CAPA.png').convert('RGBA')
base.paste(p,(1041,356),p)
A=np.asarray(base)
# Set the leather axis from the study itself. These press marks follow
# the curve and end before the wedge at the support; no generic bright rim.
ys=[312,322,333,345,355,365,376,387]
left=PchipInterpolator(ys,[1047,1054,1059,1057,1051,1045,1042,1042])(np.clip(Y,312,387))
right=PchipInterpolator(ys,[1074,1081,1085,1084,1078,1070,1064,1057])(np.clip(Y,312,387))
s=(X-left)/np.maximum(1,right-left)
gate=smooth((Y-312)/8)*smooth((387-Y)/9)*smooth((s-.07)/.19)*smooth((.93-s)/.18)
rgb=A.astype(float)
rng2=np.random.default_rng(625319)
speck=gaussian_filter(rng2.normal(size=Y.shape),(.56,.44))
speck/=speck.std()
def traces(name,spacing,depth,scale,grain):
    d=np.zeros_like(Y,dtype=float)
    for start,length,at,bow,gain in spacing:
        yy=(Y-start)/length
        x=s-(at+bow*yy*yy-.08*yy)
        profile=np.exp(-.5*yy**2)*(1-.24*np.cos((Y-start)*.68))
        dark=np.exp(-.5*(x/scale)**2)
        bright=np.exp(-.5*((x+.065)/(scale*1.25))**2)
        d+=gain*profile*(-depth*dark+.34*depth*bright)
    d=gate*(d+grain*np.clip(speck,-1.7,1.7)*smooth((s-.11)/.71))
    b=np.uint8(np.clip(np.round(rgb+d[...,None]*[1,.98,.92]),0,255))
    assert np.array_equal(b[gate==0],A[gate==0])
    print(name,int(np.any(b!=A,axis=-1).sum()))
    return name,Image.fromarray(b)
strokes=[(327,5,.31,.06,.75),(339,9,.5,-.05,1),(356,7,.35,.08,.8),(366,8,.64,-.07,1.15),(374,3,.43,.09,.65)]
tests=[traces('196 · marcas de presión',strokes,14,.044,0),traces('197 · surco interrumpido',strokes,20,.034,0),traces('198 · surco y poro',strokes,15,.041,3.8)]
# Material study: short deformed islands of patina instead of separate
# drawn grooves. Compress their transverse size as they turn to the side.
raw=rng2.normal(size=Y.shape)
from scipy.ndimage import map_coordinates
at=np.clip(1044+s*23+1.3*np.sin(Y*.23),0,X.shape[1]-1)
def field(a,b):
    f=gaussian_filter(raw,(a,b))
    return map_coordinates(f/f.std(),[Y,at],order=1,mode='nearest')
fine=field(.64,.51); med=field(1.7,.74); body=field(4.5,2.1)
islands=np.clip(.54*med+.46*body-.05,0,1.9)
d=gate*(4.4*np.clip(fine,-1.7,1.7)-10*islands+6.6*np.clip(-body-.18,0,1.5))
b=np.uint8(np.clip(np.round(rgb+d[...,None]*[1,.98,.92]),0,255))
assert np.array_equal(b[gate==0],A[gate==0])
print('199',int(np.any(b!=A,axis=-1).sum()))
tests.append(('199 · pátina corta',Image.fromarray(b)))

out=[('ORIGINAL',aligned),('CONTROL · ESTUDIO 171',base),*tests]
q=Image.new('RGB',(1512,445),'#f4ede3')
d=ImageDraw.Draw(q)
font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',14)
def detail(im): return im.crop((1029,310,1106,395)).resize((190,180),Image.Resampling.LANCZOS)
for i,(name,im) in enumerate(out):
    x=4+i*252
    d.text((x+3,3),name,fill='#38291f',font=font)
    q.paste(detail(im),(x,18))
    if i:
        d.text((x+3,202),'Original encima · 50 %',fill='#38291f',font=font)
        q.paste(Image.blend(detail(im),detail(aligned),.5).resize((190,100),Image.Resampling.LANCZOS),(x+18,221))
    q.paste(im.crop((870,326,1108,408)),(x,323))
    whole=(r if i==0 else im).copy()
    whole.thumbnail((245,32),Image.Resampling.LANCZOS)
    q.paste(whole,(x+(238-whole.width)//2,409))
q.save('PIE_CORREA_MATE_COTEJO_INTERNO.jpg',quality=90,optimize=True)
