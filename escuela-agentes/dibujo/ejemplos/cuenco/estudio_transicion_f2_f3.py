"""F2/F3: separate contact, lateral half-tone and toe-pad turn. Reference enters comparison only.
Run: python estudio_transicion_f2_f3.py original.png CUENCO_MONTAJE_SEPIA.ora PIE_F1_APOYO_CAPA.png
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
A=np.asarray(base).astype(float)
def fade(t):
    t=np.clip(t,0,1)
    return t*t*(3-2*t)
# These boundaries are the study's visible separation and outer edge.
start=np.interp(Y,[352,360,368,377,383,387,391],[955,951,948,945,946,950,959])
loc=X-start
safe=(loc>=0)&(loc<22)&(Y>=352)&(Y<=390)&(A[...,0]>150)
# Protect the existing nail and already revised F2.
nm=Image.new("L",base.size); nd=ImageDraw.Draw(nm)
nd.polygon([(953,368),(960,365),(969,369),(972,377),(969,382),(959,381),(952,377)],fill=255)
lock=np.asarray(nm)>0
existing=np.zeros(Y.shape,bool)
existing[352:383,919:950]=np.asarray(plane)[...,3]>0
safe &= ~(lock|existing)
from scipy.ndimage import distance_transform_edt
near=fade(distance_transform_edt(~(lock|existing))/2.7)
limit=safe*fade((A[...,0]-150)/26)*fade((Y-351)/7)*fade((391-Y)/3)*fade((22-loc)/5)*near
contact=-20*np.exp(-.5*((loc-.7)/1.8)**2)*g(950,370,9,10,.1)*limit
soft=-31*np.exp(-.5*((loc-4)/4.3)**2)*g(952,373,13,13,.4)*limit
terminal=-29*fade(((Y-375)-.25*(X-953))/8)*np.exp(-.5*((loc-7)/9)**2)*limit
variations=[('12 CONTACTO',contact),('13 MEDIA TINTA LATERAL',soft),('14 GIRO HACIA LA SUELA',terminal)]
out=[('ORIGINAL',aligned),('APOYO Y UNA FIJOS',base)]
results=[]


for name,delta in variations:
    B=np.uint8(np.clip(np.rint(A+delta[...,None]),0,255))
    changed=np.any(B!=A,axis=2)
    assert changed.any() and not np.any(changed & ~safe)
    assert not np.any(changed & lock)
    out.append((name,Image.fromarray(B))); results.append((B,changed))
    print(name,int(changed.sum()))
q=Image.new('RGB',(1264,768),'#f4ede3')
d=ImageDraw.Draw(q)
font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',14)
def detail(im): return im.crop((913,340,987,400)).resize((234,218),Image.Resampling.LANCZOS)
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
q.save("PIE_F2_F3_TRANSICION_COTEJO_INTERNO.jpg",quality=90,optimize=True)
