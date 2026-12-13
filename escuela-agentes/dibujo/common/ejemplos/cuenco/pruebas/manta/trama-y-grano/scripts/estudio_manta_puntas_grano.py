#!/usr/bin/env python3
"""A/B of quiet fold tips and a more physical close-up of coarse wool."""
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

def image_delta(im,delta):
    a=np.asarray(im).copy()
    a[:,:,:3]=np.clip(np.round(a[:,:,:3].astype(float)+delta[:,:,None]),0,255).astype('uint8')
    return Image.fromarray(a)

def geometry(im):
    a=np.asarray(im)
    y,x=np.ogrid[:a.shape[0],:a.shape[1]]
    alpha=a[:,:,3].astype(float)/255
    return y,x,alpha

def lower(im):
    y,x,alpha=geometry(im)
    c=np.asarray(im)[:,:,:3].mean(2)
    def norm(s):return gaussian_filter(c*alpha,s)/np.maximum(.05,gaussian_filter(alpha,s))
    sharp,wide=norm(3.2),norm(19.0)
    # The envelope is deliberately stronger at the ends than along the flanks.
    envelope=sum(a*np.exp(-((x-cx)/wx)**2-((y-cy)/wy)**2) for cx,cy,wx,wy,a in
        [(552,125,55,50,.74),(236,376,59,46,.65),(394,453,67,48,.67),(640,497,47,45,.45)])
    gate=smooth((alpha-.60)/.38)*np.minimum(envelope,1)
    return image_delta(im,gate*(-.88*(sharp-wide)-2.5))

def woven(im):
    y,x,alpha=geometry(im)
    xx=np.clip(x,110,433)
    crest=PchipInterpolator([110,152,188,234,265,299,345,395,433],
                            [410,406,391,374,393,424,439,454,462])(xx)
    dist=y-crest
    roi=smooth((x-103)/36)*smooth((454-x)/35)*smooth((y-310)/32)*smooth((503-y)/24)
    roi*=smooth((alpha-.70)/.29)
    # Two axes are warped in opposite directions, with the weft crowding into the valley.
    uu=(.87*x+.48*y+4.9*np.tanh(dist/19)+2.4*np.sin(x/12+y/9.7))/8.9
    vv=(-.57*x+.81*y+5.0*np.tanh((dist-18)/13)+2.4*np.sin(x/16.8-y/12.5))/5.6
    i,j=np.floor(uu+.5),np.floor(vv+.5)
    u,v=uu-i,vv-j
    face=(i.astype(int)+j.astype(int))%2==0
    lp=np.where(face,u,v);sp=np.where(face,v,u)
    jitter=np.sin(i*1.711+j*2.589)
    sp=sp+.061*jitter+.09*np.sin(5.8*lp+i*1.51+j*.72)
    lp=lp+.057*np.cos(i*2.46+j*.98)
    height=np.exp(-(lp/(.43+.06*jitter))**4-(sp/(.24+.055*jitter))**2)
    height*=.74+.26*np.where(face,1,.28)
    height_dark=np.exp(-(lp/.44)**4-((sp+.19)/.23)**2)
    # Short directional fibres sit on a rounded thread, not in the gap between threads.
    fibres=np.sin(53*sp+13*lp+2.2*jitter)*height
    pore=np.sin(41*lp+15*sp+i*.89)*np.sin(37*sp-11*lp+j*2.03)*height
    rnd=np.random.default_rng(501).standard_normal(height.shape)
    local=(.69+.24*np.sin(i*1.79+j*.86)+.08*np.cos(i*.72-j*2.31))*(1-.37*np.exp(-((dist-21)/12)**2))
    texture=(local*(48*height-46*height_dark+13*fibres+8*pore)+rnd*4.8)
    g=np.asarray(im)[:,:,:3].mean(2)
    delta=roi*(texture-.38*(g-gaussian_filter(g,2.1)))
    delta=(delta-gaussian_filter(delta,5.1))*np.minimum(1,2*roi)
    return image_delta(im,delta)

def study(archive,prior):
    with ZipFile(archive) as z:
        stack=list(ET.fromstring(z.read("stack.xml")).find("stack"))
        layers=[(el.get("name"),Image.open(BytesIO(z.read(el.get("src")))).convert("RGBA"))
                for el in reversed(stack)]
    base=dict(layers)["Manta"]
    before=Image.open(prior).convert("RGBA")
    assert before.size==base.size and np.array_equal(np.asarray(before)[:,:,3],np.asarray(base)[:,:,3])
    quiet=lower(before);grain=woven(quiet)
    for im in (quiet,grain):assert np.array_equal(np.asarray(before)[:,:,3],np.asarray(im)[:,:,3])
    def compose(mantle):
        out=Image.new("RGBA",base.size)
        for name,layer in layers:out.alpha_composite(mantle if name=="Manta" else layer)
        return out
    old,a,b=map(compose,(before,quiet,grain))
    for label,im,jm in [("A",old,a),("B",a,b)]:
        m,n=map(np.asarray,(im,jm));ys,xs=np.where(np.any(m!=n,axis=2))
        assert len(xs)>9000
        if label=="B":assert xs.min()>103 and xs.max()<454 and ys.min()>310 and ys.max()<503
        print(label,"changed",len(xs),"box",tuple(int(v) for v in (xs.min(),ys.min(),xs.max(),ys.max())),
            "p95 delta",float(np.percentile(np.abs(m[:,:,:3].astype(float)-n[:,:,:3]).mean(2)[ys,xs],95)))
    # Visual texture energy at the same canvas scale, in a cloth-only area.
    for label,im in [("A",a),("B",b)]:
        g=np.asarray(im.convert("L")).astype(float)
        hf=g-gaussian_filter(g,2.0)
        print(label,"grain RMS",float(np.sqrt(np.mean(hf[379:407,169:228]**2))))
    return (old,a,b),grain

def compare(ref,imgs):
    o=Image.new("RGB",(1510,720),"#f3efe6")
    d=ImageDraw.Draw(o);font=lambda n:ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",n)
    d.text((20,14),"Manta · puntas más suaves, lana con cuerpo",font=font(30),fill="#322a22")
    for j,(im,label) in enumerate(zip((ref,*imgs),("Original · referencia","Antes","A · solo suavizar puntas","B · puntas suaves y grano"))):
        sx=20+j*372;d.text((sx,63),label,font=font(17),fill="#3e342a")
        for sy,region in [(94,(0,0,*im.size)),(295,(400,82,1020,265) if not j else (290,63,742,196)),
                         (470,(195,486,508,645) if not j else (144,367,371,484))]:
            c=im.crop(region).convert("RGB")
            o.paste(c.resize((352,round(352*c.height/c.width)),Image.Resampling.LANCZOS),(sx,sy))
    d.text((20,268),"Punta alta · el claro se funde con la media tinta",font=font(17),fill="#51463b")
    d.text((20,439),"Lazada · recorte ampliado para ver el grano",font=font(17),fill="#51463b")
    return o

if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("montage",type=Path)
    p.add_argument("--prior",required=True,type=Path);p.add_argument("--reference",required=True,type=Path);p.add_argument("--out",required=True,type=Path)
    q=p.parse_args();q.out.mkdir(parents=True,exist_ok=True)
    imgs,cloth=study(q.montage,q.prior)
    cloth.save(q.out/"MANTA_PUNTAS_GRANO_CAPA.png",optimize=True)
    with Image.open(q.reference) as r:compare(r,imgs).save(q.out/"MANTA_PUNTAS_GRANO_COMPARATIVA.jpg",quality=96,optimize=True)
