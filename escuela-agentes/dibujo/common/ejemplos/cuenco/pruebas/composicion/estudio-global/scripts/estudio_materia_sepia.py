#!/usr/bin/env python3
"""Separate two materials on the verified editable sepia study."""
import argparse
from io import BytesIO
from pathlib import Path
from zipfile import ZipFile
from xml.etree import ElementTree as ET
import numpy as np
from scipy.ndimage import gaussian_filter
from PIL import Image,ImageDraw,ImageFont

def ramp(x):
    t=np.clip(x,0,1)
    return t*t*(3-2*t)

def base(im):
    a=np.asarray(im).copy()
    y,x=np.ogrid[:a.shape[0],:a.shape[1]]
    g=a[:,:,:3]@np.array([.299,.587,.114])
    alpha=a[:,:,3]/255
    return a,y,x,g,alpha

def modify(a,fx):
    result=a.copy()
    result[:,:,:3]=np.clip(np.round(a[:,:,:3].astype(float)+fx[:,:,None]),0,255).astype('uint8')
    return Image.fromarray(result)

def wool(im):
    a,y,x,g,alpha=base(im)
    mask=ramp((x-83)/32)*ramp((1140-x)/54)*ramp((395-y)/33)*ramp((y-86)/24)*ramp((alpha-.72)/.25)
    fold_a=19*np.tanh((x-535+.24*(y-188))/34)
    fold_b=13*np.tanh((y-265+.18*(x-794))/24)
    u=(.83*x+.55*y+fold_a+fold_b+1.6*np.sin(x/16+y/9))/7.3
    v=(-.49*x+.86*y+.37*fold_a-.62*fold_b+1.8*np.sin(x/13-y/16))/5.8
    i,j=np.floor(u+.5),np.floor(v+.5)
    uu,vv=u-i,v-j
    over=(i.astype(int)+j.astype(int))%2==0
    long=np.where(over,uu,vv);short=np.where(over,vv,uu)
    bend=.11*np.sin(long*6.4+i*.83+j*.56)
    fast=np.sin(43*(short+bend)+12*long+i*1.63+j*.72)
    body=np.exp(-(long/.39)**4-((short+bend-.015)/.23)**2)
    shade=np.exp(-(long/.43)**4-((short+bend+.20)/.22)**2)
    local=(.63+.27*np.sin(i*1.94+j*.87)+.09*np.cos(i*.72-j*2.31))
    local*=.80+.20*np.sin((y+.22*x)/21+0.7)
    rng=np.random.default_rng(1284)
    detail=local*(43*body-42*shade+7*fast*body)+rng.normal(0,2.4,g.shape)
    raw=mask*(detail-.64*(g-gaussian_filter(g,2)))
    fx=(raw-gaussian_filter(raw,5))*np.minimum(1,2*mask)
    return modify(a,fx)

def wood(im):
    a,y,x,g,alpha=base(im)
    mask=ramp((y-244)/45)*ramp((alpha-.69)/.29)*ramp((x-405)/32)*ramp((875-x)/38)
    # Slow ramp from rim toward the body. Project the oblique fibre along the curved bowl.
    dx=x-655.
    f=y+.25*dx-.0010*dx*dx+5*np.sin(dx/57+y/73)+2.25*np.sin(dx/21+y/39)
    # Lanes have independent widths and broken lengths in both directions.
    yr=f/5.15
    lane=np.floor(yr+.5)
    cent=yr-lane+.19*np.sin(lane*1.735)+.07*np.sin(x/17+lane)
    rng=np.random.default_rng(621)
    sharp=3.0+2.6*(.5+.5*np.sin(lane*3.189))
    thread=-17*np.exp(-((cent+.085)*sharp)**2)+10*np.exp(-((cent-.14)*3.9)**2)
    cut=ramp((np.sin(x/19+lane*2.39)+.30)/1.30)
    second=7*np.sin(.58*f+.74*np.sin(x/31+y/96))
    pools=.60+.33*np.sin(.059*y+.029*x)+.07*np.cos(.17*x-.10*y)
    fibre=gaussian_filter(rng.standard_normal(g.shape),(.40,1.8))
    raw=mask*((thread*(.22+.78*cut)+second*.69)*(.50+pools*.65)+fibre*10.0-.54*(g-gaussian_filter(g,3)))
    fx=(raw-gaussian_filter(raw,9))*np.minimum(1,2*mask)
    return modify(a,fx)

