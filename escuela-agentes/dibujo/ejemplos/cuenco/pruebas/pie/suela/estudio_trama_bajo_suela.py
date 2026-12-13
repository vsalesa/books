#!/usr/bin/env python3
"""Texture-only trial. The provided reference is used only in the comparison."""
import argparse
from io import BytesIO
from pathlib import Path
from zipfile import ZipFile
from xml.etree import ElementTree as ET
import numpy as np
from PIL import Image,ImageDraw,ImageFont
from scipy.ndimage import gaussian_filter,minimum_filter

def smooth(a):
    t=np.clip(a,0,1)
    return t*t*(3-2*t)

def cloth_texture(im):
    a=np.asarray(im).copy()
    h,w=a.shape[:2]
    y,x=np.ogrid[:h,:w]
    ramp=smooth((x-936)/24)*smooth((1250-x)/30)*smooth((y-374)/20)*smooth((532-y)/22)
    ramp*=smooth((minimum_filter(a[:,:,3],size=7).astype(float)-208)/41)
    def valley(t):return 443-.20*(t-960)+14*np.exp(-((t-1080)/79)**2)
    rng=np.random.default_rng(8145)
    field=Image.new("L",(w*2,h*2),128)
    pen=ImageDraw.Draw(field)
    for transverse in (False,True):
        for _ in range(3900 if not transverse else 1800):
            u,v=rng.uniform(934,1254),rng.uniform(373,535)
            q=np.exp(-((v-valley(u))/12)**2)
            v+=.55*(valley(u)-v)*q
            if rng.random()<.20+.43*q:continue
            slope=-.27+.11*np.sin((u-950)/78)+.12*np.tanh((v-valley(u))/20)
            angle=np.arctan(slope)+rng.normal(0,.15)+(1.46 if transverse else 0)
            length=rng.uniform(1.7,8.4)*(1-.44*q)*(0.7 if transverse else 1)
            lift=rng.uniform(13,46)*(1-.49*q)*(0.55 if transverse else 1)
            sign=1 if rng.random()>.49 else -1
            pts=[(round(2*(u+length*f*np.cos(angle))),round(2*(v+length*f*np.sin(angle)+.48*f*f)))
                 for f in (-.5,0,.5)]
            pen.line(pts,fill=round(128+sign*lift),width=int(rng.choice([1,2,3,3])))
    thread=np.asarray(field.resize((w,h),Image.Resampling.LANCZOS)).astype(float)-128
    thread-=gaussian_filter(thread,3.8)
    gray=a[:,:,:3].mean(2)
    residual=gray-gaussian_filter(gray,2.1)
    mix=gaussian_filter((thread-.66*residual)*ramp,.23)
    mix-=gaussian_filter(mix,5.4)
    mix*=np.minimum(1,2*ramp)
    out=a.copy()
    out[:,:,:3]=np.clip(np.round(a[:,:,:3].astype(float)+mix[:,:,None]),0,255).astype('uint8')
    assert np.array_equal(a[:,:,3],out[:,:,3])
    return Image.fromarray(out)

def render(path):
    with ZipFile(path) as z:
        stack=list(ET.fromstring(z.read("stack.xml")).find("stack"))
        layers=[(el.get("name"),Image.open(BytesIO(z.read(el.get("src")))).convert("RGBA")) for el in reversed(stack)]
        old=Image.open(BytesIO(z.read("mergedimage.png"))).convert("RGBA")
    mantle=cloth_texture(next(layer for name,layer in layers if name=="Manta"))
    new=Image.new("RGBA",old.size)
    for name,im in layers:new.alpha_composite(mantle if name=="Manta" else im)
    b,c=np.asarray(old),np.asarray(new)
    ys,xs=np.where(np.any(b!=c,axis=2))
    assert len(ys)>2000 and 936<xs.min()<=xs.max()<1250 and 374<ys.min()<=ys.max()<532
    error=np.abs((c[:,:,:3].astype(float)-b[:,:,:3]).mean(2))
    signed=(c[:,:,:3].astype(float)-b[:,:,:3]).mean(2)
    print("visible changed",len(xs),"box",tuple(int(z) for z in (xs.min(),ys.min(),xs.max(),ys.max())),
          "p95 delta",float(np.percentile(error[ys,xs],95)),
          "max broad tonal drift",float(np.max(np.abs(gaussian_filter(signed,6)))))
    return old,new,mantle

def compare(ref,before,after):
    o=Image.new("RGB",(1372,586),"#f3efe6")
    d=ImageDraw.Draw(o)
    font=lambda n:ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",n)
    d.text((16,12),"Bajo la suela · trama irregular sin mover el pliegue",font=font(28),fill="#322a22")
    for j,(im,label) in enumerate(zip((ref,before,after),("Original · referencia","Antes · patrón regular","Ensayo · hilos interrumpidos"))):
        x=16+j*452; d.text((x,58),label,font=font(19),fill="#3e342a")
        for y,region in [(90,(0,0,*im.size)),(352,(1175,520,1705,778) if j==0 else (850,389,1260,589))]:
            crop=im.crop(region).convert("RGB")
            o.paste(crop.resize((440,round(440*crop.height/crop.width)),Image.Resampling.LANCZOS),(x,y))
    d.text((16,321),"Detalle bajo la suela · misma luz general, solo cambia la trama",font=font(17),fill="#51463b")
    return o

if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("montage",type=Path);p.add_argument("--reference",required=True,type=Path);p.add_argument("--out",required=True,type=Path)
    args=p.parse_args();args.out.mkdir(parents=True,exist_ok=True)
    b,a,c=render(args.montage)
    c.save(args.out/"MANTA_TRAMA_SUELA_CAPA.png",optimize=True)
    with Image.open(args.reference) as im:compare(im,b,a).save(args.out/"MANTA_TRAMA_SUELA_COMPARATIVA.jpg",quality=95,optimize=True)
