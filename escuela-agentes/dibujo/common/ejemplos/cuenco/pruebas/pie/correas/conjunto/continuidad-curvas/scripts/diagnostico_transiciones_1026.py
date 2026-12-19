"""Read-only directional measurements in reserve areas of the numbered map."""
import csv,sys
import numpy as np
from PIL import Image
from lote_planos_1015 import lum,registered

def main():
    ims=lum(registered(sys.argv[1])),lum(np.asarray(Image.open(sys.argv[2]).convert("RGB"),float))
    w=csv.writer(sys.stdout);w.writerow(["zone","x","y","reference","retained","ref_minus_retained"])
    for zone,axis,stations,lo,hi in (
        ("A1-exit",0,[1040,1044,1048,1052,1056],287,308),
        ("A3-low",1,[361,364,367,370,373],1060,1081),
        ("B4-distal",0,[1212,1215,1218,1221,1224],337,363),
        ("C3-return",1,[219,222,225,228,231],1224,1254),
        ("A5-sole",0,[1107,1110,1113,1116,1119],372,396),
        ("D3-shoulder",1,[327,330,333,336,339],1251,1277),
    ):
        for u in stations:
            for v in range(lo,hi):
                x,y=(u,v) if not axis else (v,u)
                a,b=(float(m[y-175,x-876]) for m in ims)
                w.writerow([zone,x,y,round(a,1),round(b,1),round(a-b,1)])
if __name__=="__main__":
    main()
