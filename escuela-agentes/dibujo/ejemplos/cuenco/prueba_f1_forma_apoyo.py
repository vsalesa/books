"""F5 (historical filename F1): reconstruct one toe's distal shape; original appears only in the comparison."""
import argparse
from io import BytesIO
from zipfile import ZipFile
from PIL import Image,ImageDraw
import numpy as np
from scipy.interpolate import CubicSpline
from scipy.ndimage import distance_transform_edt,gaussian_filter
p=argparse.ArgumentParser()
p.add_argument('ora'); p.add_argument('reference'); p.add_argument('output')
a=p.parse_args()
with ZipFile(a.ora) as z:
    base=Image.open(BytesIO(z.read('mergedimage.png'))).convert('RGB')
assert base.size==(1320,646)
box=(981,333,1071,406)
x0,y0,x1,y1=box
Y,X=np.mgrid[y0:y1,x0:x1]
control=np.asarray(base.crop(box),dtype=float)
# Art-directed distal silhouette, with distinct corners for the turn and the support.
def poly(pts):
    q=np.asarray(pts+[pts[0]],float)
    t=np.r_[0,np.cumsum(np.linalg.norm(np.diff(q,axis=0),axis=1))]
    outline=CubicSpline(t,q,bc_type='periodic')(np.linspace(0,t[-1],400))
    c=Image.new('L',((x1-x0)*4,(y1-y0)*4))
    ImageDraw.Draw(c).polygon([((x-x0)*4,(y-y0)*4) for x,y in outline],fill=255)
    return np.asarray(c.resize((x1-x0,y1-y0),Image.Resampling.LANCZOS))/255
def sm(t):
    t=np.clip(t,0,1);return t*t*(3-2*t)
outer=poly([(1055,339),(1043,337),(1023,340),(1005,350),(992,363),(990,377),
            (995,388),(1008,395),(1024,396),(1038,391),(1051,380),(1058,365),(1061,350)])
shape=poly([(1054,340),(1043,337),(1025,340),(1008,351),(998,363),(994,373),
            (998,384),(1008,391),(1021,391),(1032,387),(1043,376),(1052,358),(1058,347)])
# Work area fades toward the live toe roots, and excludes the neighboring toe and sandal side stitching.
gate=sm((X-988)/10)*sm((Y-345)/11)*sm((1059-X)/8)*sm((399-Y)/7)
rng=np.random.default_rng(16); n=rng.normal(size=Y.shape)
g=gaussian_filter(n,2.4); g/=g.std()
grain=.85*n+1.9*g
org=control.mean(axis=2); org=org-gaussian_filter(org,2.2)
relief=np.clip(org,-6,6)*.64
d=distance_transform_edt(shape>.50)
cap=np.exp(-((X-1019+.31*(Y-368))/18)**2-((Y-364)/8.5)**2)
ridge=np.exp(-((X-1032+.50*(Y-356))/12)**2-((Y-354)/10)**2)
skin=185+14*cap+12*sm(d/10)+grain+relief+9*ridge-14*sm((Y-377)/14)
# Repaint only exposed leather where the existing toe was withdrawn.
t=np.clip((X-992)/62,0,1)
source=np.asarray(base,dtype=float).mean(axis=2)
# Sample only the study’s own leather between the seam and the old F3, never the source illustration.
lx=939+(X-985)%28
ly=382+(Y-356+(X-985)//17)%15
leather=source[ly,lx]; leather=np.clip(leather-np.median(leather),-8,8)
bed=155-4*t+grain*.70+.75*leather+1.1*np.sin(.8*(X-.42*Y))
ell=np.exp(-((X-1016)/18)**2-((Y-(392.8-.14*(X-1017)))/3.2)**2)
def rgb(value):return value[:,:,None]+[5.5,0,-5]
def draw(detail):
    receiver=rgb(bed-12*ell)
    face=skin.copy()
    if detail:
        nail=poly([(1014,376),(1009,379),(1009,383),(1011,385),(1018,385),(1024,382),(1025,376),(1021,374)])
        join=np.exp(-((X-1024-.33*(Y-360))/12)**2-((Y-357-.12*(X-1024))/1.18)**2)
        nail_edge=np.clip(gaussian_filter(nail,1.05)-gaussian_filter(nail,2.2),-.2,.2)
        face=face-7.9*join+nail*(5.8+grain*.18)+nail_edge*18
        face+=4.0*nail*sm((Y-379)/4)
    edit=receiver*(1-shape[:,:,None])+rgb(face)*shape[:,:,None]
    opacity=gate*outer
    # Let adjoining skin on the live proximal edge fade into the new volumes.
    recover=sm((Y-(347+.42*(X-1010)))/12)
    opacity*=np.maximum(recover,sm((Y-361)/13))
    r=np.round(np.clip(control+(edit-control)*opacity[:,:,None],0,255)).astype('uint8')
    ch=np.any(control!=r,axis=2)
    assert np.all(~ch|((X>=989)&(X<=1058)&(Y>=346)&(Y<=398)))
    print('píxeles retocados',int(ch.sum()))
    out=base.copy(); out.paste(Image.fromarray(r),(x0,y0))
    return out
ref=Image.open(a.reference).convert('RGB').resize(base.size,Image.Resampling.LANCZOS)
out=Image.new('RGB',(1260,403),'#f2ede4'); pen=ImageDraw.Draw(out)
for i,(im,lab) in enumerate(zip((ref,base,draw(False),draw(True)),('Original','Antes','A · nueva silueta y apoyo','B · uña y flexión sobre A'))):
    u=12+i*313;pen.text((u,10),lab,fill='#282119')
    out.paste(im.resize((300,147),Image.Resampling.LANCZOS),(u,31))
    out.paste(im.crop((921,322,1091,408)).resize((300,152),Image.Resampling.LANCZOS),(u,210))
pen.text((12,188),'Recorte del dedo pequeño (F5) y su vecino · misma escala',fill='#282119')
pen.text((12,378),'Estudio F5 · sin modificar los dedos vecinos, la costura, el empeine ni el color global.',fill='#282119')
out.save(a.output,quality=92,optimize=True)
