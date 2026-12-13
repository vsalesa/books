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
# Geometry only: map landmarks on the painted plate (never copy raster
# material from the reference) and lock the near skin rim and second toe.
from scipy.interpolate import RBFInterpolator
from scipy.ndimage import map_coordinates
src=np.array([[904.,340.],[909.,341.],[916.,344.],[921.,347.],[925.,341.],
              [926.,335.],[920.5,335.5],[913.,337.],[908.,338.5]])
pins=np.array([[897,340],[899,345],[901,350],[907,354],[916,355],[927,349],
               [930,341],[932,333],[925,329],[915,328],[904,332],[898,335]])
def warp(name,change):
    dst=src+np.array(change)
    u=RBFInterpolator(np.vstack([dst,pins]),np.vstack([src-dst,pins-pins]),
                      kernel='thin_plate_spline',smoothing=.08)
    gate=smooth((X-898)/3)*smooth((930-X)/2)*smooth((Y-330)/3)*smooth((354-Y)/2)
    ys,xs=np.where(gate>0)
    vals=u(np.stack([xs,ys],axis=-1))*gate[ys,xs,None]
    b=A.copy()
    for k in range(3):
        b[ys,xs,k]=map_coordinates(A[:,:,k],(ys+vals[:,1],xs+vals[:,0]),order=1)
    assert np.array_equal(A[gate==0],b[gate==0])
    count=int(np.any(b!=A,axis=-1).sum())
    assert count>50
    print(name,count,"landmarks",dst.tolist())
    return name,Image.fromarray(b)
tests=[
 warp('227 · giro más redondo', [[0,0],[0,.2],[0,.6],[.6,.7],[1.3,1],[.3,-1.7],[.4,-1.5],[0,-.5],[0,0]]),
 warp('228 · arco menos oblicuo', [[.4,1.3],[0,1.45],[0,.85],[0,-.45],[.8,.85],[.1,-.8],[.8,-1.5],[.5,-.4],[.3,.65]]),
 warp('229 · placa más esbelta', [[1.75,1.2],[1,1.75],[.3,1.2],[.4,0],[.5,1.5],[0,-1.2],[.5,-1.2],[1.2,.15],[1.4,.4]]),
 warp('230 · arco y giro cortos', [[1.3,.9],[.7,1.2],[.2,1.1],[.35,.2],[1,1.2],[.05,-1.2],[.7,-1.5],[.85,-.35],[.85,.3]])]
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
q.save('PIE_F1_PLACA_ARCO_COTEJO_INTERNO.jpg',quality=90,optimize=True)

