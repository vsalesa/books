"""Correa lateral: reconstruir la lengüeta que llega a la plantilla sin tocar el pespunte.
Uso: python estudio_lengueta_lateral.py original.png CUENCO_MONTAJE_SEPIA.ora PIE_F1_APOYO_CAPA.png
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
p=Image.open("PIE_SUELA_PLANTILLA_CAPA.png").convert("RGBA")
base.paste(p,(884,350),p)
A=np.asarray(base)
p=Image.open("PIE_F3_UNA_CAPA.png").convert("RGBA")
base.paste(p,(941,361),p)
A=np.asarray(base)
from scipy.ndimage import map_coordinates
ys=[355,362,369,375,381,386,389,391]
left=PchipInterpolator(ys,[1052,1050,1047,1045,1045,1045,1046,1049])(np.clip(Y,355,391))
footbed=390-.31*(X-1048)
def render(right,fold,catch):
    edge=PchipInterpolator(ys,right)(np.clip(Y,355,391))
    t=np.clip((X-left)/np.maximum(1,edge-left),0,1)
    w=np.minimum(np.clip((X-left+.45)/1.15,0,1),np.clip((edge-X+.3)/1.2,0,1))
    w*=np.clip((Y-355)/10,0,1)*np.clip((footbed-Y)/1.5,0,1)
    w*=(X>=1043)&(X<1082)&(Y<391)
    sy=353+(Y-355)*.25
    sx=1058+t*12-(Y-355)*.26
    idx=np.where(w>0)
    px=np.stack([map_coordinates(A[...,c].astype(float),(sy[idx],sx[idx]),order=1) for c in range(3)],axis=-1)
    bend=fold*np.exp(-((t[idx]-.72)/.25)**2)
    rim=catch*np.exp(-((t[idx]-.22)/.23)**2-((Y[idx]-380)/9)**2)
    B=A.copy()
    B[idx]=np.uint8(np.clip(np.rint(A[idx]*(1-w[idx][:,None])+(px+(rim-bend)[:,None])*w[idx][:,None]),0,255))
    changed=np.any(A!=B,axis=2)
    assert changed.any() and not np.any(changed & ((w==0)|(Y>=footbed)))
    print(int(changed.sum()))
    return Image.fromarray(B)
c62=render([1073,1069,1064,1060,1057,1055,1054,1052],0,0)
c63=render([1073,1071,1069,1065,1063,1061,1058,1053],0,0)
c64=render([1073,1071,1069,1065,1063,1061,1058,1053],17,10)
out=[("ORIGINAL",aligned),("CONTROL",base),("62 · LENGÜETA ESTRECHA",c62),("63 · LENGÜETA ANCHA",c63),("64 · GIRO DEL CUERO",c64)]
q=Image.new("RGB",(1370,688),"#f4ede3")
d=ImageDraw.Draw(q)
font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',14)
def detail(im): return im.crop((1025,300,1125,400)).resize((258,216),Image.Resampling.LANCZOS)
for i,(name,im) in enumerate(out):
    x=8+i*273
    d.text((x,8),name,fill='#38291f',font=font)
    q.paste(detail(im),(x,29))
    if i:
        d.text((x,251),"ORIGINAL ENCIMA · 50 %",fill='#38291f',font=font)
        q.paste(Image.blend(detail(im),detail(aligned),.5),(x,272))
    d.text((x,494),"PIE · ESCALA DEL DOCUMENTO",fill='#38291f',font=font)
    q.paste(im.crop((864,325,1122,437)),(x,515))
    whole=r.copy() if i==0 else im.copy()
    whole.thumbnail((258,56),Image.Resampling.LANCZOS)
    q.paste(whole,(x+(258-whole.width)//2,630))
q.save("PIE_CORREA_LENGUETA_COTEJO_INTERNO.jpg",quality=89,optimize=True)

# Candidate only: transparent wherever the control and rendered candidate agree.
C=np.asarray(c64)
alpha=np.uint8(np.any(C!=A,axis=-1))*255
rgba=Image.fromarray(np.dstack((C,alpha)),mode='RGBA').crop((1043,355,1082,391))
assert rgba.getbbox() is not None
merged=base.copy()
merged.paste(rgba,(1043,355),rgba)
assert np.array_equal(np.asarray(merged),C)
rgba.save("PIE_CORREA_LENGUETA_CAPA.png")
