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
# Geometry, material and combined variants. Existing study pigment only.
from scipy.ndimage import map_coordinates
A=np.asarray(base); a=A.astype(float)
ys=[316,330,342,354,367,379,391]; yy=np.clip(Y,316,391)
inner=PchipInterpolator(ys,[1052,1058,1057,1052,1044,1041,1044])(yy)
outer=PchipInterpolator(ys,[1078,1087,1089,1084,1080,1073,1057])(yy)
w=outer-inner; dist=X-inner
guard=smooth((393-.37*(X-1040)-Y)/4.3)
env=smooth((Y-319)/17)*smooth((391-Y)/8)*guard
shift=8*env*np.exp(-.5*((dist-1)/9.6)**2)
mov=np.stack([map_coordinates(a[:,:,c],[Y,X+shift],order=1,mode='nearest') for c in range(3)],axis=2)
shape=smooth((dist+11)/5)*smooth((.59*w-dist)/(.23*w))*env
shaped=a+(mov-a)*shape[...,None]
origin=inner-6.1*env; u=(X-origin)/(outer-origin)
mask=smooth((u-.04)/.12)*smooth((.91-u)/.15)*env
ridge=np.exp(-.5*((u-.263)/.147)**2)*(.72+.18*np.sin((Y-337)/5)+.1*group)
turn=np.exp(-.5*((u-.61)/.20)**2)
v=Y+.33*(X-origin)+.007*(X-origin)**2
woven=map_coordinates(lead,[np.clip((v-340)*2+340,0,A.shape[0]-1),X],order=1,mode='nearest')
pores=np.minimum(-.08,tooth)*4.5*(.74+.26*group)
tu=gaussian_filter(tooth,(.62,1.1)); tu/=tu.std()
wear=(3.3*woven+2.55*tu+.4*group+.8*pores)*(.42+.68*smooth((group+.8)/1.8))*(.57+.43*ridge)
contact=8.2*g(1048,387,5,1.6,-.46)*smooth((Y-380)/4)
tint=np.array([.99,.96,.93])
lit=shaped+mask[...,None]*(26*ridge-9*turn-contact)[...,None]*tint
fine=a+mask[...,None]*wear[...,None]*tint
patch=lit+mask[...,None]*wear[...,None]*tint
# The lower end spreads along the support line, not in a bump midway up.
# Use the expanded contour only outside, with an explicit seam exclusion.
under=389.5-.30*(X-1041)+.75*np.sin((X-1042)/7)
side=smooth((outer-X+20)/8)*smooth((X-outer+17)/8)
def remate(idx,name,heights,widths,contact):
    dy=PchipInterpolator(heights,widths)(np.clip(Y,*[heights[i] for i in [0,-1]]))
    dshift=dy*np.exp(-.5*((X-outer)/11)**2)
    src=np.stack([map_coordinates(a[:,:,c],[Y,X-dshift],order=1,mode='nearest') for c in range(3)],axis=2)
    conserve=smooth((under-Y)/3.3)*smooth((Y-342)/13)
    rebuilt=a+(src-a)*(side*conserve)[...,None]
    u2=(X-inner)/np.maximum(outer+dy-inner,1)
    gate=smooth((u2-.20)/.19)*smooth((.99-u2)/.16)*conserve
    reflected=g(1057,376,8.0,13.2,-.54)
    seam=smooth((Y-367)/10)*np.exp(-.5*((Y-under+2.7)/1.9)**2)
    val=gate*(12*reflected+wear-contact*seam)
    new=np.round(np.clip(rebuilt+val[...,None]*tint,0,255)).astype('uint8')
    ch=np.any(A!=new,-1)
    assert ch.sum()>100 and not ch[Y>=under].any()
    print(idx,int(ch.sum()))
    return f'{idx} · {name}',Image.fromarray(new)
