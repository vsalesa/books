"""Prueba localizada F8; no utiliza píxeles de la referencia para pintar.
Uso: python prueba_suela_contacto.py ORIGINAL.png MONTAJE.ora COMPARATIVA.jpg
"""
import sys
from io import BytesIO
from zipfile import ZipFile
from PIL import Image, ImageDraw, ImageFont
import numpy as np

ref, ora, out = sys.argv[1:]
with ZipFile(ora) as z:
    base = Image.open(BytesIO(z.read('mergedimage.png'))).convert('RGB')
assert base.size == (1320,646)
a = np.asarray(base).astype(float)
y,x = np.indices(a.shape[:2])
xk = [891,900,920,940,960,980,1000,1020,1040,1060,1078]
yk = [408,414,423,427,429,429,428,425,421,416,411]
d = y-np.interp(x,xk,yk)
f = np.clip((x-895)/25,0,1)*np.clip((1076-x)/22,0,1)
amp = np.interp(x,[895,930,961,975,1005,1020,1051,1076],[0,9,15,12,16,6,11,0])
# Sombra a ras del apoyo; el tono del papel y sus fibras se conservan.
mask = np.exp(-((d-2)/2.2)**2)*(d>=0)*(d<=7)*f*amp
b = np.uint8(np.clip(np.round(a-mask[:,:,None]*[1,.98,.91]),0,255))
chg = np.any(b!=a,axis=-1)
assert chg.sum()>100 and not chg[:, :895].any() and not chg[:, 1076:].any()
assert not (chg & ((d<0)|(d>7))).any()
proof = Image.fromarray(b)
original = Image.open(ref).convert('RGB').resize(base.size, Image.Resampling.LANCZOS)
p = Image.new('RGB',(1260,545),'#f4ede3')
draw=ImageDraw.Draw(p); font='/usr/share/fonts/truetype/dejavu/DejaVuSans'
def title(pos,t,n=19,bold=True):
    draw.text(pos,t,font=ImageFont.truetype(font+('-Bold.ttf' if bold else '.ttf'),n),fill='#302821')
title((16,10),'F8 · Sombra corta bajo la suela',27)
title((16,48),'Mismo recorte y escena. Solo se cambia la franja bajo el canto; no se retocan los dedos.',17,False)
for i,(im,nom) in enumerate(((original,'Original'),(base,'Montaje sin cambios'),(proof,'Prueba de contacto'))):
    sx=16+414*i
    title((sx,82),nom)
    p.paste(im.crop((870,361,1118,463)).resize((400,165)),(sx,109))
    p.paste(im.resize((400,196)),(sx,299))
title((16,513),f'{int(chg.sum())} píxeles retocados, todos en una franja de hasta 7 px por debajo del canto.',17,False)
p.save(out,quality=85,optimize=True)
print(int(chg.sum()))
