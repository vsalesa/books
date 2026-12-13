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
p=Image.open('PIE_CORREA_TRASLADO_CAPA.png').convert('RGBA')
base.paste(p,(1024,304),p)
A=np.asarray(base)
p=Image.open('PIE_F5_VUELTA_TONAL_CAPA.png').convert('RGBA')
base.paste(p,(1011,347),p)
A=np.asarray(base)
# Two visible points anchor the local comparison: top of the arch, first toe.
# This is a similarity transform, not a reconstruction of another perspective.
source_a,source_b=complex(1008,286),complex(913,345)
target_a,target_b=complex(1013,284),complex(921,346)
z=(source_b-source_a)/(target_b-target_a); t=source_a-z*target_a
r2=aligned.transform(base.size,Image.Transform.AFFINE,(z.real,-z.imag,t.real,z.imag,z.real,t.imag),resample=Image.Resampling.BICUBIC)
# Hand-observed outlines of two visible cues. The lower diagonal is indicated
# separately: this comparison cannot establish the concealed connection.
outer=[(917,332),(923,314),(936,301),(951,293),(971,289),(979,289),(957,297),(941,307),(926,321)]
instep=[(958,324),(966,318),(977,313),(988,307),(1001,297),(1010,291),(1018,287),(1011,295),(998,305),(987,314),(973,319),(963,324)]
def project(points):
    return [((complex(x,y)-t)/z).real+1j*((complex(x,y)-t)/z).imag for x,y in points]
box=(899,271,1045,355)
w,h=430,247
canvas=Image.new('RGB',(456*3,348),'#f4ede3')
d=ImageDraw.Draw(canvas)
normal=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',16)
strong=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',18)
crop=lambda i:i.crop(box).resize((w,h),Image.Resampling.LANCZOS)
def overlay(pos,regions):
    ol=Image.new('RGBA',canvas.size,(0,0,0,0));draw=ImageDraw.Draw(ol)
    for (region,color) in regions:
        xy=[(pos+(p.real-box[0])*w/(box[2]-box[0]),36+(p.imag-box[1])*h/(box[3]-box[1])) for p in project(region)]
        draw.polygon(xy,fill=color+(44,),outline=color+(255,),width=2)
    canvas.paste(ol,(0,0),ol)
d.text((12,8),'1 · Original: dos indicios distintos',fill='#33251c',font=strong)
d.text((468,8),'2 · Original sobre estudio · 50 %',fill='#33251c',font=strong)
d.text((924,8),'3 · Estudio: diagonal sin resolver',fill='#33251c',font=strong)
canvas.paste(crop(r2),(12,36))
canvas.paste(crop(Image.blend(base,r2,.5)),(468,36))
canvas.paste(crop(base),(924,36))
overlay(12,[(outer,(29,108,149)),(instep,(173,57,23))])
overlay(924,[(instep,(173,57,23))])
d.text((12,296),'Azul: vuelta exterior. Naranja: diagonal hacia el empeine.',fill='#38291f',font=normal)
d.text((12,322),'El borde diagonal no tiene continuidad en el estudio. El tramo oculto no se reconstruye a partir del calco.',fill='#38291f',font=normal)
canvas.save('PIE_A2_EMPEINE_SUPERPOSICION.jpg',quality=90,optimize=True)
