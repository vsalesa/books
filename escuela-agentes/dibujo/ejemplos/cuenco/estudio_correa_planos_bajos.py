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
# Manually observed strap axes at four levels, following *the study* geometry.
# In the reference several tonal planes meet here; do not sample its pixels.
ys=[342,354,367,379,391]
inner=PchipInterpolator(ys,[1055,1050,1042,1040,1044])(np.clip(Y,ys[0],ys[-1]))
outer=PchipInterpolator(ys,[1090,1086,1081,1074,1057])(np.clip(Y,ys[0],ys[-1]))
u=(X-inner)/np.maximum(outer-inner,1)
a=A.astype(float)
active=smooth((u-.04)/.16)*smooth((.96-u)/.15)*smooth((Y-345)/8)*smooth((392-Y)/3.2)
grain=.55*tooth+.4*group
def paint(num,label,loc,span,lift,dark,taper):
    center=loc+taper*(Y-368)/20.0
    crest=np.exp(-.5*((u-center)/span)**2)*(.73+.11*np.sin((Y-360)/3.8)+.15*group)
    turning=np.exp(-.5*((u-(center+.26))/.21)**2)
    d=active*(lift*crest-dark*turning+grain*(1.9+2.1*crest))
    rgb=np.round(np.clip(a+d[...,None]*np.array([.99,.96,.93]),0,255)).astype('uint8')
    ch=np.any(A!=rgb,axis=-1)
    assert ch.sum()>100 and not ch[active==0].any()
    print(num,int(ch.sum()))
    return f'{num} · {label}',Image.fromarray(rgb)
tests=[
 paint(268,'plano ancho',.29,.23,15,3,.08),
 paint(269,'giro cerca de piel',.22,.13,20,7,.13),
 paint(270,'giro ancho oscuro',.36,.18,25,11,.17),
 paint(271,'luz partida',.33,.16,30,6,-.13),
]
# Paint broken scuffs in the direction of leather tension, with a dark
# shoulder, not another sewing line. Constant tonal base from 269.
study269=np.asarray(tests[1][1]).astype(float)
scuffs=[
 (1052,356,1.15,3.8,.26,7),(1066,357,2.1,2.8,-1.0,12),(1072,361,2.0,4,.85,9),
 (1053,365,2.7,1.75,-.37,11),(1057,370,1.6,3,-.74,16),(1067,372,3.7,1.2,.23,10),
 (1049,377,1.15,3.5,-.35,11),(1056,380,2.3,1.1,.55,13),(1061,384,1.3,2.4,-1.3,12),
 (1050,387,1.3,1.7,-.64,9),(1070,365,1.7,1.4,.11,11)]
def wear(num,label,sc,light,dark,exclude_low):
    amount=np.zeros_like(Y,dtype=float)
    for x,y,sx,sy,t,w in scuffs:
        if exclude_low and y>375: continue
        a1=g(x,y,sx*sc,sy*sc,t)
        a2=g(x+sx*.7,y+sy*.45,sx*sc*1.1,sy*sc*.8,t)
        amount+=w*(light*a1-dark*a2)
    d=active*(amount*(1+.18*tooth)+1.2*tooth)
    rgb=np.round(np.clip(study269+d[...,None]*np.array([.99,.96,.93]),0,255)).astype('uint8')
    ch=np.any(A!=rgb,axis=-1); assert ch.sum()>100 and not ch[active==0].any()
    print(num,int(ch.sum()))
    return f'{num} · {label}',Image.fromarray(rgb)
tests.extend([wear(272,'roces tenues',.75,.65,.27,False),
 wear(273,'roces y poro',.95,.93,.56,False),
 wear(274,'roces cortados',.83,1.18,.54,True),
 wear(275,'cuero fragmentado',1.18,1.2,.82,False)])
out=[('ORIGINAL',aligned),('CONTROL · ESTUDIO 247',base),*tests]
q=Image.new('RGB',(252*5,1304),'#f4ede3')
d=ImageDraw.Draw(q)
font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',14)
def detail(im): return im.crop((1010,334,1096,397)).resize((216,185),Image.Resampling.LANCZOS)
for i,(name,im) in enumerate(out):
    x=4+(i%5)*252
    y=(i//5)*652
    d.text((x+3,y+3),name,fill='#38291f',font=font)
    q.paste(detail(im),(x+8,y+24))
    if i:
        d.text((x+3,y+223),'Original encima · 50 %',fill='#38291f',font=font)
        q.paste(Image.blend(detail(im),detail(aligned),.5).resize((113,107),Image.Resampling.LANCZOS),(x+62,y+250))
    foot=im.crop((870,274,1130,419)); foot.thumbnail((238,133),Image.Resampling.LANCZOS)
    q.paste(foot,(x,y+375))
    whole=im.copy()
    whole.thumbnail((245,120),Image.Resampling.LANCZOS)
    q.paste(whole,(x+(238-whole.width)//2,y+519))
q.save('PIE_CORREA_PLANOS_BAJOS_COTEJO_INTERNO.jpg',quality=82,optimize=True)
