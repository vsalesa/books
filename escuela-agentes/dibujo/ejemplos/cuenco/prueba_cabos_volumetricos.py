"""R2a: individual curved strand profiles with alternating depth. No source pixels transferred."""
import argparse
from io import BytesIO
from zipfile import ZipFile
from xml.etree import ElementTree as ET
import numpy as np
from PIL import Image,ImageDraw
from scipy.interpolate import CubicSpline, PchipInterpolator
from scipy.spatial import cKDTree
p=argparse.ArgumentParser()
p.add_argument('ora'); p.add_argument('reference'); p.add_argument('output')
a=p.parse_args()
with ZipFile(a.ora) as z:
    layers=[(e.get('name'),Image.open(BytesIO(z.read(e.get('src')))).convert('RGBA')) for e in reversed(list(ET.fromstring(z.read('stack.xml')).find('stack')))]
key='Tramo visible del cordel'
rope=dict(layers)[key]
w,h=rope.size
assert (w,h)==(1320,646)
box=(570,205,737,284)
x0,y0,x1,y1=box
Y,X=np.mgrid[y0:y1,x0:x1]
alpha=np.asarray(rope)[:,:,3]
columns=range(565,724,5)
points=np.array([(x,np.median(np.flatnonzero(alpha[:,x]>90))) for x in columns])
assert np.isfinite(points).all()
s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(points,axis=0),axis=1))]
t=np.linspace(0,s[-1],1800)
sp=CubicSpline(s,points,axis=0)
line=sp(t); tan=sp(t,1); tan/=np.linalg.norm(tan,axis=1)[:,None]
dist,ix=cKDTree(line).query(np.c_[X.ravel(),Y.ravel()])
k=ix.reshape(X.shape)
P=line[k]; along=t[k]
q=(Y-P[...,1])*tan[k,0]-(X-P[...,0])*tan[k,1]
def smooth(v):
    v=np.clip(v,0,1); return v*v*(3-2*v)
knots=np.array([0,8,18,28,40,52,62,74,85,96,109,119,132,142,155,167,177,190,202,214,224])
knots=knots/knots[-1]*s[-1]
phase=PchipInterpolator(knots,np.arange(len(knots))*np.pi)(along)
def paint(alternate):
    original=np.asarray(rope.crop(box)).copy()
    old=original[:,:,:3].astype(float)
    tilt=.22*np.sin(along*.10)
    warp=phase+tilt
    def strand(offset,bias):
        m=np.sin(warp+offset)
        c=m*(2.45+.32*np.sin(.2*along+offset))
        # Radius and tonal roll-off belong to each strand, not the silhouette as a whole.
        radius=3.0+.26*np.sin(.22*along+offset)
        d=(q-c)/radius
        shape=np.sqrt(np.clip(1-d*d,0,1))
        highlight=np.exp(-((d+.37)/.34)**2)
        grain=2.2*np.sin(d*17+along*1.04)+1.4*np.sin(d*23+along*.74+.6*np.sin(along))
        col=148+28*shape+14*highlight+grain+bias
        return col,smooth((1-np.abs(d))/.36)
    c1,m1=strand(0,3); c2,m2=strand(np.pi,-4)
    c0=153+20*np.sqrt(np.clip(1-(q/6.6)**2,0,1))
    turn=np.cos(warp)
    up=smooth(.5+turn/.32) if alternate else np.ones_like(turn)
    # The upper strand hides and darkens the lower strand near the seam.
    both=m1*m2
    a1=(c0*(1-m2)+c2*m2)*(1-m1)+c1*m1-8*both*(1-m1)
    a2=(c0*(1-m1)+c1*m1)*(1-m2)+c2*m2-8*both*(1-m2)
    y=a1*up+a2*(1-up)
    gate=smooth((X-577)/13)*smooth((733-X)/9)*smooth((6.6-np.abs(q))/1.5)*(original[:,:,3]>0)
    original[:,:,:3]=np.round(np.clip(old+gate[:,:,None]*(y[:,:,None]+[6,-1,-8]-old),0,255)).astype('uint8')
    result=rope.copy(); result.paste(Image.fromarray(original),box)
    assert np.array_equal(np.asarray(rope)[:,:,3],np.asarray(result)[:,:,3])
    return result
def compose(override):
    out=Image.new('RGBA',(w,h))
    for name,l in layers: out.alpha_composite(override if name==key else l)
    return out.convert('RGB')
before=compose(rope)
va,vb=compose(paint(False)),compose(paint(True))
base=np.asarray(before)
for c in (va,vb):
    diff=np.any(base!=np.asarray(c),axis=2)
    yy,xx=np.where(diff)
    assert xx.min()>=578 and xx.max()<x1 and yy.min()>=y0 and yy.max()<y1
    print(diff.sum(),[xx.min(),yy.min(),xx.max(),yy.max()],base[diff].mean(),np.asarray(c)[diff].mean())
ref=Image.open(a.reference).convert('RGB').resize((w,h),Image.Resampling.LANCZOS)
out=Image.new('RGB',(1260,465),'#f2ede4'); d=ImageDraw.Draw(out)
for i,(im,lab) in enumerate(zip((ref,before,va,vb),('Original','Antes','A · un cabo siempre encima','B · alterna la profundidad'))):
    u=12+i*313; d.text((u,10),lab,fill='#282119')
    out.paste(im.resize((300,147),Image.Resampling.LANCZOS),(u,31))
    out.paste(im.crop((510,163,746,288)).resize((300,159),Image.Resampling.LANCZOS),(u,202))
    out.paste(im.crop((584,249,685,277) if i==0 else (584,226,685,254)).resize((300,83),Image.Resampling.LANCZOS),(u,377))
d.text((12,186),'Vuelta · misma escala (ampliación inferior centrada en cada cuerda)',fill='#282119')
out.save(a.output,quality=92,optimize=True)
