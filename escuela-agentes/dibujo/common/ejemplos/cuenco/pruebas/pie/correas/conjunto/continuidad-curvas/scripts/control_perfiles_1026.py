"""Read-only regressions for a longitudinal C1 join and a coupled D1 profile."""
import csv,sys
import numpy as np
from PIL import Image
from lote_planos_1015 import lum,registered

def load(p):
    return lum(np.asarray(Image.open(p).convert("RGB"),float))

def main():
    imgs=lum(registered(sys.argv[1])),load(sys.argv[2]),load(sys.argv[3])
    w=csv.writer(sys.stdout)
    w.writerow(["zone","feature","x0","y","x1","reference","retained","study","err_retained","err_study"])
    def check(z,n,x0,y,x1):
        a,b,c=[float(v[y-175,x1-876]-v[y-175,x0-876]) for v in imgs]
        w.writerow([z,n,x0,y,x1,*map(lambda f:round(f,1),(a,b,c,abs(a-b),abs(a-c)))])
    for y in [206,208,210,212,214,216]:
        check("C1","tangent_start",1144,y,1145)
        check("C1","tangent_end",1157,y,1158)
    for y,face,dip,rise in [(261,1282,1287,1287),(262,1283,1287,1288),
                             (263,1283,1288,1288),(264,1286,1288,1290),(265,1287,1288,1290)]:
        check("D1","dip_relative_to_face",face,y,dip)
        check("D1","exit_slope",rise,y,rise+1)
if __name__=="__main__":
    main()