heights=[342,351,360,368,374,380,388,393]
previous=[
 remate(281,'bajada moderada',heights,[0,1.5,4,7,9,10,7,0],5),
 remate(282,'salida inferior',heights,[0,.9,2,5,8,12,10,0],5),
 remate(283,'apoyo más oscuro',heights,[0,.9,2,5,8,12,10,0],13),
 remate(284,'canto gradual',heights,[0,1,3,7,10,13,9,0],9),
]
# Draw a separate leather face using artist-placed control points above the seam.
# Left and right contacts do not share the same height or plane angle.
def ramp(xp, yp):
    return PchipInterpolator(xp,yp)(np.clip(X,xp[0],xp[-1]))
def face(idx,label,im,xs,roof,foot,light,shade,breaks):
    top=ramp(xs,roof); end=ramp(xs,foot)
    q=np.clip((Y-top)/np.maximum(end-top,.8),0,1.3)
    domain=smooth((X-xs[0])/3)*smooth((xs[-1]-X)/3)*smooth((under+.25-Y)/1.8)
    panel=domain*smooth((Y-top+.25)/1.8)*smooth((end+.35-Y)/1.25)
    reflect=(.39+.61*smooth((X-xs[0])/12))*(1-breaks*g(1051,380,3.8,13,0))
    # Material light falls across the plane, not along its silhouette.
    lift=reflect*(light*np.maximum(1-q,0)**1.15)
    roll=5.0*g(1048,382,3.7,7,-.32)
    value=panel*(lift-shade*(q*q)+roll+1.3*tooth)
    bg=np.asarray(im).astype(float)
    arr=np.uint8(np.round(np.clip(bg+value[...,None]*tint,0,255)))
    changed=np.any(arr!=A,-1)
    assert changed.sum()>100 and not changed[Y>=under+.3].any()
    print(idx,int(changed.sum()))
    return f'{idx} · {label}',Image.fromarray(arr)
tests=[
 face(285,'cara corta',base,[1041,1047,1055,1064,1070],[385,374,371,374,380],[389,387,385,382,380],20,10,.4),
 face(286,'giro ancho',base,[1041,1047,1055,1064,1074],[385,373,365,366,372],[389,387,385,382,379],24,13,.4),
 face(287,'ancho y cara corta',previous[1][1],[1041,1047,1055,1064,1070],[385,374,371,374,380],[389,387,385,382,380],20,10,.4),
 face(288,'ancho y cara larga',previous[1][1],[1040,1046,1055,1066,1076],[385,370,365,364,369],[389,388,385,382,378],20,13,.5),
 face(289,'luz quebrada',previous[1][1],[1040,1046,1055,1066,1074],[385,371,367,368,374],[389,388,385,382,379],27,9,.68),
 face(290,'cara contenida',previous[1][1],[1041,1047,1055,1064,1071],[385,376,370,372,376],[389,387,385,382,380],16,8,.35),
]
out=[('ORIGINAL',aligned),('CONTROL · ESTUDIO 247',base),*tests]
q=Image.new('RGB',(252*8,652),'#f4ede3')
d=ImageDraw.Draw(q)
font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',14)
def detail(im): return im.crop((1013,317,1098,397)).resize((216,185),Image.Resampling.LANCZOS)
for i,(name,im) in enumerate(out):
    x=4+i*252
    y=0
    d.text((x+3,y+3),name,fill='#38291f',font=font)
    q.paste(detail(im),(x+8,y+24))
    if i:
        d.text((x+3,y+223),'Original encima · 50 %',fill='#38291f',font=font)
        q.paste(Image.blend(detail(im),detail(aligned),.5).resize((113,107),Image.Resampling.LANCZOS),(x+62,y+250))
    foot=im.crop((881,282,1117,421)); foot.thumbnail((238,133),Image.Resampling.LANCZOS)
    q.paste(foot,(x,y+375))
    whole=im.copy()
    whole.thumbnail((245,120),Image.Resampling.LANCZOS)
    q.paste(whole,(x+(238-whole.width)//2,y+519))
q.save('PIE_CORREA_CARA_APOYO_COTEJO_INTERNO.jpg',quality=82,optimize=True)
