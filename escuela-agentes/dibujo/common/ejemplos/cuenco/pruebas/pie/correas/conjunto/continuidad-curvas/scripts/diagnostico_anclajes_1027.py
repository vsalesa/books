"""Read-only extended joins of D1 and B1; compare several luma indicators."""
import csv,sys
import numpy as np
from PIL import Image
from lote_planos_1015 import lum,registered

def load(p):
    return lum(np.asarray(Image.open(p).convert("RGB"),float))

def main():
    ims=lum(registered(sys.argv[1])),load(sys.argv[2]),load(sys.argv[3])
    w=csv.writer(sys.stdout);w.writerow(["zone","x0","y","x1","threshold_or_step","ref","base","trial"])
    for y in range(244,298):
        lo,hi=1268,1303
        rays=[a[y-175,lo-876:hi-876+1] for a in ims]
        for th in [200,211,218,226]:
            i=[np.flatnonzero((s[:-1]<th)&(s[1:]>=th)) for s in rays]
            w.writerow(["D1",lo,y,hi,th,*[lo+int(q[-1]) if len(q) else "" for q in i]])
    for y in [303,305,307,309,311,314,317,320]:
        for x in range(1126,1141):
            v=[round(float(a[y-175,x-876]),1) for a in ims]
            w.writerow(["B1",x,y,x,"luma",*v])
if __name__=="__main__":
    main()
