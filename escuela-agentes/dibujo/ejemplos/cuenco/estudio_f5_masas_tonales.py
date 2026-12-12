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
# Three tonal masses within the small toe. Keep the existing outline, nail
# and crease marks. No samples from the reference enter the paint function.
nodes=[345,355,365,375,383,390,394]
left=PchipInterpolator(nodes,[1031,1024,1020,1013,1009,1012,1018])(np.clip(Y,*nodes[::len(nodes)-1]))
right=PchipInterpolator(nodes,[1057,1054.5,1050.5,1046,1044,1036,1027])(np.clip(Y,*nodes[::len(nodes)-1]))
under=PchipInterpolator([1006,1012,1020,1028,1035,1041,1047,1053],
                        [387,390.5,392,392.8,391,388,381,372])(np.clip(X,1006,1053))
nail=((X-1016.5)/7.6)**2+((Y-379.0)/6.7)**2
k=smooth((Y-345)/7)*smooth((X-left)/4)*smooth((right-X)/4)
k*=smooth((under-Y+.2)/2.0)*smooth((nail-.92)/.7)
r=(X-left)/np.maximum(right-left,1)
a=A.astype(float)
def masses(name,light,shade,terminal,where,turn=0):
    lm=light*np.exp(-.5*((r-where)/.24)**2)*smooth((382-Y)/9)
    sm=shade*smooth((r-(where+.10))/.43)*smooth((Y-347)/17)
    pm=terminal*smooth((Y-373)/17)*(.48+.52*smooth((r-.48)/.25))
    d=k*(lm-sm-pm)
    if turn:
        # Extend the same shadow onto the flank edge rather than drawing a line.
        rim=smooth((X-1024)/6)*smooth((1048-X)/4)*smooth((under-Y+.3)/.55)
        rim*=np.exp(-.5*((under-Y-.9)/2.8)**2)
        d-=turn*rim
    b=np.uint8(np.clip(np.round(a+d[...,None]*np.array([.95,1,1.04])),0,255))
    assert np.array_equal(A[(k==0)&(d==0)],b[(k==0)&(d==0)])
    count=int(np.any(b!=A,axis=-1).sum())
    assert count>150
    print(name,count)
    return name,Image.fromarray(b)
tests=[masses('243 · giro suave',8,18,8,.35),
       masses('244 · giro largo',9,27,13,.37),
       masses('245 · sombra exterior',7,34,11,.42),
       masses('246 · más media tinta',2,27,18,.34),
       masses('247 · giro que llega al borde',7,21,9,.35,12)]
out=[('ORIGINAL',aligned),('CONTROL · ESTUDIO 208',base),*tests]
q=Image.new('RGB',(252*len(out),652),'#f4ede3')
d=ImageDraw.Draw(q)
font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',14)
def detail(im): return im.crop((985,343,1055,403)).resize((216,185),Image.Resampling.LANCZOS)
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
q.save('PIE_F5_MASAS_TONALES_COTEJO_INTERNO.jpg',quality=90,optimize=True)

arr=np.asarray(tests[-1][1])
changed=np.any(arr!=A,axis=-1)
dy,dx=np.where(changed)
bounds=(int(dx.min()),int(dy.min()),int(dx.max()+1),int(dy.max()+1))
x0,y0,x1,y1=bounds
rgba=np.dstack([arr,255*changed]).astype(np.uint8)
Image.fromarray(rgba).crop(bounds).save('PIE_F5_VUELTA_TONAL_CAPA.png')
p=Image.open('PIE_F5_VUELTA_TONAL_CAPA.png')
rebuilt=base.copy()
rebuilt.paste(p,(x0,y0),p)
assert np.array_equal(np.asarray(rebuilt),arr)
print('layer origin',x0,y0,'bounds',bounds)
