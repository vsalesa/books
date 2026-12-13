#!/usr/bin/env python3
"""F1: isolate a contact wedge and confirm where a local correction acts."""
import argparse
from pathlib import Path
import numpy as np
from PIL import Image,ImageDraw,ImageFont
from reconstruir_dedo_apoyo import repaint
from estudio_nudo_y_dedos import build,ramp,picture

def contact(im,spread=1.0):
    a=np.asarray(im).copy()
    y,x=np.ogrid[:a.shape[0],:a.shape[1]]
    # Let the toe seam dissolve towards the instep. At the support, the
    # shadow shifts away from the seam and broadens along the sole.
    centre=990.6+.40*(386-y)
    seam=np.exp(-((x-centre)/(2.3*spread))**2-((y-384.3)/5.7)**2)*ramp((y-370)/14)
    base=389.4+.024*(x-999)-.018*(x-1008)**2
    footprint=np.exp(-((x-1004)/11.5)**2-((y-base)/(2.45*spread))**2)
    soft=np.exp(-((x-1008)/13.6)**2-((y-base-2.7)/3.2)**2)
    gate=ramp((x-987)/4)*ramp((1029-x)/6)*ramp((y-370)/7)*ramp((397-y)/4)
    d=(-18*seam-14*footprint-4.5*soft)*gate
    out=picture(im,d)
    o=np.asarray(out)
    assert np.array_equal(a[:,:,3],o[:,:,3])
    ys,xs=np.where(np.any(a!=o,axis=2))
    assert 60<len(xs)<500 and xs.min()>987 and xs.max()<1029 and ys.min()>370 and ys.max()<397
    print(spread,len(xs),(int(xs.min()),int(ys.min()),int(xs.max()),int(ys.max())))
    return out

def plate(ref,imgs):
    out=Image.new("RGB",(1510,669),"#f9f4ed")
    d=ImageDraw.Draw(out);font=lambda n:ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",n)
    d.text((20,14),"F1 · unión y apoyo sin tocar la falange ni la uña",font=font(31),fill="#322a22")
    for j,(im,label) in enumerate(zip((ref,*imgs),("Original · referencia","Antes · reconstrucción","A · sombra estrecha","B · caída más ancha"))):
        sx=20+j*372;d.text((sx,66),label,font=font(18),fill="#3e342a")
        for sy,region,width in [(99,(1160,258,1800,604) if not j else (864,181,1320,434),352),
                                (365,(1306,450,1485,554) if not j else (973,345,1044,401),352)]:
            v=im.crop(region).convert("RGB")
            out.paste(v.resize((width,round(width*v.height/v.width)),Image.Resampling.LANCZOS),(sx,sy))
    d.text((20,323),"Se conserva la forma previa. Las dos variantes cambian solo la anchura de la sombra.",font=font(17),fill="#51463b")
    return out

if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("montage",type=Path)
    p.add_argument("--reference",required=True,type=Path);p.add_argument("--out",required=True,type=Path)
    q=p.parse_args();q.out.mkdir(parents=True,exist_ok=True)
    _,_,_,prior=build(q.montage)
    b=repaint(prior,True);a,c=contact(b,.66),contact(b,1.30)
    with Image.open(q.reference) as ref:plate(ref,(b,a,c)).save(q.out/"DEDO_GORDO_APOYO_LOCAL_COMPARATIVA.jpg",quality=96,optimize=True)
