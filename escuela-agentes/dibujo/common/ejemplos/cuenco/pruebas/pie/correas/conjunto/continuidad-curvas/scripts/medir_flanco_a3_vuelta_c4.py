"""Registered tone probes; not a physical edge detector."""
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
    yield ("image","zone","section","a_px","b_px","c_px","Yp_a","Yp_b","Yp_c","delta_a_b","delta_b_c")
    for name,im in [("reference",a),("1008",b)]:
        v=gaussian_filter(im,.8)
        for k,lo,hi in [(332,1060,1065),(336,1061,1066),(340,1062,1066),(344,1063,1068),(346,1063,1068),(348,1063,1068),(350,1064,1069)]:
            q=lambda u:v[k-175,u-876]
            m=min(range(lo,hi+1),key=q)
            z=[q(m-5),q(m),q(m+4)]
            yield name,"A3",k,m-5,m,m+4,*(round(float(c),1) for c in [*z,z[1]-z[0],z[2]-z[1]])
        for k in range(1260,1275,2):
            z=[float(np.mean(v[q-175:q-172,k-876])) for q in (215,220,225)]
            yield name,"C4",k,216,221,226,*(round(c,1) for c in [*z,z[1]-z[0],z[2]-z[1]])

if __name__=="__main__":
    csv.writer(sys.stdout,lineterminator="\n").writerows(rows(*sys.argv[1:]))
