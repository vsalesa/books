"""Diagnose C1 material continuity and D1 exterior halo; read-only."""
import csv,sys
import numpy as np
from PIL import Image
from lote_planos_1015 import lum,registered

def load(p):
    return lum(np.asarray(Image.open(p).convert("RGB"),float))

def main():
    imgs=(lum(registered(sys.argv[1])),load(sys.argv[2]),load(sys.argv[3]))
    w=csv.writer(sys.stdout)
    w.writerow(["zone","x","y","relative_to_992_ridge","reference","retained","study","study_minus_retained"])
    def section(zone,pts):
        for x,y,n in pts:
            v=[a[y-175,x-876] for a in imgs]
            w.writerow([zone,x,y,n,*[round(float(a),1) for a in (*v,v[2]-v[1])]])
    for y in [206,208,210,212,214,216]:
        section("C1-tangent",[(x,y,"") for x in range(1142,1162)])
    for y in range(257,269):
        lo,hi=1281,1297
        r=lo+int(np.argmax(np.diff(imgs[1][y-175,lo-876:hi+1-876])))
        section("D1-normal",[(r+n,y,n) for n in range(-5,9)])
if __name__=="__main__":
    main()
