"""Score paired rather than single derivative landmarks along two reliefs."""
import csv
import sys
import numpy as np
from PIL import Image
from lote_planos_1015 import lum, registered
from anclas_reconstruccion_pos1036 import derivative

ZONES = {
    # Bounds are split at the ridge/trough to keep the opposite signs separated.
    "A2": (range(301,307), ((1101,1106,1),(1106,1110,-1))),
    "A3": (range(343,354), ((1057,1067,-1),(1066,1072,1))),
}

def run(original, retained, previous, latest, output):
    images=[registered(original)]
    images += [np.asarray(Image.open(p).convert("RGB"),float) for p in (retained, previous, latest)]
    assert all(im.shape==(259,434,3) for im in images)
    with open(output,"w",newline="") as f:
        writer=csv.writer(f,lineterminator="\n")
        writer.writerow(("id","y","sigma","frame","first_x","first_slope","second_x","second_slope","pair","max_displacement_ref"))
        for k,(rows,signs) in ZONES.items():
            for y in rows:
                for s in (.7,1.6):
                    base=None
                    for frame,img in zip(("ref","992","1037","1038"),map(lum,images)):
                        peaks=[]
                        for lo,hi,sign in signs:
                            g=derivative(img,"y",y,lo,hi,s)[:hi-lo+1]
                            i=int(np.argmax(sign*g))
                            peaks.append((lo+i+.5,round(g[i],3),sign*g[i]>=3 and 0<i<hi-lo))
                        p,q=peaks
                        ok=p[2] and q[2] and q[0]>p[0]
                        if frame=="ref":
                            base=(p[0],q[0]) if ok else None
                        gap=max(abs(p[0]-base[0]),abs(q[0]-base[1])) if ok and base else ""
                        writer.writerow((k,y,s,frame,*p[:2],*q[:2],int(ok),gap))

if __name__=="__main__":
    run(*sys.argv[1:])
