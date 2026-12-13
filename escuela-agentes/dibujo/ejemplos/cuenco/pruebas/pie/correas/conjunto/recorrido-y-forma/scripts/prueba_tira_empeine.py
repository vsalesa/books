"""Prueba F7: ensanchar el borde interior del giro. El original solo se muestra."""
from pathlib import Path
from io import BytesIO
from zipfile import ZipFile
from xml.etree import ElementTree as ET

import numpy as np
from PIL import Image, ImageDraw, ImageFont
from scipy.interpolate import PchipInterpolator
from scipy.ndimage import map_coordinates

root = Path(__file__).resolve().parent
with ZipFile(root / 'CUENCO_MONTAJE_SEPIA.ora') as z:
    layer = lambda name: Image.open(BytesIO(z.read(name))).convert('RGBA')
    base = layer('mergedimage.png')
    stack = list(ET.fromstring(z.read('stack.xml')).find('stack'))
    assert stack[0].attrib['name'] == 'Pie y sandalia'
    foot = layer(stack[0].attrib['src'])
    under = Image.new('RGBA', base.size)
    for node in reversed(stack[1:]):
        p = node.attrib
        assert p['visibility'] == 'visible' and p['opacity'] == '1.0'
        under.alpha_composite(layer(p['src']), (int(p['x']), int(p['y'])))

left, top, right, bottom = 1028, 297, 1084, 369
y, x = np.mgrid[top:bottom, left:right]
rows = [297, 305, 312, 320, 330, 340, 350, 360, 368]
edge = PchipInterpolator(rows, [1041,1047,1052,1055,1058,1057,1055,1051,1048])(y)
extra = PchipInterpolator(rows, [0,2,5,8,10,10,8,4,0])(y)
# El desplazamiento es máximo en el canto que se mueve. Se disipa
# hacia la piel y antes de llegar al canto opuesto, que queda fijo.
distance = (x - (edge - extra)) / np.where(x < edge - extra, 5, 14)
weight = np.maximum(0, 1 - distance**2)**2
src_x = x + extra*weight
arr = np.array(foot)
pixels = [map_coordinates(arr[...,k].astype(float), (y, src_x), order=1)
          for k in range(3)]
out = arr.copy()
out[top:bottom,left:right,:3] = np.rint(np.stack(pixels, axis=-1)).astype('uint8')
assert np.array_equal(out[...,3], arr[...,3])
before = np.asarray(Image.alpha_composite(under, foot)).astype('int16')
after = np.asarray(Image.alpha_composite(under, Image.fromarray(out))).astype('int16')
v = np.clip(np.asarray(base).astype('int16') + after - before, 0, 255).astype('uint8')
mask = np.any(v != np.asarray(base), axis=2)
assert mask.any() and mask.sum() == mask[top:bottom,left:right].sum()
variant = Image.fromarray(v)
ref = Image.open(root / 'original.png').convert('RGB').resize(base.size, Image.Resampling.LANCZOS)
w, h = 1320, 597
board = Image.new('RGB',(w,h),'#e8dfd3')
d = ImageDraw.Draw(board)
font = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 17)
for i,(label,im) in enumerate(zip(['Original','Montaje de control','Prueba: giro más ancho'],[ref,base,variant])):
    xx=i*440
    d.text((xx+11,8),label,font=font,fill='#382c25')
    board.paste(im.crop((905,220,1125,385)).resize((440,330),Image.Resampling.LANCZOS),(xx,37))
    board.paste(im.resize((440,215),Image.Resampling.LANCZOS),(xx,382))
board.save(root / 'PIE_TIRA_EMPEINE_COMPARATIVA.jpg',quality=84,optimize=True)
print('Pixels modificados:',int(mask.sum()))
