"""Diagnostic A4 crops; no painting or modification of input raster."""
import csv,sys
import numpy as np
from PIL import Image,ImageDraw
from scipy.signal import find_peaks
from lote_planos_1015 import registered,lum,asim

def main():
    ref=registered(sys.argv[1])
    base=np.asarray(Image.open(sys.argv[2]).convert("RGB"),float)
    w=csv.writer(sys.stdout)
    w.writerow(["source","y","rank","x","positive_luma_step","x_minus_floor"])
    rows=[309,311,313,315,317,319,322,329,339,346,348,350,352,354]
    strips=[]
    for name,p in (("original",ref),("992",base)):
        l,t,r,b=1087,303,1131,362
        z=5
        crop=asim(p[t-175:b-175,l-876:r-876]).resize(((r-l)*z,(b-t)*z),Image.Resampling.NEAREST)
        s=Image.new("RGB",(crop.width+68,crop.height+28),"white")
        s.paste(crop,(36,24))
        a=lum(p); draw=ImageDraw.Draw(s);draw.text((36,3),name+"   A4",fill="black")
        for y in rows:
            d=np.diff(a[y-175,l-876:r-876]); px=find_peaks(d)[0]
            idx=sorted((int(x) for x in px if d[x]>0),key=lambda q:d[q],reverse=True)[:5]
            draw.text((2,(y-t)*z+22),str(y),fill="black")
            for rank,x in enumerate(idx,1):
                w.writerow([name,y,rank,l+x,round(float(d[x]),1),x])
                draw.point((36+x*z+2,(y-t)*z+26),fill="#ed5349" if rank==1 else "#00cdda")
        strips.append(s)
    out=Image.new("RGB",(sum(i.width for i in strips),strips[0].height),"white")
    out.paste(strips[0],(0,0));out.paste(strips[1],(strips[0].width,0))
    out.save(sys.argv[3])
if __name__=="__main__":
    main()
