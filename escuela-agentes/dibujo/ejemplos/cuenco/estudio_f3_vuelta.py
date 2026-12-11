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
# The dark plane bends under the tip and is one continuous turn, not an
# extra contour line. Keep the adjacent toes, sole and nail plate fixed.
ys=np.array([348,357,367,377,382,389])
right_edge=PchipInterpolator(ys,[988,982.3,977.1,973.8,973.7,977.5])(np.clip(Y,348,389))
xs=np.array([932,940,948,957,966,974])
toe_arc=PchipInterpolator(xs,[372,381,385,385,383,379])(np.clip(X,932,974))
side=right_edge-X
cap=toe_arc-Y
sdf=np.minimum(side,cap)-.75*np.exp(-np.abs(side-cap)/4)
plate=((X-951)/10.7)**2+((Y-368)/7.8)**2
zone=(smooth((X-933)/9)*smooth((Y-350)/7)*smooth((side-.5)/2.0)
    *smooth((cap-.5)/2.6)*smooth((plate-1.0)/.85))
def wrap(name,width,start,dark,high):
    v=np.exp(-.5*((sdf-start)/width)**2)
    soft=g(960,377,12,11,-.18)
    crest=g(953,358,10,8,.56)
    delta=zone*(-dark*v*(.75+.25*soft)+high*crest)
    # Tooth retention as small variation, not a fully granular new tone.
    delta*=1+.06*tooth
    b=np.uint8(np.clip(np.round(A+delta[...,None]*[1,.98,.92]),0,255))
    assert np.array_equal(b[zone==0],A[zone==0])
    print(name,int(np.any(b!=A,axis=-1).sum()))
    return name, Image.fromarray(b)
tests=[wrap('156 · borde vuelto, estrecho',3,4,13.2,0),
       wrap('157 · giro sostenido',5.7,4.7,18.3,0),
       wrap('158 · giro y plano dorsal',4.7,5.1,15.0,5.5)]
out=[('ORIGINAL',aligned),('CONTROL · ESTUDIO 143',base),*tests]
q=Image.new('RGB',(1260,590),'#f4ede3')
d=ImageDraw.Draw(q)
font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',14)
def detail(im): return im.crop((930,333,983,387)).resize((229,233),Image.Resampling.LANCZOS)
for i,(name,im) in enumerate(out):
    x=4+i*252
    d.text((x+3,3),name,fill='#38291f',font=font)
    q.paste(detail(im),(x,24))
    if i:
        d.text((x+3,264),'Original encima · 50 %',fill='#38291f',font=font)
        q.paste(Image.blend(detail(im),detail(aligned),.5).resize((169,172),Image.Resampling.LANCZOS),(x+31,284))
    q.paste(im.crop((870,329,1108,411)),(x,461))
    whole=(r if i==0 else im).copy()
    whole.thumbnail((245,40),Image.Resampling.LANCZOS)
    q.paste(whole,(x+(238-whole.width)//2,547))
q.save('PIE_F3_VUELTA_COTEJO_INTERNO.jpg',quality=91,optimize=True)
