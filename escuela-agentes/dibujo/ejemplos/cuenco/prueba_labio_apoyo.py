"""C4c: model the overturned lip and discontinuous contact without reference pixels."""
import argparse
from io import BytesIO
from zipfile import ZipFile
from xml.etree import ElementTree as ET
import numpy as np
from PIL import Image, ImageDraw
from scipy.interpolate import PchipInterpolator
from scipy.ndimage import gaussian_filter1d

p=argparse.ArgumentParser()
p.add_argument('ora'); p.add_argument('reference'); p.add_argument('output')
args=p.parse_args()
with ZipFile(args.ora) as z:
    base=Image.open(BytesIO(z.read('mergedimage.png'))).convert('RGB')
    layers={l.attrib['name']:np.asarray(Image.open(BytesIO(z.read(l.attrib['src']))).convert('RGBA'),dtype=float)/255
            for l in ET.fromstring(z.read('stack.xml')).iter('layer')
            if l.attrib['name'] in ('Cuenco','Manta','Tramo visible del cordel','Tramo posterior del cordel','Pie y sandalia','Piedras')}
w,h=base.size
assert (w,h)==(1320,646)
Y,X=np.indices((h,w),dtype=float)
wood=layers['Cuenco'][:,:,3]
edge=np.max(np.where(wood>.52,Y,0),axis=0)
edge=gaussian_filter1d(edge,1.8)
x=np.arange(w)
knots=[425,448,481,517,554,580,609,636,674,709,741,770,802,827,852]
def curve(v): return PchipInterpolator(knots,v)(np.clip(x,knots[0],knots[-1]))[None,:]
gate=curve([0,.42,.90,1,1,1,1,1,1,1,1,.91,.72,.45,0]) * ((X>=425)&(X<=852))
# Apparent thickness and local loss of the lip, not a second line or cut-out.
rim=curve([2,4,5,4,7,5,4,7,4,5,6,3,5,4,2])
irregular=.62*np.sin(x*.116)+.34*np.sin(x*.237+1.2)
depth=edge[None,:]-Y+irregular[None,:]
t=depth/rim
protect=np.prod([1-layers[name][:,:,3] for name in ('Tramo visible del cordel','Tramo posterior del cordel','Pie y sandalia','Piedras')],axis=0)
def bell(y,c,s): return np.exp(-.5*((y-c)/s)**2)
shade=curve([0,8,13,16,13,24,17,25,17,21,19,15,12,10,0])
# Darken the rim band, gently turn the wood under itself, retain the underlying grain.
turn=gate*wood*protect*(-shade*bell(t,.46,.62)-5*bell(t,1.3,1.05)+curve([0,1,2,2,3,2,5,2,3,4,1,3,2,1,0])*bell(t,2.25,.36))
contact=curve([0,13,20,13,0,24,8,28,5,20,21,8,18,6,0])
width=curve([1,1.3,1.5,2.4,1.1,2.6,2.0,2.1,1.8,2.2,2.5,1.3,1.8,1.3,1])
occ=-gate*protect*(1-wood)*layers['Manta'][:,:,3]*contact*bell(depth,-1.7,width)
# Match the movement to the existing pigment, no blur, no samples from original.
before=np.asarray(base,dtype=float)
def paint(value):
    rgb=np.round(np.clip(before+value[:,:,None]*np.array([.99,1.,1.02]),0,255)).astype('uint8')
    changed=np.any(rgb!=before,axis=2)
    assert not np.any(changed & ((X<425)|(X>852)|(Y<405)|(Y>519)))
    assert not np.any(changed & (protect<.005))
    print(int(changed.sum()))
    return Image.fromarray(rgb)
a,b=paint(turn),paint(turn+occ)
ref=Image.open(args.reference).convert('RGB').resize(base.size,Image.Resampling.LANCZOS)
lab=['Original','Antes','A · vuelta del labio','B · labio y bolsa de apoyo']
canvas=Image.new('RGB',(1260,407),'#f2ede4')
d=ImageDraw.Draw(canvas)
for i,(im,label) in enumerate(zip((ref,base,a,b),lab)):
    u=12+i*313
    d.text((u,10),label,fill='#26201a')
    canvas.paste(im.resize((300,147),Image.Resampling.LANCZOS),(u,31))
    canvas.paste(im.crop((420,433,854,516)).resize((300,57),Image.Resampling.LANCZOS),(u,205))
    canvas.paste(im.crop((518,472,704,512)).resize((300,65),Image.Resampling.LANCZOS),(u,291))
d.text((12,186),'Boca completa · misma escala',fill='#26201a')
d.text((12,272),'Recorte central · mismo encuadre',fill='#26201a')
d.text((12,376),'C4c · contorno intacto; gradientes locales. Original solo en comparativa.',fill='#26201a')
canvas.save(args.output,quality=91,optimize=True)
