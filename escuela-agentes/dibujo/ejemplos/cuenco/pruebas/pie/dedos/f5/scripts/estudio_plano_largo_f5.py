"""F5: compare long transitions from the same unshaded baseline. Reference enters comparison only.
Run: python estudio_plano_largo_f5.py original.png CUENCO_MONTAJE_SEPIA.ora PIE_F1_APOYO_CAPA.png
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

shadow=Image.open("PIE_F5_SOMBRA_CAPA.png").convert("RGBA")
observed=base.copy()
observed.paste(shadow,(1006,352),shadow)
A=np.asarray(base).astype(float)
from scipy.ndimage import distance_transform_edt
def ease(t):
    t=np.clip(t,0.,1.); return t*t*(3.-2.*t)
# A longer light–shade transition, centred away from the boot and the sole.
right=np.interp(Y,[344,350,358,366,373,379,387,392,395],
                   [1064,1059,1054,1049,1046,1044,1038,1028,1018])
left=np.interp(Y,[344,350,358,366,373,379,387,392,395],
                  [1035,1031,1024,1018,1013,1010,1008,1012,1018])
floor=np.interp(X,[1008,1013,1019,1025,1031,1035,1040,1045],
                  [386,391,393,394,393,390,386,379])
lock=np.zeros(Y.shape,bool)
lock[370:390,1003:1027]=np.asarray(t)[...,3]>0
at_contact=(A[...,0]<159)|(Y>floor+.25)
zone=(X>=left-1)&(X<=right+2)&(Y>=344)&(Y<=394)&~lock&~at_contact
weight=zone*ease((A[...,0]-157)/25)*ease((Y-345)/11)*ease(distance_transform_edt(~lock)/3.1)
px=(X-left)/np.maximum(right-left,1)
fade_len=ease((Y-344)/19)*ease((395-Y)/4)
base_dim=ease((Y-376+.27*(X-1019))/12)*g(1027,386,13,12,.21)
band1=ease((px-.30)/.67)*fade_len
band2=ease((px-.40+.09*np.sin((Y-347)/16))/.60)*fade_len
band3=ease((px-.43)/.54)*fade_len
# Independent controls for slope, coupled lower turn and return light.
# Hold the established perimeter from test 5 and replace only interior
# pixels. Keep the newly modelled area from collapsing into a second rim.
previous=np.asarray(observed).astype(float)[...,0]-A[...,0]
preserve=ease((right-X-2)/6)*ease((floor-Y-1)/5)*ease((X-left)/4)
mixed=(1-preserve)*previous+preserve*(-36*band2-12*base_dim+4*g(1025,363,6.2,12,-.36))*weight
prev_guard=np.any(np.asarray(observed)!=np.asarray(base),axis=-1)
tests=[
 ("6 PLANO LARGO", -39*band1*weight),
 ("7 PENDIENTE OBLICUA",(-39*band2-12*base_dim)*weight),
 ("8 CORTE LATERAL SUAVE",(-44*band3-9*base_dim)*weight),
 ("9 MEDIA TINTA Y LUZ DIFUSA",(-40*band2-11*base_dim+5*g(1025,363,6.2,12,-.36))*weight),
 ("10 PLANO LARGO Y BORDE FIJO",mixed),
]
out=[("ORIGINAL",aligned),("PRUEBA 5 ANTERIOR",observed)]
results=[]
for name,delta in tests:
 B=np.uint8(np.clip(np.rint(A+delta[...,None]),0,255))
 changed=np.any(B!=A,axis=-1)
 allowed=(zone|prev_guard) if name.startswith("10 ") else zone
 assert changed.any() and not np.any(changed & (~allowed|lock))
 out.append((name,Image.fromarray(B)));results.append((B,changed))
 print(name,int(changed.sum()))
q=Image.new('RGB',(1766,768),'#f4ede3')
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
q.save("PIE_F5_PLANO_LARGO_COTEJO_INTERNO.jpg",quality=90,optimize=True)
B,changed=results[-1]
rgba=np.dstack((B,255*changed.astype(np.uint8)))
x0,y0,x1,y1=1006,345,1065,395
tile=Image.fromarray(rgba[y0:y1,x0:x1])
comp=base.copy()
comp.paste(tile,(x0,y0),tile)
assert np.array_equal(np.asarray(comp),B)
tile.save("PIE_F5_PLANO_LARGO_CAPA.png")
