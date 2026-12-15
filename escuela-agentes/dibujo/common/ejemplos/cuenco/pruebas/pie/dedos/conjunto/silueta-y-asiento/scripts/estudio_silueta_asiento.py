"""Reshape visible F1/F2 in the study, before painting material. No reference pixels in the study."""
from pathlib import Path
import sys
import numpy as np
from PIL import Image,ImageDraw
from scipy.interpolate import PchipInterpolator
from scipy.ndimage import map_coordinates
base,source,out=map(Path,sys.argv[1:4]);out.mkdir(parents=True,exist_ok=True)
im=Image.open(base).convert('RGB'); a=np.asarray(im,float)
y,x=np.indices(a.shape[:2],dtype=float);X=x+876;Y=y+175
def ease(t):
    t=np.clip(t,0,1)
    return t*t*(3-2*t)
def rail(points):
    u,v=np.asarray(points).T
    return PchipInterpolator(u,v)(np.clip(X,u[0],u[-1]))
# Anchors read from registered clean exports; outlines are hypotheses, not masks
# measured from the reference. Right return is occluded by A.
old=[(970,385),(977,390),(988,390),(995,388),(1002,386),
     (1009,390),(1018,392),(1027,392),(1034,390),(1041,385),(1047,381),(1051,380)]
target=[(970,385),(977,390),(988,393),(998,391),(1005,386),
        (1011,390),(1020,393),(1027,393),(1035,390),(1041,386),(1047,383),(1051,381)]
front=rail(old);dst=rail(target)
def sample(arr,xx,yy):
    return np.stack([map_coordinates(arr[...,k],[yy-175,xx-876],order=1,mode='nearest') for k in range(3)],-1)
def paint(strength, gap, pad, contact):
    zone=ease((X-967)/7)*ease((1054-X)/7)*ease((Y-351)/13)*ease((402-Y)/5)
    n=dst-front
    dx=gap*np.exp(-((X-1003.8)/10.7)**2)*ease((Y-353)/23)*ease((399-Y)/7)
    dy=strength*n*np.exp(-((Y-front)/11)**2)+pad*np.exp(-((X-1024)/11)**2-((Y-385)/10)**2)
    z=sample(a,X-dx*zone,Y-dy*zone)
    # A restricted value mass beneath the pad, not a crisp line or a grain pass.
    bottom=front+strength*n
    m=np.exp(-((Y-bottom-1.6)/3.3)**2)*ease((Y-bottom+.15)/2.2)
    m*=.94*np.exp(-((X-984)/15)**2)+np.exp(-((X-1022)/17)**2)
    z-=(m*zone*contact)[...,None]
    mask=zone>0
    z=np.where(mask[...,None],np.uint8(np.clip(z+.5,0,255)),np.uint8(a))
    assert np.array_equal(a[~mask],z[~mask])
    assert np.array_equal(a[X>=1054],z[X>=1054])
    return z
params=[(.70,1.8,.20,0),(1.00,3.8,.28,10),(1.02,4.7,.76,18),(1.18,3.5,.34,19),(.95,3.4,.15,16)]
vals=[paint(*p) for p in params]
z=vals[-1]; iz=Image.fromarray(z)
raw=np.asarray(Image.open(source).convert('RGB'))
coords=[237.47354+1.32193154*y+.03077790*x,1222.65518+1.3210791*x-.03008875*y]
ref=np.stack([map_coordinates(raw[...,k],coords,order=1) for k in range(3)],-1)
rr=Image.fromarray(ref)
dist=np.max(abs(z.astype(float)-a),axis=-1);red=z.copy(); m=dist>=6;red[m]=(red[m]*.30+np.array([251,32,28])*.70).astype('uint8')
def panel(items,labels,box,scale,ncols):
    w=(box[2]-box[0])*scale;h=(box[3]-box[1])*scale
    o=Image.new('RGB',(ncols*w,((len(items)+ncols-1)//ncols)*(h+21)),'#f8f2eb')
    for i,(pic,title) in enumerate(zip(items,labels)):
        xx=(i%ncols)*w;yy=(i//ncols)*(h+21)
        ImageDraw.Draw(o).text((xx+7,yy+5),title,fill='#38291f')
        o.paste(pic.crop(box).resize((w,h),Image.Resampling.LANCZOS),(xx,yy+21))
    return o
key='PIE_F1_F2_SILUETA_ASIENTO'; crop=(80,153,196,231);full=(0,0,434,259)
iz.save(out/f'{key}_ESTUDIO.png')
panel([rr,im,iz,Image.fromarray(red)],['Original','958','963','Rojo / diff vs 958'],crop,4,2).save(out/f'{key}_MICRORRECORTES.png')
for box,scale,sfx in [(crop,3,'SUPERPOSICION'),(full,1,'COTEJO')]:
    panel([rr,im,iz,Image.blend(rr,im,.5),Image.blend(rr,iz,.5)],['Original','958','963','Original / 958 (50%)','Original / 963 (50%)'],box,scale,3).save(out/f'{key}_{sfx}.jpg',quality=94)
for box,scale,sfx in [(crop,3,'SERIE'),(full,1,'SERIE_PIE')]:
    panel([rr,im]+[Image.fromarray(v) for v in vals],['Original','958','959','960','961','962','963'],box,scale,3).save(out/f'{key}_{sfx}.jpg',quality=93)
for name,xx,yy in [('F1 pad',1023,389),('F1 ground',1024,396),('F2 pad',987,389),('F2 ground',989,396),('gap',1005,386)]:
    sel=(abs(X-xx)<=2)&(abs(Y-yy)<=2)
    print(name,[round(float(np.median(v[sel]@np.array([.213,.715,.072]))),1) for v in (a,ref,z)])
print('diff',int((dist>0).sum()),int(m.sum()))
