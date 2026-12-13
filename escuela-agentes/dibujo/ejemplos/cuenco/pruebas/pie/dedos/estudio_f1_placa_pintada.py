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
from scipy.interpolate import CubicSpline
from scipy.ndimage import distance_transform_edt
# Hand-placed plate from the 230 guides; native study pixels are the background.
pts=np.array([[905.4,341.1],[910.0,338.0],[918.2,334.4],[923.8,334.8],
              [926.2,338.1],[925.2,342.2],[921.3,346.7],[915.9,344.3],[910.5,342.2]])
closed=np.vstack([pts,pts[0]])
spl=CubicSpline(np.arange(len(closed)),closed,bc_type='periodic')
edge=spl(np.linspace(0,len(pts),240))
lo=(897,326); hi=(933,354)
yy,xx=np.mgrid[lo[1]:hi[1],lo[0]:hi[0]]
rgb=A[lo[1]:hi[1],lo[0]:hi[0]].astype(float)
m=Image.new('L',((hi[0]-lo[0])*6,(hi[1]-lo[1])*6))
ImageDraw.Draw(m).polygon([tuple((p-lo)*6) for p in edge],fill=255)
ins=np.asarray(m,np.float32)/255
dhi=(distance_transform_edt(ins)-distance_transform_edt(1-ins))/6
delta=np.array(Image.fromarray(dhi.astype('float32')).resize((hi[0]-lo[0],hi[1]-lo[1]),Image.Resampling.BILINEAR))
rr=np.random.default_rng(5353)
n=rr.normal(size=delta.shape)
tooth=gaussian_filter(n,(.43,.57));tooth/=tooth.std()
def plate(name,weight,shade,chip):
    face=smooth((delta+.05)/1.9)
    # Lose the proximal border into the light, then return to a darker lateral wall.
    loss=1-.45*np.exp(-.5*((xx-914)/5.5)**2-.5*((yy-336.4)/2.8)**2)
    h=np.exp(-.5*((xx-918.5)/4.3)**2-.5*((yy-339.7)/2.9)**2)
    slide=np.clip((xx-917.3)/8.5,0,1)
    target=shade+11*h-11*slide+1.6*tooth
    color=np.stack([target+5,target+2,target-3],axis=-1)
    near=np.exp(-.5*((delta+.6)/.78)**2)*smooth((yy-339)/3.2)*smooth((927-xx)/3.1)
    broad=np.exp(-.5*((xx-918)/9.6)**2-.5*((yy-340)/4.9)**2)*smooth((-delta+.2)/2.5)
    gate=smooth((xx-902)/2)*smooth((928-xx)/2)*smooth((yy-332)/2)*smooth((350-yy)/2)
    out=rgb+(color-rgb)*(gate*face*loss*weight)[...,None]
    out-=((near*chip+broad*4)*gate)[...,None]*np.array([1,.98,.92])
    b=A.copy()
    b[lo[1]:hi[1],lo[0]:hi[0]]=np.uint8(np.clip(np.round(out),0,255))
    count=int(np.any(b!=A,axis=-1).sum())
    assert count>50
    assert np.array_equal(b[lo[1]:hi[1],lo[0]:hi[0]][gate==0],rgb[gate==0])
    print(name,count)
    return name,Image.fromarray(b)
tests=[plate('231 · placa suave',.65,205,15),
       plate('232 · giro marcado',.83,205,27),
       plate('233 · placa más mate',.79,192,22),
       plate('234 · transición corta',.91,199,34)]
out=[('ORIGINAL',aligned),('CONTROL · ESTUDIO 208',base),*tests]
q=Image.new('RGB',(252*len(out),652),'#f4ede3')
d=ImageDraw.Draw(q)
font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',14)
def detail(im): return im.crop((885,325,937,374)).resize((200,188),Image.Resampling.LANCZOS)
for i,(name,im) in enumerate(out):
    x=4+i*252
    d.text((x+3,3),name,fill='#38291f',font=font)
    q.paste(detail(im),(x+8,24))
    if i:
        d.text((x+3,223),'Original encima · 50 %',fill='#38291f',font=font)
        q.paste(Image.blend(detail(im),detail(aligned),.5).resize((113,107),Image.Resampling.LANCZOS),(x+62,250))
    foot=im.crop((870,274,1130,419)); foot.thumbnail((238,133),Image.Resampling.LANCZOS)
    q.paste(foot,(x,375))
    whole=im.copy()
    whole.thumbnail((245,120),Image.Resampling.LANCZOS)
    q.paste(whole,(x+(238-whole.width)//2,519))
q.save('PIE_F1_PLACA_PINTADA_COTEJO_INTERNO.jpg',quality=90,optimize=True)

