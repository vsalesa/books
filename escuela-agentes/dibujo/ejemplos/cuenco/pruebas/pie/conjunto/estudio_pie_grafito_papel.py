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
# Keep geometry, nail plates, sole, and strap fixed. Avoid a hard boundary
# around each nail by feathering the guard outward.
skin=Image.new('L',base.size)
ImageDraw.Draw(skin).polygon([(902,338),(922,326),(944,320),(953,325),(969,326),
    (991,320),(1040,320),(1044,326),(1055,347),(1055,363),(1048,379),(1038,389),
    (1026,392),(1010,392),(1001,388),(991,393),(980,392),(969,390),(964,382),
    (956,391),(945,389),(932,385),(923,377),(911,376),(902,373),(894,369),
    (891,359),(894,348)],fill=255)
local=np.asarray(skin)/255
gate=gaussian_filter(local,1.8)*local
for x,y,rx,ry in [(910,343,9,5),(923,364,9,6.6),(948,376,9,7),(982,379,11,8),(1013,380,8,7.5)]:
    gate*=smooth((((X-x)/rx)**2+((Y-y)/ry)**2-1)/.70)
lum=A.astype(float)@np.array([.2126,.7152,.0722])
gate*=smooth((lum-111)/32)
load=np.clip(.55+.16*g(955,365,31,20,-.35)+.14*g(1017,373,26,17,-.28)-.22*smooth((lum-167)/46),.22,.80)
load*=gate
rrng=np.random.default_rng(864021)
tex=rrng.normal(size=A.shape[:2])
tex2=rrng.normal(size=A.shape[:2])
def f(raw,sy,sx):
    n=gaussian_filter(raw,(sy,sx));return n/(n.std()+1e-8)
def paper(small,large,direction):
    f0=f(tex,small,small)
    f1=f(tex2,large,large*1.12)
    streak=.60*f0+.27*f1+.27*f(np.roll(tex,1,axis=1),small,small)
    if direction:
        streak=.47*streak+.26*np.roll(streak,1,axis=0)+.20*np.roll(streak,(2,-1),axis=(0,1))
    return streak
def paint(name,si,lg,contrast,slope,back,lower):
    src=paper(si,lg,slope)
    # Tooth sits under graphite: pressure fills the valleys unevenly.
    # This preserves paper micro-gaps without scattering white confetti.
    graphite=np.clip(.65*src+1.32*load-.28,0,1.4)**1.17
    local_mean=gaussian_filter(graphite,3.8)
    delta=-(graphite-local_mean)*contrast
    if back:
        # Slight point return along the lower bend instead of bright outlines.
        delta-=back*gaussian_filter(graphite,1.4)*g(996,377,33,12,-.06)
    region=(.64+.36*g(989,368,58,25,-.11)) if not lower else (.14+.86*smooth((Y-345)/27))
    change=delta*gate*region
    b=np.uint8(np.clip(np.round(A+change[...,None]*[1,.98,.90]),0,255))
    assert np.count_nonzero(b-A)>0 and np.array_equal(b[gate==0],A[gate==0])
    c=Image.fromarray(b)
    print(name,int(np.any(b!=A,axis=-1).sum()),float(np.mean(np.abs(change[gate>.8]))))
    return name,c
def dry_brush(name,tight,group,amplitude,limit):
    # Work with broader compressed tonal areas, breaking them with tiny
    # untouched paper fragments. Keep the dips short, not dirt-like spots.
    short=f(tex,tight,tight)
    aligned_to_form=.53*short+.27*np.roll(short,(1,-1),axis=(0,1))+.20*np.roll(short,(2,-2),axis=(0,1))
    grouping=f(tex2,group,group*1.35)
    contact_load=.62+.13*g(1007,371,39,22,-.19)-.20*smooth((lum-175)/43)
    deposit=np.clip(.55+.55*contact_load+.34*aligned_to_form+.13*grouping,0,1)
    reserve=(1-deposit)**1.11
    rel=reserve-gaussian_filter(reserve,4)
    broadshade=3.0*g(989,377,56,15,-.06)*smooth((Y-350)/30)
    bal=np.clip(amplitude*rel,-limit,12)-broadshade
    c=np.uint8(np.clip(np.round(A+(bal*gate)[...,None]*[1,.98,.90]),0,255))
    assert np.array_equal(c[gate==0],A[gate==0])
    print(name,int(np.any(c!=A,axis=-1).sum()))
    return name,Image.fromarray(c)
variants=[
 paint('120 · grano fino',.64,1.42,19,False,0,False),
 paint('121 · grano medio',.83,1.62,22,False,0,False),
 paint('122 · trazo oblicuo',.70,1.70,25,True,0,False),
 paint('123 · doble escala',.74,2.25,28,False,0,False),
 paint('124 · grafito más cargado',.78,1.88,27,True,8,False),
 paint('125 · carga en las puntas',.77,2.12,28,False,5,True),
 paint('126 · reserva más gruesa',1.09,2.4,27,False,5,False),
 dry_brush('127 · reserva fina',.56,1.66,26,4),
 dry_brush('128 · reserva oblicua',.69,1.80,32,5),
 dry_brush('129 · grano más grueso',.87,2.21,34,5),
]
def sheet(entries,filename):
    space=244;rows=(len(entries)+3)//4
    q=Image.new("RGB",(space*min(4,len(entries)),380*rows),"#f4ede3"); d=ImageDraw.Draw(q)
    font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',14)
    def detail(im):return im.crop((885,331,1059,401)).resize((238,104),Image.Resampling.LANCZOS)
    for i,(name,im) in enumerate(entries):
        x=i%4*space+2;y=i//4*380
        d.text((x+3,y+3),name,fill='#38291f',font=font)
        q.paste(detail(im),(x,y+24))
        if i:
            d.text((x+3,y+132),'Original encima · 50 %',fill='#38291f',font=font)
            q.paste(Image.blend(detail(im),detail(aligned),.5),(x,y+153))
        q.paste(im.crop((870,329,1108,411)),(x,y+260))
        whole=(r if i==0 else im).copy()
        whole.thumbnail((236,33),Image.Resampling.LANCZOS)
        q.paste(whole,(x+(238-whole.width)//2,y+345))
    q.save(filename,quality=90,optimize=True)
sheet([('ORIGINAL',aligned),('CONTROL',base),*variants],"PIE_GRAFITO_PAPEL_COTEJO_INTERNO.jpg")
if len(sys.argv)>4:
    chosen=int(sys.argv[4])
    result=variants[chosen][1]
    sheet([('ORIGINAL',aligned),('ANTES',base),variants[chosen]],"PIE_GRAFITO_PAPEL_SELECCION.jpg")
    diff=(np.asarray(result)!=A).any(axis=-1)
    output=Image.fromarray(np.dstack((np.asarray(result),np.uint8(255*diff))))
    output.crop((890,319,1056,394)).save("PIE_GRAFITO_PAPEL_CAPA.png")
