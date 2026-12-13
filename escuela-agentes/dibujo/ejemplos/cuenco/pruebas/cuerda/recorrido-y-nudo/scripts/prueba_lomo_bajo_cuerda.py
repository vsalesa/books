"""M1b: probar la luz ancha del lomo de tela que cruza por detrás del cordel."""
from io import BytesIO
from pathlib import Path
from xml.etree import ElementTree as ET
from zipfile import ZipFile

import numpy as np
from PIL import Image, ImageDraw, ImageFont
from scipy.interpolate import PchipInterpolator

root = Path(__file__).resolve().parent
with ZipFile(root / 'CUENCO_MONTAJE_SEPIA.ora') as z:
    layer = lambda key: Image.open(BytesIO(z.read(key))).convert('RGBA')
    base = layer('mergedimage.png')
    nodes = list(ET.fromstring(z.read('stack.xml')).find('stack'))
    idx = next(i for i, n in enumerate(nodes) if n.get('name') == 'Manta')
    cloth = layer(nodes[idx].get('src'))
    src = np.array(cloth)
    dst = src.copy()
    # El hombro suave empieza arriba a la izquierda; el claro gira hacia
    # la derecha por debajo de la cuerda. No se repinta el valle ensayado.
    l,t,r,b = 167,279,309,442
    yy,xx=np.mgrid[t:b,l:r]
    rows=[279,298,321,346,363,384,409,441]
    axis=PchipInterpolator(rows,[216,220,224,225,230,238,251,260])(yy)
    reach=PchipInterpolator(rows,[16,27,26,19,21,24,20,16])(yy)
    tone=PchipInterpolator(rows,[0,16,24,23,24,21,15,0])(yy)
    d=(xx-axis)/np.where(xx<axis,reach*1.25,reach*.80)
    fade=np.maximum(0,1-(d/1.82)**2)**1.5
    shift=np.exp(-.6*d*d)*fade*tone
    original_patch=src[t:b,l:r,:3].astype(float)
    headroom=np.clip((238-original_patch.mean(axis=2))/50,0,1)
    dst[t:b,l:r,:3]=np.rint(np.clip(original_patch+(shift*headroom)[...,None],0,255)).astype('uint8')
    assert np.array_equal(dst[...,3],src[...,3])
    def render(cl):
        out=Image.new('RGBA',base.size)
        for i,n in reversed(list(enumerate(nodes))):
            assert n.get('visibility') == 'visible' and n.get('opacity')=='1.0'
            art=cl if i==idx else layer(n.get('src'))
            out.alpha_composite(art,(int(n.get('x')),int(n.get('y'))))
        return np.asarray(out).astype('int16')
    variant=np.clip(np.asarray(base).astype('int16')+render(Image.fromarray(dst))-render(cloth),0,255).astype('uint8')
mask=np.any(variant!=np.asarray(base),axis=2)
assert mask.any() and mask.sum()==mask[t:b,l:r].sum()
assert np.array_equal(variant[...,3],np.asarray(base)[...,3])
ref=Image.open(root/'original.png').convert('RGB').resize(base.size,Image.Resampling.LANCZOS)
w,h=1320,555
sheet=Image.new('RGB',(w,h),'#e8dfd3')
label=ImageDraw.Draw(sheet)
font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',17)
for i,(name,im) in enumerate(zip(['Original','Montaje de control','Prueba: luz del lomo'],[ref,base,Image.fromarray(variant)])):
    x=i*440
    label.text((x+10,8),name,font=font,fill='#382c25')
    sheet.paste(im.crop((114,267,434,477)).resize((440,289),Image.Resampling.LANCZOS),(x,35))
    sheet.paste(im.resize((440,215),Image.Resampling.LANCZOS),(x,340))
sheet.save(root/'MANTA_LOMO_BAJO_CUERDA_COMPARATIVA.jpg',quality=84,optimize=True)
print('Pixels visibles:',mask.sum())
