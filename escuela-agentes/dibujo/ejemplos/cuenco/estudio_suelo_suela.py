"""F8: estudio de contacto y proyección fuera de la suela.
Run: python estudio_suelo_suela.py original.png CUENCO_MONTAJE_SEPIA.ora PIE_F1_APOYO_CAPA.png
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
from scipy.ndimage import gaussian_filter1d
A=np.asarray(base)
with ZipFile(ora) as z:
    read=lambda p: np.asarray(Image.open(BytesIO(z.read(p))).convert('RGBA'))
    foot=read('data/layer0.png')[...,3]
    existing=read('data/layer8.png')[...,3].astype(float)/255
line=gaussian_filter1d(np.max(np.where(foot>64,Y,0),axis=0).astype(float),1.2)
d=Y-line[None,:]
def ramp(a):
    t=np.clip(a,0,1); return t*t*(3-2*t)
gate=ramp((X-884)/16)*ramp((1041-X)/22)*ramp((18-d)/4)
gate*= (foot==0)&(d>=0)&(Y>=398)&(Y<452)
pigment=np.array([47.,44.,40.])
ground=(A-existing[...,None]*pigment)/(1-existing[...,None])
def shade(a,b,c,variable):
    close=a*np.exp(-.5*((d-1.6)/1.8)**2)
    soft=b*np.exp(-.5*((d-5.7)/c)**2)
    beta=gate*((close+soft)*variable-existing)
    B=np.uint8(np.clip(np.rint(A+beta[...,None]*(pigment-ground)),0,255))
    changed=np.any(A!=B,axis=-1)
    assert changed.any() and not np.any(changed & (gate==0))
    print(int(changed.sum()))
    return Image.fromarray(B)
c33=shade(.32,.08,4.7,1.)
c34=shade(.12,.22,6.6,1.)
v=.64+.32*np.exp(-.5*((X-924)/12)**2)+.18*np.exp(-.5*((X-978)/17)**2)
c35=shade(.36,.14,5.3,v)
out=[('ORIGINAL',aligned),('CONTROL',base),('33 · APOYO ESTRECHO',c33),('34 · SOMBRA ABIERTA',c34),('35 · APOYO VARIABLE',c35)]
q=Image.new("RGB",(1370,688),"#f4ede3")
d=ImageDraw.Draw(q)
font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',14)
def detail(im): return im.crop((864,382,1046,453)).resize((258,216),Image.Resampling.LANCZOS)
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
q.save("PIE_SUELA_SUELO_COTEJO_INTERNO.jpg",quality=89,optimize=True)
