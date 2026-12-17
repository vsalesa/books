"""Registered tone probes. These are not physical edge detectors."""
import csv, sys
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter, map_coordinates

def luma(p):
    return np.asarray(Image.open(p).convert("RGB"),float) @ [.2126,.7152,.0722]

def rows(ref, study):
    y,x=np.indices((259,434),dtype=float)
    a=map_coordinates(luma(ref),(237.47354+1.32193154*y+.03077790*x,1222.65518+1.3210791*x-.03008875*y),order=1)
    b=luma(study)
    assert a.shape==b.shape
    yield ("image","zone","x","y1","y2","Yp_y1","Yp_y2","delta_Yp")
    specs=[("A1",*s) for s in [(960,304,312),(965,301,309),(970,300,306),(975,298,305),(980,297,304),(985,296,303),(990,295,302)]]
    specs += [("C2",k,228,233) for k in range(1200,1219,2)]
    for name,im in [("reference",a),("1008",b)]:
        v=gaussian_filter(im,.8)
        for z,k,y1,y2 in specs:
            lo,hi=v[y1-175,k-876],v[y2-175,k-876]
            yield name,z,k,y1,y2,*(round(float(c),1) for c in (lo,hi,hi-lo))

if __name__=="__main__":
    csv.writer(sys.stdout,lineterminator="\n").writerows(rows(*sys.argv[1:]))