def build(path):
    with ZipFile(path) as z:
        stack=list(ET.fromstring(z.read("stack.xml")).find("stack"))
        layers=[(el.get("name"),Image.open(BytesIO(z.read(el.get("src")))).convert("RGBA")) for el in reversed(stack)]
        old=Image.open(BytesIO(z.read("mergedimage.png"))).convert("RGBA")
    source=dict(layers);mc,bc=wool(source["Manta"]),wood(source["Cuenco"])
    assert np.array_equal(np.asarray(mc)[395:],np.asarray(source["Manta"])[395:])
    for name,val in [("Manta",mc),("Cuenco",bc)]:assert np.array_equal(np.asarray(val)[:,:,3],np.asarray(source[name])[:,:,3])
    def compose(replacements):
        dst=Image.new("RGBA",old.size)
        for key,im in layers:dst.alpha_composite(replacements.get(key,im))
        return dst
    assert np.array_equal(np.asarray(compose({})),np.asarray(old))
    a=compose({"Manta":mc})
    b=compose({"Manta":mc,"Cuenco":bc})
    for label,lo,hi in [("A",old,a),("B",a,b)]:
        m,n=np.asarray(lo),np.asarray(hi);ys,xs=np.where(np.any(m!=n,axis=2))
        assert len(xs)>13000
        if label=="A":assert ys.max()<395
        print(label,len(xs),(int(xs.min()),int(ys.min()),int(xs.max()),int(ys.max())),float(np.percentile(np.abs(m[:,:,:3].astype(float)-n[:,:,:3]).mean(2)[ys,xs],95)))
    return (old,a,b),mc,bc

def compare(ref,imgs):
    o=Image.new("RGB",(1510,705),"#f9f4ed")
    d=ImageDraw.Draw(o);font=lambda n:ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",n)
    d.text((20,14),"Dos materiales en sepia · lana arriba, veta en el cuenco",font=font(29),fill="#322a22")
    for j,(im,label) in enumerate(zip((ref,*imgs),("Original · referencia","Antes · estudio sepia","A · solo trama de la manta","B · manta y veta del cuenco"))):
        sx=20+j*372;d.text((sx,63),label,font=font(17),fill="#3e342a")
        for sy,region in [(94,(0,0,*im.size)),(308,(450,95,1370,267) if not j else (326,74,993,203)),
                         (440,(554,277,1208,644) if not j else (410,206,882,474))]:
            c=im.crop(region).convert("RGB")
            o.paste(c.resize((352,round(352*c.height/c.width)),Image.Resampling.LANCZOS),(sx,sy))
    d.text((20,278),"Trama alta · se conserva la franja baja",font=font(17),fill="#51463b")
    d.text((20,412),"Madera · la veta se curva en torno al cuerpo sin cambiar la iluminación",font=font(17),fill="#51463b")
    return o

if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("montage",type=Path)
    p.add_argument("--reference",required=True,type=Path);p.add_argument("--out",required=True,type=Path)
    q=p.parse_args();q.out.mkdir(parents=True,exist_ok=True)
    imgs,m,c=build(q.montage)
    m.save(q.out/"MANTA_TRAMA_ALTA_SEPIA_CAPA.png",optimize=True)
    c.save(q.out/"CUENCO_VETA_SEPIA_CAPA.png",optimize=True)
    with Image.open(q.reference) as r:compare(r,imgs).save(q.out/"MANTA_Y_CUENCO_MATERIA_SEPIA_COMPARATIVA.jpg",quality=95,optimize=True)
