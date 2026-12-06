#!/usr/bin/env python3
"""Separate the upper face from the narrow shoulder under the rope."""
import argparse
from pathlib import Path
from io import BytesIO
from zipfile import ZipFile
from xml.etree import ElementTree as ET
import numpy as np
from scipy.interpolate import PchipInterpolator
from PIL import Image,ImageDraw,ImageFont
from estudio_nudo_y_dedos import build,ramp,picture,knot

def model(im,mode,cover):
    a=np.asarray(im).copy()
    y,x=np.ogrid[:a.shape[0],:a.shape[1]]
    xs=np.clip(x,556,724)
    knots=[556,568,593,625,650,677,700,721,724]
    line=PchipInterpolator(knots,[207,220,236,244,246,243,235,215,208])(xs)
    ygap=PchipInterpolator(knots,[4,10,16,18,18,16,12,9,3])(xs)
    d=y-line
    slope=ramp(d/(3.8 if mode else 2.6))
    face=slope*ramp((ygap+5.0-d)/(5.0 if mode else 3.0))
    gate=ramp((x-556)/17)*ramp((724-x)/14)*ramp((.88-cover)/.74)
    # Narrow broken highlight, no uniform stroke. Both candidates keep the rim profile.
    broken=.47+.34*np.sin(x/17+.7)+.19*np.sin(x/6.6)
    lip=(9 if mode else 12)*np.exp(-((d+1.6)/2.45)**2)*broken
    flank=(19 if mode else 27)*face*(.70+.30*np.exp(-((x-621)/69)**2))
    worn=(2.7*np.sin(x/2.95)+2.0*np.sin(x/1.94))*face*ramp((d-5)/8)
    result=picture(im,gate*(lip-flank+worn))
    b=np.asarray(result);ys,xx=np.where(np.any(a!=b,axis=2))
    assert 500<len(xx)<6000 and np.array_equal(a[:,:,3],b[:,:,3])
    assert xx.min()>556 and xx.max()<724 and ys.min()>195 and ys.max()<273
    print(mode,len(xx),(int(xx.min()),int(ys.min()),int(xx.max()),int(ys.max())))
    return result

def plate(ref,imgs):
    out=Image.new("RGB",(1510,660),"#f9f4ed")
    d=ImageDraw.Draw(out);font=lambda n:ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",n)
    d.text((20,14),"C2a · se separan el disco y el canto bajo la cuerda",font=font(31),fill="#322a22")
    for j,(im,label) in enumerate(zip((ref,*imgs),("Original · referencia","Antes · estudio sepia","A · canto más marcado","B · canto y giro suaves"))):
        sx=20+j*372;d.text((sx,66),label,font=font(18),fill="#3e342a")
        for sy,region,width in [(99,(0,0,*im.size),352),(365,(692,201,1011,354) if not j else (526,170,744,280),352)]:
            v=im.crop(region).convert("RGB")
            out.paste(v.resize((width,round(width*v.height/v.width)),Image.Resampling.LANCZOS),(sx,sy))
    d.text((20,323),"Se conserva el perfil y la trama. Se prueba el salto de valor de la cara frontal.",font=font(17),fill="#51463b")
    return out

if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("montage",type=Path)
    p.add_argument("--reference",required=True,type=Path);p.add_argument("--out",required=True,type=Path)
    q=p.parse_args();q.out.mkdir(parents=True,exist_ok=True)
    _,_,base,_=build(q.montage)
    with ZipFile(q.montage) as archive:
        nodes=list(ET.fromstring(archive.read("stack.xml")).find("stack"))
        layers=[(el.get("name"),Image.open(BytesIO(archive.read(el.get("src")))).convert("RGBA"))
                for el in reversed(nodes)]
    cover=np.asarray(knot(layers)["Tramo visible del cordel"])[:,:,3]/255
    a,b=model(base,False,cover),model(base,True,cover)
    with Image.open(q.reference) as ref:plate(ref,(base,a,b)).save(q.out/"CUENCO_CANTO_C2A_COMPARATIVA.jpg",quality=96,optimize=True)
