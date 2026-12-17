"""Held-out profile checks at the C2 lip and D5 Achilles blur. No rendering."""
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
assert len(sys.argv)==5
w=csv.writer(sys.stdout)
w.writerow(('image','id','sigma','station','signal','control'))
for tag,path in zip(('ref','999','1005','1007'),sys.argv[1:]):
    a=read(path,tag=='ref')
    for s in (0,1.15):
        v=gaussian_filter(a,s) if s else a
        for x in range(1200,1219,2):
            lo=slice(x-877,x-874)
            delta=np.median(v[233-175,lo]-v[229-175,lo])
            control=np.median(v[225-175,lo]-v[221-175,lo])
            w.writerow((tag,'C2',s,x,round(delta,2),round(control,2)))
        for y in range(266,281):
            r=v[y-175]
            def med(x):return np.median(r[x-877:x-874])
            w.writerow((tag,'D5',s,y,round(med(1262)-med(1254),2),round(med(1270)-med(1266),2)))
