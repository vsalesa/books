"""F5: model the side plane without repainting the nail, strap or contact. Reference enters comparison only.
Run: python estudio_sombra_f5.py original.png CUENCO_MONTAJE_SEPIA.ora PIE_F1_APOYO_CAPA.png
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
A=np.asarray(base).astype(float)
from scipy.ndimage import distance_transform_edt
def ease(t):
    t=np.clip(t,0.,1.); return t*t*(3.-2.*t)
# Reflect the slant of the side plane. This zone lies between the nail, the
# short distal pad and the strap. No texture added in this test.
right=np.interp(Y,[352,360,369,375,381,387,392,395],[1058,1051,1048,1045,1042,1038,1028,1018])
left=np.interp(Y,[352,360,369,375,381,387,392,395],[1028,1021,1016,1011,1008,1008,1012,1018])
zone=(X>=left-1)&(X<=right+2)&(Y>=352)&(Y<=394)
lock=np.zeros(Y.shape,bool)
# Protect the full nail layer bounds only where it's opaque. Ramp smoothly away.
lock[370:390,1003:1027]=np.asarray(t)[...,3]>0
cnt=np.asarray(Image.open("PIE_F4_F5_CONTACTO_CAPA.png").convert("RGBA"))[...,3]>0
lock[387:403,969:1033]|=cnt
zone &= ~lock
skin=ease((A[...,0]-150)/39)
weight=zone*skin*ease((Y-351)/10)*ease(distance_transform_edt(~lock)/3.1)
d=right-X
profile=np.exp(-.5*((d-5.3)/5.7)**2)*g(1034,376,17,20,.17)
low=ease((Y-376+.29*(X-1019))/12)*g(1027,386,13,12,.21)
# The previous mask protected a band of lit skin next to the contact.
# Locate the actual lower boundary locally; only the skin side may change.
bottom=np.interp(X,[1008,1013,1019,1025,1031,1035,1040,1045],
                    [386,391,393,394,393,390,386,379])
second_lock=np.zeros(Y.shape,bool)
second_lock[370:390,1003:1027]=np.asarray(t)[...,3]>0
# Leave the contact pixels fixed off the skin; use fractional coverage on the edge.
in_skin=(A[...,0]>156)&(Y<=bottom+.25)
refine=(X>=left-1)&(X<=right+2)&(Y>=352)&(Y<=394)&~second_lock&in_skin
lev=refine*ease((A[...,0]-155)/35)*ease((Y-351)/10)*ease(distance_transform_edt(~second_lock)/3.4)
without_rim=(-29*profile*ease((Y-356)/18)-19*low)*lev
tests=[
 ("1 SOMBRA LATERAL", -29*profile*weight),
 ("2 CURVA DISTAL", -34*low*weight),
 ("3 MEDIA TINTA OBLICUA", (-30*profile*ease((Y-356)/18)-19*low)*weight),
 ("4 GIRO CON LUZ REFLEJADA",(-32*profile*ease((Y-357)/19)-19*low+7*np.exp(-.5*((d-1.6)/2.8)**2)*g(1037,381,12,10,0))*weight),
 ("5 GIRO SIN FRANJA",without_rim),
]
out=[("ORIGINAL",aligned),("DIBUJO BASE",base)]
results=[]
for name,delta in tests:
 B=np.uint8(np.clip(np.rint(A+delta[...,None]),0,255))
 changed=np.any(B!=A,axis=-1)
 allowed=refine if name.startswith("5 ") else zone
 assert changed.any() and not np.any(changed & ~allowed) and not np.any(changed & second_lock)
 out.append((name,Image.fromarray(B)));results.append((B,changed))
 print(name,int(changed.sum()))
q=Image.new('RGB',(1766,768),'#f4ede3')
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
q.save("PIE_F5_SOMBRA_COTEJO_INTERNO.jpg",quality=90,optimize=True)
B,changed=results[-1]
rgba=np.dstack((B,255*changed.astype(np.uint8)))
x0,y0,x1,y1=1006,352,1061,395
tile=Image.fromarray(rgba[y0:y1,x0:x1])
comp=base.copy()
comp.paste(tile,(x0,y0),tile)
assert np.array_equal(np.asarray(comp),B)
tile.save("PIE_F5_SOMBRA_CAPA.png")
