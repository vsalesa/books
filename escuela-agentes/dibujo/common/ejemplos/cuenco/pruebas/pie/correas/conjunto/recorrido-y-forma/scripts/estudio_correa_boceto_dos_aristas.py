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
# Independently registered view for an editable, unpainted guide.
astart,aend=complex(1008,286),complex(913,345)
bstart,bend=complex(1013,284),complex(921,346)
m=(aend-astart)/(bend-bstart); off=astart-m*bstart
r2=aligned.transform(base.size,Image.Transform.AFFINE,(m.real,-m.imag,off.real,m.imag,m.real,off.imag),resample=Image.Resampling.BICUBIC)
# Sketch exposed edges with independent start/end, no inventing concealed links.
xs=[922,930,940,952,966,982,1000,1016]
xi=[964,972,984,995,1007,1018,1026]
forms=[
 (303,'prolongación recta',[329,315,307,299,295,289,286,284],[330,322,315,308,302,296,292,289],
     [325,319,313,306,300,292,288],[325.5,321,316,310,305,296,288]),
 (304,'curva con hueco',[329,316,304,298,291,286,281,280],[329,323,314,307,299,294,290,285],
     [326,319,314,308,301,292,288],[326.4,322,317,311,305,297,289]),
 (305,'vuelta más baja',[332,321,312,302,294,289,284,281],[332,330,322,311,305,297,290,285],
     [329,323,319,311,305,296,290],[329.5,327,323,315,308,299,290]),
]
def edge(x,v):
    xx=np.linspace(x[0],x[-1],210)
    return list(zip(xx,PchipInterpolator(x,v)(xx)))
def curves(row):
    _,_,u,v,p1,p2=row
    return ((edge(xs,u),edge(xs,v)),(edge(xi,p1),edge(xi,p2)))
colors=('#246b8b','#a8411d')
box=(906,269,1038,350)
W,H=274,170
panel=Image.new('RGB',(310*5,660),'#f4ede3')
d=ImageDraw.Draw(panel)
f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',14)
def detail(im):return im.crop(box).resize((W,H),Image.Resampling.LANCZOS)
def pts(p,x,y):
    return [(x+W*(u-box[0])/(box[2]-box[0]),y+H*(v-box[1])/(box[3]-box[1])) for u,v in p]
def sketch(d,x,y,row,contour=True):
    for (a0,b0),col in zip(curves(row),colors):
        a,b=pts(a0,x,y),pts(b0,x,y)
        d.polygon(a+b[::-1],fill=col) if not contour else (d.line(a,fill=col,width=2),d.line(b,fill=col,width=2))
for i,(label,im) in enumerate([('Original · encaje local',r2),('Control · estudio 247',base)]+[(f'{row[0]} · {row[1]}',base) for row in forms]):
    x=i*310+12
    d.text((x,4),label,fill='#38291f',font=f)
    panel.paste(detail(im),(x,25))
    sample=detail(Image.blend(r2,base,.5))
    d.text((x,210),'50 % original sobre estudio',fill='#38291f',font=f)
    panel.paste(sample,(x,231))
    d.text((x,422),'Silueta aislada' if i>1 else 'Pie entero',fill='#38291f',font=f)
    if i>1:
        row=forms[i-2];sketch(d,x,25,row);sketch(d,x,231,row)
        d.rectangle((x,445,x+W,615),fill='#e8dfd3')
        sketch(d,x,445,row,False)
    else:
        area=im.crop((870,274,1130,419))
        panel.paste(area,(x,457))
panel.save('PIE_CORREA_BOCETO_DOS_ARISTAS_COTEJO.jpg',quality=86,optimize=True)
# Editable study geometry for the best *guide*. SVG not an image layer in the master.
f=lambda p:' '.join(f'{u:.2f},{v:.2f}' for u,v in p)
body=[]
for (t,b),c in zip(curves(forms[1]),colors):
    body.extend(f'<polyline points="{f(l)}" fill="none" stroke="{c}" stroke-width="1"/>' for l in [t,b])
Path('PIE_CORREA_A2_GUIA.svg').write_text('<svg xmlns="http://www.w3.org/2000/svg" viewBox="906 269 132 81" role="img"><title>Boceto 304 de dos aristas, no integrado</title>'+''.join(body)+'</svg>\n')
