#!/usr/bin/env python3
"""Compare individual toe crops. Try small changes one toe at a time, never across the foot."""
import argparse
from pathlib import Path
import numpy as np
from scipy.ndimage import map_coordinates
from PIL import Image,ImageDraw,ImageFont
from estudio_nudo_y_dedos import build,ramp,picture

# id, reference crop, working crop, centre/axes of distal section, retraction, nail centre/scale
ZONES=[
 (5,(1222,448,1289,506),(894,329,930,358),(916,345,10,9),1.2,(913,341,3.8,2.4)),
 (4,(1260,462,1323,523),(916,336,949,370),(935,353,11,10),2.0,(932,352,4.0,2.8)),
 (3,(1300,473,1369,532),(936,343,975,382),(953,365,11,11),2.7,(950,364,4.5,3.1)),
 (2,(1340,475,1410,536),(957,351,993,390),(975,373,13,12),2.9,(971,373,5.1,3.6)),
 (1,(1380,475,1458,539),(981,354,1029,398),(1008,380,15,12),3.7,(1001,375,5.6,3.7)),
]
def adjust(im,zone):
    k,_,box,pull,retract,nail=zone
    a=np.asarray(im).copy()
    x0,y0,x1,y1=box
    y,x=np.mgrid[y0:y1,x0:x1]
    cx,cy,rx,ry=pull
    nx,ny,nw,nh=nail
    fade=ramp((x-x0)/4)*ramp((x1-x)/4)*ramp((y-y0)/6)*ramp((y1-y)/5)
    u=x-cx
    v=y-cy-.37*u
    env=np.exp(-((u/(rx+2))**4)-((v/(ry+3))**4))*ramp((v+ry*.75)/(ry*1.35))*fade
    # Inverse mapping shifts only the distal section back toward its articulation.
    gx=x+((x-cx)*(.05+.01*k)-1.15)*env
    gy=y+retract*env
    patch=a[y0:y1,x0:x1].copy()
    for c in range(3):patch[:,:,c]=np.uint8(np.round(map_coordinates(a[:,:,c].astype(float),[gy,gx],order=1,mode="nearest")))
    shaped=a.copy();shaped[y0:y1,x0:x1]=patch
    n=(x-nx)/nw
    m=(y-ny-.41*(x-nx))/nh
    body=(abs(n)**(2.4 if k==1 else 3.7)+abs(m)**3.0)
    # A bounded nail plate and an incomplete shaded lip, not a dot of specular light.
    plate=ramp((1.12-body)/.33)
    rim=ramp((1.43-body)/.25)*ramp((body-.85)/.31)*(ramp((m+.05)/.55)*.76+.24)
    nailcap=(11.0+2.7*ramp((.36-m)/.85))*plate-10.0*rim
    cuticle=-3.0*np.exp(-((m+.69)/.39)**2-n*n)*ramp((.88-n)/.55)
    toeside=-8.0*np.exp(-((x-(cx-rx*.82+.22*(y-cy)))/1.8)**2-((y-cy-1.6)/(ry*.50))**2)
    contact=-8.0*np.exp(-((v-(ry*.44))/(ry*.28))**2-(u/(rx*.77))**2)
    fold=-4.5*np.exp(-((v+ry*.72)/1.0)**2-((u+1.55)/(rx*.45))**2)
    tone=fade*np.clip(nailcap+cuticle+toeside+contact+fold,-12,13)
    patch[:,:,:3]=np.uint8(np.clip(np.round(patch[:,:,:3].astype(float)+tone[:,:,None]),0,255))
    shaped[y0:y1,x0:x1]=patch
    yy,xx=np.where(np.any(a!=shaped,axis=2))
    assert np.array_equal(a[:,:,3],shaped[:,:,3])
    assert len(xx)>70 and xx.min()>x0 and xx.max()<x1 and yy.min()>y0 and yy.max()<y1
    print(k,len(xx),(xx.min(),yy.min(),xx.max(),yy.max()))
    return Image.fromarray(shaped)

def plate(reference,initial,views):
    s=Image.new("RGB",(1190,1290),"#fbf7f0")
    d=ImageDraw.Draw(s);font=lambda n:ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",n)
    d.text((20,15),"Cinco dedos · observación y prueba por recortes",font=font(30),fill="#342b23")
    for x,label in [(153,"Original · referencia"),(497,"Antes"),(841,"Prueba de ese dedo")]:
        d.text((x,68),label,font=font(20),fill="#3e342a")
    labels={5:"5 · pequeño",4:"4 · cuarto",3:"3 · medio",2:"2 · segundo",1:"1 · gordo"}
    for i,(z,view) in enumerate(zip(ZONES,views)):
        top=112+i*233
        d.text((18,top+7),labels[z[0]],font=font(18),fill="#51463b")
        for j,(im,region) in enumerate(((reference,z[1]),(initial,z[2]),(view,z[2]))):
            crop=im.crop(region).convert("RGB")
            width=min(300,round(210*crop.width/crop.height))
            s.paste(crop.resize((width,round(width*crop.height/crop.width)),Image.Resampling.LANCZOS),(153+j*344,top))
    return s

if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("montage",type=Path)
    p.add_argument("--reference",required=True,type=Path);p.add_argument("--out",required=True,type=Path);q=p.parse_args()
    q.out.mkdir(parents=True,exist_ok=True)
    _,_,_,start=build(q.montage);cur=start;views=[]
    for z in ZONES:
        prev=cur;cur=adjust(cur,z);views.append(cur)
    with Image.open(q.reference) as r:plate(r,start,views).save(q.out/"CINCO_DEDOS_COMPARATIVA.jpg",quality=95,optimize=True)
    cur.save(q.out/"CINCO_DEDOS_PRUEBA.png",optimize=True)
