"""F5: nail face and short free edge on fixed toe contour. Reference enters comparison only.
Run: python estudio_una_f5.py original.png CUENCO_MONTAJE_SEPIA.ora PIE_F1_APOYO_CAPA.png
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
A=np.asarray(base).astype(float)
from scipy.ndimage import grey_closing, gaussian_filter
# Measure against the toe axis. Nail face above the contact crease, not a closed ring.
u=(X-1013)+.36*(Y-380)
v=(Y-380)-.36*(X-1013)
def ease(t):
    t=np.clip(t,0.,1.)
    return t*t*(3.-2.*t)
zone=(X>=1003)&(X<=1026)&(Y>=370)&(Y<=389)
work=ease((X-1003)/2)*ease((1026-X)/2)*ease((Y-370)/2)*ease((389-Y)/2)
# Rebuild only the former stroke's dark pixels with nearby skin values.
skin=np.stack([gaussian_filter(grey_closing(A[...,c],size=(5,5)),.63) for c in range(3)],axis=-1)
erase=.92*g(1013,380,7.5,5.3,.33)*work
ground=A+np.clip(skin-A,0,42)*erase[...,None]
def plate(ww,hh,light,edge,offset=-.3):
    body=ease((1.12-(np.abs(u/ww)**2.4+np.abs((v-offset)/hh)**2.15))/.43)
    amount=light*body*(.82+.18*np.clip(-v/hh,-1,1))
    # Short asymmetric free edge: no full outline.
    free=np.exp(-.5*((v-(.80*hh+offset-.055*u*u))/1.0)**2)*ease((u+ww*.80)/2)*ease((ww*.83-u)/2)
    return amount-edge*free
tests=[
 ("32 CONTORNO ATENUADO",A+(ground-A)*.66),
 ("33 PLACA SUAVE", ground+(plate(5.7,4.0,12,10)*work)[...,None]),
 ("34 PLACA CON CANTO CORTO",ground+(plate(5.9,4.15,21,17,-.55)*work)[...,None]),
 ("35 CANTO LATERAL",ground+((plate(5.65,4.0,17,11,-.48)-10*g(1017.8,380.4,1.15,2.9,.25))*work)[...,None]),
]
out=[("ORIGINAL",aligned),("DIBUJO BASE",base)]
results=[]
for name,arr in tests:
 B=np.uint8(np.clip(np.rint(arr),0,255))
 changed=np.any(B!=A,axis=-1)
 assert changed.any() and not np.any(changed & ~zone)
 out.append((name,Image.fromarray(B)));results.append((B,changed))
 print(name,int(changed.sum()))
q=Image.new('RGB',(1515,768),'#f4ede3')
d=ImageDraw.Draw(q)
font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',14)
def detail(im): return im.crop((987,355,1051,407)).resize((234,218),Image.Resampling.LANCZOS)
for i,(name,im) in enumerate(out):
    x=9+i*251
    d.text((x,8),name,fill='#38291f',font=font)
    q.paste(detail(im),(x,31))
    if i:
        d.text((x,257),"ORIGINAL ENCIMA · 50 %",fill='#38291f',font=font)
        q.paste(Image.blend(detail(im),detail(aligned),.5),(x,280))
    d.text((x,506),"PIE · ESCALA DEL DOCUMENTO",fill='#38291f',font=font)
    q.paste(im.crop((870,305,1094,432)),(x,527))
    d.text((x,656),"ESCENA",fill='#38291f',font=font)
    whole=r.copy() if i==0 else im.copy()
    whole.thumbnail((234,91),Image.Resampling.LANCZOS)
    q.paste(whole,(x,675+(91-whole.height)//2))
q.save("PIE_F5_UNA_COTEJO_INTERNO.jpg",quality=90,optimize=True)
B,changed=results[-1]
rgba=np.dstack((B,255*changed.astype(np.uint8)))
x0,y0,x1,y1=1003,370,1027,390
tile=Image.fromarray(rgba[y0:y1,x0:x1])
comp=base.copy()
comp.paste(tile,(x0,y0),tile)
assert np.array_equal(np.asarray(comp),B)
tile.save("PIE_F5_UNA_CAPA.png")
# Selection: same crop and scale, only the best against baseline and original.
selection=Image.new("RGB",(762,433),'#f4ede3')
sd=ImageDraw.Draw(selection)
for i,(label,im) in enumerate([("ORIGINAL",aligned),("ANTES",base),("PRUEBA 35",comp)]):
 x=9+i*251
 sd.text((x,8),label,fill='#38291f',font=font)
 selection.paste(detail(im),(x,31))
 sd.text((x,263),"PIE · ESCALA DEL DOCUMENTO",fill='#38291f',font=font)
 selection.paste(im.crop((870,305,1094,432)),(x,287))
selection.save("PIE_F5_UNA_SELECCION.jpg",quality=92,optimize=True)
