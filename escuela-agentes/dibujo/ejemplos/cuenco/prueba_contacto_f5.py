"""F5: sombra de contacto debajo del dedo pequeño, sin cambiar anatomía."""
from io import BytesIO
from pathlib import Path
from zipfile import ZipFile
from xml.etree import ElementTree as ET

import numpy as np
from PIL import Image, ImageDraw, ImageFont
from scipy.interpolate import PchipInterpolator

here = Path(__file__).resolve().parent
with ZipFile(here/'CUENCO_MONTAJE_SEPIA.ora') as z:
    layer = lambda p: Image.open(BytesIO(z.read(p))).convert('RGBA')
    base = layer('mergedimage.png')
    nodes = list(ET.fromstring(z.read('stack.xml')).find('stack'))
    assert nodes[0].get('name') == 'Pie y sandalia'
    foot = layer(nodes[0].get('src'))
    src = np.asarray(foot)
    dst = src.copy()
    l,t,r,b = 992,390,1025,404
    y,x = np.mgrid[t:b,l:r]
    edge = PchipInterpolator([992,996,1001,1007,1013,1019,1024],[393,395,397,398,398,396,393])(x)
    d = y-edge
    taper = np.maximum(0, 1-((x-1008)/16)**2)**1.4
    shade = 32*taper*np.where(d>=0,(1-np.exp(-2*np.maximum(d,0)))*np.exp(-.32*np.maximum(d,0)),0)
    # No tinta sobre el dedo: la máscara arranca bajo su borde,
    # desaparece antes de la costura y conserva los valores del cuero.
    dst[t:b,l:r,:3] = np.rint(np.clip(src[t:b,l:r,:3].astype(float)-shade[...,None],0,255)).astype('uint8')
    assert np.array_equal(dst[...,3],src[...,3])
    under = Image.new('RGBA',base.size)
    for n in reversed(nodes[1:]):
        assert n.get('visibility') == 'visible' and n.get('opacity')=='1.0'
        under.alpha_composite(layer(n.get('src')),(int(n.get('x')),int(n.get('y'))))
    control = np.asarray(Image.alpha_composite(under,foot)).astype('int16')
    result = np.asarray(Image.alpha_composite(under,Image.fromarray(dst))).astype('int16')
a = np.asarray(base)
variant = np.clip(a.astype('int16')+result-control,0,255).astype('uint8')
mask = np.any(variant != a,axis=2)
assert mask.any() and mask.sum() == mask[t:b,l:r].sum()
assert np.all(~mask[t:b,l:r] | (d>=0))
ref = Image.open(here/'original.png').convert('RGB').resize(base.size,Image.Resampling.LANCZOS)
sheet=Image.new('RGB',(1320,560),'#e8dfd3')
label=ImageDraw.Draw(sheet)
font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',17)
for i,(name,im) in enumerate(zip(['Original','Montaje de control','Prueba: apoyo del dedo pequeño'],[ref,base,Image.fromarray(variant)])):
    xx=i*440
    label.text((xx+10,8),name,font=font,fill='#382c25')
    sheet.paste(im.crop((890,323,1110,470)).resize((440,294),Image.Resampling.LANCZOS),(xx,35))
    sheet.paste(im.resize((440,215),Image.Resampling.LANCZOS),(xx,345))
sheet.save(here/'PIE_DEDO_PEQUENO_CONTACTO_COMPARATIVA.jpg',quality=84,optimize=True)
print('Pixels visibles:',mask.sum())
