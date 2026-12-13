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
# Follow the side of the strap from above the bend to the sole. No horizontal seam.
# Draw from the study only; original is not an input to any rendered candidate.
yy=[354,362,370,378,385,390,394,397]
old_l=np.interp(Y,yy,[1054,1049,1046,1044,1044,1048,1051,1051])
old_r=np.interp(Y,yy,[1078,1073,1068,1063,1059,1057,1054,1052])
def ribbon(name,lefts,rights,margin):
    l=PchipInterpolator(yy,lefts)(np.clip(Y,*[yy[0],yy[-1]]))
    r=PchipInterpolator(yy,rights)(np.clip(Y,*[yy[0],yy[-1]]))
    s=(X-l)/np.maximum(r-l,1)
    sole=np.interp(X,[1037,1046,1054,1064],[396,394,392,389.5])
    m=smooth((X-l+.5)/1.6)*smooth((r-X+.5)/1.45)
    m*=smooth((sole-Y+.15)/1.65)*smooth((Y-354)/14)
    # Anchor colours above the old tip; keep detail near the unmodified upper strap.
    sampleY=np.clip(Y-0.8*np.maximum(0,Y-365),354,372).astype(int)
    row=sampleY[:,0]
    sl=old_l[row,0][:,None];sr=old_r[row,0][:,None]
    sampleX=np.rint(sl+(.16+.65*np.clip(s,0,1))*(sr-sl)).astype(int)
    ton=gaussian_filter(A.astype(float),(.75,1,0))[sampleY,sampleX]
    # Side face darkens gradually, not as a second painted contour.
    side=-margin*smooth((Y-368)/20)*np.exp(-.5*((s-.15)/.2)**2)
    frag=ton+side[...,None]*[1,.98,.92]
    b=np.uint8(np.clip(np.round((1-m[...,None])*A+m[...,None]*frag),0,255))
    assert np.array_equal(b[m==0],A[m==0])
    print(name,int(np.any(b!=A,axis=-1).sum()))
    return name,Image.fromarray(b)
tests=[ribbon('171 · borde continuo',[1054,1049,1045,1042,1041,1041,1042,1044],[1078,1073,1068,1064,1060,1057,1051,1044],0),
       ribbon('172 · frente ensanchado',[1054,1049,1045,1042,1040,1039,1040,1044],[1078,1073,1069,1066,1064,1061,1054,1045],0),
       ribbon('173 · plano lateral',[1054,1049,1045,1042,1040,1039,1040,1044],[1078,1073,1069,1066,1064,1061,1054,1045],10)]
# Retain the narrow return for the next local experiment, not the master.
b=np.asarray(tests[0][1])
delta=np.any(b!=A,axis=-1)
ys,xs=np.where(delta)
box=(int(xs.min()),int(ys.min()),int(xs.max())+1,int(ys.max())+1)
patch=Image.fromarray(np.dstack((b,delta.astype(np.uint8)*255))).crop(box)
patch.save('PIE_CORREA_CONTINUIDAD_CAPA.png')
replay=base.copy()
replay.paste(patch,box[:2],patch)
assert np.array_equal(np.asarray(replay),b)
print('Layer origin:',box[:2])
out=[('ORIGINAL',aligned),('CONTROL · ESTUDIO 143',base),*tests]
q=Image.new('RGB',(1260,445),'#f4ede3')
d=ImageDraw.Draw(q)
font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',14)
def detail(im): return im.crop((1017,340,1103,402)).resize((238,156),Image.Resampling.LANCZOS)
for i,(name,im) in enumerate(out):
    x=4+i*252
    d.text((x+3,3),name,fill='#38291f',font=font)
    q.paste(detail(im),(x,24))
    if i:
        d.text((x+3,188),'Original encima · 50 %',fill='#38291f',font=font)
        q.paste(Image.blend(detail(im),detail(aligned),.5).resize((190,109),Image.Resampling.LANCZOS),(x+18,207))
    q.paste(im.crop((870,329,1108,411)),(x,323))
    whole=(r if i==0 else im).copy()
    whole.thumbnail((245,32),Image.Resampling.LANCZOS)
    q.paste(whole,(x+(238-whole.width)//2,409))
q.save('PIE_CORREA_CONTINUIDAD_COTEJO_INTERNO.jpg',quality=90,optimize=True)
