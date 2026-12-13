#!/usr/bin/env python3
"""Independent toe pair shapes; no reference pixels in the study."""
import argparse
from pathlib import Path
import numpy as np
from scipy.ndimage import gaussian_filter, gaussian_filter1d, distance_transform_edt
from PIL import Image,ImageDraw,ImageFont
from reconstruir_dedo_apoyo import repaint,spot
from estudio_nudo_y_dedos import build,ramp

# Fixed anchors: outside of second toe (962,369), shared cleft (989,382),
# line of the unchanged sole (y403). Roofs join the unchanged skin.
SECOND=[((1002,342),(985,349),(970,356),(962,369)),
        ((962,369),(956,379),(964,383),(974,384)),
        ((974,384),(981,385),(986,385),(989,382)),
        ((989,382),(997,374),(1007,357),(1010,349)),
        ((1010,349),(1009,346),(1006,343),(1002,342))]
FIRST=[((1022,348),(1005,353),(997,363),(990,377)),
       ((990,377),(984,387),(993,390),(1003,390)),
       ((1003,390),(1012,390),(1017,386),(1021,381)),
       ((1021,381),(1026,373),(1027,363),(1032,353)),
       ((1032,353),(1029,350),(1026,348),(1022,348))]
def model(im,alt=False):
    a=np.asarray(im).copy()
    x0,y0,x1,y1=952,342,1039,403
    y,x=np.mgrid[y0:y1,x0:x1]
    core=a[y0:y1,x0:x1,:3].astype(float)
    wh=(x1-x0,y1-y0)
    # Rebuild the receiving plane using study leather south of the sole break.
    sample=np.mean(a[398:401,x0:x1,:3].astype(float),axis=0)
    leather=gaussian_filter1d(sample,9,axis=0)[None,:,:]+0.15*(394-y)[:,:,None]
    envelope=ramp((x-x0)/8)*ramp((x1-x)/5)*ramp((y-370)/13)*ramp((403-y)/8)
    leather_gate=envelope*(.89+.10*np.exp(-((x-987)/21)**2))
    receiver=core*(1-leather_gate[:,:,None])+leather*leather_gate[:,:,None]
    first=FIRST if not alt else [((1022,348),(1005,353),(997,365),(990,377)),
       ((990,377),(987,383),(994,387),(1003,387)),
       ((1003,387),(1012,387),(1017,386),(1021,381)),*FIRST[3:]]
    silhouette2=spot(SECOND,wh,x0,y0);silhouette1=spot(first,wh,x0,y0)
    contact1=388.3-(2.1 if alt else 0)
    contact=-11*np.exp(-((x-978)/13)**2-((y-385.0)/2.5)**2)
    contact+=-12*np.exp(-((x-1003)/14)**2-((y-contact1)/2.7)**2)
    contact+=-9*np.exp(-((x-989)/3.3)**2-((y-384)/3.9)**2)
    drawn=receiver+contact[:,:,None]*ramp((y-373)/8)[:,:,None]
    for v,m,cx,cy,angle in [(2,silhouette2,977,370,.62),(1,silhouette1,1003,375,.74)]:
        u=x-cx;vv=y-cy
        across=u+angle*vv
        edge=distance_transform_edt(m>.49)
        roof=196+22*np.exp(-((across-2)/11)**2-((vv+4)/12)**2)
        roof-=24*np.exp(-((across+(13 if v==2 else 11))/5.7)**2)
        roof-=14*np.exp(-((vv-(13 if v==2 else (12 if alt else 15)))/6.7)**2)
        roof-=7*np.exp(-edge/2.5)
        alpha=gaussian_filter(m,.52)*ramp((y-(347 if v==2 else 351))/(14 if v==2 else 14))*ramp((x-x0)/4)*ramp((x1-x)/6)
        drawn=drawn*(1-alpha[:,:,None])+(roof[:,:,None]+[5,-1,-7])*alpha[:,:,None]
    a[y0:y1,x0:x1,:3]=np.uint8(np.clip(np.round(drawn),0,255))
    b=np.asarray(im);ys,xs=np.where(np.any(a!=b,axis=2))
    assert np.array_equal(a[:,:,3],b[:,:,3])
    assert len(ys)>1000 and xs.min()>952 and xs.max()<1039 and ys.min()>342 and ys.max()<403
    print(alt,len(xs),(int(xs.min()),int(ys.min()),int(xs.max()),int(ys.max())))
    return Image.fromarray(a)

def plate(ref,imgs):
    out=Image.new("RGB",(1510,660),"#f9f4ed")
    d=ImageDraw.Draw(out);font=lambda n:ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",n)
    d.text((20,14),"F1–F2 · dos dedos y el apoyo que comparten",font=font(31),fill="#322a22")
    for j,(im,label) in enumerate(zip((ref,*imgs),("Original · referencia","Antes · reconstrucción","A · perfiles nuevos","B · extremo más retraído"))):
        sx=20+j*372;d.text((sx,66),label,font=font(18),fill="#3e342a")
        for sy,region,width in [(99,(1160,258,1800,604) if not j else (864,181,1320,434),352),
                                (365,(1306,450,1485,554) if not j else (949,345,1044,405),352)]:
            v=im.crop(region).convert("RGB")
            out.paste(v.resize((width,round(width*v.height/v.width)),Image.Resampling.LANCZOS),(sx,sy))
    d.text((20,323),"Se conservan el canto de la suela y la banda de cuero · sin uñas nuevas ni grano.",font=font(17),fill="#51463b")
    return out

if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("montage",type=Path)
    p.add_argument("--reference",required=True,type=Path);p.add_argument("--out",required=True,type=Path)
    q=p.parse_args();q.out.mkdir(parents=True,exist_ok=True)
    _,_,_,prior=build(q.montage)
    b=repaint(prior,True);a,c=model(prior,False),model(prior,True)
    with Image.open(q.reference) as ref:plate(ref,(b,a,c)).save(q.out/"DEDO_GORDO_SEGUNDO_PAR_COMPARATIVA.jpg",quality=96,optimize=True)
