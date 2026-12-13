"""F5: compare surface microstructure with mean lightness held fixed. Reference enters comparison only.
Run: python estudio_trama_f5.py original.png CUENCO_MONTAJE_SEPIA.ora PIE_F1_APOYO_CAPA.png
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
A=np.asarray(base).astype(float)
from scipy.ndimage import gaussian_filter
rng=np.random.default_rng(59)
def ease(t):
    t=np.clip(t,0.,1.); return t*t*(3.-2.*t)
# Narrow study region for the half-tones, away from nail and leather.
right=np.interp(Y,[352,360,369,375,381,387],[1055,1050,1047,1044,1041,1035])
left=np.interp(Y,[352,360,369,375,381,387],[1031,1024,1021,1020,1020,1018])
w=ease((X-left)/4)*ease((right-X)/4)*ease((Y-351)/8)*ease((388-Y)/5)
w*=ease((A[...,0]-165)/15)*ease((213-A[...,0])/18)
w*=1-g(1013,380,7.5,6.1,.20)
mask=w>.01
w*=mask
x0,y0,x1,y1=1018,352,1057,388
# Local directional microstructure follows oblique strokes, not uniform dots.
noise=rng.normal(size=Y.shape)
directional=sum(n*np.roll(noise,(iy,-round(iy*.55)),axis=(0,1))
                for iy,n in [(-2,.30),(-1,.69),(0,1),(1,.69),(2,.30)])
directional=gaussian_filter(directional,(.48,.5))
broad=gaussian_filter(rng.normal(size=Y.shape),(2.3,1.8))
broad=broad/(broad[mask].std()+1e-6)
def center(field):
    return (field-np.sum(w*field)/np.sum(w))*w
def normal(field):
    return field/(field[mask].std()+1e-6)
S=4
st=Image.new("L",((x1-x0)*S,(y1-y0)*S))
def strokes():
    d=ImageDraw.Draw(st)
    for _ in range(125):
        cx=rng.uniform(x0,x1);cy=rng.uniform(y0,y1)
        if w[int(cy),int(cx)]<.07: continue
        length=rng.uniform(.8,2.4)
        slope=.85-.020*(cy-354)+rng.uniform(-.25,.25)
        d.line((((cx-x0)*S,(cy-y0)*S),((cx-x0-slope*length)*S,(cy-y0+length)*S)),
               fill=int(rng.uniform(40,140)),width=2)
    a=np.zeros_like(Y,dtype=float)
    a[y0:y1,x0:x1]=np.asarray(st.resize((x1-x0,y1-y0),Image.Resampling.LANCZOS))
    return normal(a)
line=strokes()
tests=[
 ("11 GRANO FINO",center(4.5*normal(gaussian_filter(noise,.38)))),
 ("12 TRAMA OBLICUA",center(5.5*normal(directional))),
 ("13 TRAZO AGRUPADO",center(-5.0*line+1.6*normal(directional))),
 ("14 GRANO EN LA MEDIA TINTA",center((.66+.23*np.clip(broad,-1,1))*(-4.3*line+2.6*normal(directional)))),
]
out=[("ORIGINAL",aligned),("PLANO LARGO SIN TRAMA",base)]
results=[]
for name,delta in tests:
 assert abs(float(delta.sum()))<1e-6
 B=np.uint8(np.clip(np.rint(A+delta[...,None]),0,255))
 changed=np.any(B!=A,axis=-1)
 assert changed.any() and not np.any(changed & ~mask)
 err=float((B[...,0]-A[...,0])[mask].mean()); assert abs(err)<.12
 out.append((name,Image.fromarray(B)));results.append((B,changed))
 print(name,int(changed.sum()),round(err,3))
q=Image.new('RGB',(1515,768),'#f4ede3')
d=ImageDraw.Draw(q)
font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',14)
def detail(im): return im.crop((986,345,1065,409)).resize((234,218),Image.Resampling.LANCZOS)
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
q.save("PIE_F5_TRAMA_COTEJO_INTERNO.jpg",quality=90,optimize=True)
