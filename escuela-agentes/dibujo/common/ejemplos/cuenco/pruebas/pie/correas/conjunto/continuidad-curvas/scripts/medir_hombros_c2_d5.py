"""Fixed luminance samples across C2's shoulder and D5's upper skin."""
import csv,sys
import numpy as np
from PIL import Image
from scipy.ndimage import map_coordinates,gaussian_filter
def read(p):return np.asarray(Image.open(p).convert("RGB"),float)@[.2126,.7152,.0722]
def rows(ref,base,study):
    y,x=np.indices((259,434),dtype=float)
    a=map_coordinates(read(ref),(237.47354+1.32193154*y+.03077790*x,1222.65518+1.3210791*x-.03008875*y),order=1)
    yield ['image','zone','section','band_1','band_2','band_3','delta_12','delta_23']
    for name,v0 in [('reference',a),('1008',read(base)),('1009',read(study))]:
        assert v0.shape==a.shape
        v=gaussian_filter(v0,.8)
        q=lambda xx,yy:float(v[yy-175,xx-876])
        for xx in range(1196,1219,2):
            z=[np.mean([q(xx,j) for j in rr]) for rr in (range(222,225),range(225,228),range(228,231))]
            yield name,'C2',xx,*(round(float(c),1) for c in [*z,z[1]-z[0],z[2]-z[1]])
        for yy in range(266,281):
            z=[np.mean([q(j,yy) for j in rr]) for rr in ((1255,1256,1257),(1259,1260,1261),(1263,1264,1265))]
            yield name,'D5',yy,*(round(float(c),1) for c in [*z,z[1]-z[0],z[2]-z[1]])
if __name__=="__main__":csv.writer(sys.stdout,lineterminator="\n").writerows(rows(*sys.argv[1:]))
