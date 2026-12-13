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
# Visible axes only, traced by observation. Where a piece is hidden,
# the map stops rather than proposing a new connector.
arcs=[
 [ [(966,292),(984,288),(1019,286),(1047,271),(1070,284),(1093,315),(1096,348),(1092,375)],
   [(953,322),(980,303),(1014,288),(1044,286),(1063,306),(1075,339),(1070,365),(1067,390)] ],
 [ [(1083,283),(1109,287),(1134,294),(1159,307),(1186,321),(1202,335)],
   [(1069,295),(1090,292),(1121,299),(1150,310),(1175,327),(1189,347)] ],
 [ [(1111,181),(1135,193),(1170,206),(1211,220),(1248,224),(1274,208)],
   [(1134,182),(1163,194),(1193,204),(1223,211),(1255,218),(1276,204)] ],
 [ [(1266,229),(1279,250),(1286,273),(1290,296),(1286,320)],
   [(1268,228),(1275,248),(1280,270),(1287,292),(1287,318)] ],
]
labels=('A · delantera','B · empeine','C · tobillo','D · lateral del talón')
colors=('#8f3120','#204b86','#3a5e2e','#793d87')
box=(870,144,1310,434)
q=Image.new('RGB',(960,678),'#f4ede3')
d=ImageDraw.Draw(q)
font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',16)
sz=(440,290)
for j,(name,im) in enumerate((('Original · registro aproximado',aligned),('Estudio 247 · máster intacto',base))):
    x=20+j*480
    d.text((x,9),name,fill='#38291f',font=font)
    for y in [35,339]:
        q.paste(im.crop(box),(x,y))
    if j==0:
        back=[(919,331),(924,317),(934,305),(947,297),(956,294),(966,292)]
        xy=[(x+u-box[0],339+v-box[1]) for u,v in back]
        d.line(xy,fill='#cf5937',width=3,joint='curve')
        d.text((xy[0][0]-10,xy[0][1]+10),'A2',fill='#cf5937',stroke_width=2,stroke_fill='white',font=font)
    else:
        d.text((x+44,339+194),'A2 sin resolver',fill='#8f3120',stroke_width=2,stroke_fill='white',font=font)
    for k,color in enumerate(colors):
        pos=[(x+u-box[0],339+v-box[1]) for u,v in arcs[k][j]]
        d.line(pos,fill=color,width=3,joint='curve')
        for px,py in (pos[0],pos[-1]):
            d.ellipse((px-3,py-3,px+3,py+3),outline='white',fill=color)
        px,py=pos[len(pos)//2]
        d.text((px+5,py-18),chr(65+k),fill=color,stroke_width=2,stroke_fill='white',font=font)
for i,label in enumerate(labels):
    d.text((20+230*i,644),label,fill=colors[i],font=font)
q.save('MAPA_PIEZAS_SANDALIA.jpg',quality=90,optimize=True)
