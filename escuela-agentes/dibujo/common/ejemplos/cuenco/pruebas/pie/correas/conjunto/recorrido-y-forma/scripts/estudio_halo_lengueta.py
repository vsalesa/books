"""Control del reflejo interior junto al asiento del cuero.
Uso: python estudio_halo_lengueta.py original.png CUENCO_MONTAJE_SEPIA.ora PIE_F1_APOYO_CAPA.png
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
p=Image.open("PIE_CORREA_LENGUETA_CAPA.png").convert("RGBA")
base.paste(p,(1043,355),p)
A=np.asarray(base)
layer=np.zeros(A.shape[:2],dtype=bool)
layer[355:391,1043:1082]=np.asarray(p)[...,3]>0
ys=[365,370,375,381,386,389]
left=PchipInterpolator(ys,[1049,1047,1045,1045,1045,1046])(np.clip(Y,365,389))
dist=left-X
def smooth(v):
    v=np.clip(v,0,1); return v*v*(3-2*v)
mask=(~layer)*smooth((Y-365)/6)*smooth((389-Y)/3)*smooth((9-dist)/3)*(dist>0)
def tone(mu,sd,amp):
    return amp*np.exp(-.5*((dist-mu)/sd)**2)
def paint(d):
    B=np.uint8(np.clip(np.rint(A-(mask*d)[...,None]*[1,.98,.91]),0,255))
    changed=np.any(A!=B,axis=-1)
    assert changed.any() and not np.any(changed & (layer | (mask==0)))
    print(int(changed.sum()))
    return Image.fromarray(B)
c68=paint(tone(1.7,.95,27))
c69=paint(tone(2.6,2.1,19))
c70=paint(tone(2.35,1.5,26)*(.35+.65*np.exp(-.5*((Y-382)/4.3)**2)))
out=[("ORIGINAL",aligned),("CONTROL · CAPA 64",base),("68 · ATENUACIÓN ESTRECHA",c68),("69 · MEDIO TONO ANCHO",c69),("70 · REFLEJO QUE CEDE",c70)]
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
q.save("PIE_CORREA_HALO_COTEJO_INTERNO.jpg",quality=89,optimize=True)

