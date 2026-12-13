"""M1b: probar la ensanchar solo la cara clara del pliegue."""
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
    # Cambia solo la subida clara a la izquierda; pico, eje y valle fijos.
    shoulder=PchipInterpolator([-2.8,-1.85,-1.55,-.84,-.39,0,2.7],
                                [-2.8,-1.85,-.95,-.40,-.15,0,2.7])
    def widened_d(z):
        return np.where((z<0)&(z>-1.85),shoulder(z),z)
    original_patch=src[t:b,l:r,:3].astype(float)
    headroom=np.clip((221-original_patch.mean(axis=2))/48,0,1)
    def recolor(widen):
        delta=profile(widened_d(d) if widen else d)*strength
        delta=np.where(delta>0,delta*headroom,delta)
        out=src.copy()
        out[t:b,l:r,:3]=np.rint(np.clip(original_patch+delta[...,None],0,255)).astype('uint8')
        assert np.array_equal(out[...,3],src[...,3])
        return Image.fromarray(out)
    def render(cl):
        out=Image.new('RGBA',base.size)
        for i,n in reversed(list(enumerate(nodes))):
            assert n.get('visibility') == 'visible' and n.get('opacity')=='1.0'
            art=cl if i==idx else layer(n.get('src'))
            out.alpha_composite(art,(int(n.get('x')),int(n.get('y'))))
        return np.asarray(out).astype('int16')
    orig=np.asarray(base).astype('int16')
    ctrl=render(cloth)
    prior=np.clip(orig+render(recolor(False))-ctrl,0,255).astype('uint8')
    variant=np.clip(orig+render(recolor(True))-ctrl,0,255).astype('uint8')
mask=np.any(variant!=prior,axis=2)
assert mask.any() and mask.sum()==mask[t:b,l:r].sum()
assert np.all(~mask[t:b,l:r] | ((d<0)&(d>-1.85)))
assert np.array_equal(variant[...,3],prior[...,3])
ref=Image.open(root/'original.png').convert('RGB').resize(base.size,Image.Resampling.LANCZOS)
w,h=1320,655
sheet=Image.new('RGB',(w,h),'#e8dfd3')
label=ImageDraw.Draw(sheet)
font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',17)
for i,(name,im) in enumerate(zip(['Original','Candidato previo','Prueba: hombro más ancho'],[ref,Image.fromarray(prior),Image.fromarray(variant)])):
    x=i*440
    label.text((x+10,8),name,font=font,fill='#382c25')
    sheet.paste(im.crop((114,267,434,477)).resize((440,289),Image.Resampling.LANCZOS),(x,35))
    sheet.paste(im.resize((440,215),Image.Resampling.LANCZOS),(x,340))
# Mostrar el perfil nominal, no confundirlo con una medición del original.
label.text((18,570),'Perfil diseñado: anterior (gris) y hombro más ancho (sepia)',font=font,fill='#382c25')
points=[(615+i,609-float(profile(-2.8+5.5*i/635))*.89) for i in range(636)]
label.line((615,609,1250,609),fill='#b5aa9a',width=1)
label.line(points,fill='#a59b90',width=3)
label.line([(615+i,609-float(profile(widened_d(-2.8+5.5*i/635)))*.89) for i in range(636)],fill='#664a36',width=2)
sheet.save(root/'MANTA_HOMBRO_BAJO_CUERDA_COMPARATIVA.jpg',quality=84,optimize=True)
print('Pixels visibles:',mask.sum())
