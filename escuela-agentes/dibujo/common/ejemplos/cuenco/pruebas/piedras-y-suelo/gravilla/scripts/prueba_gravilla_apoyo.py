"""PG1/PG2: local underfoot gravel study. Original is only used for visual comparison."""
import argparse
from io import BytesIO
from zipfile import ZipFile
from xml.etree import ElementTree as ET
import numpy as np
from PIL import Image,ImageDraw
from scipy.ndimage import gaussian_filter
p=argparse.ArgumentParser()
p.add_argument('ora'); p.add_argument('reference'); p.add_argument('output')
a=p.parse_args()
with ZipFile(a.ora) as z:
    base=Image.open(BytesIO(z.read('mergedimage.png'))).convert('RGB')
    keep={e.get('name'):np.asarray(Image.open(BytesIO(z.read(e.get('src')))).convert('RGBA'))[:,:,3]/255
          for e in ET.fromstring(z.read('stack.xml')).iter('layer')
          if e.get('name') in ('Manta','Piedras','Pie y sandalia','Guijarros y gravilla')}
w,h=base.size
assert (w,h)==(1320,646)
box=(1022,480,1311,641)
x0,y0,x1,y1=box
Y,X=np.mgrid[y0:y1,x0:x1]
def ramp(v):
    v=np.clip(v,0,1); return v*v*(3-2*v)
gate=(ramp((X-x0)/25)*ramp((x1-X)/42)*ramp((Y-y0)/25)*ramp((y1-Y)/25))
for name in ('Manta','Piedras','Pie y sandalia'):
    gate*=1-ramp(keep[name][y0:y1,x0:x1]/.19)
gate*=1-ramp((keep['Guijarros y gravilla'][y0:y1,x0:x1]-.23)/.25)
rng=np.random.default_rng(42)
# Long bank with gaps on the free ground to the lower right of the cloth.
clusters=[(1061,568,24,8,31),(1101,558,19,10,26),(1140,542,19,13,39),
          (1175,520,13,13,31),(1203,504,13,12,25),(1214,557,25,11,45),
          (1174,590,19,12,38),(1120,599,28,8,30),(1244,581,17,10,27)]
add=np.zeros((*X.shape,2)); field=np.zeros(X.shape)
for cx,cy,sx,sy,n in clusters:
    field+=np.exp(-.5*((X-cx)**2/sx**2+(Y-cy)**2/sy**2))
    for j in range(n):
        xx=cx+rng.normal()*sx; yy=cy+rng.normal()*sy
        r=rng.uniform(.85,2.1)*np.clip(.65+(yy-485)/180, .6,1.30)
        if j<2: r*=rng.uniform(1.7,2.8)
        ang=rng.uniform(-.75,.65)
        u=((X-xx)*np.cos(ang)+(Y-yy)*np.sin(ang))/r
        v=(-(X-xx)*np.sin(ang)+(Y-yy)*np.cos(ang))/(r*rng.uniform(.49,.85))
        theta=np.arctan2(v,u)
        outline=1+.13*np.sin(3*theta+ang)+.12*np.cos(5*theta+xx)
        body=ramp((outline-np.hypot(u,v))/.46)
        fade=rng.uniform(.49,1)
        add[:,:,0]+=fade*(-9)*body
        plane=(.40*u+.91*v)
        cap=body*(5-18*ramp((plane+.14)/1.07))
        # Compact directional shadows touch the trailing foot of each visible chip.
        shadow=np.exp(-((X-xx-.26*r)/(.87*r))**2-((Y-yy-.71*r)/(.61*r))**2)
        add[:,:,1]+=fade*(cap-25*shadow*(1-body))
dust=rng.standard_normal(X.shape)
dust=.72*dust+1.9*gaussian_filter(dust,1.4)
support=gate*np.minimum(1,field/1.5)
arr=np.asarray(base,dtype=float)
def paint(value):
    rgb=arr.copy()
    rgb[y0:y1,x0:x1]+=value[:,:,None]*[.99,1.,1.02]
    rgb=np.round(np.clip(rgb,0,255)).astype('uint8')
    ch=np.any(rgb!=arr,axis=2); y,x=np.where(ch)
    assert x.min()>=x0 and x.max()<x1 and y.min()>=y0 and y.max()<y1
    assert not any(np.any(keep[k][ch]>=.19) for k in ('Manta','Piedras','Pie y sandalia'))
    print(ch.sum(),np.round(float(np.mean(rgb[ch]-arr[ch])),2))
    return Image.fromarray(rgb)
va=paint(gate*np.clip(add[:,:,0],-32,15)+support*(dust-1))
vb=paint(gate*np.clip(add[:,:,1],-32,15)+support*(dust-1))
ref=Image.open(a.reference).convert('RGB').resize(base.size,Image.Resampling.LANCZOS)
out=Image.new('RGB',(1260,403),'#f2ede4'); d=ImageDraw.Draw(out)
for i,(im,lab) in enumerate(zip((ref,base,va,vb),('Original','Antes','A · grupos sin apoyo','B · caras y apoyo individual'))):
    u=12+i*313; d.text((u,10),lab,fill='#282119')
    out.paste(im.resize((300,147),Image.Resampling.LANCZOS),(u,31))
    out.paste(im.crop((979,472,1319,640)).resize((300,148),Image.Resampling.LANCZOS),(u,202))
    out.paste(im.crop((1149,546,1299,567)).resize((300,42),Image.Resampling.LANCZOS),(u,355))
d.text((12,186),'Pedregal · encuadre y escala constantes',fill='#282119')
out.save(a.output,quality=92,optimize=True)
