"""Registered controls on C3's return and C4's visible inside shoulder."""
import csv,sys
import numpy as np
from PIL import Image
from scipy.ndimage import map_coordinates,gaussian_filter
def read(p):
    return np.asarray(Image.open(p).convert("RGB"),float)@[.2126,.7152,.0722]
def diag(ref,base,study):
    y,x=np.indices((259,434),dtype=float)
    a=map_coordinates(read(ref),(237.47354+1.32193154*y+.03077790*x,1222.65518+1.3210791*x-.03008875*y),order=1)
    yield ['image','zone','section','first','second','third','first_to_second','second_to_third','boundary_hit']
    for name,v0 in [('reference',a),('1008',read(base)),('1009',read(study))]:
        assert v0.shape==a.shape
        v=gaussian_filter(v0,.8)
        q=lambda xx,yy:float(v[yy-175,xx-876])
        for yy in range(230,246,2):
            l=(1233 if yy<234 else 1232)
            i=max(range(l,l+6),key=lambda xx:q(xx,yy))
            j=max(range(1239,1245),key=lambda xx:q(xx,yy))
            k=min(range(i,j+1),key=lambda xx:q(xx,yy))
            yield name,'C3',yy,i,k,j,round(q(k,yy)-q(i,yy),1),round(q(j,yy)-q(k,yy),1),int(k in (i,j))
        for xx in range(1258,1273,2):
            f=lambda a:float(np.mean([q(xx,j) for j in range(a-1,a+2)]))
            yield name,'C4',xx,216,221,226,round(f(221)-f(216),1),round(f(226)-f(221),1),''
if __name__=="__main__":csv.writer(sys.stdout,lineterminator="\n").writerows(diag(*sys.argv[1:]))
