#!/usr/bin/env python3
"""One toe only: shape before localized tonal marks."""
import argparse
from pathlib import Path
import numpy as np
from scipy.ndimage import map_coordinates, gaussian_filter
from PIL import Image,ImageDraw,ImageFont
from estudio_nudo_y_dedos import build,ramp,picture

def refine(im):
    a=np.asarray(im).copy()
    h,w=a.shape[:2];y,x=np.mgrid[:h,:w]
    edge=ramp((x-989)/7)*ramp((1028-x)/10)*ramp((y-352)/14)*ramp((396-y)/8)
    ox=x+((x-1006)*.18-1.6)*edge
    oy=y+(5.8+.085*(x-1006))*edge
    moved=np.stack([map_coordinates(a[:,:,k].astype(float),[oy,ox],order=1,mode="nearest") for k in range(3)],axis=2)
    b=a.copy();b[:,:,:3]=np.uint8(np.round(moved))
    shape=Image.fromarray(b)
    sep=-13*np.exp(-((x-(990.6+.17*(y-376)))/1.9)**2-((y-380.1)/5.5)**2)
    distal=-8*np.exp(-((x-1007)/11)**2-((y-(385.5-.16*(x-1007)))/3.4)**2)
    crease=-8*np.exp(-((x-1005)/5.5)**2-((y-(365+.33*(x-1005)))/.89)**2)
    crease+=-5*np.exp(-((x-1009)/3.6)**2-((y-(368+.28*(x-1009)))/.73)**2)
    u=x-999.8;v=(y-374.5)-.28*u
    nail=((u/5.15)**2+(v/3.6)**2)
    lite=17*np.exp(-.8*nail)*ramp((1.3-nail)/.45)
    rim=-7*np.exp(-((v+2.7)/1.0)**2-(u/4.7)**2)*ramp((4.9-u)/2.2)
    old_l=b[:,:,:3].mean(2);fine=old_l-gaussian_filter(old_l,1.55)
    local=ramp((x-988)/3)*ramp((1028-x)/9)*ramp((y-353)/6)*ramp((395-y)/4)
    polish=picture(shape,(sep+distal+crease+lite+rim-.17*fine)*local)
    for name,p,q in [("forma",im,shape),("valores",shape,polish)]:
        k,vv=np.asarray(p),np.asarray(q)
        ys,xs=np.where(np.any(k!=vv,axis=2))
        assert np.array_equal(k[:,:,3],vv[:,:,3])
        assert len(xs)>200 and xs.min()>988 and xs.max()<1028 and ys.min()>352 and ys.max()<396
        print(name,len(xs),(xs.min(),ys.min(),xs.max(),ys.max()))
    return shape,polish

def plate(ref,b,a,c):
    out=Image.new("RGB",(1510,705),"#f9f4ed")
    d=ImageDraw.Draw(out);font=lambda n:ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",n)
    d.text((20,14),"Un solo dedo · retraer la forma antes de sombrear",font=font(31),fill="#322a22")
    for j,(im,label) in enumerate(zip((ref,b,a,c),("Original · referencia","Antes · punta redonda","A · solo forma","B · unión, falange y uña"))):
        sx=20+j*372;d.text((sx,66),label,font=font(18),fill="#3e342a")
        for sy,region,width in [(99,(1160,258,1800,604) if not j else (864,181,1320,434),352),
                                (365,(1320,458,1490,549) if not j else (975,346,1041,397),352)]:
            v=im.crop(region).convert("RGB")
            out.paste(v.resize((width,round(width*v.height/v.width)),Image.Resampling.LANCZOS),(sx,sy))
    d.text((20,323),"Dedo gordo y vecino · recorte sin estirar. Los otros dedos no cambian.",font=font(17),fill="#51463b")
    return out

if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("montage",type=Path)
    p.add_argument("--reference",required=True,type=Path);p.add_argument("--out",required=True,type=Path)
    args=p.parse_args();args.out.mkdir(parents=True,exist_ok=True)
    _,_,_,before=build(args.montage);a,b=refine(before)
    with Image.open(args.reference) as ref:plate(ref,before,a,b).save(args.out/"MICROESTUDIO_DEDO_GORDO_COMPARATIVA.jpg",quality=96,optimize=True)
