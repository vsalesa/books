"""F7: continuidad de la tira delantera hasta su anclaje en la plantilla."""
from io import BytesIO
from pathlib import Path
from zipfile import ZipFile
from xml.etree import ElementTree as ET

import numpy as np
from PIL import Image, ImageDraw, ImageFont
from scipy.interpolate import PchipInterpolator
from scipy.ndimage import map_coordinates

here = Path(__file__).resolve().parent
with ZipFile(here/'CUENCO_MONTAJE_SEPIA.ora') as z:
    layer = lambda p: Image.open(BytesIO(z.read(p))).convert('RGBA')
    base = layer('mergedimage.png')
    nodes = list(ET.fromstring(z.read('stack.xml')).find('stack'))
    assert nodes[0].get('name') == 'Pie y sandalia'
    foot = layer(nodes[0].get('src'))
    src = np.asarray(foot)
    dst = src.copy()
    # Continuar el extremo existente hacia el cuero. Se conservan
    # la textura ya pintada, el ancho superior y la costura.
    l,t,r,b = 1041,369,1081,395
    y,x = np.mgrid[t:b,l:r]
    shift=PchipInterpolator([1041,1044,1047,1051,1055,1064,1074,1080],
                             [0,1.5,6,10,13,16,5,0])(x)
    gate=PchipInterpolator([369,374,379,382,386,389,392,394],
                            [0,.35,.77,1,1,.87,.23,0])(y)
    seam = 394-.28*(x-1041)
    gate *= np.clip((seam-y)/2.2,0,1)
    source_y=y-gate*shift
    colors=np.stack([map_coordinates(src[...,c].astype(float),(source_y,x),order=1)
                     for c in range(3)],axis=-1)
    dst[t:b,l:r,:3]=np.rint(colors).astype('uint8')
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
assert np.all(~mask[t:b,l:r] | (gate*shift!=0))
assert np.all(~mask[t:b,l:r] | (y<seam))
ref = Image.open(here/'original.png').convert('RGB').resize(base.size,Image.Resampling.LANCZOS)
sheet=Image.new('RGB',(1320,560),'#e8dfd3')
label=ImageDraw.Draw(sheet)
font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',17)
for i,(name,im) in enumerate(zip(['Original','Montaje de control','Prueba: inserción de la correa'],[ref,base,Image.fromarray(variant)])):
    xx=i*440
    label.text((xx+10,8),name,font=font,fill='#382c25')
    sheet.paste(im.crop((970,296,1190,443)).resize((440,294),Image.Resampling.LANCZOS),(xx,35))
    sheet.paste(im.resize((440,215),Image.Resampling.LANCZOS),(xx,345))
sheet.save(here/'PIE_CORREA_INSERCION_COMPARATIVA.jpg',quality=84,optimize=True)
print('Pixels visibles:',mask.sum())
