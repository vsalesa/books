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
# Follow the stitch line of the study, not the reference pixels.
xs=[894,910,925,943,965,984,1000,1015,1035,1050,1070,1090,1115,1130]
ys=[390,398,405,409,411,411,409,407,402,397,392,385,379,375]
ridge=PchipInterpolator(xs,ys)(np.clip(X,xs[0],xs[-1]))
v=Y-ridge
a=smooth((X-894)/10)*smooth((1130-X)/12)*smooth((4.7-abs(v))/2.2)
rgb=A.astype(float)
light=rgb.mean(axis=2)
# Suppress only small positive peaks compared with the neighborhood on the
# curved seam. Broad tonal structure and silhouette remain unchanged.
from scipy.ndimage import map_coordinates
samples=np.stack([map_coordinates(light,[Y+np.roll(ridge,-step,axis=1)-ridge,X+step],order=1,mode='nearest')
                  for step in (-6,-4,-2,0,2,4,6)])
res=np.maximum(0,light-np.quantile(samples,.32,axis=0))
def stitch(name,m,align,break_amp):
    turning=smooth((X-963)/109)
    zones=(.36+.64*turning if align else .45+.47*np.exp(-.5*((X-999)/49)**2))
    irregular=.76+.24*np.cos((X-932)/8.1)+.10*np.sin((X-980)/3.7)
    delta=-a*m*np.clip(res,0,47)*np.clip(zones*(1-break_amp+break_amp*irregular),0,1)
    b=np.uint8(np.clip(np.round(rgb+delta[...,None]*[1,.98,.92]),0,255))
    assert np.array_equal(b[a==0],A[a==0])
    print(name,int(np.any(b!=A,axis=-1).sum()))
    return name,Image.fromarray(b)
tests=[stitch('189 · pérdida al giro',1.18,True,0),stitch('190 · tramos desiguales',1.40,True,1),stitch('191 · centro gastado',1.20,False,1)]
# Remove the regular highlight in one segment before redrawing its accents.
# Nine intentionally non-identical traces represent thread folds, not shine.
local=smooth((X-913)/12)*smooth((1107-X)/14)
lower=map_coordinates(rgb.mean(axis=-1),[ridge+4.3,X],order=1,mode='nearest')
upper=map_coordinates(rgb.mean(axis=-1),[ridge-4.3,X],order=1,mode='nearest')
low=np.clip(.64*lower+.36*upper,0,255)
depress=local*smooth((3.7-abs(v))/2.0)*np.maximum(0,light-low)*.82
strokes=np.zeros_like(light)
for x,t,sx,sy,lean,amp in [(926,-.2,1.3,1.1,.38,26),(944,.2,1.0,1.7,-.31,17),
    (964,.4,1.8,1.2,.35,22),(978,.2,1.3,1.1,-.28,27),(1001,-.7,1.9,1.7,.45,30),
    (1025,.5,1.6,1.4,-.23,18),(1051,.1,1.3,1.3,-.33,26),(1072,.1,1.1,1.8,.34,21),
    (1090,-.8,1.4,1.05,.14,18)]:
    dx=X-x; dv=v-t
    k=np.exp(-.5*((dx-lean*dv)/sx)**2-.5*(dv/sy)**2)
    strokes+=amp*k
mask=local*smooth((4.8-abs(v))/1.0)
d=mask*np.clip(strokes,0,31)-depress
paint=np.uint8(np.clip(np.round(rgb+d[...,None]*[1,.98,.92]),0,255))
assert np.array_equal(paint[mask==0],A[mask==0])
print('192',int(np.any(paint!=A,axis=-1).sum()))
tests.append(('192 · hilo irregular',Image.fromarray(paint)))

out=[('ORIGINAL',aligned),('CONTROL · ESTUDIO 171',base),*tests]
q=Image.new('RGB',(1512,445),'#f4ede3')
d=ImageDraw.Draw(q)
font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',14)
def detail(im): return im.crop((890,370,1125,425)).resize((238,112),Image.Resampling.LANCZOS)
for i,(name,im) in enumerate(out):
    x=4+i*252
    d.text((x+3,3),name,fill='#38291f',font=font)
    q.paste(detail(im),(x,18))
    if i:
        d.text((x+3,202),'Original encima · 50 %',fill='#38291f',font=font)
        q.paste(Image.blend(detail(im),detail(aligned),.5).resize((190,100),Image.Resampling.LANCZOS),(x+18,221))
    q.paste(im.crop((870,351,1108,433)),(x,323))
    whole=(r if i==0 else im).copy()
    whole.thumbnail((245,32),Image.Resampling.LANCZOS)
    q.paste(whole,(x+(238-whole.width)//2,409))
q.save('PIE_SUELA_COSTURA_GIRO_COTEJO_INTERNO.jpg',quality=90,optimize=True)
