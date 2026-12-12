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
# Sighted section endpoints, in the coordinates of the approximate
# overlay. Sighting at an occlusion uses the visible edges, not color.
ys=np.array([296,310,325,345,365,381,391])
ref_edges=np.array([[1048,1095],[1057,1101],[1063,1111],[1069,1119],[1069,1117],[1067,1113],[1060,1100]],float)
base_edges=np.array([[1029,1062],[1046,1069],[1057,1078],[1057,1084],[1048,1075],[1041,1062],[1041,1056]],float)
def construct(cweight,wweight,last,split):
    mid=base_edges.mean(1); goal=ref_edges.mean(1)
    # Compare bend shape after matching the two centre anchors.  At the
    # lower end keep the centre fixed, but bracketing changes are testable.
    offset=goal-mid
    bend=offset-np.interp(ys,[ys[0],ys[-1]],[offset[0],offset[-1]])
    mid=mid+cweight*bend
    width=np.diff(base_edges)[:,0]+wweight*(np.diff(ref_edges)[:,0]-np.diff(base_edges)[:,0])
    width[-1]=last
    split=np.interp(ys,[ys[0],365,ys[-1]],[split,split,.5])
    return np.stack((mid-width*split,mid+width*(1-split)),axis=1)
natural=construct(.85,.55,29,.5)
versions=[
 ('203 · eje sin ensanchar',construct(.85,0,15,.5)),
 ('204 · ancho y eje',natural),
 ('205 · descarga exterior',construct(.85,.55,29,.33))]
# Move the visible strap geometry from the worked drawing using the
# 205 guides. No tonal pass. Blend the displacement to zero at the
# transverse crossing and before the support. Do not copy reference pixels.
from scipy.ndimage import map_coordinates
rgb=A.astype(float)
yc=np.clip(Y,ys[0],ys[-1])
l0=PchipInterpolator(ys,base_edges[:,0])(yc)
r0=PchipInterpolator(ys,base_edges[:,1])(yc)
g205=versions[2][1]
left205=PchipInterpolator(ys,g205[:,0])(yc)
right205=PchipInterpolator(ys,g205[:,1])(yc)
def transfer(name,gain,inner,lower):
    gate=smooth((Y-303)/17)*(1-smooth((Y-lower)/max(1.,391-lower)))
    L=l0+inner*gain*(left205-l0)*gate
    R=r0+gain*(right205-r0)*gate
    t=np.clip((X-L)/np.maximum(1,R-L),0,1)
    dx=(1-t)*(l0-L)+t*(r0-R)
    # Restore the neighboring study context over a short guard distance.
    # This taper applies to displacement only, not to the strap opacity.
    span=np.where(X<L,6.0,12.0)
    outside=np.maximum(L-X,np.maximum(X-R,0))
    dx*=smooth(1-outside/span)
    coords=[Y,X+dx]
    b=np.uint8(np.round(np.stack([map_coordinates(rgb[:,:,j],coords,order=1,mode='nearest') for j in range(3)],axis=-1)))
    assert np.array_equal(b[(Y<=303)|(Y>=391)],A[(Y<=303)|(Y>=391)])
    assert np.array_equal(b[(X<1024)|(X>1111)],A[(X<1024)|(X>1111)])
    print(name,int(np.any(b!=A,axis=-1).sum()))
    return name,Image.fromarray(b)
tests=[transfer('206 · traslado del eje',.73,1,374),transfer('207 · apertura exterior',.91,.37,375),transfer('208 · descenso gradual',.88,.42,381)]
out=[('ORIGINAL',aligned),('CONTROL · ESTUDIO 171',base),*tests]
q=Image.new('RGB',(1260,577),'#f4ede3')
d=ImageDraw.Draw(q)
font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',14)
def detail(im): return im.crop((1016,287,1111,403)).resize((196,240),Image.Resampling.LANCZOS)
for i,(name,im) in enumerate(out):
    x=4+i*252
    d.text((x+3,3),name,fill='#38291f',font=font)
    q.paste(detail(im),(x+18,24))
    if i:
        d.text((x+3,272),'Original encima · 50 %',fill='#38291f',font=font)
        q.paste(Image.blend(detail(im),detail(aligned),.5).resize((108,116),Image.Resampling.LANCZOS),(x+63,291))
    foot=im.crop((870,274,1130,419)); foot.thumbnail((238,133),Image.Resampling.LANCZOS)
    q.paste(foot,(x,411))
    whole=(r if i==0 else im).copy()
    whole.thumbnail((245,24),Image.Resampling.LANCZOS)
    q.paste(whole,(x+(238-whole.width)//2,549))
q.save('PIE_CORREA_TRASLADO_COTEJO_INTERNO.jpg',quality=90,optimize=True)

# Editable local replacement over study 171 only; transparent elsewhere.
picked=np.asarray(tests[-1][1])
diff=np.any(picked!=A,axis=-1)
rgba=np.dstack((picked,np.where(diff,255,0).astype(np.uint8)))
rect=(1024,304,1112,391)
patch=Image.fromarray(rgba).crop(rect)
replay=base.copy(); replay.paste(patch,rect[:2],patch)
assert np.array_equal(np.asarray(replay),picked)
patch.save('PIE_CORREA_TRASLADO_CAPA.png')
