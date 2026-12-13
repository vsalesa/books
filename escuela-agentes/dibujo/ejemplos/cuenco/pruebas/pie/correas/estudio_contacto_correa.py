"""F7: estudio de sombra de contacto con geometría fija. La referencia solo entra en el cotejo.
Run: python estudio_contacto_correa.py original.png CUENCO_MONTAJE_SEPIA.ora PIE_F1_APOYO_CAPA.png
"""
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
from scipy.ndimage import map_coordinates
A=np.asarray(base)
lo,top,hi,bot=1039,323,1115,388
y,x=np.mgrid[top:bot,lo:hi]
ys=[323,333,343,353,363,373,379,384,387]
def profile(vals,query=y): return PchipInterpolator(ys,vals)(np.clip(query,323,387))
li=[1056,1059,1057,1055,1050,1047,1046,1046,1046]
ri=[1086,1090,1086,1081,1075,1066,1060,1054,1052]
def plate(ext,lift,soft):
    u=profile(li)
    v=profile(ri)+profile(ext)
    t=(x-u)/(v-u)
    start=np.clip((y-323)/11.,0,1)
    # Foot bed reaches the stitched edge sooner towards the heel.
    footbed=389-.33*(x-1047)
    w=np.minimum(np.clip((x-u+.4)/1.7,0,1),np.clip((v-x)/1.8,0,1))*start
    w*=np.clip((footbed-y)/2.0,0,1)
    w*=np.clip((y-327)/6,0,1)
    # Source leather comes from the painting itself. Re-map across the curve,
    # stopping just before the point where it pinches out.
    sy=np.minimum(y-lift*np.clip((y-349)/23,0,1),372)
    sx=profile(li,sy)+2+np.clip(t,0,1)*(profile(ri,sy)-profile(li,sy)-4)
    paint=np.stack([map_coordinates(A[...,c].astype(float),(sy,sx),order=1) for c in range(3)],axis=-1)
    paint+=soft*np.exp(-((t-.34)/.30)**2)[...,None]
    B=A.copy()
    B[top:bot,lo:hi]=np.uint8(np.clip(np.rint(A[top:bot,lo:hi]*(1-w[...,None])+paint*w[...,None]),0,255))
    changed=np.any(A!=B,axis=-1)
    assert changed.any() and changed.sum()==changed[top:bot,lo:hi].sum()
    assert not np.any(changed[top:bot,lo:hi] & (y>=footbed))
    return Image.fromarray(B),int(changed.sum())
from scipy.ndimage import distance_transform_edt
control,_=plate([0,0,3,6,9,13,15,12,8],9,10)
C=np.asarray(control)
# Use the actual geometry and hard bounds, not a feature from original.
botline=389-.33*(X-1047)
ab=profile(ri,Y)+profile([0,0,3,6,9,13,15,12,8],Y)
inside=(X<ab-1)&(X>profile(li,Y))&(Y>356)&(Y<botline-1)
dist=distance_transform_edt(~inside)
def ramp(t):
    t=np.clip(t,0,1)
    return t*t*(3-2*t)
tail=ramp((Y-362)/11)*ramp((388-Y)/4)
sepia=np.array([1.00,.97,.90])
ground=(X>=1051)&(X<1094)&(Y>=363)&(Y<=389)&(Y<botline+3)&~inside
ground &= C[...,0]>135
def test(strength,width,tangent):
    tone=strength*np.exp(-.5*((dist-.8)/width)**2)*tail*tangent*ground
    B=np.uint8(np.clip(np.rint(C-tone[...,None]*sepia),0,255))
    changed=np.any(B!=C,axis=-1)
    assert changed.any() and not np.any(changed&~ground)
    print(int(changed.sum()),int(np.max(C[...,0].astype(int)-B[...,0])))
    return Image.fromarray(B),changed
vary=.40+.57*np.exp(-.5*((X-1060)/5)**2)+.32*np.exp(-.5*((X-1070)/2.1)**2)
c18,_=test(16,2.4,1.)
c19,_=test(33,1.9,1.)
c20,ch20=test(34,1.35,vary)
out=[('ORIGINAL',aligned),('CONTROL · SIN SOMBRA',control),('18 · DIFUSA',c18),('19 · CONTINUA',c19),('20 · POR TRAMOS',c20)]
q=Image.new("RGB",(1370,688),"#f4ede3")
d=ImageDraw.Draw(q)
font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',14)
def detail(im): return im.crop((987,280,1117,405)).resize((258,216),Image.Resampling.LANCZOS)
for i,(name,im) in enumerate(out):
    x=8+i*273
    d.text((x,8),name,fill='#38291f',font=font)
    q.paste(detail(im),(x,29))
    if i:
        d.text((x,251),"ORIGINAL ENCIMA · 50 %",fill='#38291f',font=font)
        q.paste(Image.blend(detail(im),detail(aligned),.5),(x,272))
    d.text((x,494),"PIE · ESCALA DEL DOCUMENTO",fill='#38291f',font=font)
    q.paste(im.crop((869,299,1127,411)),(x,515))
    whole=r.copy() if i==0 else im.copy()
    whole.thumbnail((258,56),Image.Resampling.LANCZOS)
    q.paste(whole,(x+(258-whole.width)//2,630))
q.save("PIE_CORREA_CONTACTO_COTEJO_INTERNO.jpg",quality=89,optimize=True)
