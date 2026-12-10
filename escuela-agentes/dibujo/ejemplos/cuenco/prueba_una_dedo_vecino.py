"""Reproduce the isolated nail test, without sampling the original for paint.
Usage: python prueba_una_dedo_vecino.py original.png CUENCO_MONTAJE_SEPIA.ora
"""
import sys
from io import BytesIO
from zipfile import ZipFile
from PIL import Image, ImageDraw
import numpy as np
from scipy.ndimage import gaussian_filter

ref = Image.open(sys.argv[1]).convert("RGB")
with ZipFile(sys.argv[2]) as ora:
    master = Image.open(BytesIO(ora.read("mergedimage.png"))).convert("RGB")
ref=ref.resize(master.size,Image.Resampling.LANCZOS)
box=(963,372,989,392)
x0,y0,x1,y1=box
y,x=np.mgrid[y0:y1,x0:x1].astype(float)
def stroke(points, width):
    """Cubic brush path with pressure taper at either end."""
    s=np.linspace(0,1,80)
    a,b,c,d=np.asarray(points)
    curve=(1-s[:,None])**3*a+3*(1-s[:,None])**2*s[:,None]*b+3*(1-s[:,None])*s[:,None]**2*c+s[:,None]**3*d
    out=np.zeros_like(x)
    for (px,py),t in zip(curve,s):
        pressure=np.sin(np.pi*t)**.60
        out=np.maximum(out,pressure*np.exp(-((x-px)**2+(y-py)**2)/(2*(width*(.58+.42*pressure))**2)))
    return out

# Planar lift, the soft curved toe-facing edge and its partial left corner.
plane=np.exp(-(((x-976)+.40*(y-380))/5.2)**2-((y-380)/3.1)**2)
rim=stroke([(968,382),(972,382.4),(977.5,385.7),(982.5,384.2)],.55)
corner=stroke([(982.5,384.2),(984.0,383.0),(984.6,381.0),(985.0,378.7)],.60)
lift=stroke([(969.5,381.5),(972,381.4),(977.3,384.1),(981.8,383.5)],.65)
weight=gaussian_filter(8.5*plane-21*rim-10*corner+10*lift,.36)
before=np.asarray(master)
out=before.copy()
out[y0:y1,x0:x1]=np.rint(np.clip(before[y0:y1,x0:x1].astype(float)+weight[:,:,None]*[1,.98,.95],0,255)).astype('uint8')
changed=np.any(out!=before,axis=2)
assert 0 < changed.sum() == changed[y0:y1,x0:x1].sum()
variant=Image.fromarray(out)
print('Pixels changed:',changed.sum())
panel=Image.new('RGB',(1260,470),'#f4ede0')
draw=ImageDraw.Draw(panel)
for i,(label,im) in enumerate(zip(('ORIGINAL','MONTAJE VIGENTE','ENSAYO: BORDE PARCIAL DE LA UÑA'),(ref,master,variant))):
    left=420*i
    draw.text((left+8,8),label,fill='#30251f')
    crop=im.crop((923,345,1028,414)).resize((420,276),Image.Resampling.LANCZOS)
    panel.paste(crop,(left,27))
    panel.paste(im.resize((418,148),Image.Resampling.LANCZOS),(left+1,310))
panel.save('PIE_DEDO_VECINO_UNA_COMPARATIVA.jpg',quality=90,optimize=True)
