#!/usr/bin/env python3
"""A local repaint rather than a warp of the old toe's specular highlight."""
import argparse
from pathlib import Path
import numpy as np
from scipy.ndimage import gaussian_filter,gaussian_filter1d,distance_transform_edt
from PIL import Image,ImageDraw,ImageFont
from estudio_nudo_y_dedos import build,ramp

def curve(nodes):
    points=[]
    for a,b,c,d in nodes:
        aa,bb,cc,dd=map(np.asarray,(a,b,c,d))
        for t in np.linspace(0,1,25,endpoint=False):
            points.append((1-t)**3*aa+3*t*(1-t)**2*bb+3*t*t*(1-t)*cc+t**3*dd)
    return points

def spot(nodes,size,x0,y0,aa=4):
    mask=Image.new("L",(size[0]*aa,size[1]*aa))
    d=ImageDraw.Draw(mask)
    d.polygon([(round((x-x0)*aa),round((y-y0)*aa)) for x,y in curve(nodes)],fill=255)
    return np.asarray(mask.resize(size,Image.Resampling.LANCZOS)).astype(float)/255

def repaint(im,style):
    arr=np.asarray(im).copy()
    x0,y0,x1,y1=987,346,1039,403
    y,x=np.mgrid[y0:y1,x0:x1]
    src=arr[y0:y1,x0:x1].copy()
    # Target contour: sloped proximal shoulder, short flattened contact and one rounded lateral edge.
    shape=[((1017,348),(1002,352),(993,362),(990,374)),
           ((990,374),(987,384),(995,388),(1002,388)),
           ((1002,388),(1012,390),(1018,386),(1021,381)),
           ((1021,381),(1026,373),(1028,360),(1032,353)),
           ((1032,353),(1028,349),(1022,348),(1017,348))]
    s=(x1-x0,y1-y0); solid=spot(shape,s,x0,y0)
    rng=np.random.default_rng(9071)
    rng0=rng.standard_normal(s[::-1])
    grain=gaussian_filter(rng0,.48)
    sole=gaussian_filter1d(np.mean(arr[397:401,x0:x1,:3].astype(float),axis=0),5.4,axis=0)[None,:,:]
    sole=np.repeat(sole,y1-y0,axis=0)
    sole+=grain[:,:,None]*3.6
    sole-=12.*np.exp(-((y-389-.037*(x-1002))/2.7)**2-( (x-1005)/14)**2)[:,:,None]
    # Replace the ghost of the old toe only in the narrow contact band, preserve the edge stitch.
    repair=ramp((y-372)/12)*ramp((402-y)/10)*ramp((x-987)/8)*ramp((1033-x)/8)
    repair*=ramp((x-x0)/4)*ramp((x1-x)/4)
    back=src[:,:,:3]*(1-repair[:,:,None])+sole*repair[:,:,None]
    dist=distance_transform_edt(solid>.5)
    normal=205+9*np.exp(-((x-1013)/10)**2-((y-367)/17)**2)
    normal-=22*np.exp(-((x-(993+.37*(369-y)))/4.1)**2)
    normal-=15*np.exp(-((y-(389-.045*(x-1005)))/5.5)**2)
    normal-=5*np.exp(-dist/3.2)
    mix=solid*ramp((y-351)/13)*ramp((x-x0)/3)*ramp((x1-x)/6)
    if style:
        nu=(x-999.9)-.19*(y-376);nv=(y-378)-.36*(x-1000)
        q=(abs(nu)/5.6)**2.7+(abs(nv)/4.25)**2.9
        nail=16*ramp((1.17-q)/.45)-10.4*ramp((1.34-q)/.23)*ramp((q-.84)/.31)*ramp((nv+1.6)/2.9)
        flex=-6.1*np.exp(-((y-(364+.43*(x-1007)))/.89)**2-((x-1006)/4.9)**2)
        flex+=-3.0*np.exp(-((y-(367+.37*(x-1008)))/.75)**2-((x-1008)/3.45)**2)
        normal+=nail+flex
    # Fine value variation is invented, not the original's pixels.
    normal+=grain*(4.4 if style else 1.8)
    rgb=normal[:,:,None]+[5,-1,-7]
    finished=back*(1-mix[:,:,None])+rgb*mix[:,:,None]
    arr[y0:y1,x0:x1,:3]=np.uint8(np.clip(np.round(finished),0,255))
    assert np.array_equal(arr[:,:,3],np.asarray(im)[:,:,3])
    ys,xs=np.where(np.any(arr!=np.asarray(im),2))
    assert 400<len(xs)<2500 and xs.min()>987 and xs.max()<1039 and ys.min()>349 and ys.max()<403
    print(style,len(xs),(xs.min(),ys.min(),xs.max(),ys.max()))
    return Image.fromarray(arr)

def plate(ref,b,a,c):
    out=Image.new("RGB",(1510,669),"#f9f4ed")
    d=ImageDraw.Draw(out);font=lambda n:ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",n)
    d.text((20,14),"Dedo gordo · reconstrucción de la punta y el apoyo",font=font(31),fill="#322a22")
    for j,(im,label) in enumerate(zip((ref,b,a,c),("Original · referencia","Antes","A · forma y apoyo","B · pliegue y uña"))):
        sx=20+j*372;d.text((sx,66),label,font=font(18),fill="#3e342a")
        for sy,region,width in [(99,(1160,258,1800,604) if not j else (864,181,1320,434),352),
                                (365,(1306,450,1485,554) if not j else (973,345,1044,401),352)]:
            v=im.crop(region).convert("RGB")
            out.paste(v.resize((width,round(width*v.height/v.width)),Image.Resampling.LANCZOS),(sx,sy))
    d.text((20,323),"Se repinta el extremo como una forma nueva, sin cambiar el resto del pie.",font=font(17),fill="#51463b")
    return out

if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("montage",type=Path)
    p.add_argument("--reference",required=True,type=Path);p.add_argument("--out",required=True,type=Path);args=p.parse_args()
    args.out.mkdir(parents=True,exist_ok=True)
    _,_,_,before=build(args.montage);a,b=repaint(before,False),repaint(before,True)
    with Image.open(args.reference) as ref:plate(ref,before,a,b).save(args.out/"DEDO_GORDO_RECONSTRUCCION_COMPARATIVA.jpg",quality=96,optimize=True)
