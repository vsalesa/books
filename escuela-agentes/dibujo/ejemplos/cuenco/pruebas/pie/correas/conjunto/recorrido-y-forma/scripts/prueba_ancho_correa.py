"""F7: estudio de ancho de la correa delantera con el empeine y suela intactos."""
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
    # Dos tramos del mismo ancho: canto interior en la cima; canto
    # exterior en la caída. No desplazar la silueta del propio pie.
    l,t,r,b=967,273,1109,384
    y,x=np.mgrid[t:b,l:r]
    fit=lambda xs,ys,z:PchipInterpolator(xs,ys)(np.clip(z,xs[0],xs[-1]))
    inner=fit([967,980,994,1009,1023,1034,1046,1050],
              [320,312,305,301,302,306,316,320],x)
    crown=fit([967,980,995,1010,1023,1035,1046,1050],
              [0,2,4,5,6,6,2,0],x)
    q=(y-inner-crown)/19
    dy=-crown*np.maximum(0,1-q*q)**2
    outer=fit([294,303,310,320,331,341,353,364,375,383],
              [1058,1065,1072,1078,1082,1082,1078,1071,1062,1053],y)
    width=fit([273,294,303,310,320,331,345,359,371,380,383],
              [0,0,4,8,12,14,15,14,13,9,0],y)
    q=(x-outer-width)/np.where(x<outer+width,width+24,15)
    dx=-width*np.maximum(0,1-q*q)**2
    # No arrastrar píxeles transparentes ni modificar la costura.
    legal=(src[t:b,l:r,3]==255)&(y<np.minimum(384,416-.27*(x-1000)))
    shift=legal & ((dx!=0)|(dy!=0))
    colors=np.stack([map_coordinates(src[...,c].astype(float),
                         (y+dy*legal,x+dx*legal),order=1) for c in range(3)],axis=-1)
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
assert np.all(~mask[t:b,l:r] | shift)
ref = Image.open(here/'original.png').convert('RGB').resize(base.size,Image.Resampling.LANCZOS)
sheet=Image.new('RGB',(1320,560),'#e8dfd3')
label=ImageDraw.Draw(sheet)
font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',17)
for i,(name,im) in enumerate(zip(['Original','Montaje de control','Prueba: ancho de la correa'],[ref,base,Image.fromarray(variant)])):
    xx=i*440
    label.text((xx+10,8),name,font=font,fill='#382c25')
    sheet.paste(im.crop((926,253,1155,406)).resize((440,294),Image.Resampling.LANCZOS),(xx,35))
    sheet.paste(im.resize((440,215),Image.Resampling.LANCZOS),(xx,345))
sheet.save(here/'PIE_CORREA_ANCHO_COMPARATIVA.jpg',quality=84,optimize=True)
print('Pixels visibles:',mask.sum())
