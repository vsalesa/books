"""F4/F5: near-contact study of fixed geometry. Reference enters comparison only.
Run: python estudio_contacto_f4_f5.py original.png CUENCO_MONTAJE_SEPIA.ora PIE_F1_APOYO_CAPA.png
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
A=np.asarray(base).astype(float)
def ease(t):
    t=np.clip(t,0.,1.)
    return t*t*(3.-2.*t)
# Toe tips traced for comparison, not for tint sampling. The target is the
# piece of visible insole below them. Preserve the nail, stitches and geometry.
rim=np.interp(X,[969,976,984,990,997,1004,1012,1019,1028,1032],
                  [387,390,392,393,391,388,391,392,390,387])
d=Y-rim
zone=(X>=969)&(X<=1032)&(Y>=387)&(Y<=402)&(d>=0)
# Use the insole's tone to avoid a secondary outline leaking into the skin.
cov=ease((185-A[...,0])/32)*ease((X-969)/6)*ease((1032-X)/7)
tight=-35*g(1004,391,5.4,2.4,.15)*zone*cov*ease((d+.3)/1.7)
pads=-29*(g(990,394,10.2,2.6,.02)+.82*g(1017,394,8.5,2.9,-.08))*zone*cov*ease((d+.6)/2)
gradient=np.exp(-.5*((d-2)/2.9)**2)
envelope=.69*g(986,394,11,6,0)+.78*g(1016,394,11,6,0)
continuous=(-32*gradient*envelope-17*g(1004,392,4.1,2.4,.18))*zone*cov*ease((d+.4)/1.8)
out=[("ORIGINAL",aligned),("DIBUJO BASE",base)]
results=[]
for name,delta in [("26 CONTACTO ENTRE DEDOS",tight),("27 DOS HUELLAS",pads),("28 SOMBRA CONTINUA",continuous)]:
 B=np.uint8(np.clip(np.rint(A+delta[...,None]),0,255))
 changed=np.any(B!=A,axis=-1)
 assert changed.any() and not np.any(changed & ~zone)
 out.append((name,Image.fromarray(B))); results.append((B,changed))
 print(name,int(changed.sum()))
q=Image.new('RGB',(1264,768),'#f4ede3')
d=ImageDraw.Draw(q)
font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',14)
def detail(im): return im.crop((956,351,1037,414)).resize((234,218),Image.Resampling.LANCZOS)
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
q.save("PIE_F4_F5_CONTACTO_COTEJO_INTERNO.jpg",quality=90,optimize=True)
B,changed=results[-1]
rgba=np.dstack((B,255*changed.astype(np.uint8)))
x0,y0,x1,y1=969,387,1033,403
tile=Image.fromarray(rgba[y0:y1,x0:x1])
comp=base.copy()
comp.paste(tile,(x0,y0),tile)
assert np.array_equal(np.asarray(comp),B)
tile.save("PIE_F4_F5_CONTACTO_CAPA.png")
