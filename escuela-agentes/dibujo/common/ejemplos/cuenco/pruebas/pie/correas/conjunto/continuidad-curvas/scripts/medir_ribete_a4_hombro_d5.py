"""Registered tone probes. No physical edges inferred."""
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
    yield ("image","zone","section","metric","value")
    for name,im in [("reference",a),("1008",b)]:
        v=gaussian_filter(im,.8); q=lambda x,y:v[y-175,x-876]
        for j in (359,361,363,365,367,369,371,373,375):
            yield name,"A4",j,"right_plane_minus_inner",round(float(np.mean([q(x,j) for x in range(1118,1123)])-np.mean([q(x,j) for x in range(1110,1115)])),1)
        for i in (1254,1256,1258,1260,1262,1264,1266,1268,1270):
            yield name,"D5",i,"y274_minus_y270_to_y278_midpoint",round(float(q(i,274)-(q(i,270)+q(i,278))/2),1)

if __name__=="__main__":
    csv.writer(sys.stdout,lineterminator="\n").writerows(rows(*sys.argv[1:]))
