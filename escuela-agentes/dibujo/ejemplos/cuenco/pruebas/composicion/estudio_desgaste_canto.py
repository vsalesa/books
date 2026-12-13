"""Canto bajo de la suela: desgaste irregular con pespunte fijo.
Uso: python estudio_desgaste_canto.py original.png CUENCO_MONTAJE_SEPIA.ora PIE_F1_APOYO_CAPA.png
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
def smooth(v):
    v=np.clip(v,0,1); return v*v*(3-2*v)
xs=[902,918,938,958,978,998,1018,1038,1059]
top=PchipInterpolator(xs,[399,405,410,411,411,409.3,405.8,400.5,394])(np.clip(X,xs[0],xs[-1]))
lower=PchipInterpolator(xs,[419,423,427,428,426.5,423.3,418,411.7,405])(np.clip(X,xs[0],xs[-1]))
h=lower-top
d=Y-top
mask=smooth((d-4)/2)*smooth((h-2-d)/2)*smooth((X-902)/13)*smooth((1059-X)/14)
from scipy.ndimage import map_coordinates
dist=Y-lower
def hump(x,w):return np.exp(-.5*((X-x)/w)**2)
gate=smooth((X-912)/19)*smooth((1034-X)/23)*smooth((7-np.abs(dist))/3)*(d>5)
def paint(displacement):
    B=A.copy()
    ix=np.where((gate>0)&(np.abs(displacement)>.02))
    query=Y[ix]-displacement[ix]*gate[ix]
    B[ix]=np.uint8(np.clip(np.rint(np.stack([map_coordinates(A[...,c].astype(float),(query,X[ix]),order=1) for c in range(3)],axis=-1)),0,255))
    diff=np.any(A!=B,axis=-1)
    assert diff.any() and not np.any(diff & ((gate==0)|(d<=5)))
    print(int(diff.sum()))
    return Image.fromarray(B)
c77=paint(-1.9*hump(946,4)+1.4*hump(955,8)-1.5*hump(983,4)+1.2*hump(1011,8))
c78=paint(2.6*hump(940,12)-.9*hump(955,3)-1.4*hump(971,8)+1.9*hump(995,11))
c79=paint(-2.2*hump(936,3)+1.2*hump(944,4)-2.5*hump(970,2.4)+1.6*hump(986,7)-1.5*hump(1001,3.8))
out=[("ORIGINAL",aligned),("CONTROL",base),("77 · DESGASTE DISCONTINUO",c77),("78 · APOYO MÁS ANCHO",c78),("79 · MUESCAS DESIGUALES",c79)]
q=Image.new("RGB",(1370,430),"#f4ede3")
d=ImageDraw.Draw(q)
font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',14)
def detail(im): return im.crop((901,390,1059,431)).resize((258,67),Image.Resampling.LANCZOS)
for i,(name,im) in enumerate(out):
    x=8+i*273
    d.text((x,8),name,fill='#38291f',font=font)
    q.paste(detail(im),(x,29))
    if i:
        d.text((x,114),"ORIGINAL ENCIMA · 50 %",fill='#38291f',font=font)
        q.paste(Image.blend(detail(im),detail(aligned),.5),(x,135))
    d.text((x,215),"PIE · ESCALA DEL DOCUMENTO",fill='#38291f',font=font)
    q.paste(im.crop((864,325,1122,437)),(x,237))
    whole=r.copy() if i==0 else im.copy()
    whole.thumbnail((258,56),Image.Resampling.LANCZOS)
    q.paste(whole,(x+(258-whole.width)//2,362))
q.save("PIE_SUELA_CANTO_COTEJO_INTERNO.jpg",quality=89,optimize=True)

