#!/usr/bin/env python3
"""Compare two contours. Recreate only the junction of the first and second toes."""
import argparse
from pathlib import Path
import numpy as np
from scipy.ndimage import gaussian_filter
from scipy.interpolate import PchipInterpolator
from PIL import Image,ImageDraw,ImageFont
from reconstruir_dedo_apoyo import repaint,spot
from estudio_nudo_y_dedos import build,ramp

# Fixed outer skin perimeter; only the interior divide and the distal turn move.
KNOBS={
 "short": [(352,1009),(363,1003),(374,996),(381,993),(387,994)],
 "oblique": [(352,1012),(363,1007),(374,998),(381,993),(387,994)],
}
def reshape(im,key):
    a=np.asarray(im).copy()
    y0,y1,x0,x1=351,395,977,1034
    y,x=np.mgrid[y0:y1,x0:x1]
    core=a[y0:y1,x0:x1,:3].astype(float)
    smooth=gaussian_filter(core,(1.9,1.9,0))
    k=KNOBS[key];edge=PchipInterpolator([row[0] for row in k],[row[1] for row in k])(np.clip(y,352,387))
    d=x-edge
    # The upper run is shared skin; a real cleft opens only near the toe tips.
    junction=ramp((y-354)/14)*ramp((394-y)/8)
    bottom=ramp((y-374)/10)
    band=np.exp(-(d/(8.2-2.7*bottom))**2)
    gate=ramp((x-x0)/5)*ramp((x1-x)/7)*ramp((y-y0)/6)*ramp((y1-y)/7)
    recover=band*gate*(.55+.33*junction)
    textured=core*(1-recover[:,:,None])+smooth*recover[:,:,None]
    left=-4.5*np.exp(-((d+2.2)/(2.9+bottom))**2)
    right=7.6*np.exp(-((d-(5.1-1.6*bottom))/5.7)**2)
    merge=-3.6*np.exp(-((d-.08)/(1.65+1.5*(1-bottom)))**2)*bottom
    val=(left+right+merge)*junction*gate
    a[y0:y1,x0:x1,:3]=np.uint8(np.clip(np.round(textured+val[:,:,None]),0,255))
    b=np.asarray(im)
    assert np.array_equal(a[:,:,3],b[:,:,3])
    ys,xs=np.where(np.any(a!=b,axis=2))
    assert 180<len(xs)<1700 and xs.min()>977 and xs.max()<1034 and ys.min()>351 and ys.max()<395
    print(key,len(xs),(int(xs.min()),int(ys.min()),int(xs.max()),int(ys.max())))
    return Image.fromarray(a)

def plate(ref,imgs):
    out=Image.new("RGB",(1510,669),"#f9f4ed")
    d=ImageDraw.Draw(out);font=lambda n:ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",n)
    d.text((20,14),"F1 · cambiar el giro de la unión, no añadir sombra global",font=font(30),fill="#322a22")
    for j,(im,label) in enumerate(zip((ref,*imgs),("Original · referencia","Antes · reconstrucción","A · giro corto","B · giro más oblicuo"))):
        sx=20+j*372;d.text((sx,66),label,font=font(18),fill="#3e342a")
        for sy,region,width in [(99,(1160,258,1800,604) if not j else (864,181,1320,434),352),
                                (365,(1306,450,1485,554) if not j else (973,345,1044,401),352)]:
            v=im.crop(region).convert("RGB")
            out.paste(v.resize((width,round(width*v.height/v.width)),Image.Resampling.LANCZOS),(sx,sy))
    d.text((20,323),"Vecino y suela visibles · se cambia el eje de la unión, no se retocan uñas ni correas.",font=font(17),fill="#51463b")
    return out

if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("montage",type=Path)
    p.add_argument("--reference",required=True,type=Path);p.add_argument("--out",required=True,type=Path)
    q=p.parse_args();q.out.mkdir(parents=True,exist_ok=True)
    _,_,_,prior=build(q.montage)
    base=repaint(prior,True);a,b=reshape(base,"short"),reshape(base,"oblique")
    assert not np.array_equal(np.asarray(a),np.asarray(b))
    with Image.open(q.reference) as ref:plate(ref,(base,a,b)).save(q.out/"DEDO_GORDO_SURCO_GEOMETRIA_COMPARATIVA.jpg",quality=96,optimize=True)
