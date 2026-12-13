"""M1a: estudio de silueta localizada sobre una copia de la capa Manta.
python prueba_manta_cresta_perfil.py ORIGINAL.png MONTAJE.ora COMPARATIVA.jpg
"""
import sys
import xml.etree.ElementTree as ET
from io import BytesIO
from zipfile import ZipFile
from PIL import Image, ImageDraw, ImageFont
import numpy as np
from scipy.ndimage import map_coordinates
from scipy.interpolate import PchipInterpolator

ref, ora, out = sys.argv[1:]
with ZipFile(ora) as z:
    stack = ET.fromstring(z.read('stack.xml')).find('stack')
    layers = [(l.attrib['name'], Image.open(BytesIO(z.read(l.attrib['src']))).convert('RGBA')) for l in stack]
    old = Image.open(BytesIO(z.read('mergedimage.png'))).convert('RGB')
assert old.size == (1320,646)
box = (433,72,686,224)
x0,y0,x1,y1=box
y,x=np.mgrid[y0:y1,x0:x1].astype(float)
# Rebajar punta y sostener el hombro derecho; no oscurecer ni sintetizar trama.
dx=[433,473,501,521,543,552,563,576,590,610,642,686]
delta=[0,0,-1,3,14,22,17,0,-13,-13,-6,0]
f=PchipInterpolator(dx,delta)(x)*np.clip((y-72)/17,0,1)*np.clip((224-y)/64,0,1)
def warp(im):
    a=np.asarray(im).astype(np.float32)
    a[:,:,:3]*=a[:,:,3:4]/255
    p=np.stack([map_coordinates(a[:,:,i],[y-f,x],order=1,mode='nearest') for i in range(4)],axis=2)
    p[:,:,:3]*=255/np.maximum(p[:,:,3:4],1e-6)
    b=im.copy()
    b.paste(Image.fromarray(np.uint8(np.clip(p+.5,0,255))), (x0,y0))
    return b
def composite(enabled):
    out=Image.new('RGBA',old.size)
    for name,l in reversed(layers):
        out=Image.alpha_composite(out,warp(l) if enabled and name=='Manta' else l)
    return np.asarray(out.convert('RGB')).astype(np.int16)
control, trial=composite(False),composite(True)
d=trial-control
mask=np.any(d,axis=2)
clip=np.zeros_like(mask);clip[y0:y1,x0:x1]=True
assert mask.sum()>500 and not (mask & ~clip).any()
a=np.asarray(old).astype(np.int16)
c=Image.fromarray(np.uint8(np.clip(a+d,0,255)))
o=Image.open(ref).convert('RGB').resize(old.size,Image.Resampling.LANCZOS)
p=Image.new('RGB',(1260,510),'#f4ede3')
draw=ImageDraw.Draw(p); font='/usr/share/fonts/truetype/dejavu/DejaVuSans'
def title(pos,t,n=19,bold=True):
    draw.text(pos,t,font=ImageFont.truetype(font+('-Bold.ttf' if bold else '.ttf'),n),fill='#302821')
title((16,10),'M1a · Cresta alta de la manta',27)
title((16,48),'Solo cambia la geometría del hombro. Sin añadir trama, grano ni sombras.',17,False)
for i,(im,nom) in enumerate(((o,'Original'),(old,'Montaje sin cambios'),(c,'Prueba de silueta'))):
    sx=16+414*i
    title((sx,82),nom)
    p.paste(im.crop((395,57,750,201)).resize((400,162),Image.Resampling.LANCZOS),(sx,109))
    p.paste(im.resize((400,196),Image.Resampling.LANCZOS),(sx,289))
p.save(out,quality=85,optimize=True)
print(int(mask.sum()),'píxeles visibles dentro del perímetro')
