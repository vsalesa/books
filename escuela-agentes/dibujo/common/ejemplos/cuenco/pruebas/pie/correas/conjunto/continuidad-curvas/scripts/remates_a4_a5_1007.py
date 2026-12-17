"""Profile checks of A4 leather edge and A5 seating below the strap. No rendering."""
import csv
import sys
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter, map_coordinates
def read(path,ref=False):
    a=np.asarray(Image.open(path).convert('RGB'),dtype=float) @ [.2126,.7152,.0722]
    if ref:
        y,x=np.indices((259,434),dtype=float)
        a=map_coordinates(a,(237.47354+1.32193154*y+.03077790*x,
                              1222.65518+1.3210791*x-.03008875*y),order=1)
    assert a.shape==(259,434)
    return a
assert len(sys.argv)==4
w=csv.writer(sys.stdout)
w.writerow(('image','id','sigma','station','transition','neighbor','protected'))
for tag,path in zip(('ref','999','1007'),sys.argv[1:]):
    a=read(path,tag=='ref')
    for s in (0,1.15):
        v=gaussian_filter(a,s) if s else a
        for y in range(350,374,2):
            def med(lo,hi):return np.median(v[y-176:y-173,lo-876:hi+1-876])
            vals=(med(1120,1124)-med(1107,1110),med(1114,1117)-med(1107,1110),med(1126,1129)-med(1120,1124))
            w.writerow((tag,'A4',s,y,*(round(z,2) for z in vals)))
        for x in range(1062,1078,2):
            def med(lo,hi):return np.median(v[lo-175:hi+1-175,x-877:x-874])
            vals=(med(398,400)-med(391,393),med(388,390)-med(382,384),med(401,403)-med(398,400))
            w.writerow((tag,'A5',s,x,*(round(z,2) for z in vals)))
