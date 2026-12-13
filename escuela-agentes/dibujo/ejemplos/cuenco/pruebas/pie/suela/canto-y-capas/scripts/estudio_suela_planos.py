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
# Rebuild broad leather planes before adding small surface marks.  The reference
# is used only for the comparison and the independent profile measurements.
xs=[918,934,955,980,1001,1024,1048,1068]
ys=[399,403,407,409,409,405,399,393]
seam=PchipInterpolator(xs,ys)(np.clip(X,xs[0],xs[-1]))
v=Y-seam
width=PchipInterpolator([920,945,968,991,1025,1058],[14.5,17.4,16.3,18.3,15.2,15.0])(np.clip(X,920,1058))
rgb=A.astype(float)
gating=smooth((X-920)/17)*smooth((1061-X)/19)*smooth((v-2.6)/2.0)*smooth((width-v)/3)
from scipy.ndimage import map_coordinates
def along(profile):
    q=np.clip(Y*.0+seam+profile,0,Y.max())
    return np.stack([map_coordinates(rgb[:,:,k],(q,X),order=1) for k in range(3)],axis=-1)
upper,low=along(4.5),along(width-1.6)
# Use local baseline colors, then add a volumetric turn instead of a second line.
def build(name,strength,center,depth):
    u=np.clip((v-3)/(width-3),0,1)
    xf=PchipInterpolator([925,944,969,995,1024,1052],[0.2,-0.5,.85,-.85,.35,.15])(np.clip(X,925,1052))
    t=smooth((u-(center+.07*xf))/.57)
    bridge=upper*(1-t[...,None])+low*t[...,None]
    crown=depth*np.exp(-.5*((u-.23-.08*xf)/.21)**2)
    target=bridge+crown[...,None]*np.array([1,.98,.92])
    opacity=gating*strength
    b=np.uint8(np.clip(np.round(rgb+(target-rgb)*opacity[...,None]),0,255))
    assert np.array_equal(A[gating==0],b[gating==0])
    count=int(np.any(b!=A,axis=-1).sum())
    assert count>50
    print(name,count)
    return name,Image.fromarray(b)
tests=[build('218 · plano contenido',.56,.31,5),build('219 · canto compacto',.92,.26,7.5),build('220 · vuelta ancha',.97,.38,16)]
# A separate study removes the downwards extrusion of stitch colors by
# estimating shoulder values across a wider span, away from the stitch.
from scipy.ndimage import gaussian_filter1d
def soft_field(y):
    return gaussian_filter1d(along(y),10.5,axis=1)
hi,lo=soft_field(7.5),soft_field(width-2.0)
u=np.clip((v-3)/(width-3),0,1)
midline=.47+.12*np.sin((X-952)/24)
relief=np.exp(-.5*((u-midline)/.24)**2)
def matte(name,amount):
    t=smooth((u-.35)/.57)
    target=hi*(1-t[...,None])+lo*t[...,None]
    target+=relief[...,None]*np.array([1,.98,.92])*amount
    b=np.uint8(np.clip(np.round(rgb+(target-rgb)*(gating*.9)[...,None]),0,255))
    assert np.array_equal(A[gating==0],b[gating==0])
    count=int(np.any(b!=A,axis=-1).sum())
    assert count>50
    print(name,count)
    return name,Image.fromarray(b)
tests.extend([matte('221 · giro mate',11.5),matte('222 · giro con más luz',22.5)])
for x in [945,985,1035]:
    y=int(round(seam[0,x]))
    print('corte x=',x,'y hilo=',y,'control/ref/221 a +4,+8,+12,+16:')
    for im in [base,aligned,tests[3][1]]:
        vv=np.asarray(im).mean(axis=-1)
        print([int(round(vv[y+c,x-2:x+3].mean())) for c in [4,8,12,16]])

out=[('ORIGINAL',aligned),('CONTROL · ESTUDIO 208',base),*tests]
q=Image.new('RGB',(252*len(out),503),'#f4ede3')
d=ImageDraw.Draw(q)
font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',14)
def detail(im): return im.crop((923,389,1056,435)).resize((238,83),Image.Resampling.LANCZOS)
for i,(name,im) in enumerate(out):
    x=4+i*252
    d.text((x+3,3),name,fill='#38291f',font=font)
    q.paste(detail(im),(x+8,24))
    if i:
        d.text((x+3,122),'Original encima · 50 %',fill='#38291f',font=font)
        q.paste(Image.blend(detail(im),detail(aligned),.5).resize((190,66),Image.Resampling.LANCZOS),(x+31,145))
    foot=im.crop((870,274,1130,419)); foot.thumbnail((238,133),Image.Resampling.LANCZOS)
    q.paste(foot,(x,233))
    whole=im.copy()
    whole.thumbnail((245,120),Image.Resampling.LANCZOS)
    q.paste(whole,(x+(238-whole.width)//2,376))
q.save('PIE_SUELA_PLANOS_COTEJO_INTERNO.jpg',quality=90,optimize=True)

