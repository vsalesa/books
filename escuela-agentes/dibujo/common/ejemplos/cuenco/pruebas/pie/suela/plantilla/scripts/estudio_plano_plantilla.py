"""F8: estudio de luz en la plantilla, con dedos y costura protegidos.
Run: python estudio_plano_plantilla.py original.png CUENCO_MONTAJE_SEPIA.ora PIE_F1_APOYO_CAPA.png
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
A=np.asarray(base)
xs=[881,891,906,918,930,942,951,962,972,982,991,1002,1012,1022,1032,1045]
def p(vals):
    return PchipInterpolator(xs,vals)(np.clip(X,xs[0],xs[-1]))
# Inner curve follows the outermost painted toe pixels; the other follows the stitch.
toe=p([354,362,373,378,383,385,385,390,392,391,388,389,391,391,390,384])
seam=p([390,394,399,402,405,406,408,409,409,408,407,406,404,402,398.5,395])
h=(Y-toe)/(seam-toe)
def ramp(t):
    t=np.clip(t,0,1); return t*t*(3-2*t)
gate=ramp((X-884)/16)*ramp((1044-X)/17)*ramp((Y-toe-1.6)/3.2)*ramp((seam-Y-2.7)/2.8)
gate*= (A[...,0]<192)&(A[...,0]>101)
def bump(mu,sigma): return np.exp(-.5*((h-mu)/sigma)**2)
def paint(value):
    B=np.uint8(np.clip(np.rint(A+(gate*value)[...,None]*[1,.98,.90]),0,255))
    changed=np.any(A!=B,axis=-1)
    assert changed.any() and not np.any(changed & (gate==0))
    print(int(changed.sum()))
    return Image.fromarray(B)
c39=paint(22*bump(.54,.18))
c40=paint(31*bump(.72,.15))
longitudinal=.50+.50*np.exp(-.5*((X-954)/26)**2)
c41=paint(longitudinal*(34*bump(.68,.21)-9*bump(.26,.12)))
c42=paint((.61+.39*np.exp(-.5*((X-954)/36)**2))*(28*bump(.64,.29)-8*bump(.24,.14)))
# Retain a reversible study layer; do not edit the master ORA.
rgb42=np.asarray(c42)
keep=np.any(rgb42!=A,axis=-1)
box=(884,350,1045,411)
x0,y0,x1,y1=box
assert keep.sum()==keep[y0:y1,x0:x1].sum()==1964
rgba=np.dstack((rgb42,keep.astype('uint8')*255))
patch=Image.fromarray(rgba).crop(box)
patched=base.copy()
patched.paste(patch,box[:2],patch)
assert np.array_equal(np.asarray(patched),rgb42)
patch.save("PIE_SUELA_PLANTILLA_CAPA.png")
out=[("ORIGINAL",aligned),("CONTROL",base),("39 · PLANO CENTRAL",c39),("40 · LUZ EN EL CANTO",c40),("41 · PLANO Y CONTACTO",c41),("42 · TRANSICIÓN ANCHA",c42)]
q=Image.new("RGB",(1643,688),"#f4ede3")
d=ImageDraw.Draw(q)
font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',14)
def detail(im): return im.crop((886,371,1046,422)).resize((258,216),Image.Resampling.LANCZOS)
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
q.save("PIE_SUELA_PLANTILLA_COTEJO_INTERNO.jpg",quality=89,optimize=True)
