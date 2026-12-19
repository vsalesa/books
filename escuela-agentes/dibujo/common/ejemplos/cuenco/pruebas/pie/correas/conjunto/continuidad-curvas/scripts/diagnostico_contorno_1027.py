"""Read-only traces of D1's outer gradient and B1's tangential patch."""
import csv,sys
import numpy as np
from PIL import Image
from lote_planos_1015 import lum,registered

def load(p):
    return lum(np.asarray(Image.open(p).convert("RGB"),float))

def main():
    ims=lum(registered(sys.argv[1])),load(sys.argv[2]),load(sys.argv[3])
    w=csv.writer(sys.stdout);w.writerow(["zone","feature","x0","y","x1","ref","base","trial","error_base","error_trial"])
    for y in range(255,272):
        rays=[a[y-175,1278-876:1297-876+1] for a in ims]
        peaks=[np.diff(v) for v in rays]
        x=[1278+int(np.argmax(v)) for v in peaks]
        w.writerow(["D1","strongest_rise_x",1278,y,1297,*x,abs(x[0]-x[1]),abs(x[0]-x[2])])
        # Bright-side proxy only: the rightmost rise across a robust threshold.
        # It is reported separately from the strongest slope or physical outline.
        v=[np.flatnonzero((s[:-1]<218)&(s[1:]>=218)) for s in rays]
        if all(len(i) for i in v):
            cs=[1278+int(i[-1]) for i in v]
            w.writerow(["D1","rightmost_rise_218",1278,y,1297,*cs,abs(cs[0]-cs[1]),abs(cs[0]-cs[2])])
    for y in [305,306,307,308,309,310,311,314,317]:
        for x in range(1118,1130):
            a,b,c=[float(v[y-175,x+1-876]-v[y-175,x-876]) for v in ims]
            w.writerow(["B1","tangent_step",x,y,x+1,*[round(t,1) for t in (a,b,c,abs(a-b),abs(a-c))]])
if __name__=="__main__":
    main()
