"""Normal cuts at as-yet untested stations across six numbered zones."""
import csv,sys
import numpy as np
from PIL import Image
from lote_planos_1015 import lum,registered

# Bounds half-open. Center is fixed in registered study coordinates.
SECTIONS = [
 ("A5",0,range(1095,1110,3),[386,385,385,383,383],(-9,9)),
 ("B1",0,range(1090,1103,3),[300,301,302,303,303],(-8,9)),
 ("B3",0,range(1155,1168,3),[332,334,336,338,340],(-8,9)),
 ("C2",0,range(1177,1190,3),[225,227,228,228,229],(-8,8)),
 ("C3",1,range(207,220,3),[1234,1235,1236,1236,1236],(-10,11)),
 ("D1",1,range(259,272,3),[1285,1285,1286,1287,1288],(-9,10)),
]

def main():
    ref=lum(registered(sys.argv[1])); base=lum(np.asarray(Image.open(sys.argv[2]).convert("RGB"),float))
    w=csv.writer(sys.stdout)
    w.writerow(["zone","x","y","u","reference","retained","ref_minus_base"])
    for name,axis,along,centers,(lo,hi) in SECTIONS:
        for t,c in zip(along,centers,strict=True):
            for u in range(lo,hi):
                x,y=(t,c+u) if axis==0 else (c+u,t)
                a,b=(float(m[y-175,x-876]) for m in (ref,base))
                w.writerow([name,x,y,u,round(a,1),round(b,1),round(a-b,1)])
if __name__=="__main__":
    main()
