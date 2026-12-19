"""Normal cuts at four reserve locations. No raster edits."""
import csv,sys
import numpy as np
from PIL import Image
from lote_planos_1015 import lum,registered

def main():
    ims=lum(registered(sys.argv[1])),lum(np.asarray(Image.open(sys.argv[2]).convert("RGB"),float))
    w=csv.writer(sys.stdout);w.writerow(["zone","x","y","reference","retained","ref_minus_retained"])
    for zone,axis,stations,lo,hi in (
        ("A2-interior",0,[1068,1071,1074,1077,1080],266,286),
        ("B1-center",0,[1118,1121,1124,1127,1130],298,322),
        ("B2-exit",0,[1204,1207,1210,1213,1216],305,324),
        ("D2-exit",1,[317,320,323,326,329],1283,1300),
    ):
        for u in stations:
            for v in range(lo,hi):
                x,y=(u,v) if not axis else (v,u)
                a,b=(float(m[y-175,x-876]) for m in ims)
                w.writerow([zone,x,y,round(a,1),round(b,1),round(a-b,1)])
if __name__=="__main__":
    main()
