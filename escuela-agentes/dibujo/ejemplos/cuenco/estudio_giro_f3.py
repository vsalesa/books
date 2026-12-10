"""F3: distal turning values on fixed contour. Reference enters comparison only.
Run: python estudio_giro_f3.py original.png CUENCO_MONTAJE_SEPIA.ora PIE_F1_APOYO_CAPA.png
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
A=np.asarray(base).astype(float)
from scipy.ndimage import distance_transform_edt
def ease(t):
    t=np.clip(t,0.,1.)
    return t*t*(3.-2.*t)
# Left/right visual limits of F3; do not extend into neighbouring toes.
edge_l=np.interp(Y,[371,378,383,390,392],[943,942,942,949,958])
edge_r=np.interp(Y,[371,378,383,390,392],[977,973,972,969,963])
nm=Image.new("L",base.size); nd=ImageDraw.Draw(nm)
nd.polygon([(950,368),(955,365),(962,367),(968,373),(968,378),(965,382),(959,381),(952,377)],fill=255)
lock=np.asarray(nm)>0
# Skin coverage tapers with the existing anti-aliased edge, not at a second inset line.
skin=ease((A[...,0]-146)/40)
zone=(X>=edge_l)&(X<=edge_r)&(Y>=373)&(Y<=392)&~lock
sole=np.asarray(Image.open("PIE_F1_SUELA_CAPA.png").convert("RGBA"))[...,3]>0
keep=np.zeros(Y.shape,bool); keep[365:365+sole.shape[0],884:884+sole.shape[1]]=sole
zone &= ~keep
W=zone*skin*ease(distance_transform_edt(~lock)/3.2)*ease((Y-372)/5)
axis=(Y-375)-0.25*(X-953)
under=-27*ease(axis/11)*W
rounding=(-37*ease((axis+2)/13)-7*g(946,380,3.8,5.6,.18))*W
# Put the main value change above the edge and preserve a short turning plane.
before_edge=(-26*ease((axis+4)/13)-11*g(950,382,6.4,6.3,.24))*W
out=[("ORIGINAL",aligned),("PERFIL 18 SIN TONO NUEVO",base)]
results=[]
for name,delta in [("19 EJE INCLINADO",under),("20 GIRO ASIMETRICO",rounding),("21 MEDIA TINTA ANCHA",before_edge)]:
    B=np.uint8(np.clip(np.rint(A+delta[...,None]),0,255))
    changed=np.any(B!=A,axis=-1)
    assert changed.any() and not np.any(changed & (~zone|lock|keep))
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
q.save("PIE_F3_GIRO_COTEJO_INTERNO.jpg",quality=90,optimize=True)
B,changed=results[-1]
rgba=np.dstack((B,255*changed.astype(np.uint8)))
x0,y0,x1,y1=940,373,980,393
tile=Image.fromarray(rgba[y0:y1,x0:x1])
comp=base.copy()
comp.paste(tile,(x0,y0),tile)
assert np.array_equal(np.asarray(comp),B)
tile.save("PIE_F3_GIRO_CAPA.png")
