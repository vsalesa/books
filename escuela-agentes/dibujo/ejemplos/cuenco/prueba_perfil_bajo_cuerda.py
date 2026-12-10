"""M1b: probar la perfil continuo de tres valores en el pliegue bajo la cuerda."""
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
    # Una sola sección de valor, transportada por un eje curvo.
    # En el original, el hombro es ancho y el descenso a la derecha breve.
    l,t,r,b = 147,276,370,449
    yy,xx=np.mgrid[t:b,l:r]
    rows=[276,292,320,344,358,375,401,428,448]
    axis=PchipInterpolator(rows,[216,226,233,238,240,246,254,265,280])(yy)
    reach=PchipInterpolator(rows,[23,26,27,22,18,19,23,26,28])(yy)
    strength=PchipInterpolator(rows,[0,.56,.81,.92,1,1,.80,.36,0])(yy)
    d=np.clip((xx-axis)/reach,-2.8,2.7)
    profile=PchipInterpolator([-2.8,-1.85,-.95,-.40,0,.26,.56,.91,1.31,1.89,2.7],
                              [0,-5,6,26,34,25,0,-23,-29,-11,0])
    shift=profile(d)*strength
    original_patch=src[t:b,l:r,:3].astype(float)
    headroom=np.clip((221-original_patch.mean(axis=2))/48,0,1)
    shift=np.where(shift>0,shift*headroom,shift)
    dst[t:b,l:r,:3]=np.rint(np.clip(original_patch+shift[...,None],0,255)).astype('uint8')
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
w,h=1320,655
sheet=Image.new('RGB',(w,h),'#e8dfd3')
label=ImageDraw.Draw(sheet)
font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',17)
for i,(name,im) in enumerate(zip(['Original','Montaje de control','Prueba: hombro, giro y valle'],[ref,base,Image.fromarray(variant)])):
    x=i*440
    label.text((x+10,8),name,font=font,fill='#382c25')
    sheet.paste(im.crop((114,267,434,477)).resize((440,289),Image.Resampling.LANCZOS),(x,35))
    sheet.paste(im.resize((440,215),Image.Resampling.LANCZOS),(x,340))
# Mostrar el perfil nominal, no confundirlo con una medición del original.
label.text((18,570),'Sección diseñada (no medición): subida ancha, giro corto y valle',font=font,fill='#382c25')
points=[(615+i,609-float(profile(-2.8+5.5*i/635))*.89) for i in range(636)]
label.line((615,609,1250,609),fill='#b5aa9a',width=1)
label.line(points,fill='#664a36',width=3)
sheet.save(root/'MANTA_PERFIL_BAJO_CUERDA_COMPARATIVA.jpg',quality=84,optimize=True)
print('Pixels visibles:',mask.sum())
