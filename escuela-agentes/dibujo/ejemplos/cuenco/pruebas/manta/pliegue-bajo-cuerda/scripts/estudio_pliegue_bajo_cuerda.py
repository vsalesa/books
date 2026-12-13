#!/usr/bin/env python3
"""Study the asymmetric fold under the rope, using manually placed value planes."""
import argparse
from pathlib import Path
from io import BytesIO
from zipfile import ZipFile
from xml.etree import ElementTree as ET
import numpy as np
from scipy.interpolate import PchipInterpolator
from PIL import Image,ImageDraw,ImageFont

def smooth(a):
    t=np.clip(a,0,1)
    return t*t*(3-2*t)

def shade(cloth):
    a=np.asarray(cloth).copy()
    h,w=a.shape[:2];y,x=np.ogrid[:h,:w]
    xx=np.clip(x,110,433)
    knots=[110,152,188,234,265,299,345,395,433]
    crest=PchipInterpolator(knots,[410,406,391,374,393,424,439,454,462])(xx)
    wid=PchipInterpolator(knots,[8,17,19,12,17,21,28,30,31])(xx)
    strength=PchipInterpolator(knots,[0,.35,.72,1,.95,.93,.82,.59,0])(xx)
    t=y-crest
    light=(27*np.exp(-((t+4)/(wid*.64))**2)+11*np.exp(-((t+10)/(wid*1.35))**2))
    down=39*np.exp(-((t-wid*.66)/(wid*.64+3))**2)
    mid=12*np.exp(-((t-wid*1.20)/(wid*.88))**2)
    behind=17*np.exp(-((t+wid*1.04)/(wid*.83+3))**2)
    # Fade at the existing cloth boundary; do not touch fringe or alpha.
    support=smooth((x-110)/21)*smooth((433-x)/22)*smooth((y-310)/16)*smooth((492-y)/25)
    support*=smooth((a[:,:,3].astype(float)-190)/62)
    delta=(light-down-mid-behind)*strength*support
    # Return of the same fold above the rope: narrower where it turns,
    # visible in two pieces because the existing rope occludes the middle.
    yk=np.clip(y,275,389)
    arm=PchipInterpolator([275,299,327,353,375,389],[350,321,286,256,238,235])(yk)
    aw=PchipInterpolator([275,315,353,389],[15,26,23,11])(yk)
    at=x-arm
    joined=(27*np.exp(-((at+5)/(aw*.70))**2)-37*np.exp(-((at-aw*.70)/(aw*.85))**2)
            +8*np.exp(-((at+aw*.64)/(aw*.90))**2))
    arm_mask=smooth((y-275)/38)*smooth((389-y)/27)*smooth((x-197)/23)*smooth((403-x)/36)
    arm_mask*=smooth((a[:,:,3].astype(float)-190)/62)
    delta+=joined*arm_mask
    a[:,:,:3]=np.clip(np.round(a[:,:,:3].astype(float)+delta[:,:,None]),0,255).astype('uint8')
    assert np.array_equal(a[:,:,3],np.asarray(cloth)[:,:,3])
    return Image.fromarray(a)

def study(archive,prior):
    with ZipFile(archive) as z:
        stack=list(ET.fromstring(z.read("stack.xml")).find("stack"))
        layers=[(el.get("name"),Image.open(BytesIO(z.read(el.get("src")))).convert("RGBA"))
                for el in reversed(stack)]
    base=dict(layers)["Manta"]
    before=Image.open(prior).convert("RGBA")
    assert before.size==base.size and np.array_equal(np.asarray(before)[:,:,3],np.asarray(base)[:,:,3])
    mod=np.asarray(shade(base))
    a=np.asarray(before).copy()
    yy,xx=np.ogrid[:a.shape[0],:a.shape[1]]
    blend=smooth((xx-105)/22)*smooth((440-xx)/20)*smooth((yy-274)/20)*smooth((506-yy)/18)
    a[:,:,:3]=np.uint8(np.round(a[:,:,:3]*(1-blend[:,:,None])+mod[:,:,:3]*blend[:,:,None]))
    result=Image.fromarray(a)
    def compose(mantle):
        out=Image.new("RGBA",base.size)
        for name,layer in layers:out.alpha_composite(mantle if name=="Manta" else layer)
        return out
    old,new=map(compose,(before,result))
    m,n=map(np.asarray,(old,new));ys,xs=np.where(np.any(m!=n,axis=2))
    assert np.array_equal(a[:,:,3],np.asarray(before)[:,:,3]) and len(xs)>9000
    assert xs.min()>105 and xs.max()<440 and ys.min()>274 and ys.max()<506
    print("changed",len(xs),"box",tuple(int(v) for v in (xs.min(),ys.min(),xs.max(),ys.max())),
          "p95 delta",float(np.percentile(np.abs(m[:,:,:3].astype(float)-n[:,:,:3]).mean(2)[ys,xs],95)))
    return old,new,result

def compare(ref,b,a):
    o=Image.new("RGB",(1372,627),"#f3efe6")
    d=ImageDraw.Draw(o);font=lambda n:ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",n)
    d.text((16,12),"Bajo la cuerda · el pliegue gira sin seguir la lazada",font=font(28),fill="#322a22")
    for j,(im,label) in enumerate(zip((ref,b,a),("Original · referencia","Antes · pliegues centrales","Ensayo · lomo y valle oblicuos"))):
        sx=16+j*452; d.text((sx,58),label,font=font(19),fill="#3e342a")
        for sy,region in [(90,(0,0,*im.size)),(352,(50,297,740,700) if j==0 else (38,220,530,520))]:
            c=im.crop(region).convert("RGB")
            o.paste(c.resize((440,round(440*c.height/c.width)),Image.Resampling.LANCZOS),(sx,sy))
    d.text((16,321),"Recorte equivalente · no se repintan la cuerda, los flecos ni la textura",font=font(17),fill="#51463b")
    return o

if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("montage",type=Path)
    p.add_argument("--prior",required=True,type=Path);p.add_argument("--reference",required=True,type=Path);p.add_argument("--out",required=True,type=Path)
    q=p.parse_args();q.out.mkdir(parents=True,exist_ok=True)
    b,a,c=study(q.montage,q.prior)
    c.save(q.out/"MANTA_PLIEGUE_BAJO_CUERDA_CAPA.png",optimize=True)
    with Image.open(q.reference) as r:compare(r,b,a).save(q.out/"MANTA_PLIEGUE_BAJO_CUERDA_COMPARATIVA.jpg",quality=95,optimize=True)
