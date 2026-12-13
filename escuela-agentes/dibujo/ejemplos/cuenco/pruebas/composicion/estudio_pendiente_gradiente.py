#!/usr/bin/env python3
"""Compare equal-amplitude fold gradients with two transition distances."""
import argparse
from pathlib import Path
from io import BytesIO
from zipfile import ZipFile
from xml.etree import ElementTree as ET
import numpy as np
from scipy.ndimage import gaussian_filter
from PIL import Image,ImageDraw,ImageFont

def ramp(z):
    p=np.clip(z,0,1)
    return p*p*(3-2*p)

def render(path,cloth_path):
    with ZipFile(path) as z:
        stack=list(ET.fromstring(z.read("stack.xml")).find("stack"))
        layers=[(el.get("name"),Image.open(BytesIO(z.read(el.get("src")))).convert("RGBA")) for el in reversed(stack)]
    base=dict(layers)["Manta"]
    cloth=Image.open(cloth_path).convert("RGBA")
    b=np.asarray(cloth)
    assert np.array_equal(b[:,:,3],np.asarray(base)[:,:,3])
    y,x=np.ogrid[:b.shape[0],:b.shape[1]]
    alpha=b[:,:,3].astype(float)/255
    Y=b[:,:,:3].mean(2)
    def norm(s):return gaussian_filter(Y*alpha,s)/np.maximum(.05,gaussian_filter(alpha,s))
    medium,wide=norm(3.2),norm(19.0)
    z=(x-(552-.42*(y-116)+3.5*np.sin((y-112)/30)))
    env=ramp((y-100)/24)*ramp((221-y)/42)*ramp((69-abs(z))/26)*ramp((alpha-.60)/.39)
    def pane(im):
        o=Image.new("RGBA",cloth.size)
        for name,lay in layers:o.alpha_composite(im if name=="Manta" else lay)
        return o
    original=pane(cloth)
    variants=[]
    for width in (12,34):
        sigma=width/(2*np.arctanh(.8))
        nominal=14*np.tanh(z/sigma)
        delta=env*(nominal-.72*(medium-wide))
        out=b.copy();out[:,:,:3]=np.clip(np.round(b[:,:,:3].astype(float)+delta[:,:,None]),0,255).astype('uint8')
        assert np.array_equal(b[:,:,3],out[:,:,3])
        variants.append(pane(Image.fromarray(out)))
        dy,dx=np.where(np.any(np.asarray(variants[-1])!=np.asarray(original),axis=2))
        print(width,len(dx), "px; max nominal slope",round(14/sigma,3))
    return (original,*variants)

def compare(ref,imgs):
    o=Image.new("RGB",(1510,580),"#f3efe6")
    d=ImageDraw.Draw(o);font=lambda n:ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",n)
    d.text((20,14),"Manta · mismo salto tonal, distinta distancia",font=font(31),fill="#322a22")
    for j,(im,label) in enumerate(zip((ref,*imgs),("Original · referencia","Antes","A · transición corta (12 px)","B · transición larga (34 px)"))):
        sx=20+j*372;d.text((sx,63),label,font=font(17),fill="#3e342a")
        for sy,region in [(94,(0,0,*im.size)),(318,(475,105,965,300) if not j else (332,76,687,219))]:
            c=im.crop(region).convert("RGB")
            o.paste(c.resize((352,round(352*c.height/c.width)),Image.Resampling.LANCZOS),(sx,sy))
    d.text((20,285),"Punta alta · misma forma, textura y diferencia tonal en los dos ensayos",font=font(17),fill="#51463b")
    return o

if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("montage",type=Path)
    p.add_argument("--prior",required=True,type=Path);p.add_argument("--reference",required=True,type=Path);p.add_argument("--out",required=True,type=Path)
    a=p.parse_args();a.out.mkdir(parents=True,exist_ok=True)
    imgs=render(a.montage,a.prior)
    with Image.open(a.reference) as r:compare(r,imgs).save(a.out/"MANTA_PENDIENTE_GRADIENTE_COMPARATIVA.jpg",quality=95,optimize=True)
