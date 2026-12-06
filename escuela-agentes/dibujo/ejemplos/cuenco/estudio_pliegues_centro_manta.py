#!/usr/bin/env python3
"""Local tonal study of cloth folds, preserving existing objects and the upper tip."""
import argparse
from io import BytesIO
from pathlib import Path
from zipfile import ZipFile
from xml.etree import ElementTree as ET
import numpy as np
from PIL import Image, ImageDraw, ImageFont

def smooth(a):
    t=np.clip(a,0,1)
    return t*t*(3-2*t)

def painted_folds(cloth, depth_gain=1.0):
    a=np.asarray(cloth).copy()
    y,x=np.ogrid[:a.shape[0],:a.shape[1]]
    delta=np.zeros(a.shape[:2],dtype=float)
    # Anchor endpoints, width at tip/base, asymmetrical lit/shaded face, bend.
    folds=[
      ((627,482),(502,582),10,34,41,38,-17),
      ((657,497),(856,563),9,29,32,41,-9),
      ((258,318),(201,428),9,32,29,33,12),
      ((301,245),(205,341),9,28,29,35,-12),
      ((794,154),(755,235),9,32,28,-26,11),
    ]
    for (x0,y0),(x1,y1),w0,w1,light,depth,bend in folds:
        vx,vy=x1-x0,y1-y0
        length=np.hypot(vx,vy)
        t=((x-x0)*vx+(y-y0)*vy)/length**2
        q=np.clip(t,0,1)
        n=((y-y0)*vx-(x-x0)*vy)/length - bend*np.sin(np.pi*q)
        width=w0+(w1-w0)*smooth(q)
        envelope=smooth((t+.03)/.18)*smooth((1.08-t)/.36)*(.96+.04*np.sin(np.pi*q))
        sign=1 if depth>0 else -1
        face=light*np.exp(-((n+.25*width*sign)/(width*1.10))**2)
        valley_core=np.exp(-((n-1.08*width*sign)/(width*.90))**2)
        valley=abs(depth)*(valley_core+(depth_gain-1)*valley_core**1.5)
        support=smooth((3.0*width-abs(n))/(.65*width))
        delta+=(face-valley)*envelope*support
    excluded=((x>452)&(x<627)&(y>96)&(y<230))|(x>=885)
    delta*=~excluded
    delta*=smooth((a[:,:,3].astype(float)-180)/75)
    rgb=a[:,:,:3].astype(float)
    toned=rgb+np.clip(delta,-95,55)[:,:,None]
    a[:,:,:3]=np.uint8(np.clip(np.round(toned),0,255))
    assert np.array_equal(a[:,:,3],np.asarray(cloth)[:,:,3])
    return Image.fromarray(a)

def render(path, tip_path, depth_gain):
    with ZipFile(path) as z:
        stack=list(ET.fromstring(z.read("stack.xml")).find("stack"))
        stack=[(el.get("name"),Image.open(BytesIO(z.read(el.get("src")))).convert("RGBA"))
               for el in reversed(stack)]
    tip=Image.open(tip_path).convert("RGBA")
    cloth0=next(im for name,im in stack if name=="Manta")
    assert tip.size==cloth0.size and np.array_equal(np.asarray(tip)[:,:,3],np.asarray(cloth0)[:,:,3])
    prior=painted_folds(tip)
    new=painted_folds(tip,depth_gain)
    def compose(cloth):
        out=Image.new("RGBA",tip.size)
        for name,im in stack:out.alpha_composite(cloth if name=="Manta" else im)
        return out
    before,after=compose(prior),compose(new)
    b,c=np.asarray(before),np.asarray(after)
    ys,xs=np.where(np.any(b!=c,axis=2))
    assert len(ys)>8000 and xs.max()<885 and np.array_equal(b[97:230,453:627],c[97:230,453:627])
    assert np.all(c[:,:,:3]<=b[:,:,:3]) and np.array_equal(c[:,:,3],b[:,:,3])
    print("Pixels changed:",len(xs),"box",tuple(int(v) for v in (xs.min(),ys.min(),xs.max(),ys.max())),
          "p95 change",round(float(np.percentile(np.abs(b.astype(float)-c.astype(float)).mean(2)[ys,xs],95)),1))
    return before,after,new

def compare(original,before,after):
    width=440
    o=Image.new("RGB",(1372,627),"#f3efe6")
    d=ImageDraw.Draw(o)
    font=lambda n:ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",n)
    d.text((16,12),"Pliegues alrededor del cuenco · estudio de luz y sombra",font=font(28),fill="#322a22")
    for j,(im,label) in enumerate(zip((original,before,after),("Original · referencia","Antes · sombras suaves","Ensayo · valles más profundos"))):
        x=16+j*452; d.text((x,58),label,font=font(19),fill="#3e342a")
        for y,region in [(90,(0,0,*im.size)),(352,(126,166,1216,811) if j==0 else (88,124,882,594))]:
            crop=im.crop(region).convert("RGB")
            o.paste(crop.resize((width,round(width*crop.height/crop.width)),Image.Resampling.LANCZOS),(x,y))
    d.text((16,321),"Detalle · misma cresta, mismo grano; se oscurece solo el valle",font=font(17),fill="#51463b")
    return o

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("montage",type=Path);p.add_argument("--tip",required=True,type=Path)
    p.add_argument("--reference",required=True,type=Path);p.add_argument("--out",required=True,type=Path)
    p.add_argument("--depth-gain",type=float,default=1.8)
    args=p.parse_args();args.out.mkdir(parents=True,exist_ok=True)
    b,a,c=render(args.montage,args.tip,args.depth_gain)
    c.save(args.out/"MANTA_PLIEGUES_CENTRO_CAPA.png",optimize=True)
    with Image.open(args.reference) as im:
        compare(im,b,a).save(args.out/"MANTA_PLIEGUES_CENTRO_COMPARATIVA.jpg",quality=94,optimize=True)
if __name__=="__main__":main()
