"""Diagnostic light-strip pairs near strap seats, not measured physical widths.
Usage: python pares_apoyo_999.py ORIGINAL.png SELECCION_999_ESTUDIO.png OUT
"""
import csv
from pathlib import Path
import sys
import numpy as np
from PIL import Image,ImageDraw,ImageFont
from scipy.ndimage import gaussian_filter1d,map_coordinates
from scipy.signal import find_peaks
# Separate plausible window per image; coordinates in registered study pixels.
Z={
 'A5':(range(1052,1085,4),((383,408),(381,406)),(1035,373,1095,413)),
 'B4':(range(1176,1217,4),((339,369),(340,371)),(1162,332,1224,374)),
 'D4':(range(1249,1290,4),((317,348),(315,351)),(1240,312,1300,355)),
}
SCALES=(.85,1.2,1.6)
def diagnostic(im,xx,lo,hi):
    v=np.median(im[lo-175:hi-175,xx-877:xx-874],axis=1)
    out=[]
    for sigma in SCALES:
        g=np.gradient(gaussian_filter1d(v,sigma))
        choices=[]
        for sign in (1,-1):
            ids=find_peaks(g*sign)[0]
            choices.append(sorted([(int(i+lo),round(float(g[i]*sign),2)) for i in ids if g[i]*sign>=6],key=lambda p:-p[1]))
        pos,neg=choices
        if not pos or not neg:
            out.append((None,None,'missing polarity'))
            continue
        if any(len(j)>1 and j[1][1] >= .78*j[0][1] for j in choices):
            out.append((None,None,'competing peak'))
            continue
        p,n=pos[0][0],neg[0][0]
        if not 3<=n-p<=14:
            out.append((p,n,'not bounded light strip'))
            continue
        out.append((p,n,'candidate'))
    if all(s=='candidate' for _,_,s in out):
        ps=[a for a,_,_ in out];ns=[b for _,b,_ in out]
        if max(ps)-min(ps)<=2 and max(ns)-min(ns)<=2:
            return float(np.median(ps)),float(np.median(ns)),out
    return None,None,out
def run(ref,study,dest):
    dest=Path(dest);dest.mkdir(exist_ok=True,parents=True)
    bimg=Image.open(study).convert('RGB');assert bimg.size==(434,259)
    y,x=np.indices((259,434),dtype=float)
    raw=np.asarray(Image.open(ref).convert('RGB'))
    m=(237.47354+1.32193154*y+.03077790*x,1222.65518+1.3210791*x-.03008875*y)
    o=Image.fromarray(np.stack([map_coordinates(raw[...,k],m,order=1) for k in range(3)],-1))
    ims=(o,bimg,Image.blend(o,bimg,.5))
    grays=[np.asarray(z.convert('L'),dtype=float) for z in ims[:2]]
    panel=Image.new('RGB',(960,703),'#f4f0e9')
    f=ImageFont.truetype('DejaVuSans.ttf',14);d=ImageDraw.Draw(panel)
    d.text((8,5),'Light strip: positive then negative transition at 3 scales. Points are not material edges or physical widths.',font=f,fill='#232323')
    with (dest/'pares_apoyo_999.csv').open('w',newline='') as fp:
        wr=csv.writer(fp)
        wr.writerow(['id','image','x','positive_y','negative_y','vertical_separation_px','sigma_085','sigma_12','sigma_16'])
        for row,(k,(steps,limits,box)) in enumerate(Z.items()):
            l,t,r,bot=box
            panels=[im.crop((l-876,t-175,r-876,bot-175)).resize(((r-l)*4,(bot-t)*4),Image.Resampling.NEAREST) for im in ims]
            for i,gray in enumerate(grays):
                col=('cyan','yellow')[i]
                for st in steps:
                    p,n,raws=diagnostic(gray,st,*limits[i])
                    wr.writerow([k,('original','999')[i],st,p,n,n-p if p is not None else None,*(f'{a}|{b}|{v}' for a,b,v in raws)])
                    if p is not None:
                        xx=(st-l)*4; extrema=((p-t)*4,(n-t)*4)
                        for j in (i,2):
                            draw=ImageDraw.Draw(panels[j]);draw.line((xx,extrema[0],xx,extrema[1]),fill=col,width=1)
                            for yy in extrema:draw.ellipse((xx-2,yy-2,xx+2,yy+2),fill=col)
            for i,(pic,title) in enumerate(zip(panels,('Original','999','Original / 999 50%'))):
                xx=8+i*314; yy=30+row*222
                d.text((xx,yy),k+' '+title,font=f,fill='#232323')
                panel.paste(pic,(xx,yy+22))
    panel.save(dest/'PARES_APOYO_999.jpg',quality=84)
if __name__=='__main__':run(*sys.argv[1:])
