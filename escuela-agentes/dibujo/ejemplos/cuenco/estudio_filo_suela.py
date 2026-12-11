"""F8: estudio de cobertura subpíxel del borde de cuero, sin alterar sus sombras de suelo.
Run: python estudio_filo_suela.py original.png CUENCO_MONTAJE_SEPIA.ora PIE_F1_APOYO_CAPA.png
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
from scipy.ndimage import gaussian_filter,gaussian_filter1d
from xml.etree import ElementTree as ET
A=np.asarray(base)
with ZipFile(ora) as z:
    read=lambda p: Image.open(BytesIO(z.read(p))).convert('RGBA')
    nodes=list(ET.fromstring(z.read('stack.xml')).find('stack'))
    assert nodes[0].get('name')=='Pie y sandalia'
    assert all(n.get('visibility')=='visible' and n.get('opacity')=='1.0' for n in nodes)
    under=Image.new('RGBA',base.size)
    for n in reversed(nodes[1:]):
        under.alpha_composite(read(n.get('src')),(int(n.get('x')),int(n.get('y'))))
    raw=np.asarray(read(nodes[0].get('src'))).astype(float)
    under=np.asarray(under)[...,:3].astype(float)
alpha=raw[...,3]/255
p=raw[...,:3]
n=np.maximum(np.max(np.where(alpha>=.5,Y,0),axis=0),1)
x=np.arange(base.width)
v0=alpha[n,x];v1=alpha[n+1,x]
edge=n+np.clip((v0-.5)/np.maximum(.001,v0-v1),0,1)
sigma=gaussian_filter1d(edge,2.0)
contour=edge+np.clip(sigma-edge,-.75,.75)
def ramp(t):
    t=np.clip(t,0,1); return t*t*(3-2*t)
gate=ramp((X-884)/15)*ramp((1041-X)/22)*ramp((5-np.abs(Y-edge))/2)
gate*=(Y>397)&(Y<439)
color=p[np.maximum(n-2,0),x][None,...]
def make(a,rgb):
    delta=gate[...,None]*(a[...,None]*(rgb-under)-alpha[...,None]*(p-under))
    B=np.uint8(np.clip(np.rint(A+delta),0,255))
    changed=np.any(A!=B,axis=-1)
    assert changed.any() and not np.any(changed & (gate==0))
    assert np.max(np.abs(delta))<105
    print(int(changed.sum()))
    return Image.fromarray(B)
smooth=gaussian_filter(alpha,.72)
p_smooth=np.stack([gaussian_filter(alpha*p[...,c],.72) for c in range(3)],axis=-1)
c36=make(smooth,p_smooth/np.maximum(smooth[...,None],1e-5))
def coverage(width):
    ap=ramp(.5+(contour-Y)/width)
    bp=ramp((Y-edge+2.4)/.9)
    return alpha*(1-bp)+ap*bp
c37=make(coverage(1.7),np.where((Y>edge-2.0)[...,None],color,p))
width=1.5+2.2*np.exp(-.5*((X-928)/11)**2)+1.4*np.exp(-.5*((X-988)/10)**2)
c38=make(coverage(width),np.where((Y>edge-2.0)[...,None],color,p))
out=[('ORIGINAL',aligned),('CONTROL',base),('36 · SUAVIZADO',c36),('37 · COBERTURA',c37),('38 · BORDE VARIABLE',c38)]
q=Image.new("RGB",(1370,688),"#f4ede3")
d=ImageDraw.Draw(q)
font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',14)
def detail(im): return im.crop((878,402,1044,442)).resize((258,216),Image.Resampling.LANCZOS)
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
q.save("PIE_SUELA_FILO_COTEJO_INTERNO.jpg",quality=89,optimize=True)
