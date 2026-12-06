#!/usr/bin/env python3
"""Separate a low-key tonal pass from a local woven pattern."""
import argparse
from pathlib import Path
from io import BytesIO
from zipfile import ZipFile
from xml.etree import ElementTree as ET
import numpy as np
from scipy.ndimage import gaussian_filter
from scipy.interpolate import PchipInterpolator
from PIL import Image,ImageDraw,ImageFont

def smooth(a):
    t=np.clip(a,0,1)
    return t*t*(3-2*t)

def values(im):
    a=np.asarray(im).copy()
    light=a[:,:,:3].mean(2)
    s=smooth((a[:,:,3].astype(float)-140)/107)
    large=gaussian_filter(light*a[:,:,3]/255,5.3)/np.maximum(.05,gaussian_filter(a[:,:,3]/255.,5.3))
    # Preserve the finer texture, lower and bring together the broad values.
    delta=(-16-.28*(large-173))*s
    a[:,:,:3]=np.clip(np.round(a[:,:,:3].astype(float)+delta[:,:,None]),0,255).astype('uint8')
    return Image.fromarray(a)

def weave(im):
    a=np.asarray(im).copy()
    h,w=a.shape[:2];y,x=np.ogrid[:h,:w]
    xx=np.clip(x,110,433)
    crest=PchipInterpolator([110,152,188,234,265,299,345,395,433],
                            [410,406,391,374,393,424,439,454,462])(xx)
    dist=y-crest
    roi=smooth((x-120)/31)*smooth((426-x)/35)*smooth((y-310)/31)*smooth((485-y)/29)
    roi*=smooth((a[:,:,3].astype(float)-182)/70)
    u=(x-.46*dist*np.exp(-(dist/54)**2)+1.2*np.sin(x/12+y/8.1))/7.3
    v=(.54*y+.46*dist+3.1*np.tanh(dist/17)+1.4*np.sin(x/23+y/11))/5.7
    cx=np.floor(u+.5);cy=np.floor(v+.5)
    uu=u-cx;vv=v-cy
    face=(cx.astype(int)+cy.astype(int))%2==0
    long=np.where(face,uu,vv);short=np.where(face,vv,uu)
    area=.60+.27*np.sin(cx*1.831+cy*.776)+.11*np.cos(cx*.718-cy*2.613)
    area*=1-.45*np.exp(-((dist-22)/11)**2)
    bend=.078*np.cos(5*long+cx*.81+cy*.68)
    lift=29*np.exp(-((short+bend-.09)/.18)**2-(long/.43)**2)
    shadow=39*np.exp(-((short+bend+.19)/.19)**2-(long/.47)**2)
    ink=(area*(lift-shadow)-4*np.exp(-((np.abs(long)-.46)/.10)**2))*roi
    gray=a[:,:,:3].mean(2)
    pattern=ink-(gray-gaussian_filter(gray,1.9))*roi*.37
    fine=(pattern-gaussian_filter(pattern,5))*np.minimum(1,2*roi)
    a[:,:,:3]=np.clip(np.round(a[:,:,:3].astype(float)+fine[:,:,None]),0,255).astype('uint8')
    return Image.fromarray(a)

def study(archive,prior):
    with ZipFile(archive) as z:
        stack=list(ET.fromstring(z.read("stack.xml")).find("stack"))
        layers=[(el.get("name"),Image.open(BytesIO(z.read(el.get("src")))).convert("RGBA"))
                for el in reversed(stack)]
    base=dict(layers)["Manta"]
    before=Image.open(prior).convert("RGBA")
    assert before.size==base.size and np.array_equal(np.asarray(before)[:,:,3],np.asarray(base)[:,:,3])
    dark=values(before);woven=weave(dark)
    def compose(mantle):
        out=Image.new("RGBA",base.size)
        for name,layer in layers:out.alpha_composite(mantle if name=="Manta" else layer)
        return out
    for im in (dark,woven):assert np.array_equal(np.asarray(before)[:,:,3],np.asarray(im)[:,:,3])
    old,a,b=map(compose,(before,dark,woven))
    for label,im,jm in [("A",old,a),("B",a,b)]:
        m,n=map(np.asarray,(im,jm));ys,xs=np.where(np.any(m!=n,axis=2))
        assert len(xs)>9000
        if label=="B":assert xs.min()>120 and xs.max()<426 and ys.min()>310 and ys.max()<485
        print(label,"changed",len(xs),"box",tuple(int(v) for v in (xs.min(),ys.min(),xs.max(),ys.max())),
            "p95 delta",float(np.percentile(np.abs(m[:,:,:3].astype(float)-n[:,:,:3]).mean(2)[ys,xs],95)))
    return (old,a,b),woven

def samples(im,patches):
    m=np.asarray(im.convert("L")).astype(float)
    smoothm=gaussian_filter(m,4)
    return [(round(float(np.median(smoothm[y0:y1,x0:x1])),1),round(float(np.percentile(smoothm[y0:y1,x0:x1],90)-np.percentile(smoothm[y0:y1,x0:x1],10)),1)) for x0,y0,x1,y1 in patches]

def compare(ref,imgs):
    o=Image.new("RGB",(1510,575),"#f3efe6")
    d=ImageDraw.Draw(o);font=lambda n:ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",n)
    d.text((20,14),"Manta · valores más bajos, trama sin añadir brillo",font=font(30),fill="#322a22")
    for j,(im,label) in enumerate(zip((ref,*imgs),("Original · referencia","Antes · pliegue bajo la cuerda","A · solo valores de la manta","B · mismos valores y trama"))):
        sx=20+j*372;d.text((sx,63),label,font=font(17),fill="#3e342a")
        for sy,region in [(94,(0,0,*im.size)),(318,(96,335,684,688) if not j else (66,248,492,506))]:
            c=im.crop(region).convert("RGB")
            o.paste(c.resize((352,round(352*c.height/c.width)),Image.Resampling.LANCZOS),(sx,sy))
    d.text((20,285),"Recorte equivalente · misma composición y sin alterar la cuerda",font=font(17),fill="#51463b")
    return o

if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("montage",type=Path)
    p.add_argument("--prior",required=True,type=Path);p.add_argument("--reference",required=True,type=Path);p.add_argument("--out",required=True,type=Path)
    q=p.parse_args();q.out.mkdir(parents=True,exist_ok=True)
    imgs,cloth=study(q.montage,q.prior)
    cp=[(220,317,275,341),(185,374,232,398),(332,398,381,420)]
    for j,im in enumerate(imgs):print("work patch",j,samples(im,cp))
    cloth.save(q.out/"MANTA_VALORES_Y_TRAMA_CAPA.png",optimize=True)
    with Image.open(q.reference) as r:
        print("reference patches",samples(r,[(314,409,391,437),(239,505,309,544),(477,522,535,554)]))
        compare(r,imgs).save(q.out/"MANTA_VALORES_Y_TRAMA_COMPARATIVA.jpg",quality=95,optimize=True)
